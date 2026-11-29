"""Verify a built Wave 31+ release against its archived votes and preceding Git revision.

Run from any directory with python3 -I scripts/verify_wave_release.py RUN --baseline REV.
With --write, also save the verified receipt inside the canonical run.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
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


def check_shards(base, prior_units=None):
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
            if prior_units is not None:
                for vid, verse in part["verses"].items():
                    require(vid not in prior_units and verses.get(vid) == verse, f"historical Atlas unit changed at {vid}")
                    prior_units.add(vid)
    return verses, links, old, hashes


def check_frame_units(base, chapters, models, atlas, prior_ids, audit):
    """Reconcile all published frame units with the edition and their accepted chapter files."""
    import merge_sangam_grades as merge
    from build_group_graphs import frame_admissions

    book = "tholkappiyam"
    themes = ROOT / "kg/themes" / book
    directory = ROOT / "kg/groups/grammar"
    source, sections = viz.bm.load_new(book)
    chapter_sections = viz.chapter_sections(book, viz.bm)
    ordinals = {r["id"]: i for i, r in enumerate(source.values(), 1)}
    admitted = frame_admissions()
    nodes = list(rows(directory / "nodes.jsonl"))
    by_id = {n["id"]: n for n in nodes}
    require(len(by_id) == len(nodes), "duplicate grammar graph ID")
    public_chapters, public_ids = {}, set()
    for path in sorted((ROOT / "viz").glob("data_grammar*.js")):
        shard = payload(path.read_bytes())
        require(shard["group"] == "grammar" and shard["links"] == [] and not public_chapters.keys() & shard["chapters"].keys(),
                f"invalid grammar shard {path.name}")
        public_chapters.update(shard["chapters"])
        public_ids.update(shard["verses"])
    expected_nodes, unit_ids, additions, edges = set(), set(), {}, Counter()
    current_chapters = set()
    count = Counter()
    retags = {r["id"]: r for r in audit["part_b"] if r.get("fieldset") == "frame"}
    for path in merge.published_chapters(book, themes):
        number = int(path.stem[2:])
        chapter = read_json(path)
        section = sections[number]
        cid = f"{book}-chapter:{number}"
        current = (book, number) in chapters
        model = merge.marker_model(book, number)
        node = by_id.get(cid, {})
        require(node == {"id": cid, "type": "Chapter", "book": book, "group": "grammar",
                         "number": number, "title": section["title"], "marker_model": model}
                and chapter["chapter_no"] == number,
                f"grammar chapter or its provenance differs at {cid}")
        require(set(chapter["verses"]) == set(section["verses"]) and not chapter.get("links")
                and not chapter.get("new_concepts"), f"grammar chapter inventory differs at {cid}")
        published = public_chapters.get(viz.short(cid), {})
        require(published == {"book": book, "num": number, "title": section["title"],
                              "section": chapter_sections[number]},
                f"published grammar chapter differs at {cid}")
        if current:
            current_chapters.add((book, number))
            require(models[number] == model, f"grammar marker differs from the sealed assignment at {cid}")
        expected_nodes.add(cid)
        for key in section["verses"]:
            rec = source[key]
            vid = rec["id"]
            sid = viz.short(vid)
            graph, public = by_id.get(vid, {}), atlas.get(sid, {})
            allowed = admitted[vid]
            frame = allowed["frame"]
            kind = "Payiram" if rec["adhikaram"] == "payiram" else "Nurpa"
            require(vid not in expected_nodes and graph.get("type") == public.get("kind") == kind,
                    f"missing, repeated or mistyped grammar unit {vid}")
            require(graph["book"] == public["book"] == book and graph["group"] == "grammar"
                    and graph["field_set"] == "frame" and graph["chapter"] == number and public["ch"] == viz.short(cid),
                    f"grammar chapter membership differs at {vid}")
            require(graph["tamil"] == public["t"] == rec["tamil"]
                    and all(graph[k] == rec[k] for k in ("source", "adhikaram", "iyal", "iyal_no", "number"))
                    and public["source"] == rec["source"] and public["iyal"] == rec["iyal"],
                    f"grammar source text or citation differs at {vid}")
            citation = "Payiram" if kind == "Payiram" else f'{rec["adhikaram"]} {rec["iyal_no"]}.{rec["number"]}'
            expected_public = {"book": book, "num": ordinals[vid], "t": rec["tamil"], "c": [], "pos": [],
                               "nm": f"Tholkappiyam {citation}", "lb": f"TOL {citation}", "kind": kind,
                               "source": rec["source"], "iyal": rec["iyal"], "mm": model, "ch": viz.short(cid), **allowed}
            if "layers.stated" in frame:
                expected_public["r"] = frame["layers.stated"]
            require(json.dumps(public, sort_keys=True) == json.dumps(expected_public, sort_keys=True),
                    f"public grammar field, reading, provenance or extra data differs at {vid}")
            require(set(graph) == {"id", "type", "book", "group", "field_set", "chapter", "source", "adhikaram", "iyal",
                                   "iyal_no", "number", "tamil", "marker_model", "frame", "retag"}
                    and graph["marker_model"] == model and
                    json.dumps(graph["frame"], sort_keys=True) == json.dumps(frame, sort_keys=True),
                    f"grammar graph has unadmitted fields or annotations at {vid}")
            evidence = retags.get(vid, {})
            require(evidence.get("graders") == 2 and graph["retag"] == allowed["retag"]
                    and evidence["run"] == allowed["retag"]["run"], f"grammar re-tag provenance differs at {vid}")
            expected_nodes.add(vid)
            unit_ids.add(sid)
            edges[(vid, "IN_CHAPTER", cid)] += 1
            if current:
                additions[sid] = chapter["verses"][key]
                count["units"] += 1
                count["tamil_lines"] += len(rec["tamil"])
                count["nurpas" if kind == "Nurpa" else "payiram"] += 1
                count["fields_published"] += allowed["retag"]["published"]
                count["fields_withheld"] += allowed["retag"]["withheld"]
    actual_edges = list(rows(directory / "edges.jsonl"))
    require(all(set(e) == {"s", "p", "o"} for e in actual_edges)
            and Counter((e["s"], e["p"], e["o"]) for e in actual_edges) == edges,
            "grammar edges must match the edition's chapter membership")
    require(by_id.keys() == expected_nodes, "extra or missing grammar graph node")
    require(current_chapters == chapters, "frame release declaration differs from its built chapters")
    require({sid for sid, v in atlas.items() if v["book"] == book} == public_ids == unit_ids
            and set(public_chapters) == {viz.short(n["id"]) for n in nodes if n["type"] == "Chapter"},
            "Atlas grammar units differ from all accepted chapters")
    require(additions and set(atlas) - prior_ids == additions.keys(), "Atlas additions differ from this grammar release")
    current_index = read_json(ROOT / "kg/groups/index.json")
    prior_index = json.loads(git("show", f"{base}:kg/groups/index.json"))
    require({k: v for k, v in current_index.items() if k != "grammar"}
            == {k: v for k, v in prior_index.items() if k != "grammar"}, "literary group counts changed")
    literary_graphs = [v for g, v in prior_index.items() if g != "grammar"]
    node_files = {v["nodes"] for v in literary_graphs if "nodes" in v}
    node_files.update(str(Path(folder) / "nodes.jsonl") for v in literary_graphs for folder in v["kept_graphs"].values())
    require(not git("diff", "--name-only", base, "--", *sorted(node_files)), "historical literary graph nodes changed")
    entry = current_index["grammar"]
    coverage = {k: sum(u["retag"][k] for u in admitted.values()) for k in ("published", "withheld")}
    require(entry["frame_units_by_book"] == {book: len(unit_ids)} and not entry.get("verses_by_book")
            and entry["frame_fields"] == coverage
            and entry["node_counts"] == dict(Counter(n["type"] for n in nodes))
            and entry["edge_counts"] == {"IN_CHAPTER": len(edges)} and entry["links"] == 0,
            "grammar index counts differ")
    core = payload((ROOT / "viz/data_core.js").read_bytes())
    registry = core["books"][book]
    require((registry["prefix"], registry["group"], registry["fs"], registry["verses"], registry["total"])
            == ("tol", "grammar", "frame", len(unit_ids), len(source)) and core["groups"]["grammar"]["books"] == [book]
            and registry["frame_fields"] == coverage,
            "Atlas grammar registry differs from the source or published inventory")
    return count, additions, len(unit_ids)


def check_frame_retags(base, run, manifest, audit, atlas, additions):
    """Reconstruct each audited comparison from the sealed marker tags and the two raw returns."""
    from tholkappiyam_agreement import CATEGORICAL, SETS, jaccard
    from tholkappiyam_frame_release import FIELDS, field_values

    records = [r for r in audit["part_b"] if r.get("fieldset") == "frame" and r["run"] == run.name]
    merged = {r["id"]: r for r in records}
    require(len(records) == len(merged), "duplicate grammar re-tag in the audit")
    seen = set()
    private = []
    public = manifest["frame_release"]["units"]
    field_counts = Counter()
    ratings = {key: [] for key in FIELDS}
    for name in manifest["grading_runs"]:
        directory = run.parent / name
        for number, sections in prep.gate.packet_keys(directory / "key.json").items():
            units = sections["B"]
            answers = {role: read_json(directory / "graded" / f"packet_{number}.{role}.json")["frames"]
                       for role in prep.gate.ROLES}
            require(all(len(items) == len(units) for items in answers.values()), f"frame ballot length differs in packet {number}")
            for i, item in enumerate(units):
                vid = item["id"]
                require(item["fieldset"] == "frame" and vid not in seen and vid in merged, f"unexpected frame re-tag {vid}")
                sid = viz.short(vid)
                require(sid in additions and item["tags"] == {k: additions[sid][k] for k in viz.bm.FRAME_FIELDS},
                        f"sealed marker fields differ from the original chapter at {vid}")
                tagged = {"proposer": item["tags"], **{role: ballot[i] for role, ballot in answers.items()}}
                require(all(tagged[role]["id"] == vid and tagged[role]["book"] == "tholkappiyam"
                            for role in answers), f"raw frame re-tag ID differs at {vid}")
                raw = {"marker": tagged["proposer"], "g1": tagged["g1"], "g2": tagged["g2"]}
                fields = {role: field_values(ballot) for role, ballot in raw.items()}
                notes = {role: ballot["note"] for role, ballot in raw.items()}
                agreed = {}
                for field in FIELDS:
                    values = {role: row[field] for role, row in fields.items()}
                    ratings[field].append(tuple(json.dumps(values[role]) for role in ("marker", "g1", "g2")))
                    if values["marker"] == values["g1"] == values["g2"]:
                        agreed[field] = values["marker"]
                        field_counts[field] += 1
                    else:
                        private.append({"wave": manifest["wave"], "run": run.name, "id": vid, "field": field,
                                        "values": values, "notes": notes})
                require(json.dumps(agreed, sort_keys=True) == json.dumps(public[vid], sort_keys=True)
                        == json.dumps(atlas[sid]["frame"], sort_keys=True),
                        f"public field projection differs from all three raw ballots at {vid}")
                pairs = {}
                for a, b in (("proposer", "g1"), ("proposer", "g2"), ("g1", "g2")):
                    cat, sets = {}, {}
                    for field, value in CATEGORICAL.items():
                        agree = float(value(tagged[a]) == value(tagged[b]))
                        # The pilot assigns kappa 1 to an identical, constant pair; a mismatching single pair has kappa 0.
                        cat[field] = {"agreement": agree, "kappa": agree}
                    for field, value in SETS.items():
                        left, right = value(tagged[a]), value(tagged[b])
                        sets[field] = {"mean_jaccard": jaccard(left, right),
                                       "overlap": float(bool(left & right) or not (left | right))}
                    pairs[f"{a}|{b}"] = {"n": 1, "categorical": cat, "sets": sets}
                require(merged[vid]["graders"] == 2 and "agree" not in merged[vid] and merged[vid]["pairs"] == pairs,
                        f"frame comparison differs from the two raw re-tags at {vid}")
                seen.add(vid)
    require(merged.keys() == public.keys() == seen and {viz.short(vid) for vid in seen} == additions.keys(),
            "accepted frame units differ from this release's sealed re-tags")
    agreement = manifest["frame_release"]["agreement"]
    require(agreement["units"] == len(seen) and agreement["fields_per_unit"] == len(FIELDS)
            and agreement["decisions"] == len(seen) * len(FIELDS)
            and agreement["withheld"] == len(private) and agreement["published"] == sum(field_counts.values())
            and {k: v["all_three_exact"] for k, v in agreement["fields"].items()} == {k: field_counts[k] for k in FIELDS},
            "field counts differ from the three raw ballots")
    require(agreement == read_json(run / "gate.json")["frame_agreement"], "gate and release field agreement differ")
    for field, samples in ratings.items():
        n = len(samples)
        result = agreement["fields"][field]
        require(result["n"] == n and result["exact_rate"] == field_counts[field] / n,
                f"all-three exact rate differs at {field}")
        for a, b, key in ((0, 1, "marker_g1"), (0, 2, "marker_g2"), (1, 2, "g1_g2")):
            left = Counter(row[a] for row in samples)
            right = Counter(row[b] for row in samples)
            exact = sum(row[a] == row[b] for row in samples)
            chance = sum(count * right[value] for value, count in left.items())
            denominator = n * n - chance
            pair = result["pairs"][key]
            kappa = pair["kappa"]
            same_kappa = ((kappa is not None and math.isclose(kappa, (n * exact - chance) / denominator, abs_tol=1e-12))
                          if denominator else kappa is None)
            require((pair["n"], pair["exact"], pair["exact_rate"]) == (n, exact, exact / n) and same_kappa,
                    f"literal field agreement differs at {field} for {key}")
    folder = "kg/themes/sangam_grading/contested"
    queue_name = "frame-queue.json"
    queue = read_json(run.parent / "contested" / queue_name)
    baseline_files = git("ls-tree", "--name-only", f"{base}:{folder}").decode().splitlines()
    previous = json.loads(git("show", f"{base}:{folder}/{queue_name}")) if queue_name in baseline_files else []
    ordered = lambda rows: json.dumps(sorted(rows, key=lambda r: (r["run"], r["id"], r["field"])), sort_keys=True)
    require(ordered(queue) == ordered(previous + private), "private frame queue differs from the original values or notes")
    require(not any((ROOT / "public").rglob(queue_name)), "private frame queue copied to the public site")
    return {"frame_units_retagged_twice": len(seen), "frame_fields_published": sum(field_counts.values()),
            "frame_fields_withheld": len(private), "frame_queue_entries_verified": len(private)}


def check_frame_history(base, run, manifest, previous, current):
    """All new literary audit votes in a grammar wave must be identifiable calibration observations."""
    require(manifest["proposals"] == 0 and all(manifest[k] == [] for k in ("published", "contested", "rejected")),
            "frame release has a literary proposal or disposition")
    require(read_json(run.parent / "contested/queue.json") ==
            json.loads(git("show", f"{base}:kg/themes/sangam_grading/contested/queue.json")),
            "contested queue changed during a grammar wave")
    for row in current["links"]:
        require("grammar" not in (row["group_a"], row["group_b"]), "grammar endpoint in the literary audit")
        for vote in row["grades"]:
            if vote["run"] in manifest["grading_runs"]:
                require(vote["role"] == "calibration" and vote["model"] == prep.gate.PAIR.get(vote["grader"]),
                        "unexpected literary vote or model in the frame release")
    require(previous["summary"]["by_grade"] == current["summary"]["by_grade"], "historical grade counts changed")
    require(previous["retags"] == current["retags"] and
            previous.get("part_b", []) == [r for r in current.get("part_b", []) if r.get("run") != run.name],
            "historical re-tag evidence changed during a grammar wave")
    summary = ROOT / "kg/groups/bridges_summary.json"
    require(read_json(summary) == json.loads(git("show", f"{base}:kg/groups/bridges_summary.json")),
            "literary Bridges counts or denominators changed")
    old = Counter((e["s"], e["o"], e["type"], e["grade"])
                  for e in map(json.loads, git("show", f"{base}:kg/groups/bridges.jsonl").splitlines()))
    now = Counter((e["s"], e["o"], e["type"], e["grade"]) for e in rows(summary.with_name("bridges.jsonl")))
    require(now == old, "historical bridge membership or grade changed")


def verify(run, base):
    base = git("rev-parse", "--verify", f"{base}^{{commit}}").decode().strip()
    manifest, queue = prep.publication(run)
    require(manifest == read_json(run / "publication.json"), "manifest differs from sealed evidence")
    queued = [r for r in read_json(run.parent / "contested/queue.json") if r["run"] == manifest["run"]]
    if "frame_release" in manifest:
        require(not queued, "grammar release added a literary contested entry")
        actual = [r for r in read_json(run.parent / "contested/frame-queue.json") if r["run"] == manifest["run"]]
        order = lambda row: (row["id"], row["field"])
        require(sorted(actual, key=order) == sorted(queue, key=order), "sealed frame queue differs from the private ledger")
    else:
        require(sorted(queued, key=link_id) == sorted(queue, key=link_id), "queued blocks or votes differ")
    groups = ROOT / "kg/groups"
    audit = groups / "all_link_audit.json"
    previous = git("show", f"{base}:kg/groups/all_link_audit.json")
    current = read_json(audit)
    decisions, grades, prior, raw = check_audit(run, manifest, json.loads(previous), current)
    controls = check_control_history(run, manifest, current) if manifest['wave'] >= 32 else None
    expected = {k for k, v in decisions.items() if v == "published"}
    model_files = prep.gate.run_models(run)
    chapters = {(book, int(n)) for model in model_files.values() for book, by_chapter in model["marker"].items()
                for n in by_chapter}
    frame_release = any(book == "tholkappiyam" for book, _ in chapters)
    prior_units = set() if frame_release else None
    verses, shipped, old_shipped, hashes = check_shards(base, prior_units)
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
    frame_receipt = {}
    count = Counter()
    if frame_release:
        require(all(b == "tholkappiyam" for b, _ in chapters), "mixed literary and grammar release")
        check_frame_history(base, run, manifest, json.loads(previous), current)
        models = {int(c): marker for m in model_files.values() for c, marker in m["marker"]["tholkappiyam"].items()}
        count, additions, total = check_frame_units(base, chapters, models, verses, prior_units, current)
        frame_receipt = check_frame_retags(base, run, manifest, current, verses, additions)
        frame_receipt.update(atlas_frame_units=total, atlas_literary_units=len(verses) - total)
    literary_chapters = set() if frame_release else chapters
    corpus = packets.Corpus() if literary_chapters else None
    wave_nodes, cast_names = {}, {}
    for group in {packets.GROUP[b] for b, _ in literary_chapters}:
        for node in rows(groups / group / "nodes.jsonl"):
            if node["type"] == "Person":
                cast_names[node["book"], node["cast_id"]] = node.get("tamil") or node["cast_id"]
            elif node["type"] == "Verse" and (node["book"], node["chapter"]) in chapters:
                wave_nodes[node["id"]] = node
    checked_units = set()
    for book, n in sorted(literary_chapters):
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
                **({'calibration_history': controls} if controls else {}), **frame_receipt)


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
