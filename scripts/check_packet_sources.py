"""Verify actual blind packet bytes, source coverage, and modern-witness provenance.
Usage: python3 -I scripts/check_packet_sources.py RUN CHAPTER.json [...]

Checks source coverage, packet structure, exclusive 4-token Tamil and 8-token
English overlaps, and shorter quotations against their aligned witness. A
Tamil overlap can be retained if its letters occur in the cited primary verse
under the edition's word divisions. A long
near-match separated by a single changed token also requires source review.
No packet is written and diagnostics print only controlled labels, IDs and counts.
The coverage report identifies reference material absent from a filtered checkout.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from difflib import SequenceMatcher
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import make_sangam_packets as packets
import witness_rights as rights

CORE = ROOT / "kg/core"
FIELDS = {
    "commentaries": ("kalaignar.text",),
    "naladiyar": ("mudaliar", "shanmuganar"),
    "avvaiyar": ("ramabharathi", "shanmuganar"),
    "tiruvasagam": ("hart",),
    "prabandham": ("hart",),
    "thirumurai": ("hart", "sundara_shanmuganar.text", "vaiyapuri_pillai.text"),
    "purananuru": ("duraisamy_pillai.commentary", "note", "title"),
    "siddhar": ("glosses",),
    "tirumanthiram": ("sengalvaraya_parallels",),
}
WITNESS_KEYS = {"hart", "shanmuganar", "sundara_shanmuganar", "ramabharathi", "mudaliar",
                "kalaignar", "tn_ramachandran", "duraisamy_pillai", "vaiyapuri_pillai",
                "sengalvaraya_parallels"}
WORDS = rights.WORDS
AUTHORS = re.compile(r"\b(?:shanmugan\w*|sanmuganar|kalaignar|karunanidhi|"
                     r"ramabharathi|ramachandran|durai[sc]am[yi]|"
                     r"(?:vaidehi\s+)?herbert|somasundaranar|vaiyapuri|"
                     r"pappaiya|varadarajan|kausalya\s+hart)\b", re.I)
NEUTRAL = re.compile(r"(?:\b(?:the\s+)?(?:modern\s+)?(?:commentary|translation|gloss|witness)"
                     r"\s+(?:is\s+)?(?:absent|missing|unavailable|unreadable|omitted|excluded)"
                     r"|\b(?:missing|absent|omitted|excluded)\s+(?:witness|commentary|translation))"
                     r"[.!]?", re.I)
GENERIC = re.compile(r"\b(?:commentators?|commentar(?:y|ies)|glossators?|"
                     r"(?:the|both|their|these)\s+(?:editors?|gloss(?:es)?|interpreters?))\b"
                     r"|உரையாசிரிய|உரைகார", re.I)
MODERN_ATTRIBUTION = re.compile(r"\b(?:modern|contemporary)\s+(?:Tamil\s+|English\s+)?"
                                r"(?:commentators?|commentary|translation|gloss|translator)"
                                r"\s+(?:says?|takes?|reads?|gives?|adds?|suggests?|explains?|renders?)\b", re.I)
QUOTED = re.compile(r'“([^”\n]+)”|‘([^’\n]+)’|"([^"\n]+)"|(?<!\w)\'([^\n\']+)\'(?!\w)')
# Independently adjudicated field and exact originating text. Only this overlap source is exempt.
REVIEWED = {("tiruvasagam:219", "5a7ee0f203ff2c42fb2e1f4ffbbb5df226cda0975db796d2cefc80dcc9f4763a",
             "tiruvasagam.hart"): "common English formula shared with a different verse"}
# This note discusses the word note at pmuni0270:1056. The edition and its apparatus
# are identified in docs/ingest/siddhar.md as A. Ramaswamy's public-domain 1887 text.
REVIEWED_PUBLIC_EDITORIAL = {
    ("siddhar:866", "0ff8298a366fa66f499c289ba6958ffc480377c2e38292f8eaaa214802cd7148")
}
ID = re.compile(r"[a-z][a-z0-9_]*:[a-zA-Z0-9_:.~-]+")
PRIMARY_LINE = re.compile(r"^\s*\d+\s")
counts = Counter()
issues = set()


def require(ok, category, where):
    if not ok:
        issues.add((category, where))


def records(path):
    with path.open() as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def lookup(record, key):
    for part in key.split("."):
        if not isinstance(record, dict):
            return None
        record = record.get(part)
    return record


def tokenize(value):
    return WORDS.findall(unicodedata.normalize("NFC", value.casefold().replace("’", "'")))


def grams(value):
    words = tokenize(value)
    for width, group in itertools.groupby(words, lambda w: 4 if w[0] >= "\u0b80" else 8):
        tokens = list(group)
        for i in range(len(tokens) - width + 1):
            yield tuple(tokens[i:i + width])


def normalized(value):
    return " " + " ".join(tokenize(value)) + " "


@lru_cache(maxsize=1024)
def primary_letters(vid):
    """Tamil of a cited verse, joined across the edition's word and line divisions."""
    lines = packets.bm.graph_tamil(vid) or ()
    return packets.bm.tamil_only(" ".join(rights.public_tamil(vid, lines)))


