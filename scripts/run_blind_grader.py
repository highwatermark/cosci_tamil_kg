"""Run one high-effort external grader in a sealed two-file workspace.

python3 -I scripts/run_blind_grader.py g1|g2 BLIND_FOLDER LOG_FOLDER

The orchestrator prepares a separate working folder for every assignment and
attempt, verifies its hashes against the wave, and collects the return after
validation. The packet and brief are supplied in full on stdin. The clients
cannot use file, web, shell or MCP tools to consult other material. Raw client
output stays in the log folder outside the workspace and repository. This
command never scores a packet, writes into a wave, or retries a paid request.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time


MODELS = {"g1": "claude-opus-5-5", "g2": "gemini-4-neon-high"}
ROOT = Path(__file__).resolve().parents[1]
ASSIGNMENT = (
    "You are an independent blind grader of Tamil literature. The complete "
    "grader brief comes first, followed by one complete packet. Read the brief, "
    "then every line of the packet. Use only these two documents. Grade every "
    "LINK on its merits from the supplied Tamil. The readings and proposed "
    "relations are claims to check. Independently complete every Part B item. "
    "Use no tools, other files, past conversations, web, remembered translations "
    "or modern commentary. Do not aim for any proportion of passes or failures. "
    "Retain the exact endpoint IDs, item order and array names requested in the "
    "packet. Give the deciding Tamil in each link reason. Return just the "
    "requested JSON object. The caller saves this response to the assigned file."
)
SENSE_ASSIGNMENT = (
    "You are an independent blind reader of Tamil literature. The complete "
    "brief comes first, followed by one complete packet. Read the brief, then "
    "every line of the packet. Use only these two documents. Answer every "
    "QUESTION on its merits from the supplied Tamil. The readings are claims to "
    "check. Use no tools, other files, past conversations, web, remembered "
    "translations or modern commentary. Do not aim for any proportion of "
    "answers. Retain the exact question labels, verse IDs and concept IDs in "
    "packet order. Give the deciding Tamil in each reason. Return just the "
    "requested JSON object. The caller saves this response to the assigned file."
)


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def count_summary_line(line):
    """Recognize count labels and numerical summaries; a revision is not a count summary."""
    if re.fullmatch(r"- \*\*Part [AB](?: [\w -]+)?:\*\* [^{}`\[\]]*\d[^{}`\[\]]*", line):
        return True
    label = line.strip(" *-").replace("**", "").casefold()
    if label == "there were no links to grade in this packet, so no grade, `teaches` or `gains` counts apply.":
        return True
    if re.fullmatch(r"part b \(\d+ units?\)", label):
        return True
    if re.fullmatch(r"(?:claims|rejected candidates|echoes): (?:\d+(?: in total|, one per unit)?|none found)\.", label):
        return True
    schools = r"(?:jain|buddhist|vedic|saiva|vaishnava|ajivika|lokayata|general)"
    stances = r"(?:asserted|reported|refuted)"
    return any(re.fullmatch("by "+kind+r": "+name+r" \d+(?:, "+name+r" \d+)*\.(?: no "+name+
                            r"(?:(?:, | or )"+name+r")* claims\.)?", label)
               for kind, name in (("school", schools), ("stance", stances)))


def decode_answer(text):
    """Read one JSON ballot, including a fenced ballot followed by the brief's count summary."""
    body = text.strip()
    if body.startswith("```"):
        opening, newline, rest = body.partition("\n")
        body, closing, summary = rest.partition("\n```")
        if not newline or opening.strip().lower() not in ("```", "```json") or not closing:
            raise ValueError("Expected a complete JSON code block")
        for line in summary.strip().splitlines():
            if line.strip() and not count_summary_line(line.strip()):
                raise ValueError("Unexpected content after the ballot's closing fence")
    answer = json.loads(body)
    if not isinstance(answer, dict) or not isinstance(answer.get("links"), list):
        raise ValueError("Grader did not return a packet object with a links array")
    if "senses" in answer and not isinstance(answer["senses"], list):
        raise ValueError("Grader returned a senses field that is not an array")
    return answer


def cli(role, logs, assignment=ASSIGNMENT):
    if role == "g1":
        return ["claude", "--print", "--model", MODELS[role], "--effort", "high",
                "--safe-mode", "--tools", "", "--strict-mcp-config",
                "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands",
                "--no-chrome", "--no-session-persistence", "--permission-mode",
                "dontAsk", "--output-format", "json", "--system-prompt", assignment]
    denied = ["read_file", "write_file", "read_url", "execute_url", "command", "mcp"]
    settings = {"allowNonWorkspaceAccess": False, "toolPermission": "request-review",
                "permissions": {"deny": [name + "(*)" for name in denied]}}
    return ["agy", "--model", MODELS[role], "--effort", "high", "--sandbox",
            "--new-project", "--disable-slash-commands", "--settings",
            json.dumps(settings), "--log-file", str(logs/"client.log"),
            "--input-format", "stream-json", "--output-format", "stream-json",
            "--print", ""]


