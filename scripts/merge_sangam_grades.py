#!/usr/bin/env python3
"""Merge every blind grading of the marking pass into one link audit per corpus group.

Reads every kg/themes/sangam_grading/**/key.json (round1, round2, pilots/*, wave3/*, wave4, wave5/*,
wave6, ...) with its graded/packet_N.<grader>.json (made by scripts/make_sangam_packets.py and scored
by scripts/score_sangam_grades.py) and writes:

- kg/groups/<group>/link_audit.json: the links proposed from that group's books (docs/corpus-groups.md),
  with a summary for the group;
- kg/groups/all_link_audit.json: every link, the summary per book, per group and per group pair, and
  the akam re-tags;
- kg/sangam_core/link_audit.json: the Akananuru, Purananuru and Pattupattu links and re-tags, in the
  shape scripts/build_sangam_graph.py reads.

Per link:
- grade: the STRICTEST grade any blind grader gave it (sound < weak < forced < wrong). Every grade is
  kept in `grades` with its run (the grading directory), grader, model and role. A proposal that a
  later packet reused as a calibration link was graded blind again. These regrades measure
  calibration; only grades given to the proposal itself determine its merged grade and reason.
- teaches_holds false if any grader failed `teaches`; list_adds_holds and gains_holds the same.
- better_type and reason come from the grader whose grade was kept; every reason is in `reasons`.
- Beginning with Wave 31, the accepted publication manifest selects the grading evidence.
  All proposals enter the audit; only the verified unanimously sound ones enter a graph.

Every run has models.json: marker[book][chapter number as a string] and graders[grader id].
A failed pilot remains available to score directly. Its proposals do not enter the published graph.

Summaries (per book, per group, per group pair, per run and per marker model): grade counts and
sound%, teaches failed, calibration (each grader's grade of the hidden known-grade links in the
packets that held that book's or pair's links, against the known grade: exact, stricter, more
lenient), and agreement between graders on the links graded more than once (exact, and Cohen's kappa
on sound/not sound).

Usage: python3 -I scripts/merge_sangam_grades.py
"""
import importlib.util
import json
import re
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRADING = ROOT / "kg" / "themes" / "sangam_grading"
GROUPS_DIR = ROOT / "kg" / "groups"
SANGAM_OUT = ROOT / "kg" / "sangam_core" / "link_audit.json"
SANGAM_BOOKS = ("akananuru", "purananuru", "pattupattu")
ORDER = {"sound": 0, "weak": 1, "forced": 2, "wrong": 3}


