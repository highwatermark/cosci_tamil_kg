#!/usr/bin/env python3
"""Ingest Bharathi's Tamil poetry from seven Project Madurai Unicode editions.

Run python3 -I scripts/parse_bharathi.py. Only data/text/ is read. The lyric
collections use the printed poem numbers. Paadalgal 3 (pmuni0049) is the
volume title of Kannan and Kuyil, not a third collection. pmuni0021 begins the
miscellany with the invocation and 110 sayings of Puthiya Aathichudi but omits
its title and number. Deiva 1 repeats all 40 verses of Vinayagar Nanmanimalai
(pmuni0245), which are counted and identified only under vinayagar.

Kuyil has nine numbered sections. Panchali's two parts are complementary:
pmuni0091 gives episodes 1–38, and pmuni0888 repeats its contents list before
the text of 39–73. The latter restarts stanza numbering at 1. Whole sections
(Kuyil) and parts (Panchali) go to bharathi.jsonl; only their 15–30-line units
in bharathi_units.jsonl are for marking. Unit coordinates count Tamil verse
lines within their parent; source_lines maps each one to the original file.
Cantos, episodes, stanza numbers and running line counts retain their anchors.
No English witness, commentary, prose preface or editorial gloss is ingested.
See docs/ingest/bharathi.md for the witness choices and numbering audit.
"""
import argparse
import json
import re
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = ROOT / "data" / "text"
TITLES = {
    "desiya": "தேசிய கீதங்கள்", "deiva": "தெய்வப் பாடல்கள்",
    "gnana": "ஞானப் பாடல்கள்", "palvagai": "பல்வகைப் பாடல்கள்",
    "suya_sarithai": "சுயசரிதை", "kannan": "கண்ணன் பாட்டு",
    "kuyil": "குயில் பாட்டு", "panchali": "பாஞ்சாலி சபதம்",
    "vinayagar": "விநாயகர் நான்மணிமாலை",
}
HEADING = re.compile(r"^(?:#+\s*)?(\d+)(?:\.\s*| +)([^\d\s].*)$")
TAIL = re.compile(r"\s*(?<!\d)(\d+)\s*\.?$")
TAMIL = re.compile("[஀-௿]")
RUBRIC = {"பல்லவி", "அனுபல்லவி", "சரணம்", "சரணங்கள்", "சரணஙகள்", "கண்ணிகள்",
          "கிளிக்கண்ணிகள்", "வேறு", "வெண்பா", "அகவல்", "விருத்தம்",
          "கலித்துறை", "நொண்டிச் சிந்து", "காப்பு"}
# Raw source line numbers of subtitles, tuning and instrumental instructions,
# interior rubrics, commentary and closing matter that lack a heading marker.
# No text from these lines is copied into Tamil. Named section headings in the
# narrative have their own anchors below.
PARATEXT = {
    "pmuni0012_01": {404, 540, 542, 549, 556, 567, 578, 613, 620, 627, 638, 645,
        660, 667, 674, 681, 688, 695, 702, 709, 716, 723, 734, 736, 868, 906,
        1000, 1001, 1041, 1138, 1139, 1412, 1425, 1439, 1443, 1444, 1658,
        1698, 1929, 1944, 1945, 1947, 1948, 1999, 2000, 2002, 2003, 2031,
        2032, 2067, 2174, 2256, 3039, 3098},
    "pmuni0012_02": {1625, 1692, 1964, 2163, 2736, 2895, 2897, 2899, 2906,
        2913, 2920, 2930, 2970, 3001, 3124, 3139, 3164, 3429},
    "pmuni0021": {26, 406, 558, 782, 783, 785, 790, 803, 1492, 1572, 1573,
        1574, 1576, 1614, 1760, 1843, 1926, 1964, 2002, 2036, 2065, 2094,
        2105, 2124, 2135, 2173, 2184, 2213, 2251, 2289, 2381, 2410, 2430,
        2459, 2470, 2499, 2546, 2575, 2576},
    "pmuni0049": {30, 31, 126, 221, 222, 470, 655, 656, 769, 770, *range(772,778),
        832, 833, 895, 896, 964, 965, 966, 1004, 1017, 1019, 1020, 1099, 1101,
        1102, 1147, 1184, 1185, 1216, 1218, 1219, 1250, 1252, 1253, 1293,
        1295, 1296, 1318, 1320, 1321, 1370, 1372, 1373, 1413, 1458, 1459,
        *range(1599,1606), 1855, 2036},
    "pmuni0091": {1521}, "pmuni0888": {364, 571, 822}, "pmuni0245": set(),
}
# In this file, stanza openings are also printed as N. Tamil. These positions
# are the poem headings, checked against their numbers when the text is read.
GNANA_HEADS = (25,48,69,90,118,139,160,184,229,252,306,381,404,444,467,538,556,
               571,583,603,615,627,669,707,735)
