"""Check the Section 4 gate for one wave or field-set pilot.

    python3 -I scripts/check_wave_gate.py RUN [--history-root GRADING_DIR] [--wave-number N]

Print JSON to stdout. Exit 0 for a pass, 1 for a failed threshold, or 2 for
incomplete/invalid evidence. Read the source-checked key.json and the original
graded/packet_N.g1.json and .g2.json returns. A split-brief wave pools its
immediate keyed subdirectories. For a run with packet Markdown or a blind-input
manifest, also check all packet headers against the key. From Wave 31, check the
Opus/Gemini assignments and severe splits. Per-wave and cumulative sound kappa
are diagnostics. Count every verified grading round through the candidate,
including failed attempts and independently graded repetitions. The cumulative
warning applies from 100 paired ratings. The default history is kg/themes/sangam_grading
in this repository. --wave-number identifies a renamed audit copy. Earlier
waves retain their historical gate. Wave 32 preserves its proposal ballots
and uses one new, twelve-link packet to decide calibration under §4.
"""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book_marks as bm
import tholkappiyam_frame_release as frame_release
from make_sangam_packets import PART_B_HEAD, PART_B_KEY, packet_retag_kind
from score_sangam_grades import GRADES, grade_of, identifiable_kappa

ROLES = ("g1", "g2")
PAIR = {"g1": "claude-opus-5-5", "g2": "gemini-4-neon-high"}
HISTORY_ROOT = Path(__file__).resolve().parents[1] / "kg/themes/sangam_grading"
ROLLING_MIN = 100
RETIRED_CONTROL = ("arutpa:4367", "tiruvasagam:270")
WAVE32_RETIRED = {("arutpa:thani:1:27", "tirumanthiram:331"),
                  ("arutpa:thani:1:56", "acharakkovai:97")}
RELEASE_ROUNDS = {"wave31-retry", "wave31-regrade"}
NULL = type(None)
TAG_FIELDS = {
    "frame": bm.FRAME_FIELDS,
    "song": {"voice": str, "thinai": (str, NULL), "claims": bool, "schools": list},
    "akam": {f: (dict, NULL) for f in ("ullurai", "iraicchi", "ullurai_candidate_rejected",
                                        "iraicchi_candidate_rejected")},
    "ethics": {"domain": str, "items": (list, NULL), "count_word": (str, NULL),
               "norm": (dict, NULL), "pazhamozhi": (dict, NULL)},
    "narrative": {"claims": list, "claims_rejected": list, "echoes": list},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path, digests=None):
    def unique_fields(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), "duplicate JSON field")
        return obj

    raw = path.read_bytes()
    if digests is not None:
        digests[path] = hashlib.sha256(raw).hexdigest()
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_fields)


def link_id(row):
    return row.get("a"), row.get("b"), str(row.get("type", "")).lower()


def packet_keys(path):
    key = read_json(path)
    require(isinstance(key, list) and key, "expected a nonempty key array")
    packets = defaultdict(lambda: {"A": [], "B": []})
    for i, row in enumerate(key, 1):
        require(isinstance(row, dict) and type(row.get("packet")) is int and row["packet"] > 0,
                f"invalid packet number at key row {i}")
        part, kind = row.get("part"), row.get("kind")
        if part == "A":
            require(kind in ("proposal", "calibration") and
                    all(isinstance(row.get(f), str) and row[f] for f in ("a", "b", "type")),
                    f"invalid link at key row {i}")
            require(kind != "calibration" or row.get("known") in GRADES, f"invalid known grade at key row {i}")
        else:
            require(part == "B" and kind == "retag" and isinstance(row.get("id"), str) and row["id"]
                    and row.get("fieldset", "akam") in tuple(TAG_FIELDS), f"invalid re-tag at key row {i}")
        section = packets[row["packet"]][part]
        require(type(row.get("order")) is int and row["order"] == len(section) + 1,
                f"invalid packet order at key row {i}")
        section.append(row)
    return packets


def check_retag(key, item):
    fieldset = key.get("fieldset", "akam")
    require(isinstance(item, dict) and item.get("id") == key["id"], f"expected re-tag {key['id']}")
    for field, types in TAG_FIELDS[fieldset].items():
        require(field in item and isinstance(item[field], types), f"{key['id']} needs a valid {field}")
    if fieldset == "frame":
        require(key.get("book") == "tholkappiyam" and key["id"].startswith("tholkappiyam:")
                and item.get("book") == "tholkappiyam", f"{key['id']} has an invalid book")
        errors = []
        bm.check_frame_mark(key["id"], item, None, errors)
        require(not errors, " / ".join(errors))
    elif fieldset == "akam":
        for tag, evidence in (("ullurai", {"vehicle", "pairs", "anchor"}), ("iraicchi", {"carrier", "act", "sense"})):
            accepted, rejected = item[tag], item[f"{tag}_candidate_rejected"]
            require(accepted is None or evidence <= accepted.keys(), f"{key['id']} has an incomplete {tag}")
            require(rejected is None or {"failed", "vehicle" if tag == "ullurai" else "carrier"} <= rejected.keys(),
                    f"{key['id']} has an incomplete rejected {tag}")
    elif fieldset == "ethics":
        require(item["domain"] in bm.DOMAINS, f"{key['id']} has an invalid domain")
        for field, required in (("norm", {"kinds"}), ("pazhamozhi", {"proverb_lines", "kind", "who"})):
            require(item[field] is None or required <= item[field].keys(), f"{key['id']} has an incomplete {field}")
    elif fieldset == "narrative":
        for field, required in (("claims", {"line", "school", "stance", "gist"}), ("claims_rejected", {"line", "why"}),
                                ("echoes", {"line", "kind", "b", "words"})):
            require(all(isinstance(row, dict) and required <= row.keys() for row in item[field]),
                    f"{key['id']} has an incomplete entry in {field}")
    else:
        require(item["voice"] in bm.SONG_VOICES, f"{key['id']} has an invalid voice")
        require(item["thinai"] is None or item["thinai"] in bm.AKAM_THINAI, f"{key['id']} has an invalid thinai")
        schools = item["schools"]
        require(all(isinstance(s, str) and s in bm.SCHOOLS for s in schools)
                and len(schools) == len(set(schools)) and bool(schools) == item["claims"],
                f"{key['id']} has invalid schools for its claim verdict")


