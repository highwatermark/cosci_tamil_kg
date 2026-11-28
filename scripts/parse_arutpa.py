#!/usr/bin/env python3
"""Ingest Vallalar's Tamil Thiruvarutpa from the Project Madurai mirror.

Run python3 -I scripts/parse_arutpa.py. Reads only data/text/ and writes the two
Arutpa JSONL files in kg/core/. The six books use one series, 1–5818. PM0018_01
continues past its cover's 537 to 570. The last two headings there and the first
headings of books V and VI are plain text. PM0018_02 loses five stanzas and the
heading of hymn 38. Where neighbouring stanzas establish a misprint, number is
the position and printed_number retains the printed label. No absent verse is
reconstructed. A variant of 3226 is labelled 3227 before the real 3227.

PM0135_01 is the separately numbered seven-part miscellany; PM0135_02 continues
book VI. PM0031 prints two other witnesses: the 1,596-line Agaval (VI 4615) and
the Manikka Malai (II 1385–1486; the separate witness lacks 1465). Use PM0031
for the Agaval because its line counters agree throughout. The following short
VI 4616 is a separate verse. Record witness locations without adding a duplicate
work. arutpa_units.jsonl partitions 4615 at couplet ends, 15–30 lines per unit.

Only original verse lines enter tamil. Explicit spans handle unusually long
poems, embedded editorial apparatus, and the miscellany's independent numbering.
Source lines are one-based locations in the mirrored .txt including its header.
See docs/ingest/arutpa.md for counts, permissions, defects and spot checks.
"""
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "kg/core"
# (PM suffix, Thirumurai, first number, last number). The range excludes the
# contents pages and small numerals introducing apparatus in the later volumes.
SOURCES = (
    ("0018_01", 1, 1, 570), ("0018_02", 2, 571, 1006),
    ("0136_01", 2, 1007, 1543), ("0136_02", 2, 1544, 1958),
    ("0124", 3, 1959, 2570), ("0125", 4, 2571, 3028),
    ("0128", 5, 3029, 3266), ("0130", 6, 3267, 3871),
    ("0135_02", 6, 3872, 4614), ("0146_01", 6, 4615, 5063),
    ("0146_02", 6, 5064, 5818),
)
HEADING = re.compile(r"^#+\s*(\d+)\.\s*(.+)")
# Local physical lines of the unstyled headings.
PLAIN_HEADINGS = {"0018_01": {4304: 51, 4355: 52}, "0128": {56: 1}, "0130": {125: 1}}
FIRST_HEADING = {"0018_01": 1, "0018_02": 1, "0136_01": 39, "0136_02": 80,
                 "0124": 1, "0125": 1, "0128": 1, "0130": 1, "0135_02": 39,
                 "0146_01": 81, "0146_02": 113}
# Source line, canonical number, printed label (null means label lost), prefix
# to strip. A split label occupies two physical lines in PM0128 in two places.
LABELS = {
    "0018_02": {89: (581, 561, "561."), 1000: (705, 703, "703."),
                1005: (706, 704, "704."), 1048: (713, None, "")},
    "0136_01": {2314: (1263, 263, "263.")},
    "0136_02": {856: (1620, 1620, "r> 1620."), 2699: (1837, "1837 / 1837", "1837. 1837."),
                3329: (1907, 19070, "19070."),
                3808: (1958, 1957, "1957.")},
    "0124": {4460: (2212, 2213, "2213")},
    "0125": {1929: (2827, 2627, "2627")},
    "0128": {1084: (3131, "31 / 31", "31"), 2173: (3232, "32 / 32", "32")},
    "0130": {707: (3330, 3320, "3320"), 4612: (3763, "3 763", "3 763")},
    "0146_01": {5064: (4930, 4930, "> 4930")},
}
# These low numerals are section notes, or a repeated number in editorial text.
NOT_NUMBERS = {"0018_01": {1025, 1178, 1421, 2041, 2137, 2994, 3072, 3657, 3873},
               "0128": {2106}, "0135_02": {1814}}
