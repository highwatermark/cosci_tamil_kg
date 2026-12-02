"""Build the public research index from reviewed repository records (standard library only)."""
import csv
import hashlib
import html
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DIST = HERE / "dist"
SC = Path("kg/science")
CON = SC / "consciousness"
EV = Path("evals/accuracy")
CR = Path("evals/classical_readers")
ART = Path("evidence")
REPORTS = {
    CON / "siddhar-unity.md": ("unity", "Unity, experience and fields", "Consciousness"),
    CON / "parallelisms.md": ("parallelisms", "From living bodies to the open universe", "Consciousness"),
    CON / "README.md": ("measurement", "How the texts describe knowing and measuring", "Historical measurement"),
    EV / "README.md": ("evaluation", "Evaluating the readings and links", "Reader evaluations"),
    EV / "readings/README.md": ("reading-audit", "Where Tamil-first readers agreed", "Reader evaluations"),
    EV / "links/README.md": ("link-audit", "Which verses have sound neighbours?", "Reader evaluations"),
    CR / "README.md": ("readers", "Two independent Tamil readers", "Reader evaluations"),
    CR / "views/README.md": ("traditions", "Comparing links within and across traditions", "Literary graphs"),
    Path("kg/themes/tholkappiyam_pilot/findings.md"): ("grammar", "Reading through Tolkāppiyam", "Literary graphs"),
    Path("kg/themes/siddhar_layers/findings.md"): ("layers", "How well do layered Siddhar readings hold up?", "Literary graphs"),
    SC / "README.md": ("blind-method", "How the blind science comparison was graded", "Blinded science study"),
    CR / "philology.md": ("philology", "Philological reader instructions", "Reader evaluations"),
    CR / "voice.md": ("voice", "Voice and genre reader instructions", "Reader evaluations"),
}
for path in sorted((ROOT / CON).glob("*.md")):
    rel = path.relative_to(ROOT)
    if rel not in REPORTS:
        REPORTS[rel] = (path.stem, path.read_text().splitlines()[0].lstrip("# "), "Research notes")

def rows(path):
    with (ROOT / path).open() as stream:
        return [json.loads(x) for x in stream if x.strip()]

def read_json(path):
    return json.loads((ROOT / path).read_text())

def esc(s):
    return html.escape(str(s), quote=True)

def link(label, href, external=False):
    suffix = ' target="_blank" rel="noopener noreferrer"' if external else ""
    return f'<a href="{esc(href)}"{suffix}>{label}</a>'

def file_url(path):
    return str(ART / "files" / path)

def save(rel, value):
    path = DIST / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else value.encode())

def public_records():
    edges = rows(CON / "comparisons.jsonl")
    sources = rows(CON / "sources.jsonl")
    questions = rows(CON / "inquiries.jsonl")
    historical = rows(SC / "strong_links.jsonl")
    ids = {x[k] for x in edges for k in ("s", "o") if not x[k].startswith("modern:")}
    ids.update(q["verse"] for q in questions)
    ids.update(x["verse"] for x in historical)
    anchors = defaultdict(list)
    for e in edges:
        for key, a in (("s","anchor"), ("o","target_anchor")):
            if a in e and e[a] not in anchors[e[key]]:
                anchors[e[key]].append(e[a])
    for q in questions:
        if q["anchor"] not in anchors[q["verse"]]:
            anchors[q["verse"]].append(q["anchor"])
    catalog = {r["id"].removeprefix("utf8__"):r["url"] for r in rows("data/catalog/documents.jsonl") if r["kind"]=="unicode_html"}
    if not catalog:
        catalog = {r["id"][6:]:r["url"] for r in rows("data/catalog/documents.jsonl") if r["id"].startswith("utf8__")}
    verses = {}
    for b in sorted({i.partition(":")[0] for i in ids}):
        whole = {r.get("id"):r for r in rows(f"kg/core/{b}.jsonl")}
        # Early Kural and Naladiyar records use integer verse keys and no ID.
        raw = rows(f"kg/core/{b}.jsonl") if b in {"kural","naladiyar"} else whole.values()
        items = list(raw)
        if (ROOT / f"kg/core/{b}_units.jsonl").exists():
            items += rows(f"kg/core/{b}_units.jsonl")
        for r in items:
            canonical = r.get("id") or f'{b}:{r["verse"]}'
            eligible = set([canonical])
            if b == "siddhar":
                eligible.add(f'siddhar:{r["seq"]}')
            for ident in ids & eligible:
                parent = whole.get(r.get("poem_id") or r.get("record_id")) or {}
                witness = (r.get("sources") or [{}])[0]
                source = witness.get("file") or r.get("tamil_source") or r.get("source") or parent.get("tamil_source")
                if b in {"kural","naladiyar"}:
                    source = {"kural":"pmuni0001","naladiyar":"pmuni0016"}[b]
                if b == "tiruvasagam":
                    source = "pmuni0003_01" if r["hymn"] <= 10 else "pmuni0003_02"
                if not source or source not in catalog:
                    raise ValueError(f"Missing catalogued Tamil witness for {ident}: {source}")
                for phrase in anchors[ident]:
                    if not any(phrase in line for line in r["tamil"]):
                        raise ValueError(f"Unverified Tamil citation for {ident}")
                # The public site quotes the exact anchors only. A whole primary edition is reachable at its URL.
                verses[ident] = dict(book=b, tamil=anchors[ident] or [r["tamil"][0][:65]], source=source,
                                     source_url=catalog[source], line=witness.get("line"), canonical=canonical)
    if set(verses) != ids:
        raise ValueError(f"Missing verse data {ids-set(verses)}")
    return edges, sources, questions, historical, verses, catalog