def check_return(path, links, tags, tag_name, digests=None):
    return check_ballot(read_json(path, digests), links, tags, tag_name)


def check_ballot(data, links, tags, tag_name):
    require(isinstance(data, dict) and set(data) == {"links", tag_name},
            f"expected an object with links and {tag_name} arrays")
    for name, rows in (("links", links), (tag_name, tags)):
        require(isinstance(data[name], list) and len(data[name]) == len(rows),
                f"expected exactly {len(rows)} {name}")
    grades = []
    for key, item in zip(links, data["links"]):
        where = f"link {key['order']} ({key['a']} -> {key['b']})"
        require(isinstance(item, dict) and link_id(item) == link_id(key), f"{where}: endpoints or type differ")
        grade = grade_of(item)
        require(grade in GRADES, f"{where}: invalid grade")
        required = ["teaches_holds"]
        if "list_adds" in key:
            required.append("list_adds_holds")
        if key.get("bridge") or "gains" in key:
            required.append("gains_holds")
        for field in required:
            require(isinstance(item.get(field), bool), f"{where}: {field} must be a boolean")
        require(isinstance(item.get("reason"), str) and item["reason"].strip(), f"{where}: missing reason")
        grades.append(grade)
    for key, item in zip(tags, data[tag_name]):
        check_retag(key, item)
    return grades


def sound_kappa(pairs):
    # Cohen's kappa = 1 - observed / expected disagreement. Keep counts integral
    # until the final division so an exact 0.5 cannot round below the threshold.
    n = len(pairs)
    left = sum(a == "sound" for a, _ in pairs)
    right = sum(b == "sound" for _, b in pairs)
    observed = sum((a == "sound") != (b == "sound") for a, b in pairs)
    expected = left * (n - right) + right * (n - left)
    return (expected - n * observed) / expected if expected else None


def check_headers(path, links, tags, kind):
    expected = [f"## LINK {r['a']} -> {r['b']} type={r['type'].upper()}" for r in links]
    expected += [f"## {PART_B_HEAD[kind]} {r['id']}" for r in tags]
    with path.open(encoding="utf-8") as packet:
        actual = [line.rstrip().partition(" (")[0] for line in packet if line.startswith("## ")]
    require(actual == expected, "packet headers differ from key")