def load_module(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


score = load_module("score", "score_sangam_grades.py")
packets = load_module("packets", "make_sangam_packets.py")
GROUP = packets.GROUP
FAILED_RUNS = {"failed-pilot", "failed-wave"}
CLAIM_FIELDS = ("type", "note", "teaches", "gains", "list_adds", "item")
RETIRED_CONTROL = ("arutpa:4367", "tiruvasagam:270")


def wave_number(run):
    match = re.match(r"^wave(\d+)(?:[-/]|$)", run)
    return int(match[1]) if match else 0


def link_id(row):
    return row["a"], row["b"], row["type"].lower()


@lru_cache(None)
def releases():
    """Index accepted Wave 31+ manifests by the actual keyed grading source."""
    sources = {}
    for path in sorted(GRADING.glob("wave*/**/publication.json")):
        release = json.loads(path.read_text(encoding="utf-8"))
        if release["status"] != "accepted":
            continue
        run = path.parent.relative_to(GRADING).as_posix()
        wave = wave_number(run)
        if run != release["run"] or wave < 31 or wave != release["wave"]:
            raise ValueError(f"{path}: inconsistent accepted wave or run")
        names = release["grading_runs"]
        if not names or len(names) != len(set(names)):
            raise ValueError(f"{path}: invalid grading sources")
        if wave == 31 and (run != "wave31-regrade" or set(names) != {"wave31-retry", "wave31-regrade"}):
            raise ValueError(f"{path}: Wave 31 requires the sealed retry and its regrade")
        if wave == 32:
            supplement = release.get("supplementary_calibration", {}).get("run")
            if names != ["wave32"] or run != "wave32" or supplement != "wave32/calibration-check":
                raise ValueError(f"{path}: Wave 32 needs the original proposals and separate qualifying controls")
            names = [*names, supplement]
        for name in names:
            if ".." in Path(name).parts or wave_number(name) != wave:
                raise ValueError(f"{path}: invalid grading source {name}")
            directory = GRADING / name
            if (directory / "key.json").is_file():
                keys = [directory / "key.json"]
            else:
                keys = sorted(p for p in directory.glob("*/key.json") if p.parent.name in packets.BRIEF)
            if not keys:
                raise ValueError(f"{path}: missing key for {name}")
            for key in keys:
                source = key.parent.relative_to(GRADING).as_posix()
                if source in sources:
                    raise ValueError(f"{path}: repeated grading source {source}")
                sources[source] = release
    return sources


def published_chapters(book, directory):
    return [p for p in sorted(directory.glob("ch*.json")) if (book, int(p.stem[2:])) in chapter_models()]


def graph_link(audit, link):
    """A graded historical edge, or the exact claim admitted by the newer regime."""
    if not audit:
        return False
    if wave_number(audit["proposed_in"]) < 31:
        return True
    if audit.get("publication") != "published" or audit["grade"] != "sound":
        return False
    if audit["proposal"] != {k: link[k] for k in CLAIM_FIELDS if k in link}:
        raise ValueError(f"{audit['a']} -> {audit['b']}: chapter link differs from accepted claim")
    return True


def check_published_edges(audit_rows, books, edges):
    required = {(r["a"], r["b"], r["type"].upper()) for r in audit_rows
                if r.get("publication") == "published" and r["book"] in books}
    actual = Counter((e["s"], e["o"], e["p"]) for e in edges if "audit" in e)
    missing_or_repeated = [link for link in sorted(required) if actual[link] != 1]
    if missing_or_repeated:
        raise ValueError(f"accepted links must occur exactly once in the graph: {missing_or_repeated}")


def validate_publications(sources, outcomes, source_proposals):
    """Check the admission manifest against the votes, including its denominator."""
    for run, release in {r["run"]: r for r in sources.values()}.items():
        found = outcomes[run]
        all_ids = set().union(*found.values())
        if len(all_ids) != release["proposals"]:
            raise ValueError(f"{run}: proposal denominator differs from publication manifest")
        for status in ("published", "contested"):
            expected = [link_id(row) for row in release[status]]
            if len(expected) != len(set(expected)) or set(expected) != found[status]:
                raise ValueError(f"{run}: {status} list differs from proposal votes")
        inventories = [source_proposals[s] for s, r in sources.items() if r["run"] == run]
        if release["wave"] == 31:
            if (len(all_ids), len(found["published"]), len(found["contested"])) != (47, 24, 16):
                raise ValueError(f"{run}: the Wave 31 decision requires 24 published and 16 contested of 47")
            if any(ids != all_ids for ids in inventories):
                raise ValueError(f"{run}: the retry and regrade must cover identical proposals")
        elif sum(map(len, inventories)) != len(all_ids):
            raise ValueError(f"{run}: grading sources overlap")


@lru_cache(None)
def run_models(run):
    path = GRADING / run / "models.json"
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(None)
def chapter_models():
    chapters = {}
    for p in sorted(GRADING.rglob("models.json")):
        run = p.parent.relative_to(GRADING).as_posix()
        if run.startswith("contested/") or (wave_number(run) >= 31 and run not in releases()):
            continue
        provenance = run_models(run)
        if run == releases().get(run, {}).get("supplementary_calibration", {}).get("run"):
            continue
        if run not in releases() and provenance.get("status") in FAILED_RUNS:
            continue
        for book, by_chapter in provenance["marker"].items():
            for chapter, model in by_chapter.items():
                key = (book, int(chapter))
                if key in chapters and chapters[key] != model:
                    raise ValueError(f"{p}: conflicting marker attribution for {book}:{chapter}")
                chapters[key] = model
    return chapters


def marker_model(book, chapter):
    return chapter_models()[book, int(chapter)]


def device_tag(g, field):
    """A grader's re-tag of one device: {"present", "vehicle"|"carrier", "failed"}."""
    v = g.get(field)
    rej = g.get(f"{field}_candidate_rejected")
    out = {"present": bool(v)}
    thing = (v or {}).get("vehicle" if field == "ullurai" else "carrier") if isinstance(v, dict) else None
    if thing is not None:
        out["vehicle" if field == "ullurai" else "carrier"] = thing
    if isinstance(rej, dict) and rej.get("failed") is not None:
        out["rejected_candidate"] = rej.get("vehicle") or rej.get("carrier")
        out["failed"] = rej.get("failed")
    return out


def pct(n, d):
    return round(100 * n / d, 1) if d else None


def summarise(links, cal_rows):
    """Grade counts, sound%, teaches, agreement on links graded twice or more, calibration."""
    by = Counter(l["grade"] for l in links)
    n = len(links)
    multi = [l for l in links if l["graders"] > 1]
    pairs_exact = pairs = 0
    xs, ys = [], []
    for l in multi:
        gs = [g for g in l["grades"] if g["role"] != "calibration" or wave_number(g["run"]) < 32]
        for i, first in enumerate(gs):
            for second in gs[i + 1:]:
                if "publication" in l and (first["run"] != second["run"] or
                        first["role"] != "proposal" or second["role"] != "proposal"):
                    continue
                pairs += 1
                pairs_exact += first["grade"] == second["grade"]
                xs.append(first["grade"] == "sound")
                ys.append(second["grade"] == "sound")
    k = score.kappa(xs, ys) if xs else None
    cal = Counter()
    for row in cal_rows:
        cal["n"] += 1
        cal[row["result"]] += 1
    return {
        "links": n, "by_grade": {g: by[g] for g in ORDER if by[g]},
        "sound_pct": pct(by["sound"], n), "sound_or_weak_pct": pct(by["sound"] + by["weak"], n),
        "teaches_failed": sum(l["teaches_holds"] is False for l in links),
        "agreement": {"links_graded_more_than_once": len(multi), "grade_pairs": pairs,
                      "exact": pairs_exact, "exact_pct": pct(pairs_exact, pairs),
                      "kappa_sound": None if k is None else round(k, 3),
                      "disagreements": sum(l["disagree"] for l in multi)},
        "calibration": {"links": cal["n"], "exact": cal["exact"], "stricter": cal["stricter"],
                        "more_lenient": cal["more_lenient"], "exact_pct": pct(cal["exact"], cal["n"])},
    }


def frame_audit(frame_sources, part_b):
    """Pool matched presentations; per-unit rows retain agreement without publishing either reading."""
    pooled = defaultdict(dict)
    for vid, sources in frame_sources.items():
        part_b[vid]["pairs"] = score.frame_metrics(sources)["pairs"]
        if len(sources["proposer"]) > 1:
            part_b[vid]["grading_runs"] = sorted(sources["proposer"])
        for who, by_run in sources.items():
            pooled[who].update({(run, vid): tags for run, tags in by_run.items()})
    return score.frame_metrics(pooled)


def main():
    grades = defaultdict(list)        # (a, b) -> [grade record]
    proposals = {}                    # (a, b) -> (run, key item)
    packet_of = defaultdict(set)      # (a, b) -> {(run, packet)}
    cal_by_packet = defaultdict(list)  # (run, packet) -> [calibration result]
    retags, part_b_other = {}, {}
    frame_sources = defaultdict(lambda: defaultdict(dict))
    runs = []
    accepted = releases()
    outcomes = defaultdict(lambda: defaultdict(set))
    source_proposals = defaultdict(set)
    for kp in sorted(GRADING.rglob("key.json")):
        rdir = kp.parent
        run = str(rdir.relative_to(GRADING))
        publication = accepted.get(run)
        if run.startswith("contested/"):
            continue
        if wave_number(run) >= 31 and not publication:
            continue
        provenance = run_models(run)
        if not publication and provenance.get("status") in FAILED_RUNS:
            runs.append({"run": run, "status": provenance["status"], "graders": provenance["graders"]})
            continue
        key, graded, problems = score.load(rdir)
        if publication and set(graded) != {"g1", "g2"}:
            raise ValueError(f"{run}: accepted publication needs both grader returns")
        supplement = (publication or {}).get("supplementary_calibration", {})
        calibration_only = run == supplement.get("run")
        if calibration_only and (len(key) != 12 or any(k.get("kind") != "calibration" for k in key)):
            raise ValueError(f"{run}: the qualifying packet must contain only its 12 controls")
        retired_pairs = {(c["a"], c["b"]) for c in (publication or {}).get("retired_controls", [])}
        if publication and publication["wave"] == 31:
            retired_pairs.add(RETIRED_CONTROL)
        if not graded:
            runs.append({"run": run, "graders": [], "note": "no graded files"})
            continue
        matched = score.match(key, graded, problems)
        if publication and (problems or any(len(rows) != len(key) for rows in matched.values())):
            raise ValueError(f"{run}: invalid or incomplete accepted source: {problems}")
        for k in key:
            if k["part"] == "A" and k["kind"] == "proposal":
                pair = (k["a"], k["b"])
                if publication:
                    identity = link_id(k)
                    if identity in source_proposals[run]:
                        raise ValueError(f"{run}: duplicate proposal {identity}")
                    source_proposals[run].add(identity)
                    if pair in proposals:
                        prior, other = proposals[pair]
                        fields = (*CLAIM_FIELDS, "book", "target_book", "chapter", "brief")
                        if accepted.get(prior) != publication or any(other.get(f) != k.get(f) for f in fields):
                            raise ValueError(f"{run}: different proposals for {pair}")
                proposals[pair] = (run, k)
                packet_of[(k["a"], k["b"])].add((run, k["packet"]))
        for grader, got in matched.items():
            model = provenance["graders"][grader]
            for i, g in got.items():
                k = key[i]
                if k["part"] == "A":
                    gr = score.grade_of(g)
                    role = k["kind"]
                    if publication and (gr not in ORDER or link_id(k) != link_id(g)):
                        raise ValueError(f"{run}: invalid vote for {link_id(k)}")
                    retired = role == "calibration" and (k["a"], k["b"]) in retired_pairs
                    if role == "calibration" and not retired:
                        d = ORDER.get(gr, 9) - ORDER[k["known"]]
                        cal_by_packet[(run, k["packet"])].append({
                            "grader": grader, "model": model, "known": k["known"], "grade": gr,
                            "result": "exact" if d == 0 else "stricter" if d > 0 else "more_lenient"})
                    grades[(k["a"], k["b"])].append({
                        "run": run, "grader": grader, "model": model, "role": role, "grade": gr,
                        "better_type": g.get("better_type"), "teaches_holds": g.get("teaches_holds"),
                        "list_adds_holds": g.get("list_adds_holds"), "gains_holds": g.get("gains_holds"),
                        "reason": g.get("reason"), "text_issue": g.get("text_issue"),
                        **({"packet": k["packet"], "order": k["order"]} if publication else {}),
                        **({"retired_control": True} if retired else {})})
                elif "ullurai_present" in k:
                    r = retags.setdefault(k["id"], {
                        "id": k["id"], "chapter": k["chapter"], "round": run,
                        "marker": {"ullurai": k["ullurai_present"], "iraicchi": k["iraicchi_present"],
                                   "ullurai_vehicle": k.get("ullurai_vehicle"),
                                   "iraicchi_carrier": k.get("iraicchi_carrier")},
                        "graders": {}})
                    r["graders"][f"{run}.{grader}"] = {"ullurai": device_tag(g, "ullurai"),
                                                       "iraicchi": device_tag(g, "iraicchi")}
                elif k.get("fieldset") == "frame":
                    vid = k["id"]
                    unit = part_b_other.setdefault(vid, {"id": vid, "fieldset": "frame",
                        "run": publication["run"] if publication else run, "graders": 0})
                    sources = frame_sources[vid]
                    if run in sources[grader]:
                        raise ValueError(f"{run}: repeated frame return for {vid} by {grader}")
                    sources["proposer"][run] = k["tags"]
                    sources[grader][run] = g
                    unit["graders"] += 1
                else:
                    tags = k.get("tags") or {}
                    r = part_b_other.setdefault(k["id"], {"id": k["id"], "fieldset": k.get("fieldset"),
                                                          "run": publication["run"] if publication else run,
                                                          "graders": 0, "agree": 0})
                    r["graders"] += 1
                    if k.get("fieldset") == "ethics":
                        r["agree"] += str(g.get("domain")) == str(tags.get("domain"))
                    else:
                        r["agree"] += bool(g.get("claims")) == bool(tags.get("claims"))
        _, out = score.score(rdir)
        if publication:
            cal = [row for (name, _), rows in cal_by_packet.items() if name == run for row in rows]
            out["calibration"] = {}
            for grader in graded:
                rows = [r for r in cal if r["grader"] == grader]
                out["calibration"][grader] = {
                    "n": len(rows), "exact": sum(r["known"] == r["grade"] for r in rows),
                    "sound_agree": sum((r["known"] == "sound") == (r["grade"] == "sound") for r in rows)}
            if supplement:
                recorded = supplement["calibration" if calibration_only else "active_original_calibration"]
                if any(v != recorded[g][k] for g, totals in out["calibration"].items() for k, v in totals.items()):
                    raise ValueError(f"{run}: calibration tallies differ from the release")
        runs.append({"run": run, "brief": out.get("brief"),
                     **({"publication_run": publication["run"],
                         "status": "supplementary-calibration" if calibration_only else "grading-source"}
                        if publication else {}),
                     "graders": {g: provenance["graders"][g] for g in sorted(graded)},
                     "packets": {g: sorted(graded[g]) for g in sorted(graded)},
                     "calibration": out.get("calibration", {}), "agreement": out.get("between_graders", {}),
                     **({"frame_agreement": out["part_b_frame"]} if "part_b_frame" in out else {}),
                     "problems": problems})
    for r in retags.values():
        for field in ("ullurai", "iraicchi"):
            tags = [t[field]["present"] for t in r["graders"].values()]
            if r["marker"][field]:
                r[f"{field}_status"] = ("confirmed" if any(tags) else "not_confirmed") if tags else "not_retagged"
            else:
                r[f"{field}_status"] = "grader_only" if any(tags) else "absent"
            r[f"{field}_graders_agree"] = f"{sum(t == r['marker'][field] for t in tags)}/{len(tags)}"

    def holds(gs, field):
        vals = [g.get(field) for g in gs]
        return False if any(v is False for v in vals) else True if any(v is True for v in vals) else None

    links = []
    for (a, b), (run, k) in proposals.items():
        gs = grades.get((a, b), [])
        proposal_grades = [g for g in gs if g["role"] == "proposal"]
        if not proposal_grades:
            continue
        kept = max(proposal_grades, key=lambda g: ORDER.get(g["grade"], 9))
        # New external controls measure today's readers. Keep the original link's
        # published judgments on its teaching, gains and list, including legacy evidence.
        evidence = proposal_grades if run in accepted else [g for g in gs if g["run"] not in accepted]
        issues = [g["text_issue"] for g in gs if g.get("text_issue")]
        rec = {
            "a": a, "b": b, "type": k["type"], "grade": kept["grade"],
            "graders": len(gs), "disagree": len({g["grade"] for g in gs}) > 1,
            "better_type": kept.get("better_type"),
            "teaches_holds": holds(evidence, "teaches_holds"),
            "reason": kept.get("reason"),
            "text_issue": " | ".join(dict.fromkeys(issues)) or None,
            "chapter": k["chapter"], "book": k["book"], "target_book": k["target_book"],
            "group_a": GROUP.get(k["book"]) or k["group_a"], "group_b": GROUP.get(k["target_book"]) or k["group_b"],
            "marker_model": run_models(run)["marker"][k["book"]][str(k["chapter"])], "proposed_in": run,
            "grades": [{x: g[x] for x in ("run", "grader", "model", "role", "grade", "better_type", "teaches_holds")}
                       for g in gs],
            "reasons": [g["reason"] for g in gs]}
        if publication := accepted.get(run):
            votes = [g["grade"] for g in proposal_grades]
            if all(v == "sound" for v in votes):
                status = "published"
            elif "sound" in votes:
                status = "contested"
            else:
                status = "rejected"
            rec["publication"] = status
            rec["proposed_in"] = publication["run"]
            rec["proposal"] = {f: k[f] for f in CLAIM_FIELDS if f in k}
            outcomes[publication["run"]][status].add(link_id(k))
        for details, vote in zip(rec["grades"], gs):
            if vote["run"] in accepted:
                for field in ("packet", "order", "reason", "text_issue", "gains_holds", "list_adds_holds"):
                    if field in vote and vote[field] is not None:
                        details[field] = vote[field]
                if vote.get("retired_control"):
                    details["retired_control"] = True
        rec["within_group"] = rec["group_a"] == rec["group_b"]
        if "list_adds" in k:
            rec["list_adds_holds"] = holds(evidence, "list_adds_holds")
        if k.get("bridge") or k.get("gains"):
            rec["gains_holds"] = holds(evidence, "gains_holds")
        links.append(rec)
    validate_publications(accepted, outcomes, source_proposals)
    links.sort(key=lambda l: (l["group_a"] or "", l["book"], l["chapter"], l["a"], l["b"]))

    def cal_rows(ls):
        seen = set()
        for l in ls:
            seen |= packet_of[(l["a"], l["b"])]
        return [row for p in sorted(seen) for row in cal_by_packet.get(p, [])]

    def table(keyfn):
        groups = defaultdict(list)
        for l in links:
            groups[keyfn(l)].append(l)
        return {k: summarise(v, cal_rows(v)) for k, v in sorted(groups.items())}

    per_book = table(lambda l: l["book"])
    for b, s in per_book.items():
        s["group"] = GROUP.get(b)
        s["marker_models"] = dict(Counter(l["marker_model"] for l in links if l["book"] == b))
        s["grader_models"] = dict(Counter(g["model"] for l in links if l["book"] == b for g in l["grades"]))
    per_group = table(lambda l: l["group_a"])
    per_pair = table(lambda l: f"{l['group_a']}|{l['group_b']}")
    # marker model, judged both by the strictest grade and under one grader (wave 6's g1, Sonnet)
    w6 = [l for l in links if l["proposed_in"] == "wave6"]
    by_marker = {}
    for m in sorted({l["marker_model"] for l in w6}):
        ls = [l for l in w6 if l["marker_model"] == m]
        g1 = [g["grade"] for l in ls for g in l["grades"] if g["run"] == "wave6" and g["grader"] == "g1"]
        by_marker[m] = {"links": len(ls), "strictest_sound_pct": pct(sum(l["grade"] == "sound" for l in ls), len(ls)),
                        "g1_graded": len(g1), "g1_sound_pct": pct(g1.count("sound"), len(g1)),
                        "books": dict(Counter(l["book"] for l in ls))}
    by_grader_model = {}
    for m in sorted({g["model"] for l in links for g in l["grades"]} |
                    {r["model"] for rows in cal_by_packet.values() for r in rows}):
        gs = [g for l in links for g in l["grades"] if g["model"] == m]
        rows = [row for rs in cal_by_packet.values() for row in rs if row["model"] == m]
        c = Counter(r["result"] for r in rows)
        by_grader_model[m] = {"grades": len(gs), "sound_pct": pct(sum(g["grade"] == "sound" for g in gs), len(gs)),
                              "calibration": {"links": len(rows), **{k: c[k] for k in ("exact", "stricter", "more_lenient")},
                                              "exact_pct": pct(c["exact"], len(rows))}}
    overall = summarise(links, [row for rs in cal_by_packet.values() for row in rs])
    summary = {
        "run": "Blind grading of every marked book's links, all grading runs merged, 2026-11-27",
        "method": ("Every proposed link in kg/themes/<book>/ch*.json that a packet under kg/themes/sangam_grading "
                   "held was graded blind per docs/sangam-, ethics- or epic-grader-brief.md, with links of known "
                   "grade hidden in each packet. Where more than one grader graded a proposal the strictest proposal grade is "
                   "kept and all are recorded with grader and model; teaches_holds, list_adds_holds and "
                   "gains_holds are false if any grader failed them."),
        "models": {"graders": "Opus in every run except wave6 g1 (Sonnet); wave6 g2 is an Opus spot-check",
                   "markers": "Opus, except Sonnet for wave 6's Civaka Cintamani ch102-133, Soolamani, Naga Kumara, "
                              "Udayana Kumara and Yasodhara Kaviyam"},
        **overall,
        "by_marker_model_wave6": by_marker,
        "by_grader_model": by_grader_model,
        "retags": {"poems": len(retags),
                   **{f"{f}_{s}": sum(r[f"{f}_status"] == s for r in retags.values())
                      for f in ("ullurai", "iraicchi") for s in ("confirmed", "not_confirmed", "grader_only")},
                   "ethics_items": sum(r["fieldset"] == "ethics" for r in part_b_other.values()),
                   "narrative_units": sum(r["fieldset"] == "narrative" for r in part_b_other.values())},
        "runs": runs,
        "limits": ("All graders are Claude without a Tamil lexicon; only the Kural and Naladiyar have commentary in "
                   "the corpus. No Tamil scholar has reviewed this."),
    }
    retag_list = sorted(retags.values(), key=lambda r: r["id"])
    if any(run.get("brief") in ("song", "tholkappiyam") for run in runs):
        summary["run"] = "Blind grading of marked books, all accepted grading runs merged"
        summary["method"] = summary["method"].replace("ethics- or epic-", "ethics-, epic- or song-")
        summary["models"] = {"graders": sorted(by_grader_model), "markers": sorted(set(chapter_models().values()))}
        summary["limits"] = "Model judgments from the Tamil. No Tamil scholar has reviewed this audit."
        summary["retags"]["song_units"] = sum(r["fieldset"] == "song" for r in part_b_other.values())
    if frame_sources:
        summary["retags"]["frame_units"] = len(frame_sources)
        summary["retags"]["frame_agreement"] = frame_audit(frame_sources, part_b_other)
        summary["method"] += (" For Tholkappiyam the audit reports independent frame-tag agreement "
                              "for each pair of readers and counts its literary controls under calibration.")
    if accepted:
        summary["publications"] = {
            run: {status: len(states[status]) for status in ("published", "contested", "rejected")}
            for run, states in sorted(outcomes.items())}
        summary["method"] += (
            " From Wave 31, accepted release manifests select the grading runs. Their proposal votes "
            "determine each new link's holds and disposition. Only published links enter the graph. "
            "Retired calibration votes remain in the history and are excluded from active control results.")
    GROUPS_DIR.mkdir(parents=True, exist_ok=True)

    def dump(path, obj):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    dump(GROUPS_DIR / "all_link_audit.json", {
        "summary": summary, "by_book": per_book, "by_group": per_group, "by_group_pair": per_pair,
        "links": links, "retags": retag_list, "part_b": sorted(part_b_other.values(), key=lambda r: r["id"])})
    for g in sorted({l["group_a"] for l in links}):
        ls = [l for l in links if l["group_a"] == g]
        books = sorted({l["book"] for l in ls})
        dump(GROUPS_DIR / g / "link_audit.json", {
            "summary": {"group": g, "books": books, **per_group[g],
                        "by_book": {b: per_book[b] for b in books},
                        "by_target_group": {p.split("|")[1]: s for p, s in per_pair.items() if p.split("|")[0] == g}},
            "links": ls,
            "retags": [r for r in retag_list if GROUP.get(r["id"].split(":")[0]) == g]})
    # The Sangam core graph keeps its own audit (scripts/build_sangam_graph.py reads it).
    sl = [l for l in links if l["book"] in SANGAM_BOOKS]
    dump(SANGAM_OUT, {"summary": {"books": list(SANGAM_BOOKS), **summarise(sl, cal_rows(sl)),
                                  "note": "a slice of kg/groups/all_link_audit.json"},
                      "links": sl, "retags": [r for r in retag_list if r["id"].split(":")[0] in SANGAM_BOOKS]})
    print(f"links={len(links)} {overall['by_grade']} sound={overall['sound_pct']}% "
          f"graded>1={overall['agreement']['links_graded_more_than_once']} calibration={overall['calibration']} "
          f"groups={len(per_group)} pairs={len(per_pair)} retags={len(retags)}")
    for m, s in by_marker.items():
        print(f"wave6 marker {m}: {s['links']} links, strictest sound {s['strictest_sound_pct']}%, g1 sound {s['g1_sound_pct']}%")


if __name__ == "__main__":
    main()
