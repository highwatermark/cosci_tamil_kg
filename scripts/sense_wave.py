#!/usr/bin/env python3
"""A sense wave: check concept tags that can follow a Tamil word into a second sense, and correct them.

  python3 -I scripts/sense_wave.py packets RUN [--per N] [--seed S] [--pilot K]
  python3 -I scripts/sense_wave.py run RUN ROLE [PACKET ...] [--jobs J]
  python3 -I scripts/sense_wave.py score RUN
  python3 -I scripts/sense_wave.py apply RUN

RUN is a folder under kg/themes/sangam_grading/ (for example sense1). SENSES below lists each concept,
its own sense (option A), its other senses and where each other sense goes: an existing concept, a new
concept (NEW_CONCEPTS) or none (the tag is removed). The last option is always "none of these".

packets  collects every published verse (viz/) that carries one of the concepts, one item per verse with one
         question per concept, shuffles them into packet_N.md and writes sense-key.json (the item map and the
         hidden controls; never part of a packet). The controls go into the first --pilot packets.
run      reads the packets for ROLE: m (the marker, Astra, by `codex exec`), g1 (Claude Opus 5.5) or g2
         (Gemini 4 Neon), each in a fresh two-file folder under /tmp/astra/RUN/ (outside the repository).
         Graders run through scripts/run_blind_grader.py; answers are copied to RUN/graded/.
score    checks every answer file against the packets, scores the controls per reader, agreement per
         concept (exact, Cohen's kappa on A versus not A) and the gate; writes scores.json and gate.json.
apply    applies a change only where the marker, g1 and g2 give the same answer (the Tholkappiyam frame rule:
         all three agree, no tie-breaking). Writes the marks (kg/themes/<book>/), the kept graphs'
         EXPRESSES edges (kg/<book>/edges.jsonl), the new concepts (concepts.json, concept_categories.json
         and the kept graphs' nodes), publication.json, and logs every other pair to
         kg/themes/sangam_grading/contested/sense-queue.json.

The gate (as for frame tags): each grader matches the key on all controls but one.
"""
import argparse
import concurrent.futures as cf
import glob
import json
import random
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
GRADING = ROOT / "kg" / "themes" / "sangam_grading"
BRIEF = ROOT / "docs" / "sense-grader-brief.md"
KEPT = {"kural": "k", "naladiyar": "n", "tirumanthiram": "t", "thiruppugazh": "p", "siddhar": "s"}
NONE = "none of these"

# concept: [(letter, sense, target)], A first; target None for A, a concept id, or "" (remove the tag)
SENSES = {
    "iravu": [("A", "asking; begging from others", None),
              ("B", "night: the dark hours as part of what the verse is about (a night scene, the night of "
                    "waiting, watching or fear)", "kangul"),
              ("C", NONE, "")],
    "kaalam": [("A", "right timing; the season for acting (knowing, choosing or waiting for the right time)", None),
               ("B", "time in general: days and hours, an age, the passing of time or of a life, a season "
                     "simply as a stretch of time", "pozhudu"),
               ("C", NONE, "")],
    "arul": [("A", "compassion toward living beings: kindness, mercy or pity shown by a person, a king or a "
                   "teacher", None),
             ("B", "the Lord's grace: grace given by a god", "thiruvarul"),
             ("C", NONE, "")],
    "padai": [("A", "an army; a fighting force, troops", None),
              ("B", "weapons: a spear, sword, bow, discus or other arm", "padaikkalam"),
              ("C", NONE + " (for example படைத்தல், making or creating)", "")],
    "uyir": [("A", "life; the life-breath, being alive, a life at stake", None),
             ("B", "the soul: the self that is born, bound and freed, or living beings as souls", "aanma"),
             ("C", NONE, "")],
    "kalavu": [("A", "theft: taking another's goods by stealth or deceit", None),
               ("B", "secret love: the lovers' hidden union before marriage", "kalaviyal"),
               ("C", NONE + " (for example the kalā fruit)", "")],
    "kudi": [("A", "lineage; family line, high birth, a good house", None),
             ("B", "the people of a realm: a king's subjects, citizens", "kudimakkal"),
             ("C", NONE + " (for example a dwelling, a settlement, drinking)", "")],
    "makkal": [("A", "children; offspring and the good of having them", None),
               ("B", "the people of a realm: a king's subjects", "kudimakkal"),
               ("C", "people in general; humankind, mortals", ""),
               ("D", NONE, "")],
}

