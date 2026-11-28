"""Keep modern witness interpretations out of grading packets and public literary annotations.

Use public_note on editorial prose, never to rewrite a primary verse or its metadata.
Public readings can replace a legacy reading that depended on a restricted witness.
The source records and the historians' original grading decisions stay available locally.
"""
from functools import lru_cache
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
# These are commentator names in interpreted prose. Short divine names such as Shanmuga
# belong to the poems and are distinct from Sundara Shanmuganar.
COMMENTATOR = re.compile(
    r"\b(?:shanmuganar|sanmuganar|caṇmukaṉār|shaṇmuganār|sundara\s+shanmuganar|"
    r"kalaignar|kalaingar|kalainjar|karunanidhi|karunanithi|ram[ai][ -]?bharat[hiy]+|"
    r"ramachandr[ae]n|(?:s|ch)engalvar[aā]ya(?:n)?(?:\s+pillai)?|"
    r"mahadeva\s+mudaliar|george\s+(?:l\.\s*)?hart)\b|"
    r"சண்முகனார்|கலைஞர்|கருணாநிதி|ராமபாரதி|செங்கல்வராய",
    re.IGNORECASE,
)
HART = re.compile(r"\bHart\b|\bhart['’]s\b")
MUDALIAR = re.compile(r"\bmudaliy?ar\b", re.IGNORECASE)
NALA_ATTRIBUTION = re.compile(r"\b(?:commentators?|commentar(?:y|ies)|glossators?)\b|உரையாசிரிய|உரைகார", re.IGNORECASE)
WORDS = re.compile(r"[a-z]+(?:'[a-z]+)?|[\u0b80-\u0bff]+")
FIELDS = {"tiruvasagam": ("hart",), "avvaiyar": ("ramabharathi", "shanmuganar"),
          "naladiyar": ("mudaliar", "shanmuganar"), "kural": (),
          "commentaries": ("kalaignar",), "thirumurai": ("hart", "sundara_shanmuganar")}


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def fragments(value):
    words = WORDS.findall(unicodedata.normalize("NFC", value).casefold().replace("’", "'"))
    return zip(*(words[i:] for i in range(12)))


@lru_cache(None)
def witness_fragments():
    restricted = set()
    originals = set()
    for book, fields in FIELDS.items():
        with (ROOT / "kg" / "core" / (book + ".jsonl")).open(encoding="utf-8") as source:
            for line in source:
                record = json.loads(line)
                originals.update(fragments(" ".join(strings(record.get("tamil")))))
                for field in fields:
                    for passage in strings(record.get(field)):
                        restricted.update(fragments(passage))
    return restricted - originals


def public_passage(value, book=None):
    """Whether editorial text can be printed. Catalogue references and primary lines are separate."""
    if not value:
        return True
    normalized = unicodedata.normalize("NFKC", value)
    if COMMENTATOR.search(normalized) or HART.search(normalized):
        return False
    if book == "naladiyar" and NALA_ATTRIBUTION.search(normalized):
        return False
    if book in (None, "naladiyar") and MUDALIAR.search(normalized):
        return False
    return not any(part in witness_fragments() for part in fragments(normalized))


def public_note(value, book=None):
    return value if public_passage(value, book) else ""


@lru_cache(None)
def public_annotations():
    return json.loads((ROOT / "kg/themes/public_annotations.json").read_text(encoding="utf-8"))


def public_reading(verse_id, reading):
    """An independently authored replacement when a legacy reading contains restricted exegesis."""
    reading = public_annotations().get(verse_id, {}).get("reading", reading)
    if not public_passage(reading, verse_id.partition(":")[0]):
        raise ValueError(f"{verse_id} needs a public reading from its Tamil")
    return reading


def public_nuance(verse_id, value):
    """Omit an interpretation whose only verified local source is a restricted witness."""
    if "nuance" in public_annotations().get(verse_id, {}).get("withhold_fields", []):
        return ""
    return public_note(value, verse_id.partition(":")[0])
