"""Check the Section 4 gate for one wave or field-set pilot.

    python3 -I scripts/check_wave_gate.py RUN

Print JSON to stdout. Exit 0 for a pass, 1 for a failed threshold, or 2 for
incomplete/invalid evidence. Read the source-checked key.json and the original
graded/packet_N.g1.json and .g2.json returns. A split-brief wave pools its
immediate keyed subdirectories. For a run with packet Markdown or a blind-input
manifest, also check all packet headers against the key. Model identity comes
from the run receipts.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book_marks as bm
from make_sangam_packets import PART_B_HEAD, PART_B_KEY
from score_sangam_grades import GRADES, grade_of, identifiable_kappa

ROLES = ("g1", "g2")
NULL = type(None)
TAG_FIELDS = {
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


def read_json(path):
    def unique_fields(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), "duplicate JSON field")
        return obj

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)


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
    if fieldset == "akam":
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


def check_return(path, links, tags, tag_name):
    data = read_json(path)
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


def wave_gate(root):
    problems = []
    counts = Counter()
    proposals, controls = {}, []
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
            kind = next(iter(kinds), "akam")
            if f"packet_{n}.md" in markdown:
                try:
                    check_headers(directory / f"packet_{n}.md", links, tags, kind)
                except (OSError, ValueError) as err:
                    problems.append(f"{packet}: {err}")
            grades = []
            for role in ROLES:
                path = grade_dir / f"packet_{n}.{role}.json"
                try:
                    grades.append(check_return(path, links, tags, PART_B_KEY[kind]))
                except FileNotFoundError:
                    problems.append(f"missing return {path.relative_to(root)}")
                except (OSError, ValueError) as err:
                    problems.append(f"{path.relative_to(root)}: {err}")
            if len(grades) == 2:
                proposals[packet] = []
                for row, g1, g2 in zip(links, *grades):
                    if row["kind"] == "proposal":
                        proposals[packet].append((g1, g2))
                    else:
                        controls.append((row["known"], g1, g2))
    for kind in ("proposal", "calibration"):
        if not counts[kind]:
            problems.append(f"no {kind} in the wave key")
    result = {"expected": {k: counts[k] for k in ("packets", "proposal", "calibration", "retag")}}
    if problems:
        return dict(result, status="incomplete", problems=problems)
    return dict(result, **score_pairs(proposals, controls))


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
    calibration = {}
    for i, role in enumerate(ROLES, 1):
        exact = sum(r[0] == r[i] for r in controls)
        binary = sum((r[0] == "sound") == (r[i] == "sound") for r in controls)
        calibration[role] = {"n": len(controls), "exact": exact, "sound_agree": binary,
                             "pass": binary >= len(controls) - 1}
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    result = wave_gate(parser.parse_args().run)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit({"pass": 0, "fail": 1, "incomplete": 2}[result["status"]])