# Explicit span ends for poems whose many blank-separated stanzas/couplets
# collectively carry one running number; their footnotes follow these spans.
LONG_END = {1960: 193, 1962: 1127, 1965: 2732, 2501: 6176}
# Secondary verse paragraphs within the same stanza, and repeated opening
# refrains printed in full after the last numbered stanza of a song.
EXTRA = {1149: (1513, 1518), 2642: (666, 667), 2459: (5798, 5799),
         2985: (2506, 2507), 2992: (2541, 2542), 4319: (3736, 3737),
         4336: (3834, 3835), 4352: (3896, 3897), 4457: (4355, 4357),
         4469: (4469, 4470), 4481: (4584, 4585), 4486: (4622, 4623),
         4495: (4676, 4677), 4500: (4710, 4711), 4506: (4751, 4752),
         4551: (4970, 4971), 4584: (5147, 5149), 4614: (5310, 5312),
         4913: (4986, 4987), 4946: (5132, 5134), 4961: (5269, 5270),
         5063: (5798, 5799)}
TAMIL = re.compile(r"[அ-ஹ]")
MARKER = re.compile(r"\(\s*\d+\s*\)|\[\s*\d+\s*\]")
TRAILING_COUNT = re.compile(r"\s*(?:\.\.\.+\s*)?(?:\d+/\d+|\d+)\.?\s*$")
METER = re.compile(r"^(?:.*?\s)?(?:கழிநெடிலடி ஆசிரிய விருத்தம்|கலிநிலைத்துறை|கட்டளைக் கலித்துறை|"
                   r"வெண்பா|கலிவிருத்தம்|கலித்துறை|வண்ண விருத்தம்|கொச்சகக் கலிப்பா|"
                   r"கட்டளைக் கலிப்பா|நேரிசை வெண்பா)$")
GAPS = {698, 997, 998, 999, 1000}


def source(code):
    name = "pmuni" + code
    text = (ROOT / "data/text" / (name + ".txt")).read_text(encoding="utf-8")
    head, sep, rest = text.partition("=== BODY ===")
    body, footer, _ = rest.partition("=== FOOTER ===")
    if not sep or not footer or "Project Madurai" not in head or "freely distribute" not in head:
        raise ValueError(f"{name}: unexpected licence or document boundaries")
    # Preserve physical line numbers used in the edition notes and diagnostics.
    return [""] * (head.count("\n") + 1) + body.splitlines()


def title_of(line):
    line = MARKER.sub("", line)
    return re.sub(r"\s*\(\s*\d+\s*[-–]\s*\d+\s*\)\s*$", "", line).strip()


def titles(lines, code):
    plain = PLAIN_HEADINGS.get(code, {})
    heads = {}
    for i, line in enumerate(lines):
        m = HEADING.match(line)
        if m:
            heads[i] = int(m[1]), title_of(m[2])
        elif i in plain:
            n = plain[i]
            if not line.startswith(f"{n}."):
                raise ValueError(f"pmuni{code}:{i}: heading has moved")
            name = line.partition(".")[2].strip()
            # In I.52 the heading and metre share a line.
            heads[i] = n, name.partition(" அறுசீர்க்")[0]
    if not heads or next(iter(heads.values()))[0] != FIRST_HEADING[code]:
        raise ValueError(f"pmuni{code}: first hymn missing")
    return heads


def starts(lines, code, lower, upper, heads):
    """Recognize canonical stanza starts only after the first actual hymn."""
    out = []
    for i in range(min(heads) + 1, len(lines)):
        line = lines[i]
        if i in heads or i in NOT_NUMBERS.get(code, ()):
            continue
        fix = LABELS.get(code, {}).get(i)
        if fix:
            n, printed, prefix = fix
            if not line.startswith(prefix):
                raise ValueError(f"pmuni{code}:{i}: number repair has moved")
        else:
            m = re.match(r"^(\d+)(?:[.,]+(?=\s|[\u0b80-\u0bff]|$)|(?=\s|$))\s*", line)
            if not m or not lower <= int(m[1]) <= upper:
                continue
            n = printed = int(m[1])
            prefix = m[0]
        out.append((i, n, printed, prefix))
    return out


def paragraph_end(lines, start, stop):
    i = start + 1
    while i < stop and lines[i].strip():
        i += 1
    return i - 1


