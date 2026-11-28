# Brief for Astra: marking, linking and grading the bhakti books and Avvaiyar

This is the complete brief for an agent (Astra) to bring the last parsed books into the graph. It is in
three parts: the methodology (what has to happen and why), the stages with their acceptance checks,
and the prompts to run, copy-ready. Read all of it before starting.

Repository: `/Users/harilakshmanan/Cursor/cosci_knowledge_graph` (private). Commit straight to `main`;
the owner pushes. Python is always `python3 -I`, standard library only; install nothing.

---

## 1. What is being added

Every book below is already parsed into `kg/core/` (Tamil text, numbered, with its place in the work).
None is marked, linked or graded. Together they are about 21,000 units, as much as the whole graph
holds now (40 books, 20,606 verses).

| Book (kg/core file) | Units | What it is | Field set | New group |
|---|---|---|---|---|
| Tiruvasagam (`tiruvasagam.jsonl`) | 661 stanzas, 51 hymns | Manikkavasagar, Thirumurai 8 | `bhakti` | `thirumurai` |
| Thirumurai 11 + Thiruvisaippa, Thirupallandu (`thirumurai.jsonl`, thirumurai 9 and 11) | 1,720 | Karaikkal Ammaiyar, Pattinathu Pillaiyar, Nakkirar, Kapilar, Paranar, Cheraman, Karuvur Devar, Nambiyandar Nambi | `bhakti` | `thirumurai` |
| Thirukkovaiyar (`thirumurai.jsonl`, thirumurai 8, work திருக்கோவையார்) | 400 | Manikkavasagar's akam kovai | `akam` | `thirumurai` |
| Thevaram (`thirumurai.jsonl`, thirumurai 1-7) | 8,141 verses, 795 pathigams | Sambandar, Appar, Sundarar | `bhakti` (per pathigam) | `thirumurai` |
| Periya Puranam (`thirumurai.jsonl`, thirumurai 12) | 4,286 | Sekkizhar, the lives of the 63 Nayanmars | `narrative` | `thirumurai` |
| Nalayira Divya Prabandham (`prabandham.jsonl`) | 3,961 pasurams, 25 works | the twelve Alvars | `bhakti` (per decade; andadhis and Thiruppavai per verse) | `prabandham` |
| Avvaiyar (`avvaiyar.jsonl`) | 274 | Aathichudi, Kondrai Vendhan, Nalvazhi, Moodurai | `ethics` | `ethics` |
| Tholkappiyam (`tholkappiyam.jsonl`) | 1,603 nurpas | the grammar | frame only (tags, no links) | `grammar` |

The Nayanmars' works are the Thirumurai (1-7 Thevaram, 8 Tiruvasagam and Thirukkovaiyar, 9 Thiruvisaippa
and Thirupallandu, 11 the twelve poets, 12 Periya Puranam; Thirumurai 10 is the Tirumanthiram, already
in the graph). The Alvars' works are the Prabandham. Both are already parsed.