PALVAGAI_HEADS = (788,939,1022,1185,1278,1326,1376,1407,1437,1490,1531)
# Read from the Tamil. For example, section 3 cuts between the bird's
# apology, her account of sound, and the listener's reply. In section 9 keep
# her promise to Madan, the prince's vow, his death and the sage's departure
# intact. Some sentences cross the edition's punctuation and five-line ticks.
KUYIL_ENDS = {
    1: (16, 36), 2: (30,), 3: (22, 50, 75), 4: (27,),
    5: (28, 57, 83), 6: (22, 46), 7: (28, 58, 73, 103, 125),
    8: (20, 45, 66), 9: (30, 59, 80, 107, 129, 152, 169, 192, 217, 246, 262),
}


def source(name):
    lines = (TEXT / (name + ".txt")).read_text(encoding="utf-8").splitlines()
    start, end = lines.index("=== BODY ==="), lines.index("=== FOOTER ===")
    if not any("Project Madurai" in line for line in lines[:start]):
        raise ValueError(f"{name}: missing licence header")
    return {i + 1: lines[i].strip() for i in range(start + 1, end)}


def record(collection, poem, title, name, printed=None):
    return {"id": f"bharathi:{collection}:{poem}", "collection": collection,
            "collection_title": TITLES[collection], "poem": poem, "poem_title": title,
            "printed_number": printed, "source": name,
            "field_set": "narrative" if collection in ("kuyil","panchali") else "song",
            "tamil": [], "source_lines": [], "numbering": []}


def flag(rec, message):
    rec.setdefault("text_flags", []).append(message)


def label(rec, number, position, kind):
    rec["numbering"].append({"line": position, "number": number, "kind": kind})


def add_line(rec, i, s, *, tail_kind="end"):
    """Keep source typography except numbering, stray Latin and a known HTML tag."""
    if i in PARATEXT[rec["source"]] or s.startswith("#"):
        return
    if s.rstrip(".") in RUBRIC or re.match(r"^(ராகம்|தாளம்)\s*[-:]", s):
        return
    if not s:
        return
    lines = rec["tamil"]
    if re.fullmatch(r"\d+[.,]?", s):
        is_end = s.isdigit()
        label(rec, int(s.rstrip(".,")), len(lines) if is_end else len(lines)+1,
              tail_kind if is_end else "opening")
        return
    lacuna = bool(re.search(r"(?:\.[ .]*){3}", s)) and rec["collection"] != "kuyil"
    if not TAMIL.search(s) and not lacuna:
        return
    opening = re.match(r"^(\d+)\s*[.)]\s*", s)
    if opening:
        label(rec, int(opening[1]), len(lines)+1, "opening")
        s = s[opening.end():]
    tail = TAIL.search(s)
    if tail:
        label(rec, int(tail[1]), len(lines)+1, tail_kind)
        s = s[:tail.start()].rstrip()
        if rec["collection"] == "kuyil":
            # The edition supplies leaders before its five-line marginal counts.
            s = re.sub(r"\s+[. ]+$", "", s).rstrip()
    if "< br>" in s:
        s = s.replace("< br>", "")
        flag(rec, f"source line {i}: removed embedded HTML br")
    if re.search(r"[A-Za-z]", s):
        letters = "".join(re.findall(r"[A-Za-z]", s))
        flag(rec, f"source line {i}: stray Latin {letters!r} removed")
        s = re.sub(r"[A-Za-z]", "", s)
    if lacuna or "�" in s:
        flag(rec, f"source line {i}: printed lacuna or damaged glyph")
    if re.search(r"\d", s):
        flag(rec, f"source line {i}: non-numbering digit retained as printed")
    if s:
        rec["source_lines"].append(i)
        lines.append(s)