def read_round(root, *, frame_ballots=None):
    """Read the key, original judgments and digests. Optionally return the three frame ballots by ID."""
    problems = []
    counts = Counter()
    proposals, controls, records, digests = {}, [], [], {}
    packet_kinds, frames = set(), {}
    dirs = [root]
    if not ((root / "key.json").exists() or (root / "graded").is_dir() or any(root.glob("packet_*.md"))):
        dirs = sorted({p.parent for pattern in ("*/key.json", "*/graded", "*/packet_*.md")
                       for p in root.glob(pattern)})
    if not dirs:
        problems.append("no wave or field-set key found")
    for directory in dirs:
        try:
            packets = packet_keys(directory / "key.json")
        except (OSError, ValueError) as err:
            problems.append(f"{directory / 'key.json'}: {err}")
            continue
        markdown = {p.name for p in directory.glob("packet_*.md")}
        expected_md = {f"packet_{n}.md" for n in packets}
        if (markdown or (directory / "blind-inputs.json").is_file()) and markdown != expected_md:
            problems.append(f"{directory}: packet Markdown differs from key: {sorted(markdown ^ expected_md)}")
        grade_dir = directory / "graded"
        expected = {f"packet_{n}.{role}.json" for n in packets for role in ROLES}
        for name in sorted({p.name for p in grade_dir.glob("packet_*.json")} - expected):
            problems.append(f"unexpected return {grade_dir / name}")
        for n, sections in sorted(packets.items()):
            packet = (directory / f"packet_{n}").relative_to(root).as_posix()
            links, tags = sections["A"], sections["B"]
            counts.update(row["kind"] for row in links + tags)
            counts["packets"] += 1
            kinds = {row.get("fieldset", "akam") for row in tags}
            if len(kinds) > 1:
                problems.append(f"{packet}: mixed Part B field sets")
                continue
            kind = packet_retag_kind(links, tags)
            packet_kinds.add(kind)
            if kind == "frame" and any(row["kind"] != "calibration" or row.get("brief") != "tholkappiyam"
                                       or any(row[k].startswith("tholkappiyam:") for k in ("a", "b"))
                                       for row in links):
                problems.append(f"{packet}: grammar Part A must contain literary controls only")
            if f"packet_{n}.md" in markdown:
                try:
                    check_headers(directory / f"packet_{n}.md", links, tags, kind)
                except (OSError, ValueError) as err:
                    problems.append(f"{packet}: {err}")
            grades, returned_frames = [], {}
            for role in ROLES:
                path = grade_dir / f"packet_{n}.{role}.json"
                try:
                    ballot = read_json(path, digests)
                    grades.append(check_ballot(ballot, links, tags, PART_B_KEY[kind]))
                    if kind == "frame":
                        returned_frames[role] = ballot["frames"]
                except FileNotFoundError:
                    problems.append(f"missing return {path.relative_to(root)}")
                except (OSError, ValueError) as err:
                    problems.append(f"{path.relative_to(root)}: {err}")
            if len(grades) == 2:
                if kind == "frame":
                    for i, row in enumerate(tags):
                        vid = row["id"]
                        if vid in frames:
                            problems.append(f"{packet}: repeated frame {vid}")
                            continue
                        errors = []
                        bm.check_frame_mark(vid, row.get("tags"), None, errors)
                        if errors:
                            problems.extend(errors)
                            continue
                        frames[vid] = {"marker": row["tags"], **{r: returned_frames[r][i] for r in ROLES}}
                proposals[packet] = []
                for row, g1, g2 in zip(links, *grades):
                    if row["kind"] == "proposal":
                        proposals[packet].append((g1, g2))
                        brief = row.get("brief") or {"narrative": "epic", "akam": "sangam"}.get(kind, kind)
                        printed = {f: row[f] for f in ("a", "b", "type", "note", "teaches", "item", "list_adds", "gains") if f in row}
                        version = hashlib.sha256(json.dumps(printed, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
                        records.append({"packet": packet, "order": row["order"], "brief": brief, "a": row["a"],
                                        "b": row["b"], "type": row["type"], "g1": g1, "g2": g2, "proposal_sha256": version})
                    else:
                        controls.append({"a": row["a"], "b": row["b"], "known": row["known"], "g1": g1, "g2": g2,
                                         "packet": packet, "order": row["order"]})
    grammar = "frame" in packet_kinds
    if grammar and packet_kinds != {"frame"}:
        problems.append("frame-only waves cannot mix grammar and literary field sets")
    for kind in (("retag", "calibration") if grammar else ("proposal", "calibration")):
        if not counts[kind]:
            problems.append(f"no {kind} in the wave key")
    result = {"expected": {k: counts[k] for k in ("packets", "proposal", "calibration", "retag")}}
    if problems:
        return dict(result, status="incomplete", problems=problems), [], [], {}
    if grammar:
        if frame_ballots is not None:
            frame_ballots.update(frames)
        calibration = calibration_metrics(control_grades(controls))
        passed = all(row["pass"] for row in calibration.values())
        return dict(result, policy="tholkappiyam_frame", status="pass" if passed else "fail",
                    criteria={"controls_each_all_but_one": passed}, calibration=calibration,
                    pooled={"n": 0, "kappa_grade": None, "kappa_sound": None, "exact": 0, "sound_agree": 0,
                            "stricter": dict.fromkeys(GRADES, 0), "joint_sound_pct": None},
                    packets_below_0_5={}, packets_unidentifiable={}), records, controls, digests
    return dict(result, **score_pairs(proposals, control_grades(controls))), records, controls, digests


def local_gate(root):
    """Original raw score, for archive comparisons. wave_gate applies the current release policy."""
    report, records, _, _ = read_round(root)
    return report, records


def control_grades(controls):
    return [(row["known"], row["g1"], row["g2"]) for row in controls]


def calibration_metrics(controls):
    calibration = {}
    for i, role in enumerate(ROLES, 1):
        exact = sum(r[0] == r[i] for r in controls)
        binary = sum((r[0] == "sound") == (r[i] == "sound") for r in controls)
        calibration[role] = {"n": len(controls), "exact": exact, "sound_agree": binary,
                             "pass": bool(controls) and binary >= len(controls) - 1}
    return calibration


def score_pairs(proposals, controls):
    pooled = [pair for packet in proposals.values() for pair in packet]
    left, right = zip(*pooled)
    stricter = Counter(max(a, b, key=GRADES.index) for a, b in pooled)
    below, undefined = {}, {}
    for packet, pairs in proposals.items():
        k = sound_kappa(pairs)
        if k is None:
            undefined[packet] = {"proposals": len(pairs)}
        elif k < 0.5:
            below[packet] = {"proposals": len(pairs), "kappa_sound": k}
    calibration = calibration_metrics(controls)
    pooled_sound = sound_kappa(pooled)
    tests = {"pooled_sound_kappa_at_least_0.5": pooled_sound is not None and pooled_sound >= 0.5,
             "joint_sound_at_least_20_percent": 5 * stricter["sound"] >= len(pooled),
             "controls_each_all_but_one": all(c["pass"] for c in calibration.values())}
    return dict(status="pass" if all(tests.values()) else "fail", criteria=tests,
                pooled={"n": len(pooled), "kappa_grade": identifiable_kappa(left, right), "kappa_sound": pooled_sound,
                        "exact": sum(a == b for a, b in pooled),
                        "sound_agree": sum((a == "sound") == (b == "sound") for a, b in pooled),
                        "stricter": {g: stricter[g] for g in GRADES}, "joint_sound_pct": 100 * stricter["sound"] / len(pooled)},
                calibration=calibration, packets_below_0_5=below, packets_unidentifiable=undefined)


def wave_number(name):
    match = re.fullmatch(r"wave([1-9]\d*)(?:-[\w-]+)?", name)
    return int(match[1]) if match else None


def run_models(run):
    """A split wave can assign its pair centrally or in each brief."""
    top = run / "models.json"
    briefs = [] if (run / "key.json").exists() else sorted(p.parent / "models.json" for p in run.glob("*/key.json"))
    paths = [top, *(p for p in briefs if p.is_file())] if top.is_file() else briefs or [top]
    manifests = {}
    for path in paths:
        manifest = read_json(path) if path.is_file() else {}
        require(isinstance(manifest, dict), f"{path}: invalid model manifest")
        manifests[path] = manifest
    return manifests


def check_pair(manifests, number):
    for path, manifest in manifests.items():
        assignments = manifest.get("graders")
        require(isinstance(assignments, dict) and all(assignments.get(r) == model for r, model in PAIR.items()),
                f"{path}: missing or incorrect Opus g1 / Gemini g2 assignment")
        source = manifest.get("sealed_packets_from")
        if source is not None:
            require(isinstance(source, str) and wave_number(Path(source).name) == number,
                    f"{path}: sealed packet source belongs to a different or unidentified wave")


def split_records(records):
    contested, severe = [], []
    for row in records:
        pair = row["g1"], row["g2"]
        if "sound" in pair and pair[0] != pair[1]:
            (contested if "weak" in pair else severe).append(row)
    return contested, severe


def utc_time(value):
    require(isinstance(value, str), "missing dated session receipt")
    time = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(time.tzinfo is not None, "session timestamp has no UTC offset")
    return time.astimezone(timezone.utc)


def session_finish(session, manifest):
    start = utc_time(session.get("started_utc"))
    observed = session.get("orchestrator_observed_finish_utc") or session.get("finished_utc")
    elapsed = session.get("elapsed_seconds")
    if observed:
        finish = utc_time(observed)
    elif isinstance(elapsed, (int, float)) and math.isfinite(elapsed) and elapsed >= 0:
        finish = start + timedelta(seconds=elapsed)
    else:
        finish = utc_time(manifest.get("finished_utc"))
    require(finish >= start, "session finished before it started")
    return finish


def session_receipts(manifests):
    receipts = []
    for path, manifest in manifests.items():
        sessions = manifest.get("grader_sessions", [])
        require(isinstance(sessions, list), f"{path}: invalid grader session list")
        for session in sessions:
            require(isinstance(session, dict), f"{path}: invalid grader session")
            if "uses" in session and "production" not in session["uses"]:
                continue
            receipts.append((path.parent, session, session_finish(session, manifest)))
    return receipts


def sealed_inputs(run, packet):
    manifest = read_json(packet.parent / "blind-inputs.json")
    require(isinstance(manifest, dict), f"{packet}: invalid blind input manifest")
    seal = manifest.get(packet.name)
    require(isinstance(seal, dict) and len(seal) == 2 and packet.name in seal,
            f"{packet}: missing sealed packet or grader brief")
    brief_name, = set(seal) - {packet.name}
    require(re.fullmatch(r"[a-z]+-grader-brief\.md", brief_name), f"{packet}: invalid grader brief name")
    brief = packet.parent / "briefs" / brief_name
    if not brief.is_file():
        brief = run / "briefs" / brief_name
    actual = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (packet, brief)}
    require(actual == seal, f"{packet}: archived packet or grader brief differs from its seal")
    return seal


def receipt_identities(session):
    sid = session.get("session_id")
    require(isinstance(sid, str) and sid.strip(), "missing provider session ID")
    identities = [("session", sid)]
    if "provider_output_sha256" in session:
        raw = session["provider_output_sha256"]
        require(isinstance(raw, str) and re.fullmatch(r"[0-9a-f]{64}", raw), "invalid provider output hash")
        identities.append(("provider_output", raw))
    return tuple(identities)


def verified_tasks(run, digests, receipts):
    """Bind each original return to exactly one provider session and its sealed input."""
    tasks, unique = {}, {}
    inputs_by_packet = {}
    for folder, s, _ in receipts:
        role, n = s.get("role"), s.get("packet")
        require(role in ROLES and type(n) is int and n > 0, f"{run}: invalid receipt packet or role")
        require(s.get("reported_model") == PAIR[role] and s.get("effort") == "high",
                f"{run}: receipt for packet {n} {role} does not confirm the required model and effort")
        filename = f"packet_{n}.{role}.json"
        locations = [p for p, digest in digests.items() if p.name == filename and digest == s.get("output_sha256")
                     and (folder == run or p.parent.parent == folder)
                     and (not s.get("brief") or p.parent.parent in (run, run / s["brief"]))]
        require(len(locations) == 1, f"{run}: {filename} does not uniquely match its signed output digest")
        path = locations[0]
        packet = path.parent.parent / f"packet_{n}.md"
        if packet not in inputs_by_packet:
            inputs_by_packet[packet] = sealed_inputs(run, packet)
        inputs = inputs_by_packet[packet]
        require(s.get("input_sha256") == inputs, f"{run}: {filename} receipt differs from its sealed inputs")
        label = packet.relative_to(run).with_suffix("").as_posix()
        key = label, role
        identities = receipt_identities(s)
        binding = (identities, digests[path], tuple(sorted(inputs.items())))
        require((key not in tasks or tasks[key] == binding) and all(unique.get(i, key) == key for i in identities),
                f"{run}: reused or conflicting session for {filename}")
        tasks[key] = binding
        unique.update(dict.fromkeys(identities, key))
    require(len(tasks) == len(digests), f"{run}: verified receipts cover {len(tasks)}/{len(digests)} grader returns")
    return tasks


def verify_frame_inputs(run, history, number, manifests):
    """Verify the original literary controls, primary-only packets and complete marker chapters."""
    from agreed_controls import retired_pairs, twice_agreed
    from check_packet_sources import packet_parts

    retired = retired_pairs(history, number)
    eligible = {(link_id(row), grade, origin, block) for row, grade, origin, block in twice_agreed(history, number)
                if (row["a"], row["b"]) not in retired}
    records, chapters = bm.load_new("tholkappiyam")
    marks, seen, controls = {}, set(), set()
    keys = [run / "key.json"] if (run / "key.json").is_file() else sorted(run.glob("*/key.json"))
    for key in keys:
        for packet, sections in packet_keys(key).items():
            path = key.parent / f"packet_{packet}.md"
            require("tholkappiyam-grader-brief.md" in sealed_inputs(run, path), f"{path}: wrong frame grader brief")
            prefix, markers, blocks = packet_parts(path.read_text(encoding="utf-8").splitlines())
            rows = sections["A"] + sections["B"]
            require(len(rows) == len(blocks), f"{path}: wrong number of frame packet blocks")
            n_links, n_frames = len(sections["A"]), len(sections["B"])
            brief = "docs/tholkappiyam-grader-brief.md"
            require(prefix == [f"# Packet {packet}", f"Follow {brief}. Read that brief before you start.",
                               f"Part A: {n_links} links. Part B: {n_frames} frames.",
                               'Write one JSON object: {"links": [one object per LINK, in order], '
                               f'"frames": [one object per FRAME, in order]}}, in the formats of {brief}.'],
                    f"{path}: unexpected blind frame packet instructions")
            headings = [(f"# Part A: links ({n_links})", 0)] if n_links else []
            if n_frames:
                headings.append((f"# Part B: blind re-tag of Tholkappiyam frame fields ({n_frames} frames)", n_links))
            require(markers == headings, f"{path}: unexpected frame packet section")
            for row, block in zip(rows, blocks):
                if row["part"] == "A":
                    lid = link_id(row)
                    require(lid[:2] not in controls, f"{path}: repeated frame calibration control {lid}")
                    require((lid, row["known"], row.get("calibration_source"), "\n".join(block)) in eligible,
                            f"{path}: literary control does not match a twice-agreed source for {lid}")
                    controls.add(lid[:2])
                    continue
                vid, chapter = row["id"], row["chapter"]
                key_id = vid.removeprefix("tholkappiyam:")
                rec = records.get(key_id, {})
                require(type(chapter) is int and chapter == rec.get("chapter_seq") and rec.get("id") == vid,
                        f"{vid}: grammar chapter or primary unit differs")
                want = [f"## FRAME {vid} (Tholkappiyam, {rec['iyal']})",
                        *(f"{i:4} {line}" for i, line in enumerate(rec["tamil"], 1))]
                require(block == want, f"{path}: {vid} differs from the complete numbered primary Tamil")
                if chapter not in marks:
                    source = read_json(bm.THEMES / "tholkappiyam" / f"ch{chapter:03d}.json")
                    require(source["chapter_no"] == chapter and set(source["verses"]) == set(chapters[chapter]["verses"])
                            and source["links"] == [] and source["new_concepts"] == [], f"invalid frame chapter {chapter}")
                    marks[chapter] = source["verses"]
                require(row["tags"] == {k: marks[chapter][key_id][k] for k in bm.FRAME_FIELDS},
                        f"{vid}: marker ballot differs from the original chapter")
                seen.add(key_id)
    assigned = {c for m in manifests.values() for s in m.get("marker_sessions", [])
                if s.get("book") == "tholkappiyam" for c in s["chapters"]}
    require(not assigned or assigned == marks.keys(), "frame packets differ from the assigned marker chapters")
    require(seen == {vid for chapter in marks for vid in chapters[chapter]["verses"]},
            "frame packets omit units in their assigned chapters")


def rolling_gate(history, number, candidate, records, digests, manifests):
    require(history.is_dir(), f"missing grading history directory {history}")
    receipts = session_receipts(manifests)
    tasks = verified_tasks(candidate, digests, receipts)
    cutoff = max(finish for _, _, finish in receipts)
    rounds = [(cutoff, 0, candidate.name, number, records, tasks)]
    for run in sorted(history.iterdir()):
        prior = wave_number(run.name)
        if not run.is_dir() or prior is None or prior < 31 or run.resolve() == candidate.resolve():
            continue
        models = run_models(run)
        states = {m.get("status") for m in models.values()}
        archived = bool(states & {"failed-wave", "failed-pilot", "accepted", "accepted-wave", "completed", "superseded"})
        archived = archived or (run / "gate.json").is_file() or (run / "section4-gate.json").is_file()
        sessions = session_receipts(models)
        if not sessions:
            require(not archived, f"{run}: completed round has no verified grader sessions")
            continue
        finished = max(end for _, _, end in sessions)
        if finished > cutoff:
            continue
        history_result, rows, _, hashes = read_round(run)
        if history_result["status"] == "incomplete" or len(sessions) < len(hashes):
            require(not archived, f"{run}: incomplete completed round: {history_result.get('problems', 'missing receipts')}")
            continue
        check_pair(models, prior)
        if history_result.get("policy") == "tholkappiyam_frame":
            continue  # The cumulative literary κ has no proposal pairs from a grammar wave.
        rounds.append((finished, 1, run.name, prior, rows, verified_tasks(run, hashes, sessions)))

    included, copies, pairs = [], [], []
    endpoints, versions, owners = set(), set(), {}
    for finished, _, name, wave, rows, tasks in sorted(rounds, key=lambda entry: entry[:3]):
        by_packet = defaultdict(list)
        for row in rows:
            by_packet[row["packet"]].append(row)
        fresh, copied = [], 0
        for packet in sorted({pk for pk, _ in tasks}):
            bindings = tuple(tasks[packet, role] for role in ROLES)
            ids = [identity for binding in bindings for identity in binding[0]]
            packet_rows = by_packet[packet]
            signature = (bindings, tuple((r["proposal_sha256"], r["g1"], r["g2"]) for r in packet_rows))
            if any(sid in owners for sid in ids):
                require(all(owners.get(sid) == signature for sid in ids),
                        f"{name}/{packet}: partially reused or conflicting grader tasks")
                copied += 1
                continue
            for sid in ids:
                owners[sid] = signature
            fresh.extend(packet_rows)
        if copied == len(tasks) // len(ROLES):
            copies.append(name)
            continue
        before = len(versions)
        endpoints.update((r["a"], r["b"]) for r in fresh)
        versions.update(r["proposal_sha256"] for r in fresh)
        pairs.extend((r["g1"], r["g2"]) for r in fresh)
        included.append({"wave": wave, "run": name, "proposals": len(fresh), "completed_utc": finished.isoformat(),
                         "repeated_proposal_ratings": len(fresh) - (len(versions) - before),
                         "duplicate_packets_skipped": copied})
    kappa = sound_kappa(pairs)
    warning = len(pairs) >= ROLLING_MIN and kappa is not None and kappa < 0.5
    return {"status": "warning" if warning else "undefined" if kappa is None else "reported",
            "n": len(pairs), "minimum_for_warning": ROLLING_MIN, "kappa_sound": kappa, "warning": warning,
            "unique_endpoint_pairs": len(endpoints), "repeated_endpoint_ratings": len(pairs) - len(endpoints),
            "unique_proposals": len(versions), "repeated_proposal_ratings": len(pairs) - len(versions),
            "waves": included, "duplicate_copies": copies}


def wave32_retirements(root, result, controls, digests):
    """Bind the original nine controls and 83 proposal pairs to the pre-checkpoint ballots."""
    snapshot = read_json(root / "original-votes.json")
    initial_path = root / "initial-gate.json"
    initial_digest = hashlib.sha256(initial_path.read_bytes()).hexdigest()
    require(initial_digest == snapshot.get("original_gate_sha256") == read_json(root / "verified-hold.json").get("gate_sha256"),
            "Wave 32 original gate differs from the archived hold")
    initial = read_json(initial_path)
    require(result["expected"]["proposal"] == snapshot.get("proposals") == 83 and
            snapshot.get("individual_proposal_votes") == 166 and len(controls) == 9 and
            all(result[k] == initial.get(k) for k in ("expected", "pooled", "calibration")),
            "Wave 32 original proposal or calibration scores changed")
    require({p.relative_to(root).as_posix(): digest for p, digest in digests.items()} == snapshot.get("original_return_sha256"),
            "Wave 32 original grader returns changed")
    for filename, field in (("key.json", "original_key_sha256"),
                            ("blind-inputs.json", "original_blind_input_manifest_sha256")):
        require(hashlib.sha256((root / filename).read_bytes()).hexdigest() == snapshot.get(field),
                f"Wave 32 original {filename} changed")
    retired = [row for row in controls if (row["a"], row["b"]) in WAVE32_RETIRED]
    require(Counter((row["a"], row["b"]) for row in retired) == Counter(WAVE32_RETIRED),
            "Wave 32 requires the two named original controls, each exactly once")
    for row in retired:
        require(row["known"] == "sound" and row["g1"] == row["g2"] == "weak",
                f"Wave 32 control was not reversed by both readers: {row['a']} -> {row['b']}")
        reasons = {}
        for role in ROLES:
            ballot = root / "graded" / f"{row['packet']}.{role}.json"
            votes = read_json(ballot)["links"]
            reasons[role] = votes[row["order"] - 1]["reason"]
        row["reasons"] = reasons
    return retired


def reviewed_retirements(root, controls, digests):
    """Apply editorially reviewed reversals only to controls on the exact sealed ballots."""
    path = root / "control-retirements.json"
    if not path.is_file():
        return []
    reviews = read_json(path)
    require(isinstance(reviews, list), "control retirement review must be an array")
    by_pair = {(r["a"], r["b"]): r for r in controls}
    retired, seen = [], set()
    for review in reviews:
        a, b, relation = link_id(review)
        require((a, b) in by_pair and (a, b) not in seen, f"unknown or duplicate retired control {a} -> {b}")
        seen.add((a, b))
        row = by_pair[a, b]
        require(all((row[g] == "sound") != (row["known"] == "sound") for g in ROLES),
                f"both graders must reverse the sound decision to retire {a} -> {b}")
        assessment = review.get("assessment")
        require(isinstance(assessment, str) and assessment.strip(), f"missing literary assessment for {a} -> {b}")
        packet = root / (row["packet"] + ".md")
        require(review.get("input_sha256") == sealed_inputs(root, packet), f"{packet}: reviewed inputs changed")
        reasons = {}
        for role in ROLES:
            ballot = packet.parent / "graded" / f"{packet.stem}.{role}.json"
            require(review.get("ballot_sha256", {}).get(role) == digests[ballot], f"{ballot}: reviewed vote changed")
            vote = read_json(ballot)["links"][row["order"] - 1]
            require(link_id(vote) == (a, b, relation) and grade_of(vote) == row[role],
                    f"{ballot}: retired control differs from reviewed entry")
            reasons[role] = vote["reason"]
        retired.append(dict(row, type=relation, assessment=assessment, reasons=reasons))
    return retired


def wave32_calibration(root, original_manifests):
    # Imported here because the stable pool uses this module to verify its two source rounds.
    from stable_control_pool import wave32_packet

    directory = root / "calibration-check"
    packet = directory / "packet_1.md"
    key_file = directory / "key.json"
    brief = directory / "briefs/song-grader-brief.md"
    expected_packet, expected_key = wave32_packet(root)
    require(packet.read_bytes() == expected_packet.encode("utf-8") and read_json(key_file) == expected_key,
            "supplementary packet or key differs from its preselected Wave 31 blocks")
    require(brief.read_bytes() == (root / "briefs" / brief.name).read_bytes(), "supplementary grader brief changed")
    require({p.name for p in directory.glob("packet_*.md")} == {packet.name} and
            set(read_json(directory / "blind-inputs.json")) == {packet.name},
            "expected one sealed supplementary packet")
    parts = packet_keys(key_file)
    require(set(parts) == {1} and not parts[1]["B"], "supplementary packet must contain only twelve links")
    keys = parts[1]["A"]
    mix = Counter(row.get("known") for row in keys)
    require(mix == {"sound": 8, "weak": 4} and all(row["kind"] == "calibration" for row in keys)
            and len({link_id(row) for row in keys}) == 12, "supplementary packet needs eight sound and four weak controls")
    check_headers(packet, keys, [], "song")
    models = run_models(directory)
    check_pair(models, 32)
    receipts = session_receipts(models)
    require(len(receipts) == 2 and {s.get("role") for _, s, _ in receipts} == set(ROLES),
            "supplementary packet needs one completed production return from each grader")
    require(all(s.get("packet") == 1 and s.get("uses") == ["production"] and s.get("provider_output_sha256")
                and s.get("requested_model") == PAIR[s["role"]] for _, s, _ in receipts),
            "supplementary return must identify its requested model and original provider output")
    paths = {role: directory / "graded" / f"packet_1.{role}.json" for role in ROLES}
    require(set(paths.values()) == set((directory / "graded").glob("packet_*.json")),
            "supplementary packet requires exactly two original ballots")
    digests, ballots = {}, {}
    for role, path in paths.items():
        ballot = read_json(path, digests)
        check_ballot(ballot, keys, [], "poems")
        ballots[role] = ballot["links"]
    tasks = verified_tasks(directory, digests, receipts)
    previous = session_receipts(original_manifests)
    for source in sorted(RELEASE_ROUNDS):
        previous.extend(session_receipts(run_models(root.parent / source)))
    prior_ids = {identity for _, s, _ in previous for identity in receipt_identities(s)}
    fresh_ids = {identity for identities, _, _ in tasks.values() for identity in identities}
    require(not fresh_ids.intersection(prior_ids), "supplementary grader session or provider output was reused")
    require(min(utc_time(s["started_utc"]) for _, s, _ in receipts) >= max(finish for _, _, finish in previous),
            "supplementary sessions must start after the original Wave 32 and source rounds finish")
    controls, misses = [], []
    for i, row in enumerate(keys):
        grades = {role: grade_of(ballots[role][i]) for role in ROLES}
        controls.append((row["known"], grades["g1"], grades["g2"]))
        missed = [role for role in ROLES if (grades[role] == "sound") != (row["known"] == "sound")]
        if missed:
            misses.append({**{k: row[k] for k in ("order", "a", "b", "type", "known")},
                           **grades, "missed_by": missed, "reasons": {role: ballots[role][i]["reason"] for role in ROLES}})
    calibration = calibration_metrics(controls)
    evidence = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (packet, brief, key_file, directory / "blind-inputs.json", directory / "models.json", *paths.values())}
    return {"directory": directory.name, "status": "pass" if all(r["pass"] for r in calibration.values()) else "fail",
            "minimum_sound_matches": 11, "key_mix": dict(mix), "calibration": calibration, "misses": misses,
            "evidence_sha256": evidence, "sessions": {s["role"]: {k: s[k] for k in
            ("session_id", "reported_model", "effort", "provider_output_sha256")} for _, s, _ in receipts}}


