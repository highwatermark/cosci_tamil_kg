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
    {"id": "king", "letter": "K", "en": "The king", "ta": "அரசன்", "img": "role_king.jpg",
     "blurb": "Rule, the straight and the bent sceptre, war, gifts and the realm, as the kings of the epics, the Puram poems and the Kural's chapters on kingship see them.",
     "speak": r"^(?:The|A) (?:king|ruler|chieftain)\b",
     "about": r"\b(?:king|kings|king's|ruler|rulers|chieftain|chieftains|monarch|sceptre)\b",
     "concepts": ["arasu", "vendhan", "sengol", "kodungol", "naduvu", "padai", "maram", "naadu", "eegai", "pugazh"]},
    {"id": "citizen", "letter": "C", "en": "The citizen", "ta": "குடிமகன்", "img": "role_citizen.jpg",
     "blurb": "The householder's world: virtue, guests, farming, giving, friendship and gratitude. The citizen seldom speaks in these books, so this lens follows the household and its concerns.",
     "speak": r"^(?:The|A) (?:householder|farmer|townsman|citizen|townspeople)\b",
     "about": r"\b(?:householder|householders|household|farmer|farmers|ploughman|ploughmen|guest|guests|townspeople|citizens?)\b",
     "concepts": ["aram", "eegai", "virundhu", "uzhavu", "natpu", "nanri", "makkal", "sutram", "ozhukkam"]},
    {"id": "woman", "letter": "W", "en": "The woman in love", "ta": "தலைவி", "img": "role_woman.jpg",
     "blurb": "The heroine of the love poems: secret love, waiting, the quarrel that love enjoys, longing and the steadfast wife.",
     "speak": r"^(?:The|A|His) (?:woman|heroine|wife|girl|young woman|bride|beloved)\b",
     "about": r"\b(?:heroine|wife|the woman|a woman|the girl|his beloved)\b",
     "concepts": ["kaamam", "pirivu", "oodal", "karpu", "kaamanoy", "nenju", "kalaviyal"]},
    {"id": "man", "letter": "M", "en": "The man in love", "ta": "தலைவன்", "img": "role_man.jpg",
     "blurb": "The hero of the love poems: the meeting, the journey away for wealth or war, the heart he argues with, and the return.",
     "speak": r"^(?:The|A|Her) (?:man|hero|husband|lover|young man)\b",
     "about": r"\b(?:hero|husband|the man|her lover|the lover)\b",
     "concepts": ["kaamam", "pirivu", "kalaviyal", "nenju", "kaamanoy", "selvam"]},
    {"id": "friend", "letter": "F", "en": "The friend", "ta": "தோழி", "img": "role_friend.jpg",
     "blurb": "The heroine's confidante, who speaks more Sangam love poems than anyone: she teases, warns, carries messages and pushes for marriage.",
     "speak": r"^(?:The|A|Her) (?:friend|confidante)\b",
     "about": r"\b(?:friend|friends|confidante)\b",
     "concepts": ["kalaviyal", "pirivu", "natpu", "kaamam", "oodal"]},
    {"id": "mother", "letter": "O", "en": "The mother", "ta": "தாய்", "img": "role_mother.jpg",
     "blurb": "The mother and the foster-mother: worry for a daughter who has gone away with the man she loves, pride in a brave son, and the mother's love the devotional poets borrow.",
     "speak": r"^(?:The|A|Her|His) (?:mother|foster-mother|foster mother|nurse)\b",
     "about": r"\b(?:mother|mothers|foster-mother|foster mother)\b",
     "concepts": ["makkal", "anbu", "acham", "pirivu"]},
    {"id": "father", "letter": "P", "en": "The father", "ta": "தந்தை", "img": "role_father.jpg",
     "blurb": "The heroine's father who guards the house, the father who sends a son to war, the fathers of the epic heroes. The books mostly speak about him rather than let him speak. In the hymns 'Father' is usually the god, so this lens reads only the Sangam, ethics and epic books and Bharathi.",
     "speak": r"^(?:The|A|Her|His) (?:father|foster-father)\b",
     "about": r"\b(?:father|fathers|father's|foster-father)\b",
     "groups": ["ettuthogai_akam", "ettuthogai_puram", "pattupattu", "ethics", "kilkanakku_akam", "epics_great", "epics_minor"],
     "books": ["bharathi"],
     "concepts": ["makkal", "maram", "kalvi", "pugazh", "selvam"]},
    {"id": "poet", "letter": "B", "en": "The poet", "ta": "புலவர்", "img": "06_devotion_garland.jpg",
     "blurb": "The bards and poets inside the poems: singing a patron's praise, asking for gifts, and in the hymns, speaking for themselves.",
     "speak": r"^(?:The|A) (?:bard|minstrel|poet|poetess|singer|panan)\b",
     "about": r"\b(?:bard|bards|minstrel|minstrels|panan|poets)\b",
     "concepts": ["pugazh", "eegai", "kalvi", "azhagu"]},
    {"id": "devotee", "letter": "D", "en": "The devotee", "ta": "அடியார்", "img": "role_devotee.jpg",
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

# Concepts whose Tamil word has a second sense (docs/concept-sense-check.md). The Atlas tags were
# corrected by a blind sense wave (kg/themes/sangam_grading/sense1): a tag moved only where all three
# readers agreed. What remains is held here: a verse still carrying one of these tags is set aside for
# that concept in the game when at least two of the three readers said the verse is not about the
# tag's own sense (contested queue), or all three said so but the tag could not move (held), so a
# thread never jumps senses.
SENSE_WAVES = ROOT / "kg/themes/sangam_grading"


def sense_holds():
    holds = {}
    q = SENSE_WAVES / "contested" / "sense-queue.json"
    for x in json.loads(q.read_text(encoding="utf-8")) if q.exists() else []:
        if sum("A" not in x[r] for r in ("m", "g1", "g2")) >= 2:
            holds.setdefault(x["concept"], set()).add(x["id"])
    for pub in sorted(SENSE_WAVES.glob("sense*/publication.json")):
        for x in json.loads(pub.read_text(encoding="utf-8"))["held"]:
            if "A" not in x["answer"]:
                holds.setdefault(x["concept"], set()).add(x["id"])
    return holds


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
# Patikam preface of Silappathikaram: mentions Kannaki's legend ("one-breasted woman") as the epic's moral frame.
ADULT_CH_ALLOW = {"si:1"}
# Read by hand and hidden, though the word list misses them: a girl described by her body and waist; the god as a
# visitor with many homes; a night visit; her warmth in the cold season.
ADULT_DENY = {"nt:8", "ar:pathigam:2.99", "ai:229", "ku:376"}

# Chronological eras across 2,000 years of Tamil literature (approximate scholarly consensus ranges).
ERAS = [
    {"id": "sangam",      "label": "Sangam & Grammar",       "short": "Sangam",       "span": "c. 1st c. BCE – 3rd c. CE"},
    {"id": "post_sangam", "label": "Post-Sangam Ethics",     "short": "Ethics",       "span": "c. 4th – 6th c. CE"},
    {"id": "epics_early", "label": "Twin Great Epics",       "short": "Twin Epics",   "span": "c. 5th – 6th c. CE"},
    {"id": "bhakti",      "label": "Bhakti & Early Mystic",  "short": "Bhakti",       "span": "c. 6th – 11th c. CE"},
    {"id": "epics_late",  "label": "Later Epics & Siddhars", "short": "Later",        "span": "c. 9th – 17th c. CE"},
    {"id": "modern",      "label": "Modern Tamil Dawn",      "short": "Modern",       "span": "19th – 20th c. CE"},
]

# Group-level timeline & literary context grounded in docs/corpus-groups.md
GROUP_TIMELINE = {
    "grammar":               (0,  -50, "c. 1st c. BCE – 3rd c. CE", "Classical Grammar",
                              "The theory of Tamil letters, words, and poetic meaning — the frame every classical poem is read by."),
    "ettuthogai_akam":       (0,  150, "c. 1st – 3rd c. CE",        "Sangam · Eight Anthologies (Akam)",
                              "Inner life of love, longing, and waiting, read through the five Tamil landscapes (thinai)."),
    "ettuthogai_puram":      (0,  160, "c. 1st – 3rd c. CE",        "Sangam · Eight Anthologies (Puram)",
                              "Outer life: kings, generosity, war, fame, grief, and universal human kinship."),
    "pattupattu":            (0,  210, "c. 2nd – 3rd c. CE",        "Sangam · Ten Idylls",
                              "Long guide poems leading bards to royal patrons, ancient cities, and the hills of Murugan."),
    "ettuthogai_devotional": (0,  320, "c. 3rd – 5th c. CE",        "Late Sangam · Musical Hymns",
                              "Early devotional songs celebrating Murugan, Thirumal, and the festive Vaigai river."),
    "ethics":                (1,  520, "c. 4th – 7th c. CE",        "Pathinenkilkanakku · Ethics",
                              "Short didactic verses weighing virtue, conduct, friendship, learning, and impermanence."),
    "kilkanakku_akam":       (1,  540, "c. 5th – 6th c. CE",        "Pathinenkilkanakku · Akam",
                              "Classical landscape love poetry distilled into brief post-Sangam stanzas."),
    "epics_great":           (2,  520, "c. 5th – 10th c. CE",       "Five Great Epics · ஐம்பெருங்காப்பியங்கள்",
                              "Justice, karma, and renunciation carried in sweeping Tamil narrative epics."),
    "epics_minor":           (4, 1050, "c. 9th – 12th c. CE",       "Five Minor Epics · Jain",
                              "Jain narrative and philosophical debate epics examining karma, non-violence, and doctrine."),
    "devotional":            (3,  900, "c. 6th – 17th c. CE",       "Mystic & Siddhar",
                              "Inner divinity, yoga, breath, and outspoken critique of outer ritual."),
    "thirumurai":            (3,  860, "c. 7th – 11th c. CE",       "Thirumurai · Nayanmars",
                              "Saiva devotional hymns of surrender, melting love, and sacred Tamil shrines."),
    "prabandham":            (3,  780, "c. 6th – 9th c. CE",        "Divya Prabandham · Twelve Alvars",
                              "Vaishnava devotional hymns adapting classical Sangam love imagery to address the divine."),
    "vallalar":              (5, 1855, "19th c. CE (1823–1874)",    "Vallalar · Thiruvarutpa",
                              "Songs of universal compassion (jeeva karunyam), boundless grace-light, and equality beyond caste."),
    "modern":                (5, 1912, "Early 20th c. CE (1882–1921)", "Modern Tamil Poetry · Bharathiyar",
                              "Compassion, equality, freedom, and living echoes of two millennia of classical Tamil verse."),
}

# Book-specific historical overrides & artwork where individual works have distinct eras/authors/art.
BOOK_INFO = {
    "tholkappiyam":     {"era": 0, "year":  -50, "span": "c. 1st c. BCE – 3rd c. CE", "author": "Tholkappiyar",
                         "about": "The earliest surviving Tamil grammar — framing letters, words, and poetic landscapes across the corpus.", "img": "08_grammar_astrolabe.jpg"},
    "kuruntokai":       {"era": 0, "year":  140, "span": "c. 1st – 3rd c. CE", "author": "205 Sangam poets", "img": "01_landscape_heart.jpg"},
    "purananuru":       {"era": 0, "year":  150, "span": "c. 1st – 3rd c. CE", "author": "150+ Sangam poets", "img": "02_kinship_giving.jpg"},
    "kural":            {"era": 1, "year":  450, "span": "c. 4th – 5th c. CE", "author": "Thiruvalluvar",
                         "about": "1,330 two-line couplets across virtue (aram), polity (porul), and love (inbam) — the central hub of the graph.", "img": "03_discernment.jpg"},
    "naladiyar":        {"era": 1, "year":  580, "span": "c. 6th – 7th c. CE", "author": "Jain ascetics",
                         "about": "400 four-line quatrains on impermanence, renunciation, character, and society."},
    "avvaiyar":         {"era": 4, "year": 1150, "span": "c. 12th c. CE (attributed)", "author": "Avvaiyar",
                         "about": "Aathichoodi, Konrai Vendhan, Moodhurai, and Nalvazhi — concise ethical maxims taught across generations."},
    "silappathikaram":  {"era": 2, "year":  480, "span": "c. 5th c. CE", "author": "Ilango Adigal",
                         "about": "The Tale of the Anklet — Kannaki's journey through Puhar, Madurai, and Vanji testing royal justice and fate.", "img": "epic_silappathikaram.jpg"},
    "manimekalai":      {"era": 2, "year":  550, "span": "c. 6th c. CE", "author": "Seethalai Saathanar",
                         "about": "Sequel to Silappathikaram — Madhavi's daughter receives the inexhaustible bowl Amudhasurabhi and debates philosophical schools.", "img": "epic_manimekalai.jpg"},
    "civaka_cintamani": {"era": 4, "year":  920, "span": "c. 9th – 10th c. CE", "author": "Tirutakkadevar",
                         "about": "3,145 viruttam verses tracing Prince Civakan's triumphs, marriages, and final turn toward Jain renunciation.", "img": "epic_civaka_cintamani.jpg"},
    "valayapathi":      {"era": 4, "year":  950, "span": "c. 9th – 10th c. CE", "author": "Jain poet (anonymous)",
                         "about": "72 surviving verses quoted in later commentaries — treasured fragments of a lost Great Epic on wealth and dharma.", "img": "epic_valayapathi.jpg"},
    "kundalakesi":      {"era": 4, "year":  950, "span": "c. 9th – 10th c. CE", "author": "Nathakuthanar",
                         "about": "19 surviving verses of a lost Buddhist Great Epic on impermanence, debate, and liberation.", "img": "epic_kundalakesi.jpg"},
    "tirumanthiram":    {"era": 3, "year":  700, "span": "c. 6th – 9th c. CE", "author": "Tirumular",
                         "about": "2,783 verses uniting yoga, Saiva philosophy, and inner devotion ('love itself is Siva').", "img": "05_inner_alchemy.jpg"},
    "tiruvasagam":      {"era": 3, "year":  880, "span": "c. 9th c. CE", "author": "Manikkavasagar",
                         "about": "661 intensely personal devotional hymns famed for melting even stone hearts into love.", "img": "06_devotion_garland.jpg"},
    "prabandham":       {"era": 3, "year":  780, "span": "c. 6th – 9th c. CE", "author": "The Twelve Alvars",
                         "about": "Vaishnava devotional hymns weaving Sangam landscape yearning into songs of sacred shrines.", "img": "06_devotion_garland.jpg"},
    "thiruppugazh":     {"era": 4, "year": 1450, "span": "15th c. CE", "author": "Arunagirinathar",
                         "about": "1,325 rhythmically intricate musical hymns of surrender and praise to Murugan."},
    "siddhar":          {"era": 4, "year": 1400, "span": "c. 10th – 17th c. CE", "author": "Tamil Siddhars (Pattinathar, Sivavakkiyar & others)",
                         "about": "2,701 direct, iconoclastic verses probing the body, breath, illusion, and inner awakening.", "img": "05_inner_alchemy.jpg"},
    "arutpa":           {"era": 5, "year": 1855, "span": "19th c. CE (1823–1874)", "author": "Ramalinga Adigal (Vallalar)",
                         "about": "3,016 hymns of universal compassion (jeeva karunyam), boundless grace-light, and equality beyond caste.", "img": "07_compassion_rain.jpg"},
    "bharathi":         {"era": 5, "year": 1912, "span": "Early 20th c. CE (1882–1921)", "author": "Subramania Bharathiyar",
                         "about": "390 modern poems uniting fearlessness, freedom, and vivid echoes of the classical Tamil canon.", "img": "07_compassion_rain.jpg"},
}

# Contextual artwork mapped to each of the 13 KG taxonomy categories so every concept quest has evocative art.
CAT_IMG = {
    "aram":    "04_moral_order.jpg",
    "porul":   "role_king.jpg",
    "inbam":   "01_landscape_heart.jpg",
    "veedu":   "epic_kundalakesi.jpg",
    "udal":    "05_inner_alchemy.jpg",
    "ullam":   "03_discernment.jpg",
    "irai":    "06_devotion_garland.jpg",
    "yogam":   "05_inner_alchemy.jpg",
    "iyarkai": "07_compassion_rain.jpg",
    "samugam": "02_kinship_giving.jpg",
    "aivu":    "03_discernment.jpg",
    "pulamai": "08_grammar_astrolabe.jpg",
    "kaalam":  "epic_valayapathi.jpg",
}

# Curated key scenes for the Five Great Epics (grounded in viz/data_epics_great.js chapter IDs & themes).
# Each tuple: (first_chapter_id, short_english_title, one_line_hook_from_kg_theme)
EPIC_MAJOR_SCENES = {
    "silappathikaram": [
        ("si:1",  "Preface: The Three Truths",         "Hill folk tell of Kannaki; Ilango frames justice, karma, and steadfastness."),
        ("si:3",  "Puhar: Setting Up the Household",   "Newly married Kannaki and Kovalan begin their life in prosperous Puhar."),
        ("si:13", "Leaving Puhar Before Dawn",         "Driven by past deeds, Kovalan and Kannaki slip out of Puhar for Madurai."),
        ("si:21", "The Killing in Madurai",            "Kannaki cooks Kovalan's last meal; the goldsmith's plot brings a fatal verdict."),
        ("si:26", "Kannaki Indicts the Pandya King",   "Kannaki breaks her anklet in court; the king falls crying 'Am I a king? I am the thief.'"),
        ("si:28", "The Fire of Madurai",               "Madurai burns at Kannaki's vow as the city's four guardian deities depart."),
        ("si:33", "Senguttuvan's Himalayan Stone",     "The Chera king vows to bring a Himalayan stone to consecrate the Pathini shrine."),
    ],
    "manimekalai": [
        ("mm:1",  "Preface: Puhar & Manimekalai",      "How Puhar earned its names and the arc of Madhavi's daughter turning to dharma."),
        ("mm:7",  "Chakravala Kottam",                 "Beside Puhar's burning ground, the goddess reveals the cosmos and impermanence."),
        ("mm:10", "The Jewel Seat at Manipallavam",    "At the Buddha's seat on Manipallavam, Manimekalai remembers her former birth."),
        ("mm:12", "Receiving Amudhasurabhi",           "The guardian Deepathilakai guides Manimekalai to the inexhaustible alms bowl."),
        ("mm:18", "Feeding the Public Hall",           "Filled first by Aathirai, the bowl feeds the crowd and cures Kayasandigai's hunger."),
        ("mm:20", "Prison Turned to House of Dharma",  "Manimekalai feeds prisoners and asks the king to remake the prison as a hall of care."),
        ("mm:28", "The Schools of Vanji (அளவை)",       "Manimekalai hears every philosophical school's means of valid knowledge and fallacies."),
        ("mm:32", "Dependent Arising & Renunciation",  "Aravanar expounds the twelve links of dependent arising at Kanchi."),
    ],
    "civaka_cintamani": [
        ("cc:1",   "Invocation & Preface",             "Refuge in the Jina whose bliss is self-won, his dharma, and his assembly."),
        ("cc:3",   "Emangadam & Civakan's Birth",      "The monsoon-blessed land of Emangadam and the beginning of Prince Civakan's story."),
        ("cc:23",  "Gandharvadattai's Contest",        "Debates over fate versus effort lead to the musical contest that wins Gandharvadattai."),
        ("cc:51",  "Equanimity in Exile",              "Freed from prison, Civakan meets both triumph and loss with calm as fruit of past deeds."),
        ("cc:100", "Triumphant Return to the City",    "Civakan enters his father's royal city in victory as the townspeople celebrate."),
        ("cc:112", "Mukti: The Turn to Renunciation",  "At the Jina temple, Civakan turns from kingdom and pleasures toward liberation."),
    ],
    "valayapathi": [
        ("vp:1", "Surviving Fragments (72 verses)",    "Quoted in later anthologies: release from past deeds, wealth, and Jain dharma."),
    ],
    "kundalakesi": [
        ("kd:1", "Surviving Fragments (19 verses)",    "Nineteen treasured fragments on impermanence, compassion, and Buddhist debate."),
    ],
}

# Strictly separated 2526 extrapolation metadata (NEVER mixed into or linked to the classical graph).
# Couplets & scansion are loaded verbatim from site/nilai/index.html (<script data-slot="1..10">).
FUTURE_2526_META = {
    "disclaimer": "Imagined 2026 extrapolation (கற்பனை) — stands entirely on its own for pondering the next 500 years, separate from the 48-book classical knowledge graph. Newly composed in 2026 in kural venba metre (checked by scripts/venba_check.py) and not yet reviewed by a Tamil scholar.",
    "themeNote": "Questions for accelerated human evolution over the next five centuries: cognitive discernment when answers are infinite, moral stake in living bodies, shared human commons, and inward flourishing when machines perform every outer task.",
    "heroImg": "future_hero.jpg",
    "frontiers": [
        {
            "id": "discernment",
            "title": "Cognitive Bandwidth & Discernment",
            "ta": "பொறியறிவும் அளவையும்",
            "kicker": "2526 · Question 01 · Knowing vs Judging",
            "img": "future_01_discernment.jpg",
            "question": "When intelligence and fluent answers are infinite, what sharpens human judgment instead of dulling it?",
            "dilemma": {
                "prompt": "In 2526, cognitive companions whisper instant answers before you finish forming a doubt. Where do you invest human effort?",
                "choices": [
                    {"label": "Scale evidence discipline (அளவை)", "take": "Matches Couplets 1, 2 & 6: abundance shifts scarcity from knowing to judging. Keep testing, falsifiability, and questioning alive."},
                    {"label": "Keep the mind's slow first-person struggle", "take": "Matches Couplet 1: chosen difficulty trains discernment so tools amplify human judgment rather than replacing it."}
                ]
            },
            "slots": [1, 2, 6]
        },
        {
            "id": "embodiment",
            "title": "Embodiment, Kinship & Moral Stake",
            "ta": "உயிர்மெய்யும் இணக்கமும்",
            "kicker": "2526 · Question 02 · Speech Without a Body",
            "img": "future_02_embodiment.jpg",
            "question": "A machine can simulate empathy and render verdicts at light-speed. What stays tied to a living body that can feel pain and owe a debt?",
            "dilemma": {
                "prompt": "An autonomous civic model offers faster rulings than any human court — yet cannot feel pain or regret if wrong. Who holds responsibility?",
                "choices": [
                    {"label": "Tie every voice to an accountable living body", "take": "Matches Couplet 3: speech with no body has no moment that feels pain or owes a debt — keep a human who bears the weight of judgment."},
                    {"label": "Keep testing felt kinship vs calculation", "take": "Matches Couplet 5: calculation scales infinitely while the inner self's felt kinship must be lived and continually examined."}
                ]
            },
            "slots": [3, 5]
        },
        {
            "id": "pluralism",
            "title": "Shared Commons & Human Agency",
            "ta": "யார்க்கும் பொது",
            "kicker": "2526 · Question 03 · Refusing to Eat Alone",
            "img": "future_03_commons.jpg",
            "question": "If accelerated cognition concentrates in a few hands, humanity fractures. What does it mean to refuse to eat knowledge alone?",
            "dilemma": {
                "prompt": "Cognitive augmentation arrives first as a privilege for the few. What principle keeps human evolution plural and free?",
                "choices": [
                    {"label": "Build intelligence as a shared public commons", "take": "Matches Couplet 4: the world stands on those who will not eat alone — measure progress by who is nourished, not how much is computed."},
                    {"label": "Protect diverse human paths & plural agency", "take": "Matches Couplet 4: keep open tables and independent voices so humanity steers its tools instead of converging on one oracle."}
                ]
            },
            "slots": [4]
        },
        {
            "id": "evolution",
            "title": "Scale, Impermanence & Love",
            "ta": "விசும்பும் அன்பும்",
            "kicker": "2526 · Question 04 · What Remains Human",
            "img": "future_04_evolution.jpg",
            "question": "From inside the atom to open cosmos, when machines can do every external task, what inward capacities become the frontier of human evolution?",
            "dilemma": {
                "prompt": "Five centuries from now, almost every external labour is automated. What defines a flourishing human life?",
                "choices": [
                    {"label": "Build for revision (நிலையாமை) & open awareness", "take": "Matches Couplets 7, 8 & 9: scale stops being a wall and becomes a window; learning impermanence keeps life unbewildered through rapid change."},
                    {"label": "Measure every capability by love & care (அன்பு)", "take": "Matches Couplet 10: even in an age when machines do everything, the wealth called love is what marks us human."}
                ]
            },
            "slots": [7, 8, 9, 10]
        }
    ]
}


def load_future_2526():
    """Extract the 10 verified Nilaikkural couplets verbatim from site/nilai/index.html."""
    nilai_path = ROOT / "site" / "nilai" / "index.html"
    couplets = []
    if nilai_path.is_file():
        html = nilai_path.read_text(encoding="utf-8")
        for m in re.finditer(r'<script type="text/plain" data-slot="(\d+)">(.*?)</script>', html, re.S):
            slot = int(m.group(1))
            obj = json.loads(m.group(2))
            obj["slot"] = slot
            couplets.append(obj)
        couplets.sort(key=lambda x: x["slot"])
    return {
        "status": "extrapolation",
        "year": 2526,
        "heroImg": FUTURE_2526_META["heroImg"],
        "disclaimer": FUTURE_2526_META["disclaimer"],
        "themeNote": FUTURE_2526_META["themeNote"],
        "frontiers": FUTURE_2526_META["frontiers"],
        "couplets": couplets,
    }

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

    # every book on the map, with its shard and grounded historical timeline context
    books = []
    for b, m in books_meta.items():
        if b not in layout["books"]:
            raise SystemExit("layout.json has no position for %s" % b)
        x, y, r = layout["books"][b]
        g_era, g_year, g_span, g_trad, g_about = GROUP_TIMELINE.get(
            m["group"], (3, 900, "Classical Tamil", kg["groups"][m["group"]]["name"], ""))
        bi = BOOK_INFO.get(b, {})
        books.append({"id": b, "name": m["name"], "ta": m["tamil"], "group": m["group"],
                      "groupName": kg["groups"][m["group"]]["name"], "prefix": m["prefix"],
                      "unit": m.get("unit") or "verses", "verses": m["verses"], "x": x, "y": y, "r": r,
                      "color": layout["groups"][m["group"]], "file": book_file.get(b),
                      "era": bi.get("era", g_era), "year": bi.get("year", g_year),
                      "span": bi.get("span", g_span), "author": bi.get("author", g_trad),
                      "about": bi.get("about", g_about), "img": bi.get("img")})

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
    for c, ids in sense_holds().items():
        kept = sorted(vid for vid in ids if vid in verses and c in (verses[vid].get("c") or []))
        if kept:
            off_sense[c] = kept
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
    adult_ch = sorted(c for c, ch in chapters.items() if c not in ADULT_CH_ALLOW and ADULT.search(ch.get("theme") or ""))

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

    # Taxonomy realms & concept -> realm mapping from the published Atlas core
    tax = kg.get("taxonomy") or {}
    tax_cats = {c["id"]: [c["tamil"], c["name"], c["gloss"], CAT_IMG.get(c["id"], "03_discernment.jpg")]
                for c in tax.get("categories", [])}
    concept_cat = {}
    for cid, place in (tax.get("placement") or {}).items():
        prim = (place.get("primary") or "").split(".")[0]
        if prim in tax_cats:
            concept_cat[cid] = prim

    # Curated major scenes for the Five Great Epics (verify every chapter ID exists in published chapters)
    epic_major = {}
    for eb, items in EPIC_MAJOR_SCENES.items():
        epic_major[eb] = [{"ch": ch, "en": en, "hook": hook} for ch, en, hook in items if ch in chapters]

    future_2526 = load_future_2526()

    data = {
        "source": "Built by scripts/build_payanam.py from the published Atlas shards in viz/.",
        "files": files, "types": TYPES, "grades": GRADES, "eras": ERAS,
        "groups": {g: {"name": kg["groups"][g]["name"], "color": layout["groups"][g]} for g in kg["groups"]},
        "books": books, "bridges": bridges, "links": link_rows,
        "roles": [{k: r[k] for k in ("id", "letter", "en", "ta", "blurb", "concepts", "img")} for r in ROLES],
        "lens": lens, "roleBooks": role_books,
        "concepts": {c: [v["tamil"], v["gloss"], concept_cat.get(c, "")] for c, v in concepts.items()},
        "taxCats": tax_cats,
        "conceptBooks": concept_books,
        "threads": threads, "roleThreads": role_threads, "roleWalks": role_walks,
        "offSense": {c: sorted(ids) for c, ids in sorted(off_sense.items())},
        "adult": {"verses": sorted(adult_v), "links": adult_l, "chapters": adult_ch, "concepts": ADULT_CONCEPTS},
        "landmarks": landmarks,
        "epicMajorScenes": epic_major,
        "future2526": future_2526,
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