NEW_CONCEPTS = [
    {"id": "kangul", "tamil": "கங்குல்", "gloss": "night: the dark hours of watching, fear and longing",
     "placement": {"primary": "iyarkai.seasons", "secondary": ["inbam.separation"], "keywords": ["night", "iravu", "yaamam"]}},
    {"id": "pozhudu", "tamil": "பொழுது", "gloss": "time in general: days and hours, ages, and the passing of a life",
     "placement": {"primary": "kaalam.impermanence", "secondary": ["kaalam.cosmic"], "keywords": ["time", "days", "ages"]}},
    {"id": "padaikkalam", "tamil": "படைக்கலம்", "gloss": "weapons: the spear, sword, bow and discus a warrior or god bears",
     "placement": {"primary": "porul.war", "secondary": [], "keywords": ["weapon", "arms", "spear", "sword"]}},
    {"id": "aanma", "tamil": "ஆன்மா", "gloss": "the soul: the self that is born, bound and freed; living beings as souls",
     "placement": {"primary": "veedu.births", "secondary": ["veedu.bonds"], "keywords": ["soul", "jiva", "atman", "uyir"]}},
    {"id": "kudimakkal", "tamil": "குடிமக்கள்", "gloss": "the people of a realm: a king's subjects and citizens",
     "placement": {"primary": "porul.realm", "secondary": ["porul.kingship"], "keywords": ["subjects", "citizens", "people"]}},
]

# Hidden controls, keyed from unambiguous Tamil: a Kural chapter named for the glossed sense (A), or the other
# sense's own word in the verse (B, C).
CONTROLS = {
    ("k:1051", "iravu"): ["A"], ("k:481", "kaalam"): ["A"], ("k:241", "arul"): ["A"], ("k:761", "padai"): ["A"],
    ("cc:1036", "uyir"): ["A"], ("k:281", "kalavu"): ["A"], ("k:951", "kudi"): ["A"], ("k:64", "makkal"): ["A"],
    ("a:92", "iravu"): ["B"], ("so:372", "kaalam"): ["B"], ("ar:4726", "arul"): ["B"], ("iv:38", "padai"): ["B"],
    ("nk:715", "uyir"): ["B"], ("a:400", "kalavu"): ["B"], ("el:10", "kudi"): ["B"], ("so:1981", "makkal"): ["C"],
}
LIMITS = {"m": 3, "g1": 3, "g2": 3}


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def published():
    import build_payanam as bp
    kg, files = bp.load_core()
    verses = {}
    for name in files:
        verses.update(bp.load_part(name)["verses"])
    return kg, verses


def options(c):
    return [(l, s) for l, s, _ in SENSES[c]]