def verse_line(line, source_name):
    """Drop apparatus calls and printed end counters, preserving Tamil spelling."""
    line = MARKER.sub("", line.strip()).strip()
    # Some footnote calls were flattened to bare digits between Tamil words.
    line = re.sub(r"(?<=[\u0b80-\u0bff])\d{2,3}(?=[\u0b80-\u0bff ])", "", line)
    # Remaining fragments of table markup in the mirror follow closing counts.
    line = re.sub(r"<7tr>|td valign=bottom>|(?<=\d)v$|[<>]$", "", line).strip()
    line = re.sub(r"<br\s*/?>|\bbr>", "", line, flags=re.I).strip()
    line = re.sub(r"\s*\.{3,}\s*\(\d/\d\)\s*$", "", line)
    if source_name == "pmuni0124":
        # The numbered couplets use leaders ("... ..657") before the count.
        line = re.sub(r"\s+(?:\.\s*){2,}(?=[0-9]+\s*$)", "", line)
    while TRAILING_COUNT.search(line):
        line = TRAILING_COUNT.sub("", line).rstrip()
    # The remaining embedded digits on these leaves call apparatus entries:
    # e.g. நின்தாட்3, சச்சி 11லே, வாரீர்301. Preserve the verse's word divisions.
    line = re.sub(r"(?<=[\u0b80-\u0bff])\d+|(?<= )\d+(?=[\u0b80-\u0bff])", "", line)
    return line.strip().strip(">").strip()


def text_span(lines, a, b, prefix=""):
    result = []
    for i in range(a, b + 1):
        line = lines[i].strip()
        if i == a:
            line = line.removeprefix(prefix).strip()
        if not line:
            continue
        result.append((i, line))
    return result


def take_stanza(lines, code, i, stop, number, prefix):
    # General rule: one paragraph per stanza. Boundaries of exceptional longer
    # poems and internal paragraph/refrain breaks were read in these editions.
    end = LONG_END.get(number, paragraph_end(lines, i, stop))
    raw = text_span(lines, i, end, prefix)
    result = []
    for j, line in raw:
        if number in (3131, 3232) and j == i + 1:
            continue
        if (line.startswith(("#", "----", "____", "திருச்சிற்றம்பலம்"))
                or re.match(r"^\d+[.]\s*[^\d]", line)
                or re.match(r"^\[\d+\][.]", line)):
            break
        if METER.fullmatch(line):
            continue
        result.append((j, line))
    if number in EXTRA:
        a, b = EXTRA[number]
        if not i < a <= b < stop:
            raise ValueError(f"pmuni{code}:{a}-{b}: extra paragraph moved from {number}")
        result.extend(text_span(lines, a, b))
    return result


def issues_of(line):
    reasons = []
    wrong = sorted({f"U+{ord(c):04X}" for c in line
                    if c == "\ufffd" or unicodedata.category(c) in {"Co", "Cn"}
                    or c.isalpha() and not 0x0b80 <= ord(c) <= 0x0bff})
    if wrong:
        reasons.append("unexpected character " + ", ".join(wrong))
    if re.search(r"(?:^|\s)[\u0bbe-\u0bcd]|[\u0bbe-\u0bcc]\u0bcd|\u0bcd\u0bcd", line):
        reasons.append("detached or doubled combining sign")
    if "..." in line and re.search(r"(?:\.\s*){4,}", line):
        reasons.append("printed lacuna")
    if re.search(r"\d", line):
        reasons.append("unresolved numeral")
    return reasons


def set_text(record, raw):
    tamil, problems, locations = [], [], []
    for i, text in raw:
        line = verse_line(text, record["source"])
        if not line:
            continue
        if not TAMIL.search(line) and "..." not in line:
            raise ValueError(f"{record['source']}:{i}: non-verse {line!r}")
        tamil.append(line)
        locations.append(i)
        reasons = issues_of(line)
        if reasons:
            problems.append(f"source line {i}, text line {len(tamil)}: " + ", ".join(reasons))
    if not tamil:
        raise ValueError(f"{record['id']}: empty stanza")
    record.update(tamil=tamil, line_count=len(tamil), source_lines=[locations[0], locations[-1]])
    if problems:
        record.setdefault("source_issues", []).extend(problems)