class WitnessIndex:
    """In-memory reference fingerprints. Never serialize or log the source passages."""

    def __init__(self):
        self.sources = defaultdict(set)
        self.aligned = defaultdict(list)
        primaries = set()
        for book, fields in FIELDS.items():
            populated = set()
            for rec in records(CORE / (book + ".jsonl")):
                for field in fields:
                    for value in rights.strings(lookup(rec, field)):
                        if not value.strip():
                            continue
                        populated.add(field)
                        self.add(value, book + "." + field)
                        vid = rec.get("id") or f"{'kural' if book == 'commentaries' else book}:{rec['verse']}"
                        self.aligned[vid].append((book + "." + field, normalized(value)))
                        if book == "siddhar":
                            self.aligned[f"siddhar:{rec['seq']}"].append((book + "." + field, normalized(value)))
            for field in fields:
                if field not in populated:
                    counts[f"reference field unavailable for comparison: {book}.{field}"] += 1
        # The range also contains unrelated PM works; index the seven volumes whose headers
        # actually credit Ramachandran and identify Bharathi.
        for number in (992, 993, 994, 998, 1002, 1003, 1010):
            path = ROOT / f"data/text/pmuni{number:04d}.txt"
            if not path.is_file():
                counts[f"translation volume unavailable for comparison: PM{number}"] += 1
                continue
            text = path.read_text()
            head, sep, body = text.partition("=== BODY ===")
            require(bool(sep and "ramachandran" in head.lower() and "bharat" in head.lower()),
                    "translation-header", f"PM{number}")
            for paragraph in re.split(r"\n\s*\n", body.partition("=== FOOTER ===")[0]):
                self.add(paragraph, "bharathi.tn_ramachandran")
        before = len(self.sources)
        for path in CORE.glob("*.jsonl"):
            public_fields = ("tamil", "pope", "navalar", "manakkudavar.text", "parimelazhagar.text",
                             "duraisamy_pillai.tamil", "colophon_raw", "santham")
            if path.stem == "siddhar":
                public_fields += ("variant_notes",)
            for rec in records(path):
                for key in public_fields:
                    value = lookup(rec, key)
                    for s in rights.strings(value):
                        self.remove(s)
                        primaries.add(normalized(s))
                    if isinstance(value, list) and all(isinstance(s, str) for s in value):
                        joined = " ".join(value)
                        self.remove(joined)
                        primaries.add(normalized(joined))
        self.public = "\n".join(primaries)
        # Canonical packet IDs for split volumes, decades and pathigams are different
        # from some source IDs. Project the original alignment across grouped members.
        for book in (*packets.bm.VOLUMES, "prabandham"):
            for rec in packets.bm.core_records(book):
                vid = packets.ref(book, packets.bm.key_of(book, rec))
                members = rec.get("member_ids") or [rec.get("source_id", rec["id"])]
                if members != [vid]:
                    self.aligned[vid].extend(item for m in members if m != vid
                                             for item in self.aligned.get(m, ()))
        counts["primary/PD fingerprints excluded"] = before - len(self.sources)
        counts["distinct exclusive witness fingerprints"] = len(self.sources)

    def add(self, value, source):
        for gram in grams(value):
            self.sources[gram].add(source)

    def remove(self, value):
        for gram in grams(value):
            self.sources.pop(gram, None)

    @lru_cache(maxsize=32768)
    def hits(self, value):
        return sorted({source for gram in grams(value) for source in self.sources.get(gram, ())})

    def unconfirmed_hits(self, value, ids):
        """Return witness overlaps lacking a reviewed field or the cited original Tamil."""
        hits = self.hits(value)
        if not hits:
            return []
        digest = hashlib.sha256(value.encode()).hexdigest()
        unresolved = []
        for source in hits:
            if any((vid, digest, source) in REVIEWED for vid in ids):
                counts["independently reviewed overlap occurrences"] += 1
                continue
            matches = [g for g in grams(value) if source in self.sources.get(g, ())]
            if all(g[0][0] >= "\u0b80" and any("".join(g) in primary_letters(vid) for vid in ids)
                   for g in matches):
                counts["overlap occurrences verified in the cited primary Tamil"] += 1
                continue
            unresolved.append(source)
        return unresolved

    @lru_cache(maxsize=16384)
    def near_hits(self, value, vid):
        """Two aligned runs separated by a single substitution, addition, or deletion."""
        result = set()
        for tamil, group in itertools.groupby(tokenize(value), lambda w: w[0] >= "\u0b80"):
            tokens = list(group)
            minimum = 5 if tamil else 9
            if len(tokens) < minimum:
                continue
            for source, ref in self.aligned.get(vid, ()):
                blocks = SequenceMatcher(None, tokens, ref.split(), autojunk=False).get_matching_blocks()
                for left, right in zip(blocks, blocks[1:]):
                    if min(left.size, right.size) < 2 or left.size + right.size < minimum:
                        continue
                    gaps = (right.a - left.a - left.size, right.b - left.b - left.size)
                    if max(gaps) == 1:
                        phrase = " " + " ".join(tokens[left.a:right.a + right.size]) + " "
                        if phrase not in self.public:
                            result.add(source)
        return result

    def check(self, value, ids, where, allow_neutral=False, *, deity_label=False):
        books = {i.partition(":")[0] for i in ids}
        if not isinstance(value, str) or not value:
            return
        require(not rights.reviewed_private_passage(value), "reviewed private field", where)
        # An entire neutral status message may mention "commentary"; an attributed
        # interpretation appended to such a message must pass the ordinary checks.
        neutral_label = re.sub(r"^(?:(?:Hart|Shanmuganar|Mudaliar|Kalaignar|Ramabharathi)"
                               r"(?:['’]s)?\s+)", "", value.strip(), flags=re.I)
        neutral = allow_neutral and NEUTRAL.fullmatch(neutral_label)
        if neutral:
            counts["neutral witness-status fields"] += 1
        named = AUTHORS.search(value) or rights.COMMENTATOR.search(value) or rights.HART.search(value)
        # Vallalar addresses the deity as கருணாநிதி, also the name of a modern commentator.
        # Resolve a homonym only for a complete Tamil deity label attested in this verse.
        if named and deity_label and len(ids) == 1 and re.fullmatch(r"[\u0b80-\u0bff\s]+", value):
            if packets.bm.tamil_only(value) in primary_letters(ids[0]):
                named = None
                counts["divine names verified in the cited primary Tamil"] += 1
        require(neutral or (not named and not ("naladiyar" in books and rights.MUDALIAR.search(value))),
                "named-witness", where)
        if not neutral and "naladiyar" in books:
            require(not GENERIC.search(value), "unnamed-Naladiyar-attribution", where)
        if not neutral and "siddhar" in books and GENERIC.search(value):
            fingerprint = hashlib.sha256(value.encode()).hexdigest()
            reviewed = any((vid, fingerprint) in REVIEWED_PUBLIC_EDITORIAL for vid in ids)
            require(reviewed, "unnamed-Siddhar-editorial-attribution", where)
            if reviewed:
                counts["reviewed public-domain editor annotations"] += 1
        if not neutral:
            require(not MODERN_ATTRIBUTION.search(value), "unnamed modern interpretation", where)
        for source in self.unconfirmed_hits(value, ids):
            require(False, "exclusive overlap " + source, where)
        for vid in ids:
            for source in self.near_hits(value, vid):
                require(False, "aligned near-match " + source, where)
        # A short quotation or standalone gloss can be distinctive when tied to the
        # same verse, even though it is too short for the corpus-wide screen.
        candidates = {value} | {next(s for s in m.groups() if s) for m in QUOTED.finditer(value)}
        for candidate in candidates:
            phrase = normalized(candidate)
            words = phrase.split()
            if not words:
                continue
            tamil = words[0][0] >= "\u0b80"
            if not ((2 <= len(words) < 4) if tamil else (4 <= len(words) < 8)):
                continue
            for vid in ids:
                for source, text in self.aligned.get(vid, ()):
                    if phrase in text and phrase not in self.public:
                        require(False, "aligned short quoted/standalone overlap " + source, where)
                        break