def cmd_packets(a):
    run = GRADING / a.run
    if run.exists():
        raise SystemExit(f"{run} exists; choose a new run name")
    kg, verses = published()
    names = {b: m["name"] for b, m in kg["books"].items()}
    items = []
    for vid, v in verses.items():
        cs = [c for c in (v.get("c") or []) if c in SENSES]
        if cs:
            items.append({"id": vid, "book": v["book"], "concepts": cs})
    keys = {(it["id"], c) for it in items for c in it["concepts"]}
    missing = [k for k in CONTROLS if k not in keys]
    if missing:
        raise SystemExit(f"controls not among the tagged pairs: {missing}")
    rng = random.Random(a.seed)
    ctrl_ids = {vid for vid, _ in CONTROLS}
    ctrl = [it for it in items if it["id"] in ctrl_ids]
    rest = [it for it in items if it["id"] not in ctrl_ids]
    rng.shuffle(rest)
    n_packets = -(-len(items) // a.per)
    packets = [[] for _ in range(n_packets)]
    for i, it in enumerate(ctrl):
        packets[i % a.pilot].append(it)
    i = 0
    for it in rest:
        while len(packets[i % n_packets]) >= a.per + 1:
            i += 1
        packets[i % n_packets].append(it)
        i += 1
    run.mkdir(parents=True)
    (run / "briefs").mkdir()
    shutil.copy(BRIEF, run / "briefs" / BRIEF.name)
    key = {"brief": BRIEF.name, "seed": a.seed, "per": a.per, "pilot": list(range(1, a.pilot + 1)),
           "senses": {c: [{"letter": l, "sense": s, "target": t} for l, s, t in SENSES[c]] for c in SENSES},
           "controls": [{"id": vid, "concept": c, "answer": ans} for (vid, c), ans in CONTROLS.items()],
           "packets": {}}
    for pi, pk in enumerate(packets, 1):
        rng.shuffle(pk)
        lines = [f"# Packet {pi}", "",
                 f"{len(pk)} verses, {sum(len(it['concepts']) for it in pk)} questions. "
                 "Answer every QUESTION as the brief describes.", ""]
        qs = []
        for ii, it in enumerate(pk, 1):
            v = verses[it["id"]]
            tamil = v.get("t") or []
            tamil = "\n".join(tamil) if isinstance(tamil, list) else str(tamil)
            lines += [f"## Verse {ii} · `{it['id']}` · {names.get(it['book'], it['book'])}", "", "```",
                      tamil.strip(), "```", "", f"Reading (a claim to check): {v.get('r') or '(none)'}", ""]
            for qi, c in enumerate(it["concepts"]):
                q = f"{ii}{'abc'[qi]}"
                meta = kg["concepts"][c]
                lines += [f"**QUESTION {q}** · `{c}` ({meta['tamil']}), tagged as: {meta['gloss']}", ""]
                lines += [f"- {l}. {s}" for l, s in options(c)] + [""]
                qs.append({"q": q, "id": it["id"], "concept": c})
        (run / f"packet_{pi}.md").write_text("\n".join(lines), encoding="utf-8")
        key["packets"][str(pi)] = qs
    dump(run / "sense-key.json", key)
    print(f"{a.run}: {len(items)} verses, {len(keys)} questions, {n_packets} packets, "
          f"{len(CONTROLS)} controls in packets 1-{a.pilot}")


MARKER = (
    "You are marking concept tags for a knowledge graph of Tamil literature. The brief comes first, then one "
    "packet. Read the brief, then every verse of the packet, and answer every QUESTION from the Tamil. Use only "
    "these two documents: no files, no shell, no web, no remembered modern translation or commentary. The "
    "readings are another reader's English and a claim to check. Return only the JSON object the brief asks for.")


def run_one(run, role, pi):
    src = run / f"packet_{pi}.md"
    out = run / "graded" / f"packet_{pi}.{role}.json"
    if out.exists():
        return f"packet_{pi} {role} already graded"
    base = Path("/tmp/astra") / run.name / role / f"packet_{pi}"
    n = 1
    while (base / f"try{n}").exists():
        n += 1
    folder, logs = base / f"try{n}" / "work", base / f"try{n}" / "logs"
    folder.mkdir(parents=True)
    logs.mkdir()
    shutil.copy(src, folder / src.name)
    shutil.copy(run / "briefs" / BRIEF.name, folder / BRIEF.name)
    if role in ("g1", "g2"):
        p = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "run_blind_grader.py"), role,
                            str(folder), str(logs)], capture_output=True, text=True)
        if p.returncode:
            return f"packet_{pi} {role} FAILED: {(p.stderr or p.stdout).strip()[-300:]}"
        got = folder / f"packet_{pi}.{role}.json"
        shutil.copy(logs / "receipt.json", run / "graded" / f"packet_{pi}.{role}.receipt.json")
    else:
        docs = (f"{MARKER}\n\n--- {BRIEF.name} ---\n{(folder / BRIEF.name).read_text()}\n"
                f"--- {src.name} ---\n{(folder / src.name).read_text()}")
        last = logs / "last.txt"
        with (logs / "stdout.log").open("w") as so, (logs / "stderr.log").open("w") as se:
            p = subprocess.run(["codex", "exec", "-m", "gpt-6.2-astra", "-c", 'model_reasoning_effort="high"',
                                "-s", "read-only", "--skip-git-repo-check", "--ephemeral", "-C", str(folder),
                                "-o", str(last), "-"], input=docs, text=True, stdout=so, stderr=se)
        if p.returncode or not last.exists():
            return f"packet_{pi} m FAILED: exit {p.returncode}"
        import run_blind_grader as rbg
        try:
            answer = rbg.decode_answer(last.read_text())
        except ValueError as exc:
            return f"packet_{pi} m FAILED: {exc}"
        got = folder / f"packet_{pi}.m.json"
        dump(got, answer)
        dump(run / "graded" / f"packet_{pi}.m.receipt.json",
             {"role": "m", "requested_model": "gpt-6.2-astra", "effort": "high", "client": "codex exec"})
    shutil.copy(got, out)
    problems = check(run, pi, role)
    if problems:
        out.rename(out.with_suffix(".invalid"))
        return f"packet_{pi} {role} INVALID: {problems[:3]}"
    return f"packet_{pi} {role} ok"