def canonical():
    result = []
    for code, tm, lo, hi in SOURCES:
        lines = source(code)
        headings = titles(lines, code)
        numbers = starts(lines, code, lo, hi, headings)
        order = [n for _, n, _, _ in numbers]
        expected = [n for n in range(lo, hi + 1) if n not in GAPS]
        if order != expected:
            raise ValueError(f"pmuni{code}: unexpected numbering: missing {sorted(set(expected)-set(order))}, "
                             f"duplicates {dict((n,c) for n,c in Counter(order).items() if c>1)}")
        local = Counter()
        for (i, number, printed, prefix), stop in zip(numbers, [x[0] for x in numbers[1:]] + [len(lines)]):
            h, title = headings[max(j for j in headings if j < i)]
            if code == "0018_02" and number >= 1001:
                h, title = 38, None
            local[h] += 1
            r = {"id": f"arutpa:{number}", "number": number, "printed_number": printed,
                 "thirumurai": tm, "pathigam": h, "pathigam_title": title,
                 "verse_in_pathigam": local[h], "source": "pmuni" + code}
            if ((tm, h) == (2, 13) and number > 698) or (tm, h) == (2, 38):
                r["verse_in_pathigam"] += 1 if h == 13 else 4
            if number == 713:
                r["source_issues"] = ["The stanza number and opening line are absent; three lines survive."]
            if number == 533:
                r["source_issues"] = ["Two lines precede the next numbered stanza; neighbouring stanzas have four."]
            if number == 2505:
                r["source_issues"] = ["The edition marks the latter half of this stanza and the following four stanzas of the hymn as lost. The running series continues at the next hymn."]
            if number == 1001:
                r["source_issues"] = ["The preceding hymn ends at 996. The heading of hymn 38 and verses 997–1000 are absent."]
            if number == 4615:
                r["number_source"] = r["source"]
                r["witnesses"] = [{"source": r["source"], "source_lines": [i, 2583]}]
                r["source"] = "pmuni0031"
                agaval = source("0031")
                raw = text_span(agaval, 32, 2424)
                if len(raw) != 1596:
                    raise ValueError("pmuni0031: Agaval count changed")
                for j, (_, line) in enumerate(raw, 1):
                    end_count = re.search(r"(\d+)$", line)
                    if end_count and int(end_count[1]) != j:
                        raise ValueError(f"Agaval line {j}: source reads {end_count[1]}")
            else:
                raw = take_stanza(lines, code, i, stop, number, prefix)
            set_text(r, raw)
            if number == 3226:
                r["witnesses"] = [{"source": "pmuni0128", "printed_number": 3227,
                                   "source_lines": [2106, 2116], "kind": "variant in same edition"}]
            result.append(r)
    return result


def malai_witness(records):
    lines = source("0031")
    start = lines.index("காப்பு", lines.index("### வள்ளலார் அருளிய திருவொற்றியூர் வடிவுடை மாணிக்க மாலை")) + 1
    final = lines.index("திருச்சிற்றம்பலம்", start)
    verses = []
    for i in range(start, final):
        line = lines[i].strip()
        if not line or line == "நூல்":
            continue
        if not verses or not lines[i-1].strip() or lines[i-1] == "நூல்":
            verses.append([])
        verses[-1].append((i, line))
    if len(verses) != 101:
        raise ValueError(f"Vadivudai Manikka Malai: {len(verses)} stanzas")
    canon = {r["number"]: r for r in records}
    for j, stanza in enumerate(verses):
        suffix = re.search(r"\d+$", stanza[-1][1])
        printed = j if j < 79 else j + 1
        if j and (not suffix or int(suffix[0]) != printed):
            raise ValueError(f"pmuni0031:{stanza[-1][0]}: expected stanza {j}")
        r = canon[1385 + j + (j >= 80)]
        if (r["thirumurai"], r["pathigam"]) != (2, 75):
            raise ValueError(f"{r['id']}: unexpected Manikka Malai location")
        r["witnesses"] = [{"source": "pmuni0031", "printed_number": printed or None,
                           "source_lines": [stanza[0][0], stanza[-1][0]]}]