def scan_tree(obj, ids, where, witness, neutral=False, *, verse_fields=False):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.casefold() in WITNESS_KEYS:
                require(False, "restricted structured field", where)
            # Only known schema field names enter logs. No user-supplied key text.
            field = k if re.fullmatch(r"[a-z_]{1,30}", k) else "entry"
            if verse_fields and k == "deity" and isinstance(v, str):
                witness.check(v, ids, where + ".deity", deity_label=True)
            else:
                scan_tree(v, ids, where + "." + field, witness, neutral or k == "source_issues")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            scan_tree(v, ids, f"{where}[{i}]", witness, neutral)
    elif isinstance(obj, str):
        witness.check(obj, ids, where, neutral)


def safe_ref(book, value):
    vid = packets.ref(book, value)
    if not ID.fullmatch(vid) or packets.book_of(vid) not in packets.ALL_BOOKS:
        raise ValueError("invalid source identifier")
    return vid


def chapter_inputs(paths, witness, loaded=None):
    expected_a, expected_b = Counter(), Counter()
    for p in paths:
        book = p.parent.name
        if book not in packets.MARKED_BOOKS or not re.fullmatch(r"ch\d+\.json", p.name):
            raise ValueError("invalid chapter input")
        chapter = int(p.stem[2:])
        obj = json.loads(p.read_text()) if loaded is None else loaded[p]
        if packets.part_b_kind(book, chapter) == "frame":
            unit = packets.bm.load_new(book)[1].get(chapter)
            require(unit is not None and set(obj["verses"]) == set(unit["verses"]),
                    "incomplete/extra canonical frame units", f"{book}/ch{chapter}")
        for k, v in obj["verses"].items():
            vid = safe_ref(book, k)
            scan_tree(v, (vid,), vid, witness, verse_fields=True)
        for i, link in enumerate(obj["links"]):
            ends = tuple(safe_ref(book, link[k]) for k in ("a", "b"))
            expected_a[(*ends, link["type"].lower())] += 1
            scan_tree(link, ends, f"{book}/ch{chapter}.links[{i}]", witness)
        for k, v in obj.items():
            if k not in {"links", "verses"}:
                location = f"{book}/ch{chapter}"
                scan_tree({k: v}, (f"{book}:{chapter}",), location, witness)
        expected_b.update((q["id"], q["fieldset"]) for q in packets.part_b_items(book, chapter, obj))
    return expected_a, expected_b