def cmd_run(a):
    run = GRADING / a.run
    (run / "graded").mkdir(exist_ok=True)
    key = json.loads((run / "sense-key.json").read_text())
    pis = a.packets or sorted(key["packets"], key=int)
    with cf.ThreadPoolExecutor(a.jobs or LIMITS[a.role]) as ex:
        for msg in ex.map(lambda pi: run_one(run, a.role, pi), pis):
            print(msg, flush=True)


def answers(run, pi, role):
    p = run / "graded" / f"packet_{pi}.{role}.json"
    if not p.exists():
        return None
    return json.loads(p.read_text()).get("senses")


def check(run, pi, role):
    key = json.loads((run / "sense-key.json").read_text())
    want = key["packets"][str(pi)]
    got = answers(run, pi, role) or []
    problems = []
    if len(got) != len(want):
        problems.append(f"{len(got)} answers for {len(want)} questions")
    for w, g in zip(want, got):
        if (g.get("q"), g.get("id"), g.get("concept")) != (w["q"], w["id"], w["concept"]):
            problems.append(f"order or ids differ at {w['q']}: {g.get('q')} {g.get('id')} {g.get('concept')}")
            continue
        letters = [l for l, _ in options(w["concept"])]
        ans = g.get("answer")
        if not isinstance(ans, list) or not 1 <= len(ans) <= 2 or any(x not in letters for x in ans):
            problems.append(f"bad answer at {w['q']}: {ans}")
    return problems


def table(run, roles=("m", "g1", "g2")):
    key = json.loads((run / "sense-key.json").read_text())
    rows = {}
    for pi, qs in key["packets"].items():
        got = {r: answers(run, pi, r) for r in roles}
        for i, q in enumerate(qs):
            row = rows.setdefault((q["id"], q["concept"]), {"packet": int(pi), "q": q["q"]})
            for r in roles:
                if got[r] is not None and i < len(got[r]):
                    row[r] = sorted(set(got[r][i]["answer"]))
                    row[r + "_reason"] = got[r][i].get("reason", "")
    return key, rows


def kappa(xs, ys):
    n = len(xs)
    if not n:
        return None
    po = sum(x == y for x, y in zip(xs, ys)) / n
    cx, cy = Counter(xs), Counter(ys)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n / n
    return None if pe == 1 else round((po - pe) / (1 - pe), 3)