def miscellany():
    lines = source("0135_01")
    headings = {}
    for line in lines:
        heading = HEADING.match(line)
        if heading:
            headings[int(heading[1])] = title_of(heading[2])
    result = []
    def add(section, ordinal, printed, raw, sub=None):
        r = {"id": f"arutpa:thani:{section}:{ordinal}", "number": ordinal, "printed_number": printed,
             "thirumurai": None, "collection": "thanippadalgal", "pathigam": section,
             "pathigam_title": headings[section], "verse_in_pathigam": ordinal, "source": "pmuni0135_01"}
        if sub:
            r["subsection"] = sub
        set_text(r, raw)
        result.append(r)

    # The first two series and the seven short letters print a running local
    # index before every stanza. Categorical rubrics use numerals plus periods.
    for section, first, last, count in [(1, 90, 1027, 116), (2, 1042, 1216, 19), (6, 2103, 2193, 7)]:
        ns = [(i, m) for i in range(first, last + 1) if (m := re.match(r"^(\d+)\s+", lines[i]))]
        if [int(m[1]) for i, m in ns] != list(range(1, count+1)):
            raise ValueError(f"miscellany section {section}: missing or duplicate number")
        for i, m in ns:
            end = paragraph_end(lines, i, last+1)
            raw = []
            for j, line in text_span(lines, i, end, m[0]):
                if re.match(r"^\(\d+[.)]", line):
                    break
                raw.append((j, line))
            n = int(m[1])
            sub = None
            if section == 1:
                sub = "காப்பு" if n <= 4 else "அவையடக்கம்" if n == 5 else (
                    "குருதரிசனப் படலம்" if i < 517 else "முயற்சிப் படலம்")
            elif section == 2:
                sub = "2.1" if n <= 14 else "2.2"
            restored = section == 2 and any("(" in l for j,l in raw)
            if restored:
                # The apparatus after this work identifies parenthesized words
                # as the later editor's conjectures in a damaged manuscript.
                raw = [(j, re.sub(r"\([^0-9()]*?\)", "[…]", line)) for j, line in raw]
            add(section, n, n, raw, sub)
            if restored:
                result[-1].setdefault("source_issues", []).append(
                    "[…] marks a manuscript gap where this edition supplies a conjectural reading.")
    for section, first, end in [(3, 1227, 1681), (4, 1702, 1779)]:
        # Parenthesised dramatis personae in the long poem are editorial rubrics.
        raw = [(i,l) for i,l in text_span(lines, first, end, "1 ")
               if not re.fullmatch(r"\([^()]*\)",l)]
        add(section, 1, 1, raw)
        if section == 3:
            result[-1].setdefault("source_issues", []).append(
                "The mirror joins metrical lines. Its printed checkpoint 410 precedes two closing lines.")

    add(5, 1, None, text_span(lines, 1791, 1909), "5.1")
    # In 5.2 the metre follows each of the first three printed numbers. The
    # fifth number shares its line with a note quoting Naladiyar 162.
    blocks = [[(1919,1950),(1954,1985),(1987,2018),(2025,2056)],
              [(2060,2063)], [(2067,2070)], [(2072,2075)], [(2085,2088)], [(2090,2093)]]
    for j, spans in enumerate(blocks, 1):
        raw = [line for a,b in spans for line in text_span(lines, a, b, f"{j} ")]
        add(5, j+1, j, raw, "5.2")
        if j in (5, 6):
            result[-1].setdefault("source_issues", []).append(
                "Dots in the last two stanzas of this series mark damage to the leaves.")

    # 7.2 inserts an editorial Naladiyar quotation between Vallalar's long
    # aciriyappa and five short stanzas. Keep its invocation and all seven pieces.
    addresses = [(1,2201,2208), (2,2227,2227), (2,2231,2308),
                 (2,2320,2327), (2,2329,2336), (2,2338,2345), (2,2347,2354),
                 (2,2356,2363), (3,2370,2377), (4,2387,2394), (5,2403,2410), (6,2417,2420)]
    for j, (sub, a, b) in enumerate(addresses, 1):
        add(7, j, j-3 if 4<=j<=8 else None, text_span(lines, a, b), f"7.{sub}")
    return sorted(result, key=lambda r: (r["pathigam"], r["number"]))