def songs(name, collection, first, end, numbers, positions=None):
    data = source(name)
    if positions is None:
        positions = [i for i in range(first,end) if HEADING.match(data[i])
                     and not data[i].startswith("#")]
    if len(positions) != len(numbers):
        raise ValueError(f"{name} {collection}: expected {len(numbers)} headings, found {positions}")
    records = []
    for i,j,n in zip(positions, (*positions[1:], end), numbers):
        if collection == "palvagai" and n == 1:
            r = record(collection, n, "புதிய ஆத்திசூடி", name)
            flag(r, f"source line {i}: title and number 1 absent; identified by invocation and 110 sayings")
        else:
            m = HEADING.fullmatch(data[i])
            if not m or int(m[1]) != n:
                raise ValueError(f"{name}:{i}: expected heading {n}, found {data[i]!r}")
            r = record(collection, n, m[2], name, n)
        for pos in range(i+1,j):
            add_line(r, pos, data[pos])
        if (collection, n) == ("deiva",42):
            flag(r, "source lines 2161–2163: the poem breaks off in the middle of the final line")
        if collection == "kuyil" and n in (5,7):
            flag(r, "printed line counts omit the inserted three-line reprise of the bird's song; "
                    "retained it, with literal line positions in the units")
        if not r["tamil"]:
            raise ValueError(f"{r['id']}: empty poem")
        records.append(r)
    return records


def vinayagar():
    """Align by metre blocks; the anthology misnumbers the eleventh stanza."""
    editions = []
    for name, lo, hi in (("pmuni0245",33,433), ("pmuni0012_02",29,537)):
        data = source(name)
        starts = [i for i in range(lo,hi) if data[i].rstrip(".") in
                  {"வெண்பா","கலித்துறை","விருத்தம்","அகவல்"}]
        if name == "pmuni0012_02":
            # No rubric in the blank between the numbered end of 31 and the
            # beginning of 32. The standalone edition supplies its metre.
            assert data[407].endswith(" 31") and not data[408] and data[409].startswith("பேசாப்")
            starts.append(408)
            starts.sort()
        if len(starts) != 40:
            raise ValueError(f"{name}: expected 40 metrical rubrics, found {len(starts)}")
        rows = []
        for n,(a,b) in enumerate(zip(starts,(*starts[1:],hi)),1):
            r = record("vinayagar", n, TITLES["vinayagar"], name, n)
            r["metre"] = data[a].rstrip(".") or "அகவல்"
            end_line = max(i for i in range(a+1,b) if TAMIL.search(data[i]))
            printed = re.search(r"(?:\((\d+)\)|(\d+))\.?$", data[end_line])
            r["printed_number"] = int(printed[1] or printed[2])
            for i in range(a+1,b):
                s = data[i]
                if i == end_line:
                    s = s[:printed.start()].rstrip()
                add_line(r, i, s, tail_kind="line_count")
            rows.append(r)
        editions.append(rows)
    out = []
    for standard, anthology in zip(*editions):
        n = standard["poem"]
        if standard["printed_number"] != n or standard["metre"] != anthology["metre"]:
            raise ValueError(f"Vinayagar {n}: witness numbering or metre differs")
        # The two texts divide words and lines differently. Compare letters,
        # so a complete block shifted to the wrong stanza cannot pass on metre.
        first, second = ("".join(TAMIL.findall("".join(r["tamil"]))) for r in (standard, anthology))
        if SequenceMatcher(None, first, second, autojunk=False).ratio() < 0.65:
            raise ValueError(f"Vinayagar {n}: text does not agree across the two witnesses")
        # This witness prints uncertain supplies in parentheses. Retain the gaps
        # but do not attribute later completions to the poet. pmuni0245 also
        # repeats verse 3's final phrase in 4–7, and breaks off the end of 30.
        has_supply = any("(" in line for line in anthology["tamil"])
        use_anthology = has_supply or n in (4,7,30)
        chosen, other = (anthology, standard) if use_anthology else (standard, anthology)
        chosen["parallel_source"] = {"source": other["source"], "printed_number": other["printed_number"],
                                    "start": other["source_lines"][0], "end": other["source_lines"][-1]}
        if has_supply:
            text = "\n".join(chosen["tamil"])
            text = re.sub(r"\([^()]*\)", lambda m: "\n".join("…" for _ in m[0].splitlines()), text)
            chosen["tamil"] = text.splitlines()
            flag(chosen, "parenthesised supplies of uncertain authorship represented by ellipses")
        if n in (4,5,6,7):
            flag(chosen, "pmuni0245 repeats verse 3's closing phrase here; followed anthology")
        if n == 30:
            flag(chosen, "pmuni0245 stops mid-sentence in the last line; followed anthology")
        if n == 32:
            flag(chosen, "parallel anthology omits the metre heading before this verse")
        if anthology["printed_number"] != n:
            flag(chosen, f"parallel anthology labels verse {n} as {anthology['printed_number']}")
        if not other["tamil"] or not chosen["tamil"]:
            raise ValueError(f"Vinayagar {n}: empty parallel witness")
        out.append(chosen)
    return out


