"""Select hidden controls from the Opus–Gemini comparison and accepted waves.

Wave 29's original comparison receipts refer to both models as G2. Later
production packets use Opus G1 and Gemini G2. A control carries its original
proposal and must have the same sound or weak verdict from both readers in
every grading round used for its release. Calibration votes are never keys.
"""

from collections import defaultdict
import hashlib
import json
import re


PAIR = {"g1": "claude-opus-5-5", "g2": "gemini-4-neon-high"}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def wave_number(path):
    for name in reversed(path.parts):
        match = re.fullmatch(r"wave(\d+)(?:-[\w-]+)?", name)
        if match:
            return int(match[1])
    return None


def link_id(row):
    return row["a"], row["b"], row["type"].lower()


def packet_proposals(rows, returns):
    votes = [load(path)["links"] for path in returns]
    for ballot in votes:
        if [link_id(v) for v in ballot] != [link_id(row) for row in rows]:
            raise ValueError(f"Control source does not match its sealed key: {returns}")
    return [(row, [ballot[i]["grade"] for ballot in votes]) for i, row in enumerate(rows)
            if row["kind"] == "proposal"]


def grouped_key(directory):
    packets = defaultdict(list)
    for row in load(directory / "key.json"):
        if row["part"] == "A":
            packets[row["packet"]].append(row)
    return packets


def comparison_proposals(grading):
    run = grading / "wave29"
    provenance = load(run / "neon-comparison/provenance.json")
    packets = grouped_key(run)
    for packet, hashes in provenance["source_grade_sha256"].items():
        returns = []
        for name, folder in (("Opus", "opus"), ("Gemini", "neon")):
            subset = "pilot" if packet == "2" else "comparison"
            path = run / f"{folder}-{subset}" / f"packet_{packet}.g2.json"
            if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
                raise ValueError(f"Changed Wave 29 comparison return: {path}")
            returns.append(path)
        for row, votes in packet_proposals(packets[int(packet)], returns):
            yield row, votes, "wave29/opus-comparison + neon-comparison"


def released_proposals(grading, number):
    for path in sorted(grading.glob("wave*/publication.json")):
        publication = load(path)
        wave = publication["wave"]
        if publication["status"] != "accepted" or not 31 <= wave < number:
            continue
        rounds = publication["grading_runs"]
        claims = defaultdict(list)
        for name in rounds:
            run = grading / name
            directories = [run] if (run / "key.json").is_file() else sorted(p.parent for p in run.glob("*/key.json"))
            if not directories:
                raise ValueError(f"Missing accepted control source: {run}")
            for directory in directories:
                models = directory / "models.json" if (directory / "models.json").is_file() else run / "models.json"
                graders = load(models)["graders"]
                if any(graders.get(role) != model for role, model in PAIR.items()):
                    raise ValueError(f"Unexpected control-source graders: {models}")
                for n, rows in grouped_key(directory).items():
                    results = [directory / "graded" / f"packet_{n}.{role}.json" for role in PAIR]
                    for row, votes in packet_proposals(rows, results):
                        claims[link_id(row)].append((row, votes))
        for items in claims.values():
            row = items[0][0]
            if len(items) != len(rounds) or any((item["note"], item["teaches"]) !=
                                                (row["note"], row["teaches"]) for item, _ in items):
                raise ValueError(f"The released control claim differs between rounds: {link_id(row)}")
            yield row, [grade for _, votes in items for grade in votes], publication["run"]


def pools(grading, number, rng, public_field):
    """Candidates are popped from the end, so verified Wave 29 rows go last."""
    seen = set()
    groups = []
    for source in (comparison_proposals(grading), released_proposals(grading, number)):
        group = {"sound": [], "weak": []}
        for row, votes, origin in source:
            a, b, relation = link_id(row)
            if (a, b) in seen or len(set(votes)) != 1 or votes[0] not in group:
                continue
            if not all(public_field(row.get(field), a, b) for field in ("note", "teaches", "gains", "list_adds", "item")):
                continue
            seen.add((a, b))
            ancillary = {field: row[field] for field in ("gains", "list_adds", "item") if field in row}
            group[votes[0]].append({"s": a, "o": b, "p": relation, "audit": votes[0],
                                    "_note": row["note"], "_teaches": row["teaches"], "_sangam": True,
                                    "_control_fields": {**ancillary, "calibration_source": origin}})
        for items in group.values():
            rng.shuffle(items)
        groups.append(group)
    return {grade: groups[1][grade] + groups[0][grade] for grade in ("sound", "weak")}