def wave_gate(root, history_root=None, number=None):
    frames = {}
    result, records, controls, digests = read_round(root, frame_ballots=frames)
    if result["status"] == "incomplete":
        return result
    try:
        named = wave_number(root.name)
        require(number is None or number > 0 and named in (None, number),
                "wave number conflicts with the run name or is not positive")
        number = number or named
        if frames:
            require(number is None or number >= 33, "grammar controls require the twice-agreed archive")
        if number is not None and number < 31:
            return result
        manifests = run_models(root)
        if number is None:
            sources = {wave_number(Path(m["sealed_packets_from"]).name) for m in manifests.values()
                       if isinstance(m.get("sealed_packets_from"), str)}
            if len(sources) == 1 and None not in sources:
                number = sources.pop()
            else:
                require(not frames and history_root is None and not sources
                        and all(m.get("graders") != PAIR for m in manifests.values()),
                        "unidentified wave; supply --wave-number for this audit copy")
                return result
        if frames:
            require(number >= 33, "grammar controls require the twice-agreed archive")
        if number < 31:
            return result
        check_pair(manifests, number)
        retired = []
        if number == 31 and root.name in RELEASE_ROUNDS:
            retired = [r for r in controls if (r["a"], r["b"]) == RETIRED_CONTROL]
            require(len(retired) == 1, "Wave 31 release requires exactly one original Arutpa 4367 / Tiruvasagam 270 control")
        elif number == 32:
            retired = wave32_retirements(root, result, controls, digests)
        elif number >= 33:
            retired = reviewed_retirements(root, controls, digests)
        retired_slots = {(r["packet"], r["order"]) for r in retired}
        active = [r for r in controls if (r["packet"], r["order"]) not in retired_slots]
        require(bool(active), "no active calibration controls")
        result["controls"] = {"total": len(controls), "active": len(active), "retired": len(retired),
                              "retired_links": retired, "original_calibration": result["calibration"]}
        result["calibration"] = calibration_metrics(control_grades(active))
        if frames:
            verified_tasks(root, digests, session_receipts(manifests))
            verify_frame_inputs(root, HISTORY_ROOT if history_root is None else history_root, number, manifests)
            report, _ = frame_release.decide(frames)
            result["frame_agreement"] = report["agreement"]
            passed = all(c["pass"] for c in result["calibration"].values())
            result["criteria"] = {"controls_each_all_but_one": passed}
            result["status"] = "pass" if passed else "fail"
            return result
        del result["criteria"]["pooled_sound_kappa_at_least_0.5"]
        result["criteria"]["controls_each_all_but_one"] = all(c["pass"] for c in result["calibration"].values())
        contested, severe = split_records(records)
        result["contested"] = {"n": len(contested), "links": contested}
        result["severe_splits"] = {"n": len(severe), "links": severe}
        result["criteria"]["no_severe_sound_splits"] = not severe
        result["rolling"] = rolling_gate(HISTORY_ROOT if history_root is None else history_root,
                                         number, root, records, digests, manifests)
        if number == 32:
            result["controls"]["active_calibration"] = result["calibration"]
            result["supplementary_calibration"] = {"directory": "calibration-check", "status": "incomplete",
                                                   "minimum_sound_matches": 11}
            supplement = wave32_calibration(root, manifests)
            result["supplementary_calibration"] = supplement
            result["calibration"] = supplement["calibration"]
            result["criteria"]["controls_each_all_but_one"] = supplement["status"] == "pass"
        result["status"] = "pass" if all(result["criteria"].values()) else "fail"
    except (OSError, ValueError, TypeError, KeyError) as exc:
        result.update(status="incomplete", problems=[str(exc)])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--history-root", type=Path)
    parser.add_argument("--wave-number", type=int)
    args = parser.parse_args()
    result = wave_gate(args.run, args.history_root, args.wave_number)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit({"pass": 0, "fail": 1, "incomplete": 2}[result["status"]])