def public_files():
    files = {Path("scripts") / name for name in (
        "science_census.py", "science_combinations.py", "science_pairs.py", "science_threshold.py", "science_inquiry.py",
        "tholkappiyam_agreement.py", "siddhar_layers_check.py")}
    files |= {p.relative_to(ROOT) for p in (ROOT / "evals").rglob("*")
              if p.is_file() and p.suffix in {".py",".md",".json",".jsonl",".csv",".tsv",".gz"}}
    files |= {p.relative_to(ROOT) for p in (ROOT / CON).glob("*") if p.is_file()}
    files |= {p.relative_to(ROOT) for p in (ROOT / SC).glob("*.json*") if p.is_file()}
    files |= {p.relative_to(ROOT) for p in (ROOT / SC / "grading/graded").glob("*.json")}
    files |= {SC / "grading/key.json", Path("kg/themes/tholkappiyam_pilot/agreement.txt")}
    files |= set(REPORTS)
    for rel in sorted(files):
        data = (ROOT / rel).read_bytes()
        if rel.name in {"pilot.json","packet.json","discovery.json","grammar.jsonl"}:
            # Keep the public packet traceable while leaving complete verse texts in their editions.
            is_lines = rel.suffix == ".jsonl"
            recs = rows(rel) if is_lines else read_json(rel)
            orig = list(csv.DictReader((ROOT / EV / "comparison/prior_grades.csv").open())) if rel == EV / "comparison/packet.json" else []
            for i, rec in enumerate(recs):
                if orig:
                    rec["source_id"], rec["target_id"] = orig[i]["source"], orig[i]["target"]
                for field in ("a", "b", "tamil", "a_tamil", "b_tamil"):
                    if isinstance(rec.get(field),list):
                        del rec[field]
            value = ("\n".join(json.dumps(x,ensure_ascii=False) for x in recs) if is_lines
                     else json.dumps(recs,ensure_ascii=False,indent=2))+"\n"
            data = value.encode()
        save(ART / "files" / rel, data)
    return files

def inline(txt, path, files, catalog):
    retained = []
    def keep(value):
        retained.append(value)
        return f"\x00{len(retained)-1}\x00"
    def mdlink(match):
        label, target = match.groups()
        if target.startswith(("https://","http://")):
            return keep(link(esc(label), target, True))
        dest = (ROOT / path.parent / target).resolve().relative_to(ROOT.resolve())
        if dest in REPORTS:
            url = str(ART / "reports" / (REPORTS[dest][0]+".html"))
        elif dest in files:
            url = file_url(dest)
        elif dest.suffix == ".txt" and dest.stem in catalog:
            return keep(link(esc(label),catalog[dest.stem],True))
        elif dest in {Path("docs/ingest/thiruppugazh.md"), Path("docs/ingest/tirumanthiram.md")}:
            book = dest.stem
            return keep(link(esc(label),catalog["pmuni0180" if book=="thiruppugazh" else "pmuni0004"],True))
        else:
            raise ValueError(f"Public destination missing for {path}: {target}")
        return keep(link(esc(label),url))
    txt = re.sub(r"`([^`]+)`",lambda m:keep("<code>"+esc(m[1])+"</code>"),txt)
    txt = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",mdlink,txt)
    txt = re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",esc(txt))
    txt = re.sub(r"(?<!\*)\*([^*]+)\*",r"<em>\1</em>",txt)
    for i in reversed(range(len(retained))):
        txt = txt.replace(f"\x00{i}\x00",retained[i])
    return txt