def panchali():
    parts = []
    for part,(name,first,end,ep_first,ep_last,last_stanza) in enumerate((
        ("pmuni0091",28,1960,1,38,204),("pmuni0888",82,1336,39,73,104)),1):
        data = source(name)
        r = record("panchali", part, data[26 if part == 1 else 80].strip("# "), name, part)
        r["episodes"], r["cantos"] = [], []
        if part == 2:
            r["cantos"].append({"line": 1, "title": data[81]})
        else:
            flag(r, "source lines 524–527 repeat the last four lines of stanza 50 within stanza 51 "
                    "with spelling variants; both numbered stanzas retained")
        for pos in range(first,end):
            s = data[pos]
            if s.startswith("###") and "சருக்கம்" in s:
                r["cantos"].append({"line": len(r["tamil"])+1, "title": s.strip("# ")})
            elif m := HEADING.match(s):
                title = m[2]
                if part == 2 and int(m[1]) == 55:
                    title += " " + data[pos+1]
                r["episodes"].append({"line": len(r["tamil"])+1, "number": int(m[1]), "title": title})
            else:
                add_line(r,pos,s,tail_kind="stanza")
        if [e["number"] for e in r["episodes"]] != list(range(ep_first,ep_last+1)):
            raise ValueError(f"{name}: missing or duplicated episode in text")
        if [e["number"] for e in r["numbering"]] != list(range(1,last_stanza+1)):
            raise ValueError(f"{name}: missing or duplicated stanza in text")
        parts.append(r)
    return parts


def panchali_ends(r):
    """Partition each part at episode, stanza and sentence ends.

    Dynamic programming considers future cuts so the last unit also satisfies
    the minimum. A cut inside a metrical stanza costs more than one at its end.
    """
    lines = r["tamil"]
    n = len(lines)
    episodes = {e["line"]-1 for e in r.get("episodes",[])}
    cantos = {e["line"]-1 for e in r.get("cantos",[])} - {0}
    stanzas = {e["line"] for e in r["numbering"] if e["kind"]=="stanza"}
    def cut_cost(i):
        if i in episodes or i==n: return 0
        if i in stanzas: return 2
        inside_stanza = 30 if stanzas else 0
        last = re.sub(r"['’”\")\s]+$", "", lines[i-1])
        if last.endswith((".","?","!")): return inside_stanza + 3
        if last.endswith((";",":")): return inside_stanza + 6
        if last.endswith(","): return inside_stanza + 12
        return inside_stanza + 19
    costs, prev = {0:0}, {}
    for j in range(15,n+1):
        options = [(costs[i] + cut_cost(j) + abs(j-i-22)/10
                    + 12*sum(i < k < j for k in episodes),i)
                   for i in range(max(0,j-30), j-14) if i in costs and not any(i<k<j for k in cantos)]
        if options:
            costs[j], prev[j] = min(options)
    if n not in prev:
        raise ValueError(f"Cannot partition {r['id']} ({n} lines)")
    ends = []
    j = n
    while j:
        ends.append(j)
        j = prev[j]
    return list(reversed(ends))