def parse_google(path):
    init = None
    results = []
    tool_calls = set()
    with path.open() as stream:
        for line in stream:
            if not line.strip():
                continue
            event = json.loads(line)
            if event.get("event") == "init":
                init = event
            elif event.get("event") == "result":
                results.append(event["result"])
            step = event.get("step_update", {})
            if step.get("tool_info") or step.get("subagent_info"):
                tool_calls.add(step.get("step_type", "tool"))
    if not init or len(results) != 1:
        raise ValueError("Missing session initialization or single terminal result")
    result = results[0]
    if result.get("status") != "SUCCESS":
        raise ValueError(str(result.get("error") or result.get("status"))[:650])
    if init.get("conversation_id") != result.get("conversation_id") or result.get("num_turns") != 1:
        raise ValueError("Conversation identity or number of turns is inconsistent")
    if tool_calls:
        raise ValueError("Unexpected tool activity: " + ", ".join(sorted(tool_calls)))
    return result, init["init"]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("role", choices=MODELS)
    ap.add_argument("folder", type=Path)
    ap.add_argument("logs", type=Path)
    args = ap.parse_args()
    folder, logs = args.folder.resolve(strict=True), args.logs.resolve(strict=True)
    if (folder.is_relative_to(ROOT) or logs.is_relative_to(ROOT) or logs.is_relative_to(folder)
            or folder.is_relative_to(logs) or any(logs.iterdir())):
        ap.error("Use separate fresh grading and log folders, both outside the repository")
    files = list(folder.iterdir())
    if len(files) != 2 or any(p.is_symlink() or not p.is_file() for p in files):
        ap.error("Each new grading folder must contain only the two ordinary input files")
    packets = [p for p in files if re.fullmatch(r"packet_\d+\.md", p.name)]
    briefs = [p for p in files if re.fullmatch(r"[a-z]+-grader-brief\.md", p.name)]
    if len(packets) != 1 or len(briefs) != 1:
        ap.error("Expected one packet and one named grader brief")
    packet, brief = packets[0], briefs[0]
    out = folder / f"{packet.stem}.{args.role}.json"
    original = {p.name: digest(p) for p in files}
    docs = f"--- {brief.name} ---\n{brief.read_text()}\n--- {packet.name} ---\n{packet.read_text()}"
    assignment = SENSE_ASSIGNMENT if brief.name == "sense-grader-brief.md" else ASSIGNMENT
    command = cli(args.role, logs, assignment)
    payload = docs if args.role == "g1" else json.dumps({
        "event": "user", "message": {"content": assignment + "\n\n" + docs}},
        ensure_ascii=False) + "\n"
    version = subprocess.check_output([command[0], "--version"], cwd=folder, text=True).strip()
    meta = {"role": args.role, "requested_model": MODELS[args.role], "effort": "high",
            "client": command[0], "client_version": version, "input_sha256": original,
            "started_utc": datetime.now(timezone.utc).isoformat(), "state": "running"}
    dump(logs/"receipt.json", meta)
    raw = logs/"result.log"
    start = time.monotonic()
    try:
        with raw.open("xb") as stdout, (logs/"stderr.log").open("xb") as stderr:
            proc = subprocess.run(command, cwd=folder, input=payload.encode(), stdout=stdout, stderr=stderr)
        meta["elapsed_seconds"] = round(time.monotonic() - start, 3)
        meta["exit_code"] = proc.returncode
        meta["provider_output_sha256"] = digest(raw)
        if args.role == "g1":
            result = json.loads(raw.read_bytes())
            usage = result.get("usage", {})
            by_model = result.get("modelUsage") or {}
            meta.update(session_id=result.get("session_id"), usage=usage, by_model=by_model,
                        client_duration_ms=result.get("duration_ms"))
            if result.get("is_error") or proc.returncode:
                raise ValueError(str(result.get("result") or result.get("api_error_status"))[:650])
            if set(by_model) != {MODELS["g1"]} or result.get("num_turns") != 1:
                raise ValueError("Expected one Opus 5.5 turn in the provider receipt")
            meta["reported_model"] = next(iter(by_model))
            meta["model_evidence"] = "Claude result.modelUsage"
            content = result["result"]
        else:
            result, init = parse_google(raw)
            meta.update(session_id=result["conversation_id"], usage=result.get("usage", {}),
                        client_duration_seconds=result.get("duration_seconds"),
                        client_init={k:v for k,v in init.items() if k in ("model","effort","permission_mode")})
            if proc.returncode or Path(init["cwd"]).resolve() != folder:
                raise ValueError("Gemini client failed or ran outside its assigned workspace")
            if init.get("model"):
                meta["reported_model"] = init["model"]
                meta["model_evidence"] = "Antigravity init.model"
            content = result["response"]
        answer = decode_answer(content)
        if set(files) != set(folder.iterdir()) or any(digest(p) != original[p.name] for p in files):
            raise ValueError("Sealed inputs changed while the grader was running")
        if not meta.get("reported_model"):
            raise ValueError("The CLI did not identify its model in the grading output")
        observed = re.sub(r"[^a-z0-9]+", "", str(meta["reported_model"]).lower())
        if args.role == "g2" and observed != "gemini4neonhigh":
            raise ValueError("Unexpected Gemini model in client initialization: " + str(meta["reported_model"]))
        dump(out, answer)
        meta.update(state="returned", output_sha256=digest(out),
                    items={k:len(v) for k,v in answer.items() if isinstance(v,list)})
    except (KeyError, OSError, ValueError) as exc:
        meta.update(state="failed", error=str(exc), elapsed_seconds=round(time.monotonic()-start,3))
        raise SystemExit(f"{packet.stem} {args.role} failed: {exc}") from None
    finally:
        dump(logs/"receipt.json", meta)
    print(f"{packet.stem} {args.role} {meta['reported_model']} {meta['elapsed_seconds']:.1f}s {meta['items']}")


if __name__ == "__main__":
    main()