@lru_cache(None)
def legacy(book):
    field = {"siddhar": "seq", "kural": "verse", "naladiyar": "verse"}.get(book, "number")
    return {str(r[field]): r for r in records(CORE / (book + ".jsonl"))}


def exact_primary(corpus, vid, block):
    book, key = vid.split(":", 1)
    if book in packets.NODE_BOOKS:
        rec = legacy(book)[key]
        want = ["Tamil: " + " / ".join(rec["tamil"])]
        got = [s for s in block if s.startswith("Tamil:")]
        pope = rec.get("pope")
        if book in ("kural", "naladiyar") and pope:
            translation = pope.get("text") or pope.get("gloss") or " / ".join(pope.get("couplet", []))
            require([l for l in block if l.startswith("Pope:")] == ["Pope: " + translation],
                    "PD witness differs from source", vid)
    else:
        _, lines, _, _ = corpus.unit_text(vid)
        want = [f"{i:4} {s}" for i, s in lines]
        got = [s for s in block if re.match(r"^\s*\d+\s", s)]
    require(bool(want) and got == want, "missing/altered primary", vid)
    counts["source endpoint occurrences"] += 1


def packet_parts(lines):
    """Keep every nonblank line, including extra material between endpoint blocks."""
    prefix, markers, blocks = [], [], []
    block = None
    for line in lines:
        if line.startswith("# Part "):
            markers.append((line, len(blocks)))
            block = None
        elif line.startswith("## "):
            block = [line]
            blocks.append(block)
        elif block is not None:
            block.append(line)
        elif line:
            prefix.append(line)
    for block in blocks:
        while block and not block[-1]:
            block.pop()
    return prefix, markers, blocks