def cmd_score(a):
    run = GRADING / a.run
    key, rows = table(run)
    problems = {}
    for pi in key["packets"]:
        for r in ("m", "g1", "g2"):
            if answers(run, pi, r) is not None:
                pr = check(run, pi, r)
                if pr:
                    problems[f"packet_{pi}.{r}"] = pr
    done = {r: sorted((int(pi) for pi in key["packets"] if answers(run, pi, r) is not None)) for r in ("m", "g1", "g2")}
    ctrl = {}
    for c in key["controls"]:
        row = rows[(c["id"], c["concept"])]
        for r in ("m", "g1", "g2"):
            if r in row:
                ctrl.setdefault(r, {"match": 0, "of": 0, "misses": []})
                ctrl[r]["of"] += 1
                if row[r] == sorted(c["answer"]):
                    ctrl[r]["match"] += 1
                else:
                    ctrl[r]["misses"].append({"id": c["id"], "concept": c["concept"], "key": c["answer"],
                                              "answer": row[r], "reason": row[r + "_reason"]})
    per = {}
    for (vid, c), row in rows.items():
        if not all(r in row for r in ("m", "g1", "g2")):
            continue
        s = per.setdefault(c, {"questions": 0, "all_three": 0, "changes": 0, "dist": {r: Counter() for r in ("m", "g1", "g2")},
                               "pairs": {"m-g1": [[], []], "m-g2": [[], []], "g1-g2": [[], []]}})
        s["questions"] += 1
        for r in ("m", "g1", "g2"):
            s["dist"][r]["+".join(row[r])] += 1
        if row["m"] == row["g1"] == row["g2"]:
            s["all_three"] += 1
            s["changes"] += row["m"] != ["A"]
        for pair in s["pairs"]:
            x, y = pair.split("-")
            s["pairs"][pair][0].append("+".join(row[x]))
            s["pairs"][pair][1].append("+".join(row[y]))
    summary = {}
    for c, s in sorted(per.items()):
        summary[c] = {"questions": s["questions"], "all_three_agree": s["all_three"], "agreed_changes": s["changes"],
                      "answers": {r: dict(d) for r, d in s["dist"].items()},
                      "exact": {p: round(sum(x == y for x, y in zip(*v)) / len(v[0]), 3) for p, v in s["pairs"].items()},
                      "kappa_A": {p: kappa([x == "A" for x in v[0]], [y == "A" for y in v[1]]) for p, v in s["pairs"].items()}}
    gate = {r: ctrl.get(r, {}) for r in ("g1", "g2")}
    passed = all(g.get("of") and g["match"] >= g["of"] - 1 for g in gate.values())
    out = {"done": done, "problems": problems, "controls": ctrl, "concepts": summary,
           "gate": {"rule": "each grader matches the key on all controls but one", "passed": passed}}
    dump(run / "scores.json", out)
    dump(run / "gate.json", out["gate"] | {"controls": {r: {k: v for k, v in g.items()} for r, g in ctrl.items()}})
    print(json.dumps({"done": {r: len(v) for r, v in done.items()}, "problems": len(problems),
                      "controls": {r: f"{g['match']}/{g['of']}" for r, g in ctrl.items()}, "gate": passed}, indent=1))
    for c, s in summary.items():
        print(c, s["questions"], "agree", s["all_three_agree"], "changes", s["agreed_changes"], "kappaA", s["kappa_A"])


def theme_files(book):
    where = {}
    for f in sorted(glob.glob(str(ROOT / "kg" / "themes" / book / "ch*.json"))):
        for k in json.loads(Path(f).read_text(encoding="utf-8")).get("verses") or {}:
            where[k] = Path(f)
    return where


