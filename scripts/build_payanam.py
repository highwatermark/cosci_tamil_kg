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
  threads    concept -> indices of sound links joining two books' verses that both carry it
  roleThreads role -> concept -> [stops, link indices]: a thread whose every stop has the role in it
  roleWalks  role -> [stops, link indices]: the role itself followed from book to book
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
     "concepts": ["kaamam", "pirivu", "oodal", "karpu", "kaamanoy", "nenju", "kalaviyal"]},
    {"id": "man", "letter": "M", "en": "The man in love", "ta": "தலைவன்",
     "blurb": "The hero of the love poems: the meeting, the journey away for wealth or war, the heart he argues with, and the return.",
     "speak": r"^(?:The|A|Her) (?:man|hero|husband|lover|young man)\b",
     "about": r"\b(?:hero|husband|the man|her lover|the lover)\b",
     "concepts": ["kaamam", "pirivu", "kalaviyal", "nenju", "kaamanoy", "selvam"]},
    {"id": "friend", "letter": "F", "en": "The friend", "ta": "தோழி",
     "blurb": "The heroine's confidante, who speaks more Sangam love poems than anyone: she teases, warns, carries messages and pushes for marriage.",
     "speak": r"^(?:The|A|Her) (?:friend|confidante)\b",
     "about": r"\b(?:friend|friends|confidante)\b",
     "concepts": ["kalaviyal", "pirivu", "natpu", "kaamam", "oodal"]},
    {"id": "mother", "letter": "O", "en": "The mother", "ta": "தாய்",
     "blurb": "The mother and the foster-mother: worry for a daughter who has gone away with the man she loves, pride in a brave son, and the mother's love the devotional poets borrow.",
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

# Concepts whose Tamil word has a second sense that the tags sometimes follow (screened 2026-12-04;
# see docs/concept-sense-check.md). A verse tagged with one of these is set aside for that concept in
# the game when its reading uses the other sense and not the glossed one, so a thread never jumps
# senses. The Atlas tags themselves are unchanged.
def _w(words):
    return re.compile(r"\b(?:%s)\b" % words, re.I)


SENSE_GUARD = {
    "iravu": (_w("beg|begs|begging|beggar|beggars|ask|asks|asking|alms|petition|suppliants?|supplicants?|gifts?"), _w("night|nights|midnight|darkness")),
    "kaalam": (_w("timing|right time|seasons?|occasions?|opportunity|time to act|wait|waits|waiting|moment"), _w("day|days|night|nights|hours?|morning|evening|years|ages?")),
    "arul": (_w("compassion|kindness|kind|mercy|merciful|pity|living beings|creatures|tender|cruel|cruelty|kill|killing"), _w("god|lord|siva|shiva|divine|murugan|vishnu|deity|worship|devotees?")),
    "padai": (_w("army|armies|troops|forces|host|soldiers|warriors|ranks"), _w("weapons?|spears?|swords?|bows?|arrows?|blades?|discus|staff")),
    "uyir": (_w("life|lives|breath|alive|die|dies|death|dying|live"), _w("souls?|beings|creatures|living things")),
    "kalavu": (_w("theft|thief|thieves|steal|steals|stealing|stolen|rob|robbers?|goldsmith"), _w("tryst|lovers?|beloved|heroine|secret love|union")),
    "kudi": (_w("lineage|line|famil(?:y|ies)|birth|born|clan|ancestors?|house of|descent|noble"), _w("subjects|citizens|populace|tax|taxes")),
    "makkal": (_w("child|children|sons?|daughters?|infant|baby|offspring|womb|bore|birth|born|prince|princess|heir"), _w("people|subjects|citizens|mankind|humans?|human beings|populace|mortals")),
}

# Family view (on by default in the game): a verse, link note or epic scene summary that speaks of
# grown-up love, gore or drinking is marked, so the game keeps it out of quests and lists and hides
# its text until a grown-up turns family view off. Cautious by design: it hides some harmless ones.
ADULT = re.compile(
    r"\b(?:breasts?|bosoms?|nipples?|embrac\w*|lovemaking|love-making|making love|courtesans?|harlots?|"
    r"prostitut\w*|concubines?|mistress|naked|nude|nudity|lust|lusts|lustful|lusting|sex|sexual\w*|intercourse|"
    r"seduc\w*|adulter\w*|kiss\w*|thighs?|loins|genital\w*|union of lovers|lovers' union|sleeps? with|lies? with|"
    r"her lips|his lips|blood\w*|gore|corpses?|carcass\w*|behead\w*|entrails|guts|severed|slaughter\w*|"
    r"disembowel\w*|flesh-eating|eat(?:s|ing)? (?:the )?flesh|toddy|liquor|drunken\w*|drunkards?|intoxicat\w*|arrack|"
    r"other wom[ae]n(?:'s)?|another woman(?:'s)?|rival wi\w*|co-wi\w*|second wife|new wife|new wedding|new bride|"
    r"unfaithful\w*|infidelit\w*|philander\w*|womani[sz]\w*|faithless\w*|wed another|marry another|"
    r"bright-jewelled women|"
    # added after reading every role thread by hand: love poems that dwell on the body or the bed, other men's
    # wives, the widow's pyre, a wife told to be struck, courtesans named another way
    r"breast\w*|(?:his|her|man's|broad|soft|small) chest|girdle|soft bed|slept\b.*\bshoulders|spent sweetly|"
    r"shoulders? (?:for|as) (?:a )?(?:companion|pillow)|the day he took her|desire pressing|axe of desire|"
    r"desire rises|breaks her restraint|door of restraint|menses|menstru\w*|(?:another|other) man's wife|"
    r"neighbou?r's wife|another's wife|others' wives|other men's wives|strike me|capture men|straying wives|"
    r"pyre|long fire)\b",
    re.I)
ADULT_CONCEPTS = ["punarchi", "parathai", "varaivinmagalir", "kal", "piranil", "kaimmai"]
# Read by hand and found suitable, though the word list catches them (a god and his consort).
ADULT_ALLOW = {"ar:4034"}
# Read by hand and hidden, though the word list misses them: a girl described by her body and waist; the god as a
# visitor with many homes; a night visit; her warmth in the cold season.
ADULT_DENY = {"nt:8", "ar:pathigam:2.99", "ai:229", "ku:376"}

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

    verses, links, book_file, chapters = {}, [], {}, {}
    for fi, name in enumerate(files):
        part = load_part(name)
        chapters.update(part.get("chapters", {}))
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

    off_sense = {}
    for vid, v in verses.items():
        for c in v.get("c") or []:
            if c in SENSE_GUARD:
                keep, other = SENSE_GUARD[c]
                r = v.get("r") or ""
                if other.search(r) and not keep.search(r):
                    off_sense.setdefault(c, []).append(vid)
    off = {c: set(ids) for c, ids in off_sense.items()}

    def carries(vid, c):
        return c in (verses[vid].get("c") or []) and vid not in off.get(c, ())

    adult_v = {vid for vid, v in verses.items()
               if vid in ADULT_DENY or (vid not in ADULT_ALLOW
                                        and (ADULT.search(v.get("r") or "") or ADULT.search(v.get("n") or "")))}
    notes = {}
    for name in files:
        for l in load_part(name)["links"]:
            notes[(l["a"], l["b"])] = l.get("note") or ""
    adult_l = [i for i, (a, b, t, g, fi) in enumerate(links)
               if a in adult_v or b in adult_v or ADULT.search(notes.get((a, b), ""))]
    adult_ch = sorted(c for c, ch in chapters.items() if ADULT.search(ch.get("theme") or ""))

    # concept threads: for each concept, the sound links between two verses in different books that
    # both carry it, as indices into the links list. A quest walks one of these chains.
    threads = {}
    for i, (a, b, t, g, fi) in enumerate(links):
        if g != "sound" or book_of(a) == book_of(b):
            continue
        for c in set(verses[a].get("c") or []) & set(verses[b].get("c") or []):
            if carries(a, c) and carries(b, c):
                threads.setdefault(c, []).append(i)

    # role threads: under a role, a thread stops only on verses where that role is present (at the centre or
    # named), so the game never asks you to read a verse "as the mother" when she is not in it. Planned here,
    # with the family filter applied, so the game and the checks see the same routes.
    adult_l_set = set(adult_l)

    def present(vid, letter):
        return letter.lower() in lens.get(vid, "").lower()

    def plan(edges, bonus, min_stops):
        adj = {}
        for i in edges:
            a, b = links[i][0], links[i][1]
            adj.setdefault(a, []).append((b, i))
            adj.setdefault(b, []).append((a, i))
        best, best_score, budget = None, -1, [60000]

        def dfs(path, used, books, score):
            budget[0] -= 1
            if budget[0] < 0:
                return
            nonlocal best, best_score
            sc = len(path) * 10 + score
            if sc > best_score:
                best_score, best = sc, (path[:], used[:])
            if len(path) >= 7:
                return
            for w, i in adj.get(path[-1], []):
                wb = book_of(w)
                if wb in books:
                    continue
                path.append(w); used.append(i); books.add(wb)
                dfs(path, used, books, score + bonus(w))
                path.pop(); used.pop(); books.discard(wb)

        starts = sorted(adj, key=lambda s: (-bonus(s), -len(adj[s]), s))
        for s in starts[:80]:
            if budget[0] < 0:
                break
            dfs([s], [], {book_of(s)}, bonus(s) * 1.5)
        return best if best and len(best[0]) >= min_stops else None

    sound_cross = [i for i, (a, b, t, g, fi) in enumerate(links)
                   if g == "sound" and book_of(a) != book_of(b) and i not in adult_l_set]
    role_threads, role_walks = {}, {}
    for role in ROLES:
        L = role["letter"]
        rc = set(role["concepts"])

        def bonus(vid, L=L, rc=rc):
            code = lens.get(vid, "")
            return (4 if L in code else 2 if L.lower() in code else 0) + (1 if rc & set(verses[vid].get("c") or []) else 0)
        mine = {}
        for c, idx in threads.items():
            if c in ADULT_CONCEPTS:
                continue
            edges = [i for i in idx if i not in adult_l_set and present(links[i][0], L) and present(links[i][1], L)]
            th = plan(edges, bonus, 3) if edges else None
            if th:
                mine[c] = [th[0], th[1]]
        role_threads[role["id"]] = mine
        walk_edges = [i for i in sound_cross if present(links[i][0], L) and present(links[i][1], L)]
        w = plan(walk_edges, bonus, 2)
        if w:
            role_walks[role["id"]] = [w[0], w[1]]

    concept_books = {}
    for vid, v in verses.items():
        for c in v.get("c") or []:
            if not carries(vid, c):
                continue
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
        "threads": threads, "roleThreads": role_threads, "roleWalks": role_walks,
        "offSense": {c: sorted(ids) for c, ids in sorted(off_sense.items())},
        "adult": {"verses": sorted(adult_v), "links": adult_l, "chapters": adult_ch, "concepts": ADULT_CONCEPTS},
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
        rt = role_threads[r["id"]]
        print("  %-8s %2d role threads, walk of %d books" % (r["id"], len(rt), len(role_walks.get(r["id"], [[]])[0])))
    for r in ROLES:
        rb = role_books[r["id"]]
        print("  %-8s centre %5d  appears %5d  concerns %5d" % (r["id"], sum(v[0] for v in rb.values()),
              sum(v[1] for v in rb.values()), sum(v[2] for v in rb.values())))


if __name__ == "__main__":
    main()