**Order** (from `docs/next-books.md`, most relevant to the graph's questions first):
1. Tiruvasagam (pilot of the `bhakti` field set; 661 is a good pilot size)
2. Thirumurai 11 and 9 (the Thirumurai that argues rather than praises: Karaikkal Ammaiyar, Pattinathar)
3. Prabandham: Thiruvaimozhi first (1,102), then the Mudhal Alvars' andadhis, Thiruppavai, Periya
   Thirumozhi and the rest
4. Avvaiyar (one batch, ethics field set, no new engineering)
5. Thirukkovaiyar (akam field set, no new engineering)
6. Thevaram (per pathigam, the largest batch)
7. Periya Puranam (narrative field set, like the epics)
8. Tholkappiyam frame tags (`docs/tholkappiyam-tagging-brief.md`; the 2% pilot is in
   `kg/themes/tholkappiyam_pilot/`)

---

## 2. Methodology

The graph's credibility rests on four rules. Every earlier wave followed them; follow them exactly.

### 2.1 Mark, then propose links, then grade blind

1. **Marking.** A marker agent reads one chapter (a run of verses, a hymn, a decade) from the Tamil and
   writes `kg/themes/<book>/chNNN.json`: per verse a `reading` in its own words, 1-4 `concepts` from
   `kg/themes/concepts.json`, optional `nuance`, `uncertain` where the sense is not secure, and the
   field set's own fields; per chapter a `chapter_theme`; and a few `links` with a `type`, a `note`
   and a `teaches` sentence (what the pairing shows that neither verse shows alone).
2. **Linking** is part of marking: links may point within the book or to any marked verse in the graph
   (`<book>:<key>`). Most verses need none. A link must teach something; shared topic is not a link.
3. **Grading.** Every proposed link is graded **blind** by **two** grader agents who see only a packet
   (the two verses' Tamil and readings, the type, note and teaches) and the grader brief, never the
   marker's identity, never earlier grades. Hidden **calibration links** of known grade are mixed in.
   Grades: `sound`, `weak`, `forced`, `wrong`; plus `teaches_holds` and an optional `better_type`.
4. **Merge.** The **strictest** grade of the two counts. Only `sound` links become threads in Nilai and
   bright bridges in the atlas.

### 2.2 Read the Tamil, never a modern translation or commentary

- Readings rest on the Tamil. Old public-domain renderings may be read as witnesses (Pope's 1900
  Tiruvasagam is in the record as `pope`), never copied.
- **In-copyright material in these records must never be shown to a marker or grader, quoted, or used:**
  - `kg/core/tiruvasagam.jsonl` field `hart` (a modern translation)
  - `kg/core/avvaiyar.jsonl` field `shanmuganar` (a modern commentary); treat `ramabharathi` as modern
    unless its date is verified
  - **These fields are committed in the repository today.** Stage 0 strips them from the working tree
    (see below); removing them from git history is the owner's decision (`scripts/git_strip_modern_commentary.py`).
- No web search for meanings. A short true reading beats a full confident one; use `uncertain`.

### 2.3 What to watch for in bhakti verse

These are the failure modes the graders in earlier waves found most often, adapted to the new books:

- **Stock praise is not a theme.** Siva's matted hair, the Ganga, the burning of the three cities,
  Vishnu's ten forms, the conch and discus appear in almost every hymn. Concepts and links mark what
  is distinctive in a hymn, not its epithets.
- **Shared topic is not a link.** "Both praise the Lord's feet" or "both lament the body" is weak at
  best. A link needs a specific relation: one verse answers another, a doctrine moves between periods
  or traditions, an image changes use.
- **Bridal mysticism (நாயகி பாவம்) is akam in another key.** Nammalvar's Thiruviruttam, Andal, parts of
  the Thevaram and the whole Thirukkovaiyar use akam conventions (thinai, the friend, the mother, the
  lovesick girl). These are the richest bridges in the graph: mark the akam frame (`voice`, `akam_frame`)
  and link to the Ettuthogai and Kilkanakku akam books where the convention is specifically reused.
- **Polemic is a claim.** Sambandar and Appar attack the Jains and Buddhists; the Alvars contest other
  gods. Record these as `claims` with `school` and `stance` (as the epics do), report them, never
  endorse them, and link to the Jain epics (Neelakesi, Civaka Cintamani) only where the doctrine named
  is the one argued there.
- **Saiva-Vaishnava pairs are the new bridge to test.** The same image or plea in Appar and Nammalvar
  is the kind of cross-tradition link the graph exists to grade; it counts only if it beats the
  within-group baseline.
- **Places are data, not themes.** Each Thevaram pathigam and many decades name a shrine (தலம்) and a
  deity form; record them as fields, not concepts.
- **Hagiography is not doctrine.** Periya Puranam tells lives; mark who acts and what is claimed, like
  the epics, and link a life to the saint's own hymn only where the story cites it.
- **Siddha and yogic content stays history.** Breath, longevity and medicine in these texts are
  recorded as what the text says, never as practice or remedy.

### 2.4 Model and quality bar

- Markers and graders must be the strongest model available. Wave 6 used Sonnet to mark the Jain minor
  epics and Soolamani: their links held at 7-14% sound (10.0% overall), against 18.3% for the
  Opus-marked Civaka Cintamani chapters in the same wave and 30-58% for most other Opus-marked books
  (`kg/groups/all_link_audit.json`, `summary` and `by_book`).
- **Pilot first, always.** Each new field set starts with a pilot of 3-5 chapters, graded, scored and
  read by Astra before the rest is marked. Stop and revise the brief if the pilot's sound rate is
  under 20% or grader agreement (kappa on sound/not sound) is under 0.5.
- Waves of at most ~40 chapters, each graded before the next is marked, so a bad pattern is caught early.

---

## 3. Stages and acceptance checks

### Stage 0. Engineering (one session, before any marking)

1. **Strip the copyright fields from the working tree**: remove `hart` from `kg/core/tiruvasagam.jsonl`
   and `shanmuganar` (and `ramabharathi`, unless verified public domain) from `kg/core/avvaiyar.jsonl`,
   by changing `scripts/parse_tiruvasagam.py` and `scripts/parse_avvaiyar.py` to keep them out (or to
   write them only to `data/private/`, which is gitignored), then re-running the parsers. Add both to the
   `.gitignore` comment list of modern commentaries. Do not rewrite git history.
2. **Register the books** in `scripts/book_marks.py`:
   - add `bhakti` as a field set in `NEW`, with chapter schemes: Tiruvasagam by hymn (split long hymns
     into runs of 25), Thevaram by pathigam, Prabandham by decade (`pathu`, `decade`) and per verse
     for works with no decades (runs of 25), Thirumurai 9 and 11 by work (runs of 25);
   - Thirukkovaiyar under `akam`, Periya Puranam under `narrative`, Avvaiyar under `ethics` (runs of 20).
     `thirumurai.jsonl` holds several works: give each its own book key (`tiruvasagam`, `thevaram`,
     `thirukkovaiyar`, `thiruvisaippa`, `thirumurai11`, `periya_puranam`) with a filter on the record,
     so ids, chapters and links stay per work.
   - `bhakti` fields per verse: `reading`, `concepts`, `nuance`, `uncertain` (as SCHEMA.md); `voice`
     (`poet` | `nayaki` | `mother` | `friend` | `devotee` | `other`); `akam_frame` (thinai and situation,
     when the voice is not the poet's own); `deity` (form named); `place` (shrine, when named);
     `claims` (school, stance, line, as the epics); `echoes` (quotes or echoes of earlier texts, as the
     epics). `check` must validate all of them.
3. **Grading**: map `bhakti` to a new grader brief `docs/bhakti-grader-brief.md` in
   `scripts/make_sangam_packets.py` (`BRIEF`, `GROUP`), with Part B a blind re-tag of `voice` and
   `claims` (to measure agreement on the new fields), and teach `scripts/score_sangam_grades.py` and
   `scripts/merge_sangam_grades.py` the new brief and the new groups.
4. **Graph**: add the `thirumurai` and `prabandham` groups to `docs/corpus-groups.md`, to `GROUP` in
   `make_sangam_packets.py`, and to `scripts/build_group_graphs.py` (fields for `bhakti`); then to
   `scripts/export_viz.py` (a shard per new group, the `bhakti` detail frame) and the group colours and
   book names in `viz/index.html` and `site/nilai/v4/build.py` (`BOOK_NAME`, and `story_ta.json`'s
   `books` and `groups`).
5. **Calibration fix (recommended)**: in `merge_sangam_grades.py`, keep a calibration link's regrade in
   its record but do not let it lower that link's merged grade (wave 7 demoted nanmanikkadigai:70 ->
   kural:83 that way). Say in the docstring what changed.

**Accept when:** `book_marks.py <book> chapters` lists sensible chapters for every new book; `check` on
a hand-made sample chapter passes and rejects a bad one; `make_sangam_packets.py` builds a packet for a
sample chapter with the right brief; the full rebuild (below) runs clean with no new books marked; and
`git grep -n hart kg/core/tiruvasagam.jsonl` finds nothing.

### Stage 1. Write the briefs

- `docs/bhakti-marking-brief.md`, modelled on `docs/thiruppugazh-marking-brief.md` and
  `docs/epic-marking-brief.md`: how to read a hymn or decade, the fields, section 2.3 above, link
  targets (list the marked books and how to search them: `book_marks.py index OUT` gives one line per
  marked verse), the copyright rules, and the reply format.
- `docs/bhakti-grader-brief.md`, modelled on `docs/sangam-grader-brief.md`: Part A link grading with
  section 2.3's failure modes, Part B blind re-tag of `voice` and `claims`.
- Book notes inside the marking brief for each book (form, voice, what is stock, what is distinctive).

**Accept when:** a pilot marker can follow the brief without asking anything (the pilot shows this).

### Stage 2. Pilot (per field set)

1. Mark Tiruvasagam hymns 1-5 (or its first 3-5 chapters) with one marker agent per chapter.
2. `python3 -I scripts/book_marks.py tiruvasagam check 1 2 3 4 5` passes.
3. Build packets: `python3 -I scripts/make_sangam_packets.py kg/themes/sangam_grading/wave8-pilot tiruvasagam:1 tiruvasagam:2 ...`
4. Two grader agents per packet, each seeing only its packet and the grader brief (copy both into an
   empty scratch folder; the grader gets no repository access). Save their JSON to
   `kg/themes/sangam_grading/wave8-pilot/graded/packet_N.g1.json` and `.g2.json`.
5. `python3 -I scripts/score_sangam_grades.py kg/themes/sangam_grading/wave8-pilot`
6. Read the scores and a sample of the readings yourself. Revise the briefs if needed.

**Accept when:** both graders match the calibration links' known grades on at least 2 of every 3;
kappa on sound/not sound >= 0.5; sound rate >= 20%; no in-copyright text anywhere in the marks.

### Stage 3. Waves

Repeat for each book in the order above, waves of up to ~40 chapters: mark (one agent per 1-3
chapters, in parallel), `check`, packet, two blind graders, score, then merge and rebuild:

```bash
python3 -I scripts/merge_sangam_grades.py
python3 -I scripts/build_group_graphs.py
python3 -I scripts/export_viz.py
python3 -I site/nilai/v4/validate_chapters.py     # must still print VALIDATION PASSED
python3 -I site/nilai/v4/build.py                 # Nilai reads the sound-bridge count from the graph
python3 -I scripts/build_publish.py               # the static site
```

Commit after each wave with the wave's numbers in the message (chapters, links, grade counts, sound %,
calibration, kappa). The owner pushes.

**Accept per wave when:** every chapter passes `check`; `grep -c not_audited kg/groups/*/edges.jsonl`
is 0 for every group; the rebuild and validation pass; calibration and agreement are reported.

### Stage 4. Report

Write `docs/bhakti-wave-report.md`: per book units marked, links proposed, grade counts and sound %,
within-group against cross-group sound %, the strongest new bridges (Saiva-Vaishnava, bhakti-akam,
bhakti-Siddhar, bhakti-Jain polemic), grader calibration and agreement, uncertain counts, text problems,
and anything the briefs got wrong.

---

## 4. Prompts (copy-ready)

### 4.1 Astra, the orchestrator

> You are bringing the Tamil bhakti books and Avvaiyar into a knowledge graph of Tamil literature at
> `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`. Read `docs/astra-brief.md` in full, then
> `kg/themes/SCHEMA.md`, `docs/corpus-groups.md`, `docs/next-books.md`, `docs/thiruppugazh-marking-brief.md`,
> `docs/epic-marking-brief.md` and `docs/sangam-grader-brief.md`. Do Stage 0, then Stage 1, then the
> Stage 2 pilot, and stop to report the pilot's numbers and five sample readings before Stage 3.
> Rules: Python as `python3 -I`, standard library only, install nothing. Never quote, store or show to
> any agent a modern (in-copyright) translation or commentary, including the `hart` and `shanmuganar`
> fields. No web search for meanings. Siddha and yogic content is history, never practice or remedy.
> Graders are blind: each sees only its packet and the grader brief, in an empty folder. Commit straight
> to `main` after each stage; never push; never rewrite git history. Report numbers honestly, including
> failures.

### 4.2 Marker (one per 1-3 chapters; fill in the brackets)

> You are marking [BOOK] chapters [N, M] for a knowledge graph of Tamil literature at
> `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`. Read `docs/bhakti-marking-brief.md` and
> `kg/themes/SCHEMA.md` and follow them exactly; read the worked examples they name. Show your chapters
> with `python3 -I scripts/book_marks.py [BOOK] show [N M]`. Write `kg/themes/[BOOK]/chNNN.json` for
> each, and run `python3 -I scripts/book_marks.py [BOOK] check [N M]` until it passes. Read the Tamil
> first; readings are your own words; use `uncertain` when the sense is not secure. Links: few, each
> with a `teaches` sentence that says what the pair shows that neither shows alone; read the other verse
> before linking (`book_marks.py <book> show <chapter>`, or grep the index at [INDEX PATH]). Do not use
> or look up any modern translation or commentary, and do not search the web. Edit only your chapter
> files; do not commit. Reply only with: chapters done, new concept ids, link counts by target book,
> verses marked uncertain, and text problems.

### 4.3 Grader (two per packet, each in an empty folder with two files)

> You are grading links in a knowledge graph of Tamil literature. Your folder has two files: a packet
> (`packet_[N].md`) and a brief (`bhakti-grader-brief.md`). Read the brief, then the packet, and nothing
> else: no other files, no web, no memory of any modern translation or commentary. Grade every link on
> its merits from the Tamil; the marked readings were written by another agent and are a claim to
> check, not evidence. Write your answer as the JSON the packet asks for to `packet_[N].[g1|g2].json`
> in this folder. Reasons cite the Tamil.

### 4.4 Stage 0 engineer

> Do Stage 0 of `docs/astra-brief.md` in `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`: strip
> the in-copyright fields from the working tree via the parsers, register the new books and the `bhakti`
> field set in `scripts/book_marks.py`, wire the new grader brief and groups through
> `make_sangam_packets.py`, `score_sangam_grades.py`, `merge_sangam_grades.py`, `build_group_graphs.py`,
> `export_viz.py`, `viz/index.html` and `site/nilai/v4/build.py`, and apply the calibration fix. Follow
> the existing patterns in each file; keep every existing book's output unchanged (diff
> `kg/groups/` and `viz/data_*.js` before and after with no new marks: they must be identical apart from
> the calibration fix). Python as `python3 -I`, standard library only. Run every acceptance check in
> Stage 0 and report each result. Commit to `main`; do not push.