def cmd_apply(a):
    run = GRADING / a.run
    key, rows = table(run)
    kg, verses = published()
    prefix_book = {m["prefix"]: b for b, m in kg["books"].items()}
    target = {c: {l: t for l, _, t in SENSES[c]} for c in SENSES}
    incomplete = [k for k, r in rows.items() if not all(x in r for x in ("m", "g1", "g2"))]
    if incomplete:
        raise SystemExit(f"{len(incomplete)} questions lack an answer from all three readers")
    plan, queue, held = defaultdict(list), [], []
    for (vid, c), row in sorted(rows.items()):
        if row["m"] == row["g1"] == row["g2"]:
            if row["m"] != ["A"]:
                plan[vid].append((c, row["m"]))
        elif {"m", "g1", "g2"} and any(row[r] != ["A"] for r in ("m", "g1", "g2")):
            queue.append({"wave": a.run, "id": vid, "concept": c, "packet": row["packet"], "q": row["q"],
                          **{r: row[r] for r in ("m", "g1", "g2")},
                          **{r + "_reason": row[r + "_reason"] for r in ("m", "g1", "g2")}})
    # new concepts first
    concepts = json.loads((ROOT / "kg/themes/concepts.json").read_text(encoding="utf-8"))
    have = {c["id"] for c in concepts}
    used = {t for vid, chs in plan.items() for c, ans in chs for l in ans if (t := target[c][l])}
    added = []
    for nc in NEW_CONCEPTS:
        if nc["id"] in used and nc["id"] not in have:
            concepts.append({k: nc[k] for k in ("id", "tamil", "gloss")})
            added.append(nc["id"])
    dump(ROOT / "kg/themes/concepts.json", concepts)
    tax = json.loads((ROOT / "kg/themes/concept_categories.json").read_text(encoding="utf-8"))
    for nc in NEW_CONCEPTS:
        if nc["id"] in added:
            tax["placement"][nc["id"]] = nc["placement"]
            for cat in tax["categories"]:
                for sub in cat["subthemes"]:
                    if sub["id"] == nc["placement"]["primary"]:
                        sub["concepts"].append(nc["id"])
    dump(ROOT / "kg/themes/concept_categories.json", tax)
    # verse by verse
    changed, log = defaultdict(dict), []
    files_cache, edges_cache = {}, {}
    for vid, chs in sorted(plan.items()):
        prefix, rest = vid.split(":", 1)
        book = prefix_book[prefix]
        if book not in files_cache:
            files_cache[book] = theme_files(book)
        where = files_cache[book]
        k = rest if rest in where else f"{book}:{rest}"
        f = where[k]
        doc = changed[f] or json.loads(f.read_text(encoding="utf-8"))
        changed[f] = doc
        cs = list(doc["verses"][k]["concepts"])
        before = list(cs)
        for c, ans in chs:
            if c not in cs:
                held.append({"id": vid, "concept": c, "answer": ans, "why": "tag not in the marks"})
                continue
            targets = [target[c][l] for l in ans if target[c][l]]
            if "A" in ans:
                for t in targets:
                    if t not in cs:
                        if len(cs) >= 4:
                            held.append({"id": vid, "concept": c, "answer": ans, "why": f"{t} would make five concepts"})
                        else:
                            cs.append(t)
                continue
            i = cs.index(c)
            new = [t for t in targets if t not in cs]
            if not new and len(cs) == 1:
                held.append({"id": vid, "concept": c, "answer": ans, "why": "removing it would leave no concept"})
                continue
            cs[i:i + 1] = new[:1]
            for t in new[1:]:
                if len(cs) < 4:
                    cs.append(t)
        doc["verses"][k]["concepts"] = cs
        if cs != before:
            log.append({"id": vid, "book": book, "before": before, "after": cs})
            if book in KEPT:
                edges_cache.setdefault(book, {})[f"{book}:{rest}"] = cs
    for f, doc in changed.items():
        f.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for book, new_cs in edges_cache.items():
        kept_edges(book, new_cs, added)
    pub = {"wave": a.run, "rule": "a tag changes only where the marker, g1 and g2 give the same answer",
           "new_concepts": added, "verses_changed": len(log), "held": held, "changes": log}
    dump(run / "publication.json", pub)
    qpath = GRADING / "contested" / "sense-queue.json"
    old = json.loads(qpath.read_text(encoding="utf-8")) if qpath.exists() else []
    old = [x for x in old if x["wave"] != a.run] + queue
    dump(qpath, old)
    moves = Counter()
    for x in log:
        for c in set(x["before"]) - set(x["after"]):
            moves["-" + c] += 1
        for c in set(x["after"]) - set(x["before"]):
            moves["+" + c] += 1
    print(f"{len(log)} verses changed; {len(held)} held; {len(queue)} contested; new concepts {added}")
    print(dict(sorted(moves.items())))