def narrative_units(r):
    ends = KUYIL_ENDS[r["poem"]] if r["collection"] == "kuyil" else panchali_ends(r)
    lines = r["tamil"]
    if ends[-1] != len(lines):
        raise ValueError(f"{r['id']}: final cut misses the end of the text")
    units = []
    for i, j in zip((0, *ends), ends):
        if not 15 <= j-i <= 30:
            raise ValueError(f"{r['id']}:{i+1}-{j}: unit outside 15–30 lines")
        u = {k:r[k] for k in ("collection","collection_title","poem","poem_title","source","field_set")}
        u.update(id=f"{r['id']}:{i+1}-{j}", record_id=r["id"], number=r["number"],
                 start=i+1,end=j,line_count=j-i,tamil=lines[i:j],source_lines=r["source_lines"][i:j])
        for issue in r.get("text_flags", []):
            span = re.match(r"source lines? (\d+)(?:–(\d+))?", issue)
            if span:
                a, b = int(span[1]), int(span[2] or span[1])
                if b < u["source_lines"][0] or a > u["source_lines"][-1]:
                    continue
            flag(u, issue)
        for field in ("episodes","cantos"):
            headings = r.get(field, [])
            preceding = [x for x in headings if x["line"]<=i+1]
            within = [x for x in headings if i+1<x["line"]<=j]
            if preceding or within:
                u[field] = preceding[-1:]+within
        units.append(u)
    return units


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as out:
        for r in rows:
            out.write(json.dumps(r,ensure_ascii=False)+"\n")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out-dir",type=Path,default=ROOT/"kg"/"core")
    out = p.parse_args().out_dir
    rows = (songs("pmuni0012_01","desiya",24,3145,range(1,54))
            + songs("pmuni0012_02","deiva",539,3675,range(2,79))
            + songs("pmuni0021","gnana",25,788,range(1,26),GNANA_HEADS)
            + songs("pmuni0021","palvagai",788,1568,range(1,12),PALVAGAI_HEADS)
            + songs("pmuni0021","suya_sarithai",1570,2667,range(1,3))
            + songs("pmuni0049","kannan",28,1550,range(1,24))
            + songs("pmuni0049","kuyil",1552,2500,range(1,10)) + panchali() + vinayagar())
    units = []
    for n,r in enumerate(rows,1):
        r["number"], r["line_count"] = n, len(r["tamil"])
        if len(r["source_lines"]) != r["line_count"]:
            raise ValueError(f"{r['id']}: line map disagrees")
        if r["field_set"]=="narrative":
            units.extend(narrative_units(r))
        labels = [e["number"] for e in r["numbering"]]
        if labels:
            # Editions print either stanza numbers or running ticks every five
            # lines. Report gaps/duplicates rather than filling their text.
            step = 5 if labels[0] == 5 else 1
            expected = list(range(step, labels[-1]+1, step))
            if labels != expected:
                flag(r, f"internal printed numbers {labels}; expected sequence {expected}")
        if not r["numbering"]:
            del r["numbering"]
    ids = [r["id"] for r in rows+units]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate poem or unit id")
    out.mkdir(parents=True,exist_ok=True)
    write_jsonl(out/"bharathi.jsonl",rows)
    write_jsonl(out/"bharathi_units.jsonl",units)
    for k in TITLES:
        selected = [r for r in rows if r["collection"]==k]
        print(f"{k}: {len(selected)} records, poem numbers {selected[0]['poem']}–{selected[-1]['poem']}, "
              f"{sum(r['line_count'] for r in selected)} lines, "
              f"{sum(u['collection']==k for u in units)} narrative units")
    for r in rows:
        for issue in r.get("text_flags",[]):
            print(f"{r['id']}: {issue}")
    print("Deiva 1 = Vinayagar 1–40, each indexed once; no missing poems apart from the unprinted "
          "Palvagai 1 heading. Panchali episodes 1–73 and stanzas 1–204 / 1–104, no gaps or duplicate numbers.")
    print(f"Wrote {len(rows)} records and {len(units)} narrative units; "
          f"{sum(r['field_set']=='song' for r in rows)+len(units)} marking units.")


if __name__ == "__main__":
    main()