def check_header(number, rows, other_books, prefix, markers):
    a = [r for r in rows if r["part"] == "A"]
    b = [r for r in rows if r["part"] == "B"]
    where = f"packet_{number}"
    require(rows == a + b, "unexpected key section order", where)
    for section in (a, b):
        require([r["order"] for r in section] == list(range(1, len(section) + 1)), "key item order", where)
    brief = rows[0].get("brief") or packets.brief_of(rows[0]["book"], rows[0]["chapter"])
    kind = packets.packet_retag_kind(a, b)
    name = packets.PART_B_KEY.get(kind, "poems")
    heading = packets.PART_B_HEAD.get(kind, "POEM")
    topics = {"akam": "ullurai and iraicchi", "ethics": "domain, items, norm and the Pazhamozhi story",
              "narrative": "claims and echoes", "song": "voice, akam thinai and claims",
              "frame": "Tholkappiyam frame fields"}
    if brief == "tholkappiyam":
        require(all(row["kind"] == "calibration" and all(packets.book_of(row[k]) != "tholkappiyam"
                    for k in ("a", "b")) for row in a), "ineligible frame Part A item", where)
    expected_markers = []
    if a:
        expected_markers.append((f"# Part A: links ({len(a)})", 0))
    if b:
        expected_markers.append((f"# Part B: blind re-tag of {topics[kind]} ({len(b)} {name})", len(a)))
    require(markers == expected_markers, "unexpected section/order", where)
    brief_path = packets.BRIEF[brief]
    expected = [f"# Packet {number}", f"Follow {brief_path}. Read that brief before you start.",
                f"Part A: {len(a)} links. Part B: {len(b)} {name}.",
                f'Write one JSON object: {{"links": [one object per LINK, in order], '
                f'"{name}": [one object per {heading}, in order]}}, in the formats of {brief_path}.']
    if brief == "sangam" and other_books:
        specs = []
        for book in other_books:
            extra = ", or `paripadal:<song>:<start>-<end>` for a span of a song" if book == "paripadal" else ""
            specs.append(f"{packets.BOOK_NAME[book]} (`{book}:N`{extra})")
        expected.append("Besides the books the brief names, links here come from " + ", ".join(specs) +
                        ", marked with the same Sangam fields; grade them the same way.")
    require(prefix == expected, "unexpected grader instructions", where)
    return kind, {r[side] for r in a for side in ("a", "b")}


