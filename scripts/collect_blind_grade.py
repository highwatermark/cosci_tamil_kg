"""Collect one sealed external grading return and its measured CLI session.

    python3 -I scripts/collect_blind_grade.py RUN JOB_FOLDER [--smoke-only | --also-smoke]

JOB_FOLDER contains blind/ and logs/ from run_blind_grader.py. The default
archives the returned file in RUN/graded/. A smoke-only run archives it in
RUN/cli-smoke/. With --also-smoke one production file serves both purposes.
"""

import argparse
from datetime import datetime
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_wave_gate import PART_B_KEY, check_return, packet_keys, read_json, require
from make_sangam_packets import packet_retag_kind
from run_blind_grader import MODELS, decode_answer, digest, parse_google


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def normalized_json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False)


def canonical_answer(text):
    return normalized_json(decode_answer(text))


def input_and_return(run, folder, receipt):
    role = receipt["role"]
    seals = receipt["input_sha256"]
    require(isinstance(seals, dict) and len(seals) == 2, "expected two sealed inputs")
    packets = [name for name in seals if re.fullmatch(r"packet_[1-9]\d*\.md", name)]
    briefs = [name for name in seals if re.fullmatch(r"[a-z]+-grader-brief\.md", name)]
    require(len(packets) == len(briefs) == 1, "invalid sealed packet or grader brief name")
    packet, brief = packets[0], briefs[0]
    packet_number = int(Path(packet).stem.removeprefix("packet_"))
    output = folder / f"{Path(packet).stem}.{role}.json"
    files = list(folder.iterdir())
    require(all(p.is_file() and not p.is_symlink() for p in files)
            and {p.name for p in files} == {packet, brief, output.name},
            "assigned folder must contain its two inputs and exactly its packet/role return")
    manifest = read_json(run / "blind-inputs.json")
    require(isinstance(manifest, dict) and manifest.get(packet) == seals, "input hashes disagree with the wave seal")
    for name, archived in ((packet, run / packet), (brief, run / "briefs" / brief)):
        require(digest(folder / name) == seals[name] == digest(archived),
                f"{name} differs from the sealed input")
    payload = output.read_bytes()
    require(sha256(payload) == receipt["output_sha256"], "returned file differs from receipt digest")
    keyed = packet_keys(run / "key.json")
    require(packet_number in keyed, "the returned packet is absent from the wave key")
    links, tags = keyed[packet_number]["A"], keyed[packet_number]["B"]
    kinds = {row.get("fieldset", "akam") for row in tags}
    require(len(kinds) <= 1, "mixed Part B field sets")
    part_b = PART_B_KEY[packet_retag_kind(links, tags)]
    check_return(output, links, tags, part_b)
    require(receipt["items"] == {"links": len(links), part_b: len(tags)}, "receipt item counts differ")
    return packet_number, output.name, payload


def numeric_fields(data, names, *, integers=False):
    require(isinstance(data, dict), "invalid numeric receipt block")
    counts = {}
    for name in names:
        if data.get(name) is not None:
            value = data[name]
            valid_type = type(value) is int if integers else type(value) in (int, float)
            require(valid_type and math.isfinite(value) and value >= 0,
                    f"invalid numeric receipt field {name}")
            counts[name] = value
    return counts


def token_usage(data):
    require(isinstance(data, dict), "invalid provider usage block")
    counts = numeric_fields(data, [k for k in data if re.fullmatch(r"[a-z0-9_]*tokens", k)], integers=True)
    for group in ("input_tokens_details", "output_tokens_details", "cache_creation"):
        if data.get(group) is not None:
            counts[group] = token_usage(data[group])
    return counts