def agaval_units(r):
    """Cut after complete couplets. Prefer the end of the local chain of vocatives."""
    lines = r["tamil"]
    # Many pairs end in a vocative; long series share the same final word.
    # Transition to a different refrain is a stronger break than a line number.
    def ending(text):
        return re.sub(r"[^\u0b80-\u0bff]", "", text)[-8:]

    start = 0
    # At 1337–46 a chain of attributes reaches its noun (gold) in the last
    # pair. At 1449–76 the bodily verbs depend on the final address to love.
    # Keep the latter intact, and the former inside the series on gold.
    for section_end in (1320, 1336, 1360, 1448, 1476, len(lines)):
        while section_end - start > 30:
            candidates = [end for end in range(start+16, start+31, 2) if section_end-end >= 16]
            def score(end):
                before = ending(lines[end-1])
                after = ending(lines[end+1])
                return (before != after and before == ending(lines[end-3]),
                        before.endswith(("ஜோதி","சோதி","தனை","னையே","வே","ணியே","மே","யே")),
                        -abs(end-start-24))
            end = max(candidates, key=score)
            yield unit(r, start, end)
            start = end
        yield unit(r, start, section_end)
        start = section_end


def unit(r, start, end):
    item = {"id": f"{r['id']}:{start+1}-{end}", "record_id": r["id"], "book": "arutpa",
            "number": r["number"], "printed_number": r["printed_number"],
            "thirumurai": r["thirumurai"], "pathigam": r["pathigam"], "pathigam_title": r["pathigam_title"],
            "start": start+1, "end": end, "line_count": end-start, "source": r["source"],
            "tamil": r["tamil"][start:end]}
    problems = []
    for issue in r.get("source_issues", []):
        match = re.search(r"text line (\d+)", issue)
        if match and start < int(match[1]) <= end:
            problems.append(issue)
    if problems:
        item["source_issues"] = problems
    return item


def write(path, rows):
    with path.open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    records = canonical()
    malai_witness(records)
    agaval = next(r for r in records if r["number"] == 4615)
    units = list(agaval_units(agaval))
    for code, tm, lo, hi in SOURCES:
        ns = {r["number"] for r in records if lo<=r["number"]<=hi}
        print(f"Thirumurai {tm}, pmuni{code} {lo}-{hi}: {len(ns)}/{hi-lo+1}, missing {sorted(set(range(lo,hi+1))-ns)}")
    for r in records:
        if r["number"] != r["printed_number"]:
            print(f"{r['id']}: printed {r['printed_number']!r} in {r['source']}")
    labels = {}
    for r in records:
        if isinstance(r["printed_number"], int):
            labels.setdefault(r["printed_number"], []).append(r["id"])
    labels[3227].append("arutpa:3226 (variant, pmuni0128 lines 2106–2116)")
    for n, ids in sorted(labels.items()):
        if len(ids) > 1:
            print(f"duplicate printed number {n}: {', '.join(ids)}")
    thani = miscellany()
    print("Thanippadalgal:", dict(sorted(Counter(r["pathigam"] for r in thani).items())), f"({len(thani)} total)")
    print(f"PM0031: 101 Manikka Malai witnesses (printed 79 absent; 80 corresponds to canonical 1464; 1465 absent); {agaval['line_count']} Agaval lines in {len(units)} units")
    all_rows = records + thani
    if len({r["id"] for r in all_rows + units}) != len(all_rows) + len(units):
        raise ValueError("duplicate graph id")
    same_words = {}
    for r in all_rows:
        form = re.sub(r"[^\u0b80-\u0bff]", "", "".join(r["tamil"]))
        same_words.setdefault(form, []).append(r["id"])
    for ids in same_words.values():
        if len(ids) > 1:
            print("same Tamil after removing spacing and punctuation: " + ", ".join(ids))
    for r in all_rows:
        for issue in r.get("source_issues", []):
            print(f"{r['id']} {r['source']}: {issue}")
    write(CORE / "arutpa.jsonl", all_rows)
    write(CORE / "arutpa_units.jsonl", units)
    print(f"wrote {len(all_rows)} records and {len(units)} Agaval units")


if __name__ == "__main__":
    main()
