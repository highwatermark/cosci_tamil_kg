"""Verify a built Wave 31+ release against its archived votes and preceding Git revision.

Run from any directory with python3 -I scripts/verify_wave_release.py RUN --baseline REV.
With --write, also save the verified receipt inside the canonical run.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import export_viz as viz
import make_sangam_packets as packets
import prepare_wave_publication as prep
from check_wave_gate import link_id, read_json, require


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def payload(blob):
    text = blob.decode()
    return json.JSONDecoder().raw_decode(text, text.index("{"))[0]


def rows(path):
    with path.open(encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def indexed(items):
    values = {}
    for row in items:
        key = link_id(row)
        require(key not in values, f"duplicate audit link {key}")
        values[key] = row
    return values


def check_audit(run, manifest, previous, current):
    old = indexed(previous["links"])
    new = indexed(current["links"])
    decisions = {link_id(row): status for status in ("published", "contested", "rejected")
                 for row in manifest[status]}
    require(not old.keys() & decisions.keys() and new.keys() == old.keys() | decisions.keys(),
            "audit additions differ from the wave's proposals")
    for key, before in old.items():
        after = new[key]
        for field in ("grade", "teaches_holds", "list_adds_holds", "gains_holds"):
            require(before.get(field) == after.get(field), f"historical {field} changed at {key}")
        history = [(g, r) for g, r in zip(after["grades"], after["reasons"])
                   if g["run"].split("/")[0] not in manifest["grading_runs"]]
        require(history == list(zip(before["grades"], before["reasons"])), f"prior votes changed at {key}")
    votes = {key: [] for key in decisions}
    for name in manifest["grading_runs"]:
        source = run.parent / name
        keys = [source / "key.json"] if (source / "key.json").exists() else sorted(source.glob("*/key.json"))
        for path in keys:
            data = read_json(path)
            for n in {k["packet"] for k in data}:
                section = [k for k in data if k["part"] == "A" and k["packet"] == n]
                for role in ("g1", "g2"):
                    grades = read_json(path.parent / "graded" / f"packet_{n}.{role}.json")["links"]
                    require(len(section) == len(grades), f"wrong raw return length: {path}, {role}, {n}")
                    for k, g in zip(section, grades):
                        if k["kind"] == "proposal":
                            key = link_id(k)
                            require(link_id(g) == key, f"wrong raw vote for {key}")
                            actual_run = path.parent.relative_to(run.parent).as_posix()
                            votes[key].append((actual_run, role, g["grade"], g["reason"]))
    strictest = Counter()
    for key, status in decisions.items():
        row = new[key]
        raw = votes[key]
        recorded = [(g["run"], g["grader"], g["grade"], g["reason"])
                    for g in row["grades"] if g["role"] == "proposal"]
        require(sorted(raw) == sorted(recorded), f"audit votes differ from raw returns at {key}")
        grade = max((v[2] for v in raw), key=("sound", "weak", "forced", "wrong").index)
        require((row["grade"], row["publication"], row["proposed_in"]) == (grade, status, run.name),
                f"audit grade or publication differs at {key}")
        strictest[grade] += 1
    return decisions, dict(strictest), len(old), sum(map(len, votes.values()))


def check_control_history(run, manifest, audit):
    """Verify each calibration vote, retirement and tally against its sealed return."""
    check = manifest.get('supplementary_calibration')
    sources = (run.name, check['run']) if check else (run.name,)
    retired = {(r['a'], r['b']) for r in manifest.get('retired_controls', [])}
    if check:
        require(len(retired) == 2, 'Wave 32 requires two retired controls')
    fields = ('grade', 'better_type', 'teaches_holds', 'gains_holds', 'list_adds_holds', 'reason', 'text_issue')
    expected, recorded = {}, {}
    for name in sources:
        directory = run.parent / name
        for number, sections in prep.gate.packet_keys(directory / 'key.json').items():
            for role in prep.gate.ROLES:
                votes = read_json(directory / 'graded' / f'packet_{number}.{role}.json')['links']
                require(len(votes) == len(sections['A']), f'{name}/{number}/{role}: wrong vote count')
                for link, vote in zip(sections['A'], votes):
                    if link['kind'] == 'calibration':
                        require(link_id(link) == link_id(vote), f'{name}: control endpoint differs')
                        slot = name, number, link['order'], role
                        expected[slot] = (link_id(link), (link['a'], link['b']) in retired,
                                          tuple(vote.get(f) for f in fields))
    for row in audit['links']:
        for vote in row['grades']:
            if vote['run'] not in sources:
                continue
            if vote['role'] == 'calibration':
                slot = vote['run'], vote['packet'], vote['order'], vote['grader']
                require(slot not in recorded, f'duplicate control vote in audit {slot}')
                recorded[slot] = (link_id(row), vote.get('retired_control', False), tuple(vote.get(f) for f in fields))
            elif check:
                require(vote['run'] != check['run'], 'qualifying packet contributed a proposal to the audit')
    require(expected == recorded, 'audit control votes differ from their original sealed ballots')
    totals = Counter(slot[0] for slot in recorded)
    retired_n = sum(retired_flag for _, retired_flag, _ in recorded.values())
    if check:
        require((totals[run.name], totals[check['run']], retired_n) == (18, 24, 4),
                'Wave 32 control history must contain 18 original and 24 qualifying votes, including four retired votes')
        studies = [(run.name, check['active_original_calibration']), (check['run'], check['calibration'])]
    else:
        studies = [(run.name, read_json(run/'gate.json')['calibration'])]
    runs = {r['run']: r for r in audit['summary']['runs']}
    for name, metrics in studies:
        for role in prep.gate.ROLES:
            require(runs[name]['calibration'][role] == {k:metrics[role][k] for k in ('n','exact','sound_agree')},
                    f'{name}: audit calibration summary differs for {role}')
    return dict(original_individual_votes=totals[run.name], retired_individual_votes=retired_n,
                supplementary_individual_votes=totals[check['run']] if check else 0)


check_wave32_controls = check_control_history


def check_shards(base):
    paths = sorted((ROOT / "viz").glob("data_*.js"))
    names = {p.name for p in paths}
    require(names == {p.name for p in (ROOT / "public/viz").glob("data_*.js")}, "public shard inventory differs")
    verses, links, hashes = {}, Counter(), {}
    for path in paths:
        blob = path.read_bytes()
        require(blob == (ROOT / "public/viz" / path.name).read_bytes(), f"public shard differs: {path.name}")
        hashes[path.name] = sha(blob)
        if path.name == "data_core.js":
            files = json.loads(blob.decode().split("window.KG_FILES = ", 1)[1].strip().removesuffix(";"))
            require(set(files) == names - {path.name} and len(files) == len(set(files)), "loader inventory differs")
            continue
        part = payload(blob)
        require(not verses.keys() & part["verses"].keys(), f"duplicate verse in {path.name}")
        verses.update(part["verses"])
        links.update((*link_id(row), row["grade"]) for row in part["links"])
    old = Counter()
    files = git("ls-tree", "--name-only", f"{base}:viz").decode().splitlines()
    for name in files:
        if name.startswith("data_") and name.endswith(".js") and name != "data_core.js":
            part = payload(git("show", f"{base}:viz/{name}"))
            old.update((*link_id(row), row["grade"]) for row in part["links"])
    return verses, links, old, hashes


def verify(run, base):
    base = git("rev-parse", "--verify", f"{base}^{{commit}}").decode().strip()
    manifest, queue = prep.publication(run)
    require(manifest == read_json(run / "publication.json"), "manifest differs from sealed evidence")
    queued = [r for r in read_json(run.parent / "contested/queue.json") if r["run"] == manifest["run"]]
    require(sorted(queued, key=link_id) == sorted(queue, key=link_id), "queued blocks or votes differ")
    groups = ROOT / "kg/groups"
    audit = groups / "all_link_audit.json"
    previous = git("show", f"{base}:kg/groups/all_link_audit.json")
    current = read_json(audit)
    decisions, grades, prior, raw = check_audit(run, manifest, json.loads(previous), current)
    controls = check_control_history(run, manifest, current) if manifest['wave'] >= 32 else None
    expected = {k for k, v in decisions.items() if v == "published"}
    verses, shipped, old_shipped, hashes = check_shards(base)
    graph, all_marking, bridges, short_links = Counter(), Counter(), Counter(), Counter()
    for path in sorted(groups.glob("*/edges.jsonl")):
        for e in rows(path):
            key = e["s"], e["o"], e["p"].lower()
            if e.get("pass") == "marking":
                all_marking[(*key, e["audit"])] += 1
            if key in decisions:
                require(e["audit"] == "sound" and path.parent.name == e["group_a"], f"invalid graph edge {key}")
                graph[key] += 1
                short_links[(viz.short(e.get("s_unit") or key[0]), viz.short(e.get("o_unit") or key[1]),
                             key[2], e["audit"])] += 1
                if not e["within_group"]:
                    bridges[key] += 1
    require(graph == Counter(expected), "published group edges differ from admitted proposals")
    expected_marking = Counter((*link_id(r), r["grade"]) for r in current["links"]
                               if r.get("publication", "published") == "published")
    require(all_marking == expected_marking, "marking graph membership or grades differ from audit")
    found_bridges = Counter()
    for e in rows(groups / "bridges.jsonl"):
        key = e["s"], e["o"], e["type"]
        if key in decisions:
            require(e["grade"] == "sound", f"non-sound bridge for accepted wave: {key}")
            found_bridges[key] += 1
    require(found_bridges == bridges, "bridge membership differs")
    require(shipped == old_shipped + short_links, "Atlas link membership or grades differ from baseline plus admissions")
    corpus = packets.Corpus()
    chapters = {(b, int(c)) for d in prep.gate.run_models(run).values() for b, ch in d["marker"].items() for c in ch}
    wave_nodes, cast_names = {}, {}
    for group in {packets.GROUP[b] for b, _ in chapters}:
        for node in rows(groups / group / "nodes.jsonl"):
            if node["type"] == "Person":
                cast_names[node["book"], node["cast_id"]] = node.get("tamil") or node["cast_id"]
            elif node["type"] == "Verse" and (node["book"], node["chapter"]) in chapters:
                wave_nodes[node["id"]] = node
    checked_units = set()
    count = Counter()
    for book, n in sorted(chapters):
        ch = read_json(ROOT / "kg/themes" / book / f"ch{n:03}.json")
        def person(pid):
            return cast_names.get((book, pid), pid) or ""
        for k, mark in ch["verses"].items():
            vid = packets.ref(book, k)
            public = verses[viz.short(vid)]
            _, lines, _, _ = corpus.unit_text(vid)
            require(vid not in checked_units and vid in wave_nodes, f"missing or repeated marked verse {vid}")
            checked_units.add(vid)
            require(public["t"] == wave_nodes[vid]["tamil"] == [line for _, line in lines],
                    f"primary Tamil differs at {vid}")
            require(public["r"] == viz.rights.public_reading(vid, mark["reading"]) and
                    (public.get("n") or "") == (viz.rights.public_nuance(vid, mark.get("nuance")) or "") and
                    bool(public.get("u")) == bool(mark.get("uncertain")), f"published reading differs at {vid}")
            for field, wire in (("voice", "vo"), ("deity", "dy"), ("place", "pl")):
                if "voice" in mark:
                    require(public.get(wire) == mark.get(field), f"published {field} differs at {vid}")
            if wave_nodes[vid]["field_set"] == "ethics":
                require(public["dm"] == mark["domain"] and public["cw"] == (mark.get("count_word") or ""),
                        f"published ethics domain or count word differs at {vid}")
                items = [[item["thing"], viz.public_note(item["claim"], book), item["line"]]
                         for item in mark.get("items") or []]
                require(public["it"] == items, f"published list items or their order differ at {vid}")
                norm = mark.get("norm")
                public_norm = [norm["kinds"], viz.public_note(norm.get("note") or "", book)] if norm else None
                require(wave_nodes[vid].get("norm") == norm and public.get("nr") == public_norm,
                        f"published historical norm differs at {vid}")
                count["ethics_units"] += 1
                count["enumerated_items"] += len(items)
                count["historical_norms"] += bool(norm)
            if wave_nodes[vid]["field_set"] == "narrative":
                speaker = mark["speaker"]
                named = [person(speaker["who"]), person(speaker.get("addressee"))] if speaker["who"] != "narrator" else None
                require(wave_nodes[vid]["speaker"] == speaker and public.get("spk") == named,
                        f"published speaker differs at {vid}")
                require(public.get("ev") == viz.public_note(mark.get("event") or "", book), f"published event differs at {vid}")
                require(Counter(public["ag"]) == Counter(person(a["id"]) for a in mark.get("agents", [])),
                        f"published agents differ at {vid}")
                claims = [(viz.public_note(c["claim"], book), c["school"], c["stance"], c["line"], c["voiced_by"])
                          for c in mark.get("claims", [])]
                echoes = [(viz.short(e["b"]), e["kind"]) for e in mark.get("echoes", [])]
                require(Counter(map(tuple, public["cl"])) == Counter(claims), f"published claims differ at {vid}")
                require(Counter(map(tuple, public["ec"])) == Counter(echoes), f"published echoes differ at {vid}")
                require(book != "bharathi" or public.get("fs") == "narrative", f"missing narrative field set at {vid}")
                count["narrative_units"] += 1
                count["narrative_claims"] += len(claims)
                count["narrative_echoes"] += len(echoes)
            count["units"] += 1
            count["tamil_lines"] += len(lines)
    require(checked_units == wave_nodes.keys(), "unexpected graph verses in the published chapters")
    return dict(run=run.name, baseline_commit=base, baseline_audit_sha256=sha(previous),
                released_audit_sha256=sha(audit.read_bytes()), publication_sha256=sha((run / "publication.json").read_bytes()),
                chapters=[f"{b}:{n}" for b, n in sorted(chapters)], marked=dict(count), raw_proposal_votes=raw,
                prior_audit_grades_verified=prior, prior_atlas_link_grades_verified=old_shipped.total(),
                audited_proposals=len(decisions), strictest=grades, decisions=dict(Counter(decisions.values())),
                published_group_edges=graph.total(), published_cross_group_bridges=bridges.total(),
                withheld_from_group_and_atlas=len(decisions) - len(expected), atlas_units=len(verses),
                atlas_links=shipped.total(), matching_repository_and_public_sha256=hashes,
                **({'calibration_history': controls} if controls else {}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--baseline", required=True, help="Git revision of preceding release")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run = args.run.resolve()
    receipt = verify(run, args.baseline)
    if args.write:
        prep.replace_json(run / "verified-release.json", receipt)
    print(json.dumps(receipt, indent=1))