def usage_evidence(role, measured):
    counts = token_usage(measured)
    evidence = {"usage": counts}
    if measured.get("iterations") is not None:
        require(isinstance(measured["iterations"], list), "invalid provider iteration usage")
        evidence["iteration_usage"] = [token_usage(item) for item in measured["iterations"]]
    expected = ["input_tokens", "output_tokens"]
    if role == "g1":
        expected.extend(("cache_read_input_tokens", "cache_creation_input_tokens",
                         "output_tokens_details.thinking_tokens"))
    else:
        expected.extend(("cache_read_tokens", "thinking_tokens", "total_tokens"))
    reported = {key for key, value in counts.items() if type(value) is int}
    for group, fields in counts.items():
        if isinstance(fields, dict):
            reported.update(f"{group}.{key}" for key in fields)
    missing = [field for field in expected if field not in reported]
    if missing:
        evidence["unreported_usage_fields"] = missing
    return evidence


def gemini_response(session_id, expected_model, response):
    """Read only this conversation's final model reply. The short transcript can truncate it."""
    log_dir = (Path.home() / ".gemini" / "antigravity-cli" / "brain" / session_id
               / ".system_generated" / "logs")
    unavailable = {"status": "unavailable"}
    for name in ("transcript_full.jsonl", "transcript.jsonl"):
        path = log_dir / name
        try:
            stream = path.open(encoding="utf-8")
        except (FileNotFoundError, PermissionError):
            continue
        final = None
        with stream:
            for line in stream:
                if not line.strip():
                    continue
                row = json.loads(line)
                if (row.get("source"), row.get("type"), row.get("status")) == ("MODEL", "PLANNER_RESPONSE", "DONE"):
                    final = {k: row.get(k) for k in ("model", "step_index", "content", "truncated_fields")}
        if final is None:
            continue
        require(final["model"] == expected_model, "Gemini final response records a different model")
        metadata = {"source": "MODEL", "type": "PLANNER_RESPONSE", "transcript": name,
                    "step_index": final["step_index"], "model": final["model"]}
        if "content" in (final["truncated_fields"] or ()):
            unavailable.update(metadata, response_match="truncated")
            continue
        text = final["content"]
        require(isinstance(text, str), "Gemini final response lacks text")
        exact = text.strip() == response.strip()
        require(exact or canonical_answer(text) == canonical_answer(response),
                "Gemini final response differs from the CLI return")
        return {**metadata, "status": "verified",
                "response_match": "trimmed_text" if exact else "parsed_json",
                "response_sha256": sha256(text.strip().encode())}
    return unavailable


def provider_session(receipt, raw_path, payload):
    role = receipt["role"]
    model = MODELS[role]
    require(receipt["requested_model"] == receipt["reported_model"] == model and receipt["effort"] == "high",
            "incorrect requested model, reported model or effort for this role")
    require(receipt["client"] == {"g1": "claude", "g2": "agy"}[role], "wrong CLI for this role")
    require(digest(raw_path) == receipt["provider_output_sha256"], "original provider output digest differs")
    session_id = receipt["session_id"]
    require(isinstance(session_id, str) and str(UUID(session_id)) == session_id, "invalid CLI session ID")
    details = {}
    if role == "g1":
        result = read_json(raw_path)
        require(result["type"] == "result" and result["subtype"] == "success" and result["is_error"] is False
                and result["num_turns"] == 1 and result["session_id"] == session_id,
                "expected a single successful Claude result for this session")
        by_model = result["modelUsage"]
        require(isinstance(by_model, dict) and set(by_model) == {model} and isinstance(by_model[model], dict)
                and normalized_json(by_model) == normalized_json(receipt["by_model"])
                and by_model[model].get("canonicalModel", model) == model, "Claude model usage differs")
        counters = [key for key in by_model[model] if re.fullmatch(r"[a-zA-Z0-9]*Tokens", key)
                    and not key.startswith("max")]
        model_usage = numeric_fields(by_model[model], [*counters, "webSearchRequests"], integers=True)
        model_usage.update(numeric_fields(by_model[model], ("costUSD",)))
        details["by_model"] = {model: model_usage}
        if "uuid" in result:
            details["client_result_id"] = str(UUID(result["uuid"]))
        evidence = "Claude result.modelUsage"
        duration_key, duration = "client_duration_ms", result.get("duration_ms")
        response = result["result"]
    else:
        result, init = parse_google(raw_path)
        require(result["conversation_id"] == session_id and init.get("model") == model,
                "Gemini initialization or session ID differs")
        selection = {k: init[k] for k in ("model", "effort", "permission_mode") if k in init}
        require(selection == receipt["client_init"] and selection.get("effort", "high") == "high",
                "Gemini CLI selection differs")
        evidence = "Antigravity init.model"
        duration_key, duration = "client_duration_seconds", result.get("duration_seconds")
        response = result["response"]
        details["gemini_response"] = gemini_response(session_id, model, response)
    measured, recorded = result.get("usage"), receipt.get("usage")
    require(all(v is None or isinstance(v, dict) for v in (measured, recorded)),
            "invalid provider or receipt usage block")
    require(receipt["model_evidence"] == evidence and receipt.get(duration_key) == duration
            and normalized_json(recorded or {}) == normalized_json(measured or {}),
            "receipt differs from the provider model or measurements")
    require(canonical_answer(response) == canonical_answer(payload.decode("utf-8")),
            "provider answer differs from the returned grade")
    details.update(numeric_fields(receipt, (duration_key, "elapsed_seconds")))
    details.update(usage_evidence(role, measured or {}))
    details.update(model_evidence=evidence,
                   response_sha256=sha256(response.strip().encode()), num_turns=1)
    return details


