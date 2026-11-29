"""Select blind controls according to the policy in force for the destination wave.

Wave 29's original comparison receipts refer to both models as G2. Later
production packets use Opus G1 and Gemini G2. Wave 32 retains its original
one-round sampling protocol. From Wave 33 a released proposal needs two
independent, matching pairs of verdicts on the same complete block. Recorded
retirements exclude a control from all subsequent packets.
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


def retired_pairs(grading, number):
    """Apply only retirements recorded before the destination wave."""
    retired = set()
    for path in grading.glob("wave*/*gate.json"):
        previous = wave_number(path.parent)
        if path.name not in ("gate.json", "section4-gate.json") or previous is None or previous >= number:
            continue
        for row in load(path).get("controls", {}).get("retired_links", []):
            retired.add((row["a"], row["b"]))
    return retired


def twice_agreed(grading, number):
    from stable_control_pool import common_grade, verified_round, wave31_examples

    _, first = wave31_examples(grading)
    for grade, (original, repeat) in first.values():
        yield original["row"], grade, f"{original['run']} + {repeat['run']}", original["block"]
    for publication_path in sorted(grading.glob("wave*/publication.json")):
        release = load(publication_path)
        if release["status"] != "accepted" or not 32 <= release["wave"] < number:
            continue
        # A later regrade can be archived beside an accepted run. A copy with
        # the same provider IDs or raw response hashes cannot supply a second vote.
        sources = release["grading_runs"]
        additional = sorted(path.name for path in grading.glob(f"wave{release['wave']}*")
                            if wave_number(path) == release["wave"] and path.name not in sources
                            and (path / "gate.json").is_file()
                            and load(path / "gate.json").get("status") in ("pass", "fail"))
        names = [*sources, *additional]
        if len(set(names)) < 2:
            continue
        rounds = {name: verified_round(grading / name, set(), release["evidence_sha256"].get(name))
                  for name in names}
        for key, anchor in rounds[sources[0]].items():
            rows = [group[key] for group in rounds.values() if key in group and
                    (group[key]["block"], group[key]["brief_sha256"]) == (anchor["block"], anchor["brief_sha256"])]
            grade = common_grade(rows)
            if grade:
                origin = " + ".join(row["run"] for row in rows if row["grades"] == (grade, grade))
                yield anchor["row"], grade, origin, anchor["block"]


def pools(grading, number, rng, public_field):
    """Candidates are popped from the end. Only Wave 32 gives Wave 29 comparisons priority."""
    if number >= 33:
        seen = retired_pairs(grading, number)
        sources = (twice_agreed(grading, number),)
    else:
        seen = set()
        def previously_agreed(source):
            for row, votes, origin in source:
                if len(set(votes)) == 1:
                    yield row, votes[0], origin, None
        sources = (previously_agreed(comparison_proposals(grading)),
                   previously_agreed(released_proposals(grading, number)))
    pool = {"sound": [], "weak": []}
    for source in sources:
        group = {"sound": [], "weak": []}
        for row, grade, origin, block in source:
            a, b, relation = link_id(row)
            if (a, b) in seen or grade not in group:
                continue
            if not all(public_field(row.get(field), a, b) for field in ("note", "teaches", "gains", "list_adds", "item")):
                continue
            seen.add((a, b))
            ancillary = {field: row[field] for field in ("gains", "list_adds", "item") if field in row}
            control = {"s": a, "o": b, "p": relation, "audit": grade,
                       "_note": row["note"], "_teaches": row["teaches"], "_sangam": True,
                       "_control_fields": {**ancillary, "calibration_source": origin}}
            if block is not None:
                control["_packet_block"] = block
            group[grade].append(control)
        for grade, items in group.items():
            rng.shuffle(items)
            pool[grade] = items + pool[grade]
    return pool