def kept_edges(book, new_cs, added):
    """Rewrite a kept graph's EXPRESSES edges for the changed verses, ranks in concept order."""
    folder = ROOT / "kg" / book
    lines = (folder / "edges.jsonl").read_text(encoding="utf-8").splitlines()
    out, done = [], set()
    for line in lines:
        e = json.loads(line)
        if e["p"] == "EXPRESSES" and e["s"] in new_cs:
            if e["s"] in done:
                continue
            done.add(e["s"])
            for rank, c in enumerate(new_cs[e["s"]], 1):
                out.append(json.dumps({"s": e["s"], "p": "EXPRESSES", "o": f"concept:{c}", "rank": rank,
                                       "basis": e.get("basis", "interpretation"), "status": e.get("status", "proposed")},
                                      ensure_ascii=False))
            continue
        out.append(line)
    missing = set(new_cs) - done
    if missing:
        raise SystemExit(f"{book}: no EXPRESSES edges for {sorted(missing)[:5]}")
    (folder / "edges.jsonl").write_text("\n".join(out) + "\n", encoding="utf-8")
    nodes_p = folder / "nodes.jsonl"
    nodes = nodes_p.read_text(encoding="utf-8").splitlines()
    have = {json.loads(n)["id"] for n in nodes}
    need = {c for cs in new_cs.values() for c in cs}
    extra = []
    for nc in NEW_CONCEPTS:
        if nc["id"] in need and f"concept:{nc['id']}" not in have:
            extra.append(json.dumps({"id": f"concept:{nc['id']}", "type": "Concept", "status": "proposed",
                                     "tamil": nc["tamil"], "gloss": nc["gloss"]}, ensure_ascii=False))
    concept_ids = {c["id"] for c in json.loads((ROOT / "kg/themes/concepts.json").read_text(encoding="utf-8"))}
    for c in need - {nc["id"] for nc in NEW_CONCEPTS}:
        if f"concept:{c}" not in have:
            meta = next(x for x in json.loads((ROOT / "kg/themes/concepts.json").read_text(encoding="utf-8")) if x["id"] == c)
            extra.append(json.dumps({"id": f"concept:{c}", "type": "Concept", "status": "proposed",
                                     "tamil": meta["tamil"], "gloss": meta["gloss"]}, ensure_ascii=False))
    # Only a graph that keeps its own Concept nodes (Kural) needs them; the others read concepts.json.
    if extra and any(json.loads(n)["type"] == "Concept" for n in nodes):
        last = max(i for i, n in enumerate(nodes) if json.loads(n)["type"] == "Concept")
        nodes[last + 1:last + 1] = extra
        nodes_p.write_text("\n".join(nodes) + "\n", encoding="utf-8")
    assert concept_ids >= need, sorted(need - concept_ids)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("packets"); p.add_argument("run"); p.add_argument("--per", type=int, default=60)
    p.add_argument("--seed", type=int, default=20261204); p.add_argument("--pilot", type=int, default=2)
    p = sub.add_parser("run"); p.add_argument("run"); p.add_argument("role", choices=["m", "g1", "g2"])
    p.add_argument("packets", nargs="*"); p.add_argument("--jobs", type=int)
    p = sub.add_parser("score"); p.add_argument("run")
    p = sub.add_parser("apply"); p.add_argument("run")
    a = ap.parse_args()
    {"packets": cmd_packets, "run": cmd_run, "score": cmd_score, "apply": cmd_apply}[a.cmd](a)


if __name__ == "__main__":
    main()