def merge_session(models, entry, uses):
    sessions = models.setdefault("grader_sessions", [])
    require(isinstance(sessions, list) and all(isinstance(s, dict) for s in sessions),
            "grader_sessions must be an array of session records")
    matching = [s for s in sessions if s.get("session_id") == entry["session_id"]]
    require(len(matching) <= 1, "duplicate archived session ID")
    if not matching:
        sessions.append(dict(entry, uses=uses))
        return True
    prior = matching[0]
    require(all(k not in prior or prior[k] == v for k, v in entry.items() if k != "gemini_response"),
            "this session ID is already archived with different evidence")
    observed = prior.get("gemini_response", {})
    if observed.get("status") == "verified" and entry.get("gemini_response", {}).get("status") == "unavailable":
        entry["gemini_response"] = observed
    prior_uses = prior.get("uses", [])
    require(isinstance(prior_uses, list) and set(prior_uses) <= {"production", "smoke"},
            "invalid archived uses for this session")
    combined = dict(prior, **entry, uses=[use for use in ("production", "smoke") if use in uses or use in prior_uses])
    if combined == prior:
        return False
    prior.update(combined)
    return True


def archive(destination, payload, models_path, updated_models):
    """Never replace a grade. Install it before publishing an index that references it."""
    existing = destination.exists()
    require(not destination.is_symlink() and not destination.parent.is_symlink()
            and (not existing or destination.read_bytes() == payload),
            f"refusing to replace a different archived return at {destination.parent.name}/{destination.name}")
    destination.parent.mkdir(exist_ok=True)
    installed = False
    try:
        if not existing:
            with tempfile.NamedTemporaryFile(dir=destination.parent) as tmp:
                tmp.write(payload)
                tmp.flush()
                os.link(tmp.name, destination)
                installed = True
        if updated_models is not None:
            with tempfile.NamedTemporaryFile(dir=models_path.parent, delete=False) as tmp:
                temp_path = Path(tmp.name)
                try:
                    os.fchmod(tmp.fileno(), stat.S_IMODE(models_path.stat().st_mode))
                    tmp.write(updated_models)
                    tmp.flush()
                    os.replace(temp_path, models_path)
                finally:
                    temp_path.unlink(missing_ok=True)
    except OSError:
        if installed:
            destination.unlink()
        raise