def markdown(text, path, files, catalog):
    lines = text.splitlines()
    frags = []
    paragraph = []
    def render(value):
        return inline(value,path,files,catalog)
    def flush():
        if paragraph:
            frags.append("<p>"+render(" ".join(paragraph))+"</p>")
            paragraph.clear()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        i += 1
        if not s:
            flush()
        elif s.startswith("```"):
            flush()
            buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            frags.append("<pre><code>"+esc("\n".join(buf))+"</code></pre>")
        elif re.match(r"^#{1,6} ",s):
            flush()
            level = min(6,len(s)-len(s.lstrip("#"))+1)
            if level != 2:  # Page title is rendered by the interface.
                frags.append(f"<h{level}>"+render(s.lstrip("# ")) +f"</h{level}>")
        elif s.startswith("|"):
            flush()
            buf = []
            while True:
                cells = s.strip("|").split("|")
                if not all(re.fullmatch(r"[:\s-]+",c) for c in cells):
                    tag = "th" if not buf else "td"
                    buf.append("<tr>"+"".join(f"<{tag}>"+render(c.strip())+f"</{tag}>" for c in cells)+"</tr>")
                if i == len(lines) or not lines[i].strip().startswith("|"):
                    break
                s=lines[i].strip();i+=1
            frags.append('<div class="table-wrap" style="overflow-x:auto"><table><thead>'+buf[0]+"</thead><tbody>"+"".join(buf[1:])+"</tbody></table></div>")
        elif re.match(r"^(?:[-*]|\d+\.) ",s):
            flush()
            marker = re.match(r"^([-*]|\d+\.) (.*)",s)
            content = [marker[2]]
            while i < len(lines) and re.match(r"^\s+\S",lines[i]) and not re.match(r"^\s*(?:[-*]|\d+\.|\|) ",lines[i]):
                content.append(lines[i].strip());i+=1
            frags.append('<p class="report-item">'+esc(marker[1] if marker[1].endswith(".") else "•")+" "+render(" ".join(content))+"</p>")
        else:
            paragraph.append(s)
    flush()
    return "\n".join(frags)

def report_page(title, body):
    return ('<!doctype html><html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<base href="../../"><title>'+esc(title)+'</title><style>body{margin:2rem auto;padding:0 1.2rem;max-width:55rem;font:17px/1.65 system-ui;color:#1d2836}'
            'a{color:#155e70}h1,h2,h3{line-height:1.2}pre{overflow:auto;padding:1rem;background:#f0f4f2}table{border-collapse:collapse}th,td{padding:.55rem;border-bottom:1px solid #bbb;text-align:left;vertical-align:top}</style>'
            '<main><a href="index.html">Research atlas</a><h1>'+esc(title)+'</h1>'+body+'</main></html>')

def graded_report(grades, verses):
    findings = {r["id"]:r for r in rows(SC / "findings.jsonl")}
    summary = read_json(SC/"threshold_summary.json")
    output = [f'<p>Two AI graders evaluated {summary["candidates_graded"]} candidate comparisons alongside {summary["controls_graded"]} hidden random pairings. {len(grades)} candidates passed the control-calibrated threshold. Each item below retains the original direction judgment, mean grade and both reasons.</p>']
    for grade in grades:
        f = findings[grade["finding"]]; v = verses[grade["verse"]]
        output.extend([f'<details><summary>{esc(v["canonical"])} · {esc(f["id"].split(":")[-1].replace("-"," "))}</summary>',
                       f'<p><strong>{esc(grade["direction"].title())}</strong> · mean grade {grade["mean_grade"]}/3 · {esc(f["strength"])}</p>',
                       '<p lang="ta">'+esc(v["tamil"][0])+'</p><p>'+link(esc(v["source"])+" · Tamil edition",v["source_url"],True)+'</p>',
                       '<p><strong>Modern claim</strong> '+esc(f["claim"])+'</p>',
                       *['<p><strong>Reader '+str(i)+'</strong> '+esc(reason)+'</p>' for i,reason in enumerate(grade["reasons"],1)],
                       '<p>'+' · '.join(link("Study "+str(i),u,True) for i,u in enumerate(f["sources"],1) if u.startswith(("http://","https://")))+'</p></details>'])
    return "".join(output)