---

## 5. Does this complete the Tamil corpus?

No, but it completes the **classical canon to about the 12th century**. With these books the graph holds:
all of the Sangam (Ettuthogai 8 of 8, Pattupattu 10 of 10), the Pathinenkilkanakku (18 of 18), the five
great and five minor epics, the whole Thirumurai (1-12), the whole Nalayira Divya Prabandham, the
Tirumanthiram, the Thiruppugazh, the Siddhars, Avvaiyar and the Tholkappiyam.

Still outside it, if the owner wants them later (each needs ingest first, from Project Madurai where it
has them):
- **Kamba Ramayanam** (about 10,500 verses), the largest gap; then Villiputhurar's Bharatam
- the **puranas**: Kanda Puranam, Thiruvilaiyadal Puranam
- the **minor genres** (சிற்றிலக்கியம்): Kalingattupparani, Nandikkalambakam, Muvar Ula, the kovai,
  ula, parani, kalambakam and pillaitamil poems
- **later devotion and philosophy**: Thayumanavar, Vallalar's Thiruvarutpa, Kumaraguruparar,
  Sivagnana Bodham and the Saiva Siddhanta sastras
- **Islamic and Christian Tamil epics**: Umaru Pulavar's Seerapuranam, Veeramamunivar's Thembavani
- **later grammars**: Nannul, Yapparungalam, Dandiyalankaram
- **modern public-domain poets**: Bharathiyar (died 1921), Bharathidasan's status to be checked

Note on overlaps: Pattinathar appears both in the Siddhar songs and in Thirumurai 11 (Pattinathu
Pillaiyar); the attributions differ. Keep them as separate works and link them where a verse repeats.