def extract_saved_ballot(job, receipt):
    """Recover the structured answer from a successful CLI call rejected by the old JSON reader."""
    require(receipt.get("state") == "failed" and receipt.get("exit_code") == 0
            and str(receipt.get("error", "")).startswith(("Expecting value:", "Extra data:",
                                                         "Unexpected content after the ballot's closing fence")),
            "saved result is not a completed session with a JSON formatting error")
    raw = job / "logs/result.log"
    require(digest(raw) == receipt["provider_output_sha256"], "original provider output digest differs")
    text = (read_json(raw)["result"] if receipt["role"] == "g1" else parse_google(raw)[0]["response"])
    answer = decode_answer(text)
    payload = (json.dumps(answer, ensure_ascii=False, indent=2) + "\n").encode()
    provider_session(receipt, raw, payload)
    folder = job / "blind"
    seals = receipt["input_sha256"]
    packets = [n for n in seals if re.fullmatch(r"packet_[1-9]\d*\.md", n)]
    require(len(packets) == 1 and len(seals) == 2, "expected the original packet and brief")
    out = folder / f"{Path(packets[0]).stem}.{receipt['role']}.json"
    require(not out.is_symlink() and all(p.is_file() and not p.is_symlink() for p in folder.iterdir())
            and {p.name: digest(p) for p in folder.iterdir() if p != out} == seals,
            "the original sealed workspace differs")
    if out.exists():
        require(out.read_bytes() == payload, "saved result disagrees with the existing output")
    else:
        with out.open("xb") as stream:
            stream.write(payload)
    return dict(receipt, state="returned", output_sha256=sha256(payload),
                items={k: len(v) for k, v in answer.items() if isinstance(v, list)})


def collect(run, job, smoke_only=False, also_smoke=False, extract_saved=False):
    logs = job / "logs"
    require(all(p.is_file() and not p.is_symlink() for p in (logs / "receipt.json", logs / "result.log")),
            "expected the original runner receipt and CLI output")
    receipt = read_json(logs / "receipt.json")
    if extract_saved:
        require(receipt.get("role") in MODELS, "unknown grader role")
        receipt = extract_saved_ballot(job, receipt)
    require(isinstance(receipt, dict) and receipt.get("state") == "returned" and receipt.get("exit_code") == 0,
            "the grader has not returned successfully")
    require(receipt.get("role") in MODELS, "unknown grader role")
    number, filename, payload = input_and_return(run, job / "blind", receipt)
    details = provider_session(receipt, logs / "result.log", payload)
    require(isinstance(receipt["client_version"], str) and re.fullmatch(r"[\w. +()-]+", receipt["client_version"]),
            "invalid CLI version")
    require(datetime.fromisoformat(receipt["started_utc"]).tzinfo is not None, "missing session timezone")
    entry = {k: receipt[k] for k in ("role", "session_id", "requested_model", "reported_model", "effort",
                                     "client", "client_version", "started_utc", "input_sha256", "output_sha256",
                                     "provider_output_sha256", "items")}
    entry.update(packet=number, **details)
    if extract_saved:
        entry["saved_response_extraction"] = {"original_receipt_sha256": digest(logs / "receipt.json"),
                                              "format": "one JSON ballot followed by a count summary"}
    uses = ["smoke"] if smoke_only else ["production"]
    if also_smoke:
        uses.append("smoke")
    models_path = run / "models.json"
    directory = os.open(run, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        models = read_json(models_path)
        require(isinstance(models, dict), "models.json must be an object")
        updated = None
        if merge_session(models, entry, uses):
            updated = (json.dumps(models, ensure_ascii=False, indent=2) + "\n").encode()
        archive(run / ("cli-smoke" if smoke_only else "graded") / filename, payload, models_path, updated)
    finally:
        os.close(directory)
    return filename, uses


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", type=Path)
    parser.add_argument("job_folder", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--smoke-only", action="store_true")
    mode.add_argument("--also-smoke", action="store_true")
    parser.add_argument("--extract-saved", action="store_true",
                        help="Read a successful client's original response after a local JSON formatting failure")
    args = parser.parse_args()
    try:
        filename, uses = collect(args.run, args.job_folder, args.smoke_only, args.also_smoke, args.extract_saved)
    except (OSError, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"Collection failed: {exc}")
    print(f"Verified {filename} ({', '.join(uses)})")