@lru_cache(maxsize=3)
def bharathi_edition_headings(source):
    """Printed Tamil headings of the three primary narrative witnesses."""
    if source not in {"pmuni0049", "pmuni0091", "pmuni0888"}:
        return frozenset()
    headings = set()
    with (ROOT / "data/text" / (source + ".txt")).open(encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if line.startswith("#"):
                headings.add(line.lstrip("#").strip())
            elif source == "pmuni0049" and 1552 <= n < 2500:
                numbered = re.fullmatch(r"[1-9]\.\s+(.+)", line.strip())
                if numbered:
                    headings.add(numbered[1])
    return frozenset(headings)


def printed_bharathi_title(title, record):
    return title == record.get("poem_title") and title in bharathi_edition_headings(record.get("source"))


def check_blind(row, block, corpus, kind, shown, witness):
    vid = safe_ref(row["book"], row["id"])
    require(row["fieldset"] == kind, "mixed Part B fieldsets", vid)
    require(vid not in shown or (kind == "akam" and row.get("reading_in_own_packet")), "blind overlap", vid)
    require(block == packets.part_b_lines(corpus, row, row["order"])[:-1],
            "Part B differs from source/context-only block", vid)
    context = ("WORK:", "HEADING:", "BOOK:", "BEFORE (context only;", "AFTER (context only;", "COLOPHON:")
    for line in block[1:]:
        require(PRIMARY_LINE.match(line) or line.startswith(context), "ineligible Part B line", vid)
        if line.startswith(("WORK:", "HEADING:", "BOOK:", "COLOPHON:")):
            metadata = line.partition(":")[2].strip()
            if row["book"] == "bharathi" and kind == "narrative" and line.startswith("BOOK:"):
                record = corpus.new_resolve(vid)[0]
                label, sep, title = metadata.partition(" | SECTION: ")
                if sep and printed_bharathi_title(title, record):
                    # A modern translation can repeat the original title. Verify the complete
                    # bibliographic field at the primary witness and still screen the book label.
                    metadata = label
                    counts["Part B bibliographic titles verified in printed Tamil headings"] += 1
            witness.check(metadata, (vid,), f"{vid}.PartB.metadata")
    title, primary, _, _ = corpus.unit_text(vid)
    require(block[0] == f"## {packets.PART_B_HEAD[kind]} {vid} ({title})", "Part B heading", vid)
    if kind == "frame":
        record, _, _, whole = corpus.new_resolve(vid)
        want = [f"## FRAME {vid} (Tholkappiyam, {record['iyal']})",
                *(f"{i:4} {line}" for i, line in enumerate(record["tamil"], 1))]
        require(whole and record["id"] == vid and block == want, "frame differs from the whole primary unit", vid)
    neighbors = []
    if kind == "narrative":
        before, after = corpus.context(vid)
        for side, member in (("BEFORE", before), ("AFTER", after)):
            if member:
                neighbors.append(f"{side} (context only; {member[0]}): {member[1]}")
    require([s for s in block if s.startswith(("BEFORE (", "AFTER ("))] == neighbors,
            "Part B context differs from source", vid)
    require(primary and [s for s in block if PRIMARY_LINE.match(s)] == [f"{i:4} {v}" for i, v in primary],
            "Part B primary", vid)
    counts["blind Part B blocks"] += 1
    return vid, kind


def check_link(row, block, corpus, witness, where):
    a, b = (safe_ref(packets.book_of(row[k]), row[k]) for k in ("a", "b"))
    preface = [f"## LINK {a} -> {b} type={row['type'].upper()}",
               f"Note: {row['note']}", f"Teaches: {row['teaches']}"]
    if "item" in row:
        preface.append(f"Item: {row['item']} (item {row['item']} of {a}'s marked items)")
    if "list_adds" in row:
        preface.append(f"List adds: {row['list_adds']}")
    if isinstance(row.get("gains"), dict):
        preface.append(f"Gains: epic side: {row['gains'].get('a')} | other side: {row['gains'].get('b')}")
    for field in ("note", "teaches", "list_adds", "gains", "item"):
        scan_tree(row.get(field), (a, b), f"{where}.{a}->{b}.{field}", witness)
    headers = [i for i, s in enumerate(block) if s.startswith("### ")]
    require(len(headers) == 2, "wrong link endpoint count", where)
    if len(headers) == 2:
        first, second = headers
        require(block[:first] == preface + [""] and block[second - 1] == "",
                "link fields or endpoint separator inconsistent", where)
        for vid, lines in ((a, block[first:second - 1]), (b, block[second:])):
            exact_primary(corpus, vid, lines)
            require(lines == corpus.block(vid), "endpoint differs from authorized block", vid)
            for line in lines[1:]:
                if PRIMARY_LINE.match(line) or line.startswith(("Pope:", "Tamil:")):
                    continue
                label, _, value = line.partition(": ")
                witness.check(value or line, (vid,), f"{where}.{vid}", line.startswith("FLAG "),
                              deity_label=label == "deity")
    counts["Part A links"] += 1
    return a, b, row["type"]


def check_packet(number, content, rows, other_books, corpus, witness, seen_a, seen_b):
    """Check exactly the rendered packet content, whether read from disk or awaiting publication."""
    where = f"packet_{int(number)}"
    prefix, markers, blocks = packet_parts(content.splitlines())
    require(len(blocks) == len(rows), "wrong block count", where)
    kind, shown = check_header(number, rows, other_books, prefix, markers)
    for row, block in zip(rows, blocks):
        if row["part"] == "B":
            seen_b[check_blind(row, block, corpus, kind, shown, witness)] += 1
        else:
            link = check_link(row, block, corpus, witness, where)
            if row["kind"] == "proposal":
                seen_a[link] += 1
    counts["packets"] += 1


def check_packet_set(key, names, read_packet, corpus, witness, seen_a, seen_b, other_books):
    by_packet = defaultdict(list)
    for row in key:
        by_packet[row["packet"]].append(row)
    require(set(names) == {f"packet_{i}.md" for i in by_packet}, "packet file set differs from key", "run")
    for number, rows in sorted(by_packet.items()):
        name = f"packet_{int(number)}.md"
        if name in names:
            check_packet(number, read_packet(name), rows, other_books, corpus, witness, seen_a, seen_b)


def check_run(path, corpus, witness, seen_a, seen_b, chapters):
    key = json.loads((path / "key.json").read_text())
    briefs = {r.get("brief") or packets.brief_of(r["book"], r["chapter"]) for r in key}
    other_books = sorted({p.parent.name for p in chapters
                          if packets.brief_of(p.parent.name, int(p.stem[2:])) in briefs} - set(packets.SANGAM))
    names = {p.name for p in path.glob("packet_*.md")}
    check_packet_set(key, names, lambda name: (path / name).read_text(encoding="utf-8"),
                     corpus, witness, seen_a, seen_b, other_books)


def check_coverage(expected_links, expected_blind, seen_links, seen_blind):
    require(seen_links == expected_links, "incomplete/extra proposed links", "chapters")
    require(seen_blind == expected_blind, "incomplete/extra eligible Part B items", "chapters")


def start_run():
    WitnessIndex.hits.cache_clear()
    WitnessIndex.near_hits.cache_clear()
    counts.clear()
    issues.clear()
    return WitnessIndex()


def report_issues():
    for category, location in sorted(issues):
        print(f"FAIL {category} at {location}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("chapters", nargs="+", type=Path)
    args = parser.parse_args()
    witness = start_run()
    expected_links, expected_blind = chapter_inputs(args.chapters, witness)
    counts["chapter files"] = len(args.chapters)
    corpus = packets.Corpus()
    seen_links, seen_blind = Counter(), Counter()
    keys = sorted(args.run.rglob("key.json"))
    require(bool(keys), "no key found", "run")
    for key in keys:
        check_run(key.parent, corpus, witness, seen_links, seen_blind, args.chapters)
    check_coverage(expected_links, expected_blind, seen_links, seen_blind)
    for label, n in counts.items():
        print(f"{label}: {n}")
    report_issues()
    print(f"{'FAIL' if issues else 'PASS'} | {len(issues)} disqualifying findings")
    return bool(issues)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError) as exc:
        # Exceptions from malformed input can include a private passage.
        sys.exit(f"FAIL | malformed input or unresolved primary ({type(exc).__name__})")
