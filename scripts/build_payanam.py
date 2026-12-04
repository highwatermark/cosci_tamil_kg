#!/usr/bin/env python3
"""Build site/payanam/payanam-data.json, the map and index behind Payanam, the traversal game.

    python3 -I scripts/build_payanam.py

Everything comes from the published Atlas shards in viz/ (already filtered for public display) and
site/payanam/layout.json (star-map positions). Nothing here invents a reading: landmark cards and
role lenses quote the graph's own readings and grades. The game loads the Atlas shards themselves
for verse text when a player enters a book.

Output:
  books      id, names, group, verse count, map position, shard file
  bridges    every pair of books with graded links between them, counted by grade
  links      every graded link, compact: a|b|type|grade|shard
  roles      the characters a player can take, with how each one is read from the verses
  lens       verse id -> role letters (upper case: the role is at the centre; lower case: it appears)
  roleBooks  role -> book -> [at the centre, appears, concerns]
  concepts   id -> [tamil, gloss]; conceptBooks: concept -> book -> verse count
  landmarks  the eight illustrated stops, each a verse and one of its sound links
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIZ = ROOT / "viz"
OUT = ROOT / "site" / "payanam" / "payanam-data.json"
LAYOUT = ROOT / "site" / "payanam" / "layout.json"


def load_core():
    text = (VIZ / "data_core.js").read_text(encoding="utf-8")
    kg_src, files_src = text.split("\nwindow.KG_FILES = ", 1)
    kg = json.loads(kg_src.removeprefix("window.KG = ").rstrip().rstrip(";"))
    files = json.loads(files_src.strip().rstrip(";"))
    return kg, files


def load_part(name):
    text = (VIZ / name).read_text(encoding="utf-8")
    head = "(window.KG_PARTS = window.KG_PARTS || []).push("
    if not text.startswith(head):
        raise SystemExit("%s does not start with the KG_PARTS push" % name)
    return json.loads(text[len(head):].rstrip().rstrip(";").rstrip(")"))


# The characters of the books. A role is "at the centre" when the graph's reading opens with that person
# (speaking or acting), and
# "appears" when the reading names it. Concerns are the concepts that belong to the role's world.
ROLES = [
    {"id": "king", "letter": "K", "en": "The king", "ta": "அரசன்",
     "blurb": "Rule, the straight and the bent sceptre, war, gifts and the realm, as the kings of the epics, the Puram poems and the Kural's chapters on kingship see them.",
     "speak": r"^(?:The|A) (?:king|ruler|chieftain)\b",
     "about": r"\b(?:king|kings|king's|ruler|rulers|chieftain|chieftains|monarch|sceptre)\b",
     "concepts": ["arasu", "vendhan", "sengol", "kodungol", "naduvu", "padai", "maram", "naadu", "eegai", "pugazh"]},
    {"id": "citizen", "letter": "C", "en": "The citizen", "ta": "குடிமகன்",
     "blurb": "The householder's world: virtue, guests, farming, giving, friendship and gratitude. The citizen seldom speaks in these books, so this lens follows the household and its concerns.",
     "speak": r"^(?:The|A) (?:householder|farmer|townsman|citizen|townspeople)\b",
     "about": r"\b(?:householder|householders|household|farmer|farmers|ploughman|ploughmen|guest|guests|townspeople|citizens?)\b",
     "concepts": ["aram", "eegai", "virundhu", "uzhavu", "natpu", "nanri", "makkal", "sutram", "ozhukkam"]},
    {"id": "woman", "letter": "W", "en": "The woman in love", "ta": "தலைவி",
     "blurb": "The heroine of the love poems: secret love, waiting, the quarrel that love enjoys, longing and the steadfast wife.",
     "speak": r"^(?:The|A|His) (?:woman|heroine|wife|girl|young woman|bride|beloved)\b",
     "about": r"\b(?:heroine|wife|the woman|a woman|the girl|his beloved)\b",
     "concepts": ["kaamam", "pirivu", "oodal", "karpu", "kaamanoy", "nenju", "kalaviyal", "punarchi"]},
    {"id": "man", "letter": "M", "en": "The man in love", "ta": "தலைவன்",
     "blurb": "The hero of the love poems: the meeting, the journey away for wealth or war, the heart he argues with, and the return.",
     "speak": r"^(?:The|A|Her) (?:man|hero|husband|lover|young man)\b",
     "about": r"\b(?:hero|husband|the man|her lover|the lover)\b",
     "concepts": ["kaamam", "pirivu", "kalaviyal", "punarchi", "nenju", "kaamanoy", "selvam"]},
    {"id": "friend", "letter": "F", "en": "The friend", "ta": "தோழி",
     "blurb": "The heroine's confidante, who speaks more Sangam love poems than anyone: she teases, warns, carries messages and pushes for marriage.",
     "speak": r"^(?:The|A|Her) (?:friend|confidante)\b",
     "about": r"\b(?:friend|friends|confidante)\b",
     "concepts": ["kalaviyal", "pirivu", "natpu", "kaamam", "oodal"]},
    {"id": "mother", "letter": "O", "en": "The mother", "ta": "தாய்",
     "blurb": "The mother and the foster-mother: worry for a daughter who has eloped, pride in a son at war, and the mother's love the devotional poets borrow.",
     "speak": r"^(?:The|A|Her|His) (?:mother|foster-mother|foster mother|nurse)\b",
     "about": r"\b(?:mother|mothers|foster-mother|foster mother)\b",
     "concepts": ["makkal", "anbu", "acham", "pirivu"]},
    {"id": "father", "letter": "P", "en": "The father", "ta": "தந்தை",
     "blurb": "The heroine's father who guards the house, the father who sends a son to war, the fathers of the epic heroes. The books mostly speak about him rather than let him speak. In the hymns 'Father' is usually the god, so this lens reads only the Sangam, ethics and epic books and Bharathi.",
     "speak": r"^(?:The|A|Her|His) (?:father|foster-father)\b",
     "about": r"\b(?:father|fathers|father's|foster-father)\b",
     "groups": ["ettuthogai_akam", "ettuthogai_puram", "pattupattu", "ethics", "kilkanakku_akam", "epics_great", "epics_minor"],
     "books": ["bharathi"],
     "concepts": ["makkal", "maram", "kalvi", "pugazh", "selvam"]},
    {"id": "poet", "letter": "B", "en": "The poet", "ta": "புலவர்",
     "blurb": "The bards and poets inside the poems: singing a patron's praise, asking for gifts, and in the hymns, speaking for themselves.",
     "speak": r"^(?:The|A) (?:bard|minstrel|poet|poetess|singer|panan)\b",
     "about": r"\b(?:bard|bards|minstrel|minstrels|panan|poets)\b",
     "concepts": ["pugazh", "eegai", "kalvi", "azhagu"]},
    {"id": "devotee", "letter": "D", "en": "The devotee", "ta": "அடியார்",
     "blurb": "The servant of the god in the hymns: service, grace, the feet of the lord and the company of other devotees.",
     "speak": r"^(?:The|A) (?:devotee|servant|saint)\b",
     "about": r"\b(?:devotee|devotees|servants of)\b",
     "concepts": ["paththi", "adiyaar", "thondu", "thiruvarul", "vazhipaadu", "thiruvadi"]},
]

# The eight illustrated stops. Each is a verse and one of its sound links; the readings are the graph's.
LANDMARKS = [
    ("ku:95", "k:1088", "01_landscape_heart.jpg", "Water and fire",
     "A waterfall on a flowered slope sets the scene; the point is in the last lines."),
    ("pn:192", "k:379", "02_kinship_giving.jpg", "Every town is ours",
     "A life moves by its order, like a raft carried down a roaring river."),
    ("k:423", "t:59", "03_discernment.jpg", "Seeing what is true",
     "Whoever says it, understanding looks for the substance."),
    ("si:5:135-140", "k:559", "04_moral_order.jpg", "The bent sceptre",
     "When justice bends, the Kural withholds the rain and the epic's image weeps."),
    ("t:440", "tvs:484", "05_inner_alchemy.jpg", "One clay, many vessels",
     "Many vessels from one clay; one eye that sees everything but itself."),
    ("dp:2649", "ar:4034", "06_devotion_garland.jpg", "A garland of words",
     "An Alvar and Vallalar, centuries apart, both garland the lord with words."),
    ("bh:vinayagar:21", "k:211", "07_compassion_rain.jpg", "What do we owe the rain?",
     "Bharathi asks the giver what the receivers can do in return."),
    (None, None, "08_grammar_astrolabe.jpg", "The grammar around it all",
     "The Tholkappiyam has no literary links: it is the grammar the poems are read by."),
]

TYPES = ["agrees", "develops", "qualifies", "tension", "same_image", "parallel_domain"]
GRADES = ["sound", "weak", "forced", "wrong"]


def main():
    kg, files = load_core()
    layout = json.loads(LAYOUT.read_text(encoding="utf-8"))
    books_meta = kg["books"]
    prefix_book = {m["prefix"]: b for b, m in books_meta.items()}
    prefixes = sorted(prefix_book, key=len, reverse=True)

    def book_of(vid):
        for p in prefixes:
            if vid.startswith(p + ":"):
                return prefix_book[p]
        raise SystemExit("no book for verse id %s" % vid)

    verses, links, book_file = {}, [], {}
    for fi, name in enumerate(files):
        part = load_part(name)
        for vid, v in part["verses"].items():
            verses[vid] = v
            book_file[v["book"]] = fi
        for l in part["links"]:
            links.append((l["a"], l["b"], l["type"], l["grade"], fi))

    # every book on the map, with its shard
    books = []
    for b, m in books_meta.items():
        if b not in layout["books"]:
            raise SystemExit("layout.json has no position for %s" % b)
        x, y, r = layout["books"][b]
        books.append({"id": b, "name": m["name"], "ta": m["tamil"], "group": m["group"],
                      "groupName": kg["groups"][m["group"]]["name"], "prefix": m["prefix"],
                      "unit": m.get("unit") or "verses", "verses": m["verses"], "x": x, "y": y, "r": r,
                      "color": layout["groups"][m["group"]], "file": book_file.get(b)})

    # bridges between books, counted by grade
    pair = {}
    for a, b, t, g, fi in links:
        ba, bb = sorted((book_of(a), book_of(b)))
        if ba == bb:
            continue
        pair.setdefault((ba, bb), [0, 0, 0, 0])[GRADES.index(g)] += 1
    bridges = [[a, b, *c] for (a, b), c in sorted(pair.items())]

    for a, b, t, g, fi in links:
        if t not in TYPES or g not in GRADES:
            raise SystemExit("unexpected link type or grade: %s %s" % (t, g))
    link_rows = "\n".join("%s|%s|%d|%d|%d" % (a, b, TYPES.index(t), GRADES.index(g), fi) for a, b, t, g, fi in links)

    # role lenses
    concepts = kg["concepts"]
    for role in ROLES:
        missing = [c for c in role["concepts"] if c not in concepts]
        if missing:
            raise SystemExit("role %s names unknown concepts %s" % (role["id"], missing))
    compiled = [(r, re.compile(r["speak"], re.I), re.compile(r["about"], re.I), set(r["concepts"])) for r in ROLES]
    books_group = {b: m["group"] for b, m in books_meta.items()}

    def in_scope(role, book):
        """A role with groups or books reads only those books (the father: not the hymns, where 'Father' is the god)."""
        if "groups" not in role and "books" not in role:
            return True
        return books_group[book] in role.get("groups", []) or book in role.get("books", [])
    lens, role_books = {}, {r["id"]: {} for r in ROLES}
    for vid, v in verses.items():
        reading = v.get("r") or ""
        code = ""
        for role, sp, ab, cs in compiled:
            counts = role_books[role["id"]].setdefault(v["book"], [0, 0, 0])
            if not in_scope(role, v["book"]):
                continue
            if sp.search(reading):
                code += role["letter"]
                counts[0] += 1
            elif ab.search(reading):
                code += role["letter"].lower()
                counts[1] += 1
            if cs.intersection(v.get("c") or []):
                counts[2] += 1
        if code:
            lens[vid] = code

    concept_books = {}
    for v in verses.values():
        for c in v.get("c") or []:
            concept_books.setdefault(c, {}).setdefault(v["book"], 0)
            concept_books[c][v["book"]] += 1

    # landmarks: the graph's own readings and the link's own grade and note
    link_by_pair = {}
    note_by_pair = {}
    for fi, name in enumerate(files):
        for l in load_part(name)["links"]:
            link_by_pair[(l["a"], l["b"])] = l
    landmarks = []
    for vid, other, img, title, line in LANDMARKS:
        if not (ROOT / "site/payanam/img" / img).is_file():
            raise SystemExit("missing illustration %s" % img)
        if vid is None:
            landmarks.append({"verse": None, "book": "tholkappiyam", "img": img, "title": title, "line": line})
            continue
        l = link_by_pair.get((vid, other)) or link_by_pair.get((other, vid))
        if not l or l["grade"] != "sound":
            raise SystemExit("landmark link %s - %s is not a sound link" % (vid, other))
        landmarks.append({"verse": vid, "book": book_of(vid), "other": other, "otherBook": book_of(other),
                          "type": l["type"], "img": img, "title": title, "line": line})

    index = json.loads((ROOT / "kg/groups/index.json").read_text(encoding="utf-8"))
    fields = index.get("grammar", {}).get("frame_fields", {})

    data = {
        "source": "Built by scripts/build_payanam.py from the published Atlas shards in viz/.",
        "files": files, "types": TYPES, "grades": GRADES,
        "groups": {g: {"name": kg["groups"][g]["name"], "color": layout["groups"][g]} for g in kg["groups"]},
        "books": books, "bridges": bridges, "links": link_rows,
        "roles": [{k: r[k] for k in ("id", "letter", "en", "ta", "blurb", "concepts")} for r in ROLES],
        "lens": lens, "roleBooks": role_books,
        "concepts": {c: [v["tamil"], v["gloss"]] for c, v in concepts.items()},
        "conceptBooks": concept_books,
        "landmarks": landmarks,
        "totals": {"books": len(books), "verses": sum(1 for v in verses.values() if v["book"] != "tholkappiyam"),
                   "grammarUnits": sum(1 for v in verses.values() if v["book"] == "tholkappiyam"),
                   "links": len(links), "sound": sum(1 for l in links if l[3] == "sound"),
                   "grammarAgreed": fields.get("published")},
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    t = data["totals"]
    print("wrote %s: %.0f KB; %d books, %d verses, %d grammar units, %d links (%d sound), %d bridges, %d lens entries"
          % (OUT.relative_to(ROOT), OUT.stat().st_size / 1024, t["books"], t["verses"], t["grammarUnits"],
             t["links"], t["sound"], len(bridges), len(lens)))
    for r in ROLES:
        rb = role_books[r["id"]]
        print("  %-8s centre %5d  appears %5d  concerns %5d" % (r["id"], sum(v[0] for v in rb.values()),
              sum(v[1] for v in rb.values()), sum(v[2] for v in rb.values())))


if __name__ == "__main__":
    main()