def main():
    edges, sources, questions, historic, verses, catalog = public_records()
    files = public_files()
    reports=[]
    for path,(ident,title,group) in REPORTS.items():
        text=(ROOT/path).read_text()
        if path == SC/"README.md":
            text=text.partition("## Status")[0]+"\n## Completed run\n\nTwo graders scored all 400 items. For decisions, open the blinded science results report.\n"
        body=markdown(text,path,files,catalog)
        if path.name=="findings.md":
            body="<p><strong>Reading this dated record.</strong> The final grading section updates the initial pilot observations below.</p>"+body
        reports.append(dict(id=ident,title=title,group=group,html=body))
    reports.insert(3,dict(id="blind-results",title="The blinded science comparisons",group="Blinded science study",html=graded_report(historic,verses)))
    reports.append(dict(id="reproduce",title="Reproduce a result from the public data",group="Methods and data",html=(
        '<p>The public archive contains the blinded science key, the 20 grader files, source register and original threshold script. '
        'Download and unzip it. Open a terminal in the extracted directory and run the following with Python 3.</p>'
        '<pre><code>python3 -I scripts/science_threshold.py</code></pre>'
        '<p>This recalculates the control percentiles and updates <code>kg/science/threshold_summary.json</code> and '
        '<code>kg/science/strong_links.jsonl</code>. Compare the number of passing candidate pairs, number of controls at grade two or above, '
        'and direction counts with the published results.</p>'
        '<p>For the Tamil corpus scan, use a checkout of the project containing its <code>kg/core</code> files. Run '
        '<code>python3 -I scripts/science_inquiry.py scan</code> and compare the output to the saved snapshot. New books can change this count. '
        'Full-text retrieval and fresh blinded model judgments require the corresponding corpus and model access. The public archive includes '
        'research scripts, candidate IDs, grades and rationale. Published Tamil citations point to Project Madurai editions.</p>'
        '<p>'+link("Download the reproducibility archive","evidence/reproduction.zip")+' · '
        +link("Open the historical scores","evidence/reports/blind-results.html")+'</p>')))
    for r in reports:
        save(ART/"reports"/(r["id"]+".html"),report_page(r["title"],r["html"]))
    downloads=[dict(label="Research data and reproduction scripts (ZIP)",href=str(ART/"reproduction.zip")),
               dict(label="Search phrases (JSON)",href=file_url(CON/"search_lenses.json")),
               dict(label="Corpus snapshot (JSON)",href=file_url(CON/"search_snapshot.json")),
               dict(label="All comparisons (JSONL)",href=file_url(CON/"comparisons.jsonl"))]
    metadata=dict(census=read_json(CON/"census.json"), combinations=read_json(CON/"combinations.json"),
                  readings=rows(CON/"book-readings.jsonl"), comparisons=edges, sources=sources, verses=verses, inquiries=questions,
                  snapshot=read_json(CON/"search_snapshot.json"),reports=reports,downloads=downloads,
                  blindSummary=read_json(SC/"threshold_summary.json"))
    save("data.js","window.ATLAS = "+json.dumps(metadata,ensure_ascii=False,separators=(",",":"))+";\n")
    manifest = ["# Research reproduction files","","To reproduce the blinded science scoring from this archive, run python3 -I scripts/science_threshold.py from its extracted root.", "", "Run the other corpus-dependent commands in the reports from a checkout of the Tamil Literary Knowledge Graph with the corresponding source data.",
                "The ZIP includes original research, study scripts, query terms, modest Tamil citations, decisions and the published outputs. Complete Tamil editions and modern translations are excluded.",
                "Packets with full Tamil lines are represented here by their stable references and metadata; regenerate the full packets with the original scripts and corpus.",
                "The four-book evaluations use cbd67a5 and the five-book view uses 72fdf53. The corpus search snapshot is recorded separately.",
                "", "## File hashes",""]
    for rel in sorted(files):
        digest=hashlib.sha256((DIST/file_url(rel)).read_bytes()).hexdigest()
        manifest.append(f"{digest}  {rel}")
    with zipfile.ZipFile(DIST/ART/"reproduction.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
        # A pinned timestamp makes repeated builds of the same study byte-identical.
        for name,value in [("REPRODUCE.md","\n".join(manifest).encode())]+[(str(rel),(DIST/file_url(rel)).read_bytes()) for rel in sorted(files)]:
            z.writestr(zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0)),value,compress_type=zipfile.ZIP_DEFLATED)
    print(f"{len(edges)} comparisons, {len(verses)} cited units, {len(reports)} reports, {len(historic)} blinded comparisons")
if __name__=="__main__":
    main()
