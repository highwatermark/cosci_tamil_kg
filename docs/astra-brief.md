# Brief for Astra: completing the bhakti canon, Avvaiyar, Vallalar and Bharathiyar

You are Astra (GPT 6.2). This brief is everything you need to continue a knowledge graph of Tamil
literature that other agents built over many sessions: what is there, what to add, the method every
earlier wave followed, how to keep the Tamil Corpus Atlas and the other pages current as you go, the
checks that say a stage is done, and copy-ready prompts. Read it all before you change anything.

Repository: `/Users/harilakshmanan/Cursor/cosci_knowledge_graph` (private). You work on `main`.

---

## 0. Standing rules (never break these)

1. **Python** is always `python3 -I`, standard library only. Install nothing. No pip, no npm.
2. **Commits** go straight to `main`, one per stage or wave, with the numbers in the message. **Never
   push** (the owner pushes). Never rewrite git history. Never force anything.
3. **The Tamil is the source.** Readings are written from the Tamil, in your own words.
4. **Modern (in-copyright) translations and commentaries are references only.** They may be consulted
   to check a hard sense. They are **never quoted, never closely paraphrased, never put in a grading
   packet, never exported** to `viz/` or `site/`, and never shown to a grader. They are:
   - `kg/core/tiruvasagam.jsonl` field `hart`
   - `kg/core/avvaiyar.jsonl` field `shanmuganar`
   - T. N. Ramachandran's English Bharathiyar (Project Madurai pmuni0992-pmuni1010) and any other
     translation or commentary whose author died after 1960 or whose date you cannot establish
   The `ramabharathi` field (`kg/core/avvaiyar.jsonl`) follows the same handling for a different
   reason. It is very likely public domain (a 1901 Jaffna edition; see NOTICE), but it is a later
   poet's reworking of Avvaiyar, so keep it out of packets and exports to keep readings independent.
   - Public-domain witnesses that may be read freely (still never copied into a reading): Pope's 1900
     Tiruvasagam (`pope`), Arumuga Navalar (`navalar`), Parimelazhagar, Manakkudavar.
5. **No web search for meanings.** The only sources are the files in the repository.
6. **Siddha, yogic and medical content is history, never practice or remedy.** Say what the text says.
7. **Graders are blind.** A grader sees only its packet and the grader brief, in a context that has
   never seen the marks, the marker's reasoning, earlier grades or the answer key. If you cannot spawn
   separate agents, run each grader as a fresh session or API call with only those two files. **Never
   grade links you proposed in the same context.**
8. **Report honestly.** Low sound rates, failed checks and skipped steps go in the report as they are.
9. **Do not touch** `site/nilai/v4/chapters.json`, `site/nilai/v4/story.json` content other than the
   counts named in section 6, `site/unarvu.html`, `site/nilai.html`, `site/nilai/index.html`,
   `site/nilai/v2/`, `research-atlas/`, or anything under `data/private/` and `data/incoming/`.

---

## 1. Where things are

| Path | What it is |
|---|---|
| `data/catalog/works.jsonl` | Project Madurai's catalogue: `title`, `author`, `text_ids` (`utf8__pmuniNNNN` -> `data/text/pmuniNNNN.txt`) |
| `data/text/*.txt` | The mirrored Tamil e-texts: licence header, `=== BODY ===`, text, `=== FOOTER ===`; headings start with `#` |
| `kg/core/<book>.jsonl` | Parsed books: one record per unit, `id`, numbering, place in the work, `tamil` |
| `kg/themes/<book>/chNNN.json` | The marks: one file per chapter (readings, concepts, fields, links) |
| `kg/themes/concepts.json` | The shared concept list (reuse ids; add only when nothing fits) |
| `kg/themes/concept_categories.json` | The 13-category taxonomy every concept must sit in |
| `kg/themes/SCHEMA.md` | The base marking schema (Kural) every brief extends |
| `kg/themes/sangam_grading/<run>/` | Every grading run: `packet_N.md`, `key.json`, `graded/packet_N.<grader>.json`, `scores.json` |
| `kg/groups/` | The built graph: per group `nodes.jsonl`, `edges.jsonl`, `link_audit.json`; `all_link_audit.json`, `bridges.jsonl`, `bridges_summary.json`, `index.json` |
| `kg/kural/`, `kg/naladiyar/`, `kg/tirumanthiram/`, `kg/thiruppugazh/`, `kg/siddhar/` | The five older graphs, kept as they are |
| `viz/index.html` + `viz/data_*.js` | **The Tamil Corpus Atlas** and its data shards (written by `scripts/export_viz.py`) |
| `site/nilai/v4/` | Nilai v4 (`build.py` builds `index.html`; it reads the graph for its counts and constellation) |
| `docs/report/index.html` | The methods report (written by `scripts/gen_report.py`) |
| `public/` | The publishable static site (written by `scripts/build_publish.py`; gitignored) |
| `docs/corpus-groups.md`, `docs/corpus-summary.md`, `docs/next-books.md` | Group definitions, the corpus summary, the reading order |

Scripts you will use (each has a docstring; read it before running):

| Script | Does |
|---|---|
| `scripts/book_marks.py <book> chapters / show N / check N` | List a book's chapters, print one for marking, validate marks |
| `scripts/book_marks.py index OUT` | One line per marked verse of every finished book (for finding link targets) |
| `scripts/make_sangam_packets.py OUTDIR book:ch ...` | Build blind grading packets with hidden calibration links |
| `scripts/score_sangam_grades.py OUTDIR` | Score a run: grades, calibration, agreement (kappa) |
| `scripts/merge_sangam_grades.py` | Merge every run into `kg/groups/*/link_audit.json` and `all_link_audit.json` |
| `scripts/build_group_graphs.py` | Build `kg/groups/` from the marks and the merged audit |
| `scripts/export_viz.py` | Write the atlas shards `viz/data_*.js` |
| `scripts/gen_report.py` | Rebuild `docs/report/index.html` (run from the repo root) |
| `site/nilai/v4/validate_chapters.py`, `site/nilai/v4/build.py` | Check and rebuild Nilai v4 |
| `scripts/build_publish.py` | Rebuild `public/` and check every local link |

Worked examples to read before writing any brief or mark: `kg/themes/kural/ch038.json`,
`kg/themes/tirumanthiram/ch004.json`, `kg/themes/thiruppugazh/ch004.json`, a Siddhar chapter,
an epic chapter (`kg/themes/manimekalai/`), and the briefs `docs/thiruppugazh-marking-brief.md`,
`docs/epic-marking-brief.md`, `docs/sangam-grader-brief.md`, `docs/epic-grader-brief.md`.

---

## 2. What you are adding

### 2.1 Already parsed (in `kg/core/`), not yet marked

| Book key (new) | Source | Units | What it is | Field set | Group |
|---|---|---|---|---|---|
| `tiruvasagam` | `tiruvasagam.jsonl` | 661 stanzas, 51 hymns | Manikkavasagar, Thirumurai 8 | `song` | `thirumurai` |
| `thiruvisaippa` | `thirumurai.jsonl`, thirumurai 9 | 301 | Thiruvisaippa (288) and Thirupallandu (13): nine poets | `song` | `thirumurai` |
| `thirumurai11` | `thirumurai.jsonl`, thirumurai 11 | 1,419 | Karaikkal Ammaiyar, Pattinathu Pillaiyar, Nakkirar, Kapilar, Paranar, Cheraman, Nambiyandar Nambi and others | `song` | `thirumurai` |
| `thirukkovaiyar` | `thirumurai.jsonl`, thirumurai 8 | 400 | Manikkavasagar's akam kovai | `akam` | `thirumurai` |
| `thevaram` | `thirumurai.jsonl`, thirumurai 1-7 | 8,141 verses in 795 pathigams | Sambandar, Appar, Sundarar | `song`, **unit = pathigam** | `thirumurai` |
| `periya_puranam` | `thirumurai.jsonl`, thirumurai 12 | 4,286 | Sekkizhar, the lives of the 63 Nayanmars | `narrative` | `thirumurai` |
| `prabandham` | `prabandham.jsonl` | 3,961 pasurams, 25 works | the twelve Alvars | `song`, unit = decade where the work has decades, else verse | `prabandham` |
| `avvaiyar` | `avvaiyar.jsonl` | 274 | Aathichudi, Kondrai Vendhan, Nalvazhi, Moodurai | `ethics` | `ethics` |
| `tholkappiyam` | `tholkappiyam.jsonl` | 1,603 nurpas | the grammar | frame tags only (`docs/tholkappiyam-tagging-brief.md`) | `grammar` |

The Nayanmars' works are the Thirumurai (1-7 Thevaram; 8 Tiruvasagam and Thirukkovaiyar; 9 Thiruvisaippa
and Thirupallandu; 10 the Tirumanthiram, already in the graph; 11 the twelve poets; 12 Periya Puranam).
The Alvars' works are the Prabandham. `thirumurai.jsonl` holds several works: each gets its own book
key, filtered by the record's `thirumurai` (and `work`) field, so ids, chapters and links stay per work.

### 2.2 To ingest first (mirrored in `data/text/`, not yet parsed)

**Vallalar (இராமலிங்க அடிகள், 1823-1874): Thiruvarutpa.** Public domain. Book key `arutpa`, group
`modern`, field set `song`.

| Part | Verses (printed) | Project Madurai files |
|---|---|---|
| Thirumurai 1 | 1-570 | pmuni0018_01, pmuni0018_02 |
| Thirumurai 2.1 | 571-1006 | pmuni0018_01, pmuni0018_02 |
| Thirumurai 2.2 | 1007-1958 | pmuni0136_01, pmuni0136_02 |
| Thirumurai 3 | 1959-2570 | pmuni0124 |
| Thirumurai 4 | 2571-3028 | pmuni0125 |
| Thirumurai 5 | 3029-3266 | pmuni0128 |
| Thirumurai 6.1 | 3267-3871 | pmuni0130 |
| Thirumurai 6.2 | 3872-4614 | pmuni0135_01, pmuni0135_02 |
| Thirumurai 6.3 | 4615-5818 | pmuni0146_01, pmuni0146_02 |
| Thanippadalgal | (separate numbering) | pmuni0135_01, pmuni0135_02 |
| Arutperunjothi Agaval, Vadivudai Manikka Malai | (lines; agaval) | pmuni0031 |

Unit: the pathigam for Thirumurai 1-5 (as the Thevaram); the verse for Thirumurai 6 (the mature,
mystical and reforming songs: the Arutperunjothi, the critique of caste, ritual and religion, the
deathless body; mark these closely); the Agaval in units of 15-30 lines at sense breaks (like
`kg/core/silappathikaram_units.jsonl`).

**Bharathiyar (சி. சுப்பிரமணிய பாரதியார், 1882-1921): the poetry only.** Public domain (the Tamil Nadu
government nationalised his works in 1949). Book key `bharathi`, group `modern`. Prose is excluded
(essays, stories, the Gita translation, Gnanaratham, Chandrikaiyin Kathai).

| Collection | Project Madurai file | Unit | Field set |
|---|---|---|---|
| Desiya Geethangal (national songs) | pmuni0012_01 | poem | `song` |
| Deiva Paadalgal (devotional songs) | pmuni0012_02 | poem | `song` |
| Gnana Paadalgal, Palvagai Paadalgal, Suya Sarithai (verse) | pmuni0021 | poem | `song` |
| Kannan Paattu, Kuyil Paattu, Paadalgal 3 | pmuni0049 | poem (Kannan Paattu); units of 15-30 lines (Kuyil Paattu) | `song`; Kuyil Paattu `narrative` |
| Panchali Sabatham, parts 1 and 2 | pmuni0091, pmuni0888 | units of 15-30 lines at sense breaks | `narrative` |
| Vinayagar Nanmanimalai | pmuni0245 | verse | `song` |

Check each file's licence header and headings before parsing; if a collection is split oddly across
files, follow the headings, not the file boundaries, and record what you found in the parser's docstring.

### 2.3 Order of work

1. Stage 0 engineering (section 5), including the two ingests.
2. **Tiruvasagam** as the pilot of the `song` field set.
3. **Thirumurai 11 and Thiruvisaippa** (the Thirumurai that argues: Karaikkal Ammaiyar, Pattinathar).
4. **Prabandham**: Thiruvaimozhi first (1,102), then the Mudhal Alvars' andadhis, Thiruppavai,
   Nachiyar Thirumozhi, Periyalvar Thirumozhi, Periya Thirumozhi, the rest.
5. **Vallalar, Thirumurai 6 first** (the Arutperunjothi Agaval and 3267-5818), then 1-5.
6. **Bharathiyar**: Gnana Paadalgal and Kannan Paattu first, then the national and devotional songs,
   Kuyil Paattu, Panchali Sabatham.
7. **Avvaiyar** (ethics field set, one batch).
8. **Tholkappiyam** frame tags (`docs/tholkappiyam-tagging-brief.md`; pilot in `kg/themes/tholkappiyam_pilot/`).
9. **Stop.** When Tholkappiyam is committed the project is complete. Write the Stage 4 report
   (section 7), rebuild and check the atlas one last time, leave the contested queue logged as it is,
   and start no further book.

**Scope cut, 29 November 2026 (owner's decision).** Only steps 6-8 remain: finish Bharathiyar
(chapters 50-69, Kuyil Paattu and Panchali Sabatham), then Avvaiyar, then Tholkappiyam. Everything else
is deferred and must not be started: Thirukkovaiyar, Thevaram and Periya Puranam (in `kg/core/` but
unmarked), every book in sections 2.4 and 2.5, and the census. Do not regrade Waves 8-30 or grade the
contested queue. Keep the deferred sections below as a record for a possible later phase.

Waves of up to ~40 chapters, each graded and built before the next is marked. Update the atlas after
every wave (section 6), so the work is visible as it grows.

### 2.4 The rest of the corpus (deferred: out of scope since 29 November 2026; do not start)

Added 28 November 2026. These complete the Tamil literary corpus through the 19th century, plus
Bharathidasan. Each needs an ingest first (section 8.4 prompt, one ingest worker per book), its own
`docs/ingest/<book>.md`, and registration as in 6.1. Every one is public domain in the original; never
ingest a modern commentary, translation, introduction or study, even when it sits in the same file.

The Project Madurai ids below are the files in `data/text/` whose header names the work. They are
**candidates**: some are modern studies or anthologies about the work and must be dropped. Read each
header, keep only the original text, and record kept and dropped files in the ingest note. Three works
are **not in the mirror** (marked "find source"): locate a public-domain edition, record its URL and
edition, and mirror it to `data/text/` before parsing.

| Book key | Work | Approx. units | Candidates in `data/text/` | Field set | Group |
|---|---|---|---|---|---|
| `kamba_ramayanam` | Kamban, Iramavataram (6 kandams) | ~10,500 verses | pmuni0052, 0154, 0202, 0205, 0321, 0414_01-02, 0422_01-02, 0430, 0455, 0478, 0539, 0541_01-02, 0545_01-02, 0558_01-02, 0561_01-02, 0748 and later hits for "kampa" | `narrative`, units of 10-20 verses at sense breaks (padalam boundaries kept) | `epics_later` |
| `villi_bharatam` | Villiputhurar, Bharatam | ~4,350 | find source | `narrative` | `epics_later` |
| `kanda_puranam` | Kachiyappa Sivachariyar, Kanda Puranam | ~10,300 | pmuni0239, 0241, 0249, 0251, 0268, 0273, 0286_01-02, 0289_01-03, 0293_01-03, 0304, 0307_01-02, 0318_01-02 | `narrative` | `epics_later` |
| `thiruvilaiyadal` | Paranjothi, Thiruvilaiyadal Puranam | ~3,360 | pmuni0463_01-02, 0474_01-02, 0497 (pmuni0853_01 is a modern prose retelling: exclude) | `narrative` | `epics_later` |
| `nalavenba` | Pugazhendhi, Nalavenba | ~430 | pmuni0015 | `narrative` | `epics_later` |
| `seerapuranam` | Umaru Pulavar, Seerapuranam | ~5,000 | pmuni0167, 0168, 0174, 0175, 0178, 0184, 0190, 0203 | `narrative` | `epics_later` |
| `thembavani` | Veeramamunivar (Beschi), Thembavani | ~3,600 | find source | `narrative` | `epics_later` |
| `minor_genres` | Kalingattupparani; Nandikkalambakam; Muvar Ula; Kumaraguruparar's kalambakam and pillaitamil; other ula, parani, kovai, kalambakam and pillaitamil poems | one book key per poem | Kalingattupparani pmuni0123, 0730, 0970; Nandikkalambakam pmuni0142; Muvar Ula pmuni0116 (Ottakkuthar); Thakkayagapparani pmuni1016_01-02, 1038; Kumaraguruparar below | `song`; kovai poems `akam`; parani battle sections `narrative` | `prabandha_minor` |
| `kumaraguruparar` | Kumaraguruparar's works (Kandar Kalivenba, Meenakshi Ammai Pillaitamil, Madurai Kalambakam, Neethineri Vilakkam and the rest) | ~1,500 | pmuni0034_01, 0043, 0045, 0163, 0164, 0170, 0171, 0176, 0197_01-03, 0702 | `song`; Neethineri Vilakkam `ethics` | `devotional_later` |
| `thayumanavar` | Thayumanavar's songs | ~1,450 | pmuni0303, 0305, 0308_01-02, 0560 | `song` | `devotional_later` |
| `siddhanta` | The 14 Saiva Siddhanta sastras (Sivagnana Bodham, Sivagnana Siddhiyar, Thiruvarutpayan, Unmai Vilakkam and the rest), one book key each | ~2,000 in all | pmuni0068, 0080, 0081, 0255; find the others by header | `song` with `claims` marked closely (these are doctrine) | `siddhanta` |
| `bharathidasan` | Bharathidasan's poetry | ~1,500 | pmuni0084, 0086, 0089, 0090, 0093, 0104, 0108, 0159, 0165, 0166_01-02, 0177, 0669, 0874-0878, 0884, 0885_01-02, 0886, 0887 | `song`; long narrative poems `narrative` | `modern` |
| `nannul`, `yapparungalam` | Nannul; Yapparungalakkarikai | ~460; ~50 | Nannul pmuni0147, 0152; Yapparungalakkarikai pmuni0055 | frame tags only, as the Tholkappiyam | `grammar` |

Bharathidasan (1891-1964): his works were nationalised by the Tamil Nadu government. Confirm the
order and its date from a primary source and record it in `docs/ingest/bharathidasan.md` **before**
ingesting; if it cannot be confirmed, skip him and say so in the progress log.

Overlaps to keep separate: Kamban and Villi tell stories the Silappathikaram and Manimekalai allude to;
the Kanda Puranam and Thiruppugazh share Murugan's legend; Kumaraguruparar's Neethineri Vilakkam
belongs beside the ethics group; Seerapuranam and Thembavani are Islamic and Christian epics in the
Tamil epic form. Link across, never merge.

### 2.5 The puranams, the remaining genres and a full census (deferred: out of scope since 29 November 2026; do not start)

Added 28 November 2026, to close the corpus. Same rules as 2.4: ingest first, original text only,
candidates checked by header.

**Puranams** (field set `narrative`, group `puranam`, one book key each):

| Book key | Work | Candidates in `data/text/` |
|---|---|---|
| `koyil_puranam` | Umapathi Sivachariyar, Koyil Puranam (Chidambaram) | pmuni0447_01-02 |
| `kanchi_puranam` | Sivagnana Swamigal (part 1) and Kachiyappa Munivar (part 2), Kanchi Puranam | pmuni0292, 0294, 0299, 0302_01-02, 0486, 0491, 0498, 0501, 0520, 0527 |
| `perur_puranam` | Kachiyappa Munivar, Perur Puranam | pmuni0319_01-02, 0324_01-02 |
| `pattinathar_puranam` | Pattinathu Pillaiyar Puranam | pmuni0480 |
| `seekazhi_puranam` | Arunachala Kavirayar, Seekazhi Sthala Puranam | pmuni0472, 0477 |
| `sthala_puranams` | Thirunallaru, Thirukkuvam, Thiruppasur, Kandadevi, Veeravanam (Meenakshisundaram Pillai), Thiruvaiyaru, Thirumayilai, one book key each | pmuni0290, 0354, 0370, 0382, 0891, 1074_01-02, 1084 |
| find source | Thiruvathavurar Puranam, Thanigai Puranam, Naidatham, Arichandra Puranam, the Tamil Bhagavatam, Arunagirinathar's Kandar Anubhuti, Kandar Alangaram and Thiruvaguppu, Iratchaniya Yathrigam, Gopalakrishna Bharathi's Nandanar Charithiram, Arunachala Kavirayar's Rama Natakam | not in the mirror |

**Single works:** Kalladam (pmuni0244, `akam`), Kalamegam's songs (pmuni0220, 0765, `song`),
Ottakkuthar's Eetti Ezhupathu (pmuni0313), Vetri Verkai and Nanneri (pmuni0139, `ethics`, group
`ethics`), Manonmaniyam (pmuni0105, Sundaram Pillai, 1891, `narrative`, group `modern`).

**The minor genres in bulk** (group `prabandha_minor`). The mirror holds many more of these than 2.4
names: about 21 kalambakam, 39 pillaitamil, 33 kovai, 18 thoothu, 8 kuravanji, 3 pallu, 7 parani, 34
satakam, 24 anthathi and many malai files (by header search). Mark them in this order: the poems
with a named classical author before the 18th century; then the kuravanji, pallu and thoothu poems
(Kutrala Kuravanji, Mukkoodar Pallu, Thamizh Vidu Thoothu); then the satakams (`ethics` where they
argue conduct); then the rest. Kovai poems use `akam`.

**The census (do this before ingesting 2.4 or 2.5).** Write `docs/ingest/census.md`: one row for every
file in `data/text/` (about 1,380) giving its id, work, author, date if stated, and one status:
`in graph` (already a book), `planned` (a row of 2.4 or 2.5), `add` (original public-domain poetry not
yet listed: give it a book key and group, and add it to 2.5), `prose` (excluded), `modern study or
commentary` (excluded), or `in copyright` (excluded; give the author's death year). Prose plays such
as Pammal Sambandha Mudaliar's are `prose`. The census is the record that the corpus is complete:
when every row is `in graph` or excluded with a reason, the work is done. Update its counts in
`docs/astra-progress.md` after each wave.

---

## 3. The method (what every earlier wave did)

### 3.1 Mark

A marker reads one chapter from the Tamil and writes `kg/themes/<book>/chNNN.json`:
- per chapter: `chapter_theme` (one or two sentences), optional `structure_note`, `source_issues`;
- per unit ("verse" in the schema): `reading` (one to three sentences in the marker's own words),
  `concepts` (1-4 ids, most central first), optional `nuance` (what a quick reader would miss), and
  `uncertain: true` when the sense depends on a doubtful word split, an obscure word, an allusion the
  marker cannot identify, or a corrupt line; plus the field set's fields (3.3);
- `links`: each `{a, b, type, note, teaches}`; `b` is a key in the same book or `<book>:<key>` anywhere
  in the graph; `type` is one of `tension`, `agrees`, `develops`, `qualifies`, `same_image`,
  `parallel_domain`; `note` says what each verse does; `teaches` says what the pairing shows that
  neither verse shows alone. At most three links per unit; most units need none;
  **Claim no more than the lines show.** The note and `teaches` state only a relation that words in the two passages establish. Do not write that one passage explains, answers, replies to, causes, justifies or is the reason for something in the other, or that a poet borrows, corrects or changes another, unless a line says so or shared words prove it; then quote those words. When the shared phrase is one epithet in a list, say so and do not make it the poem's argument. Do not stretch a word's sense ("already felt" for உறு) or supply an image the verse lacks (a horn where the verse names only the bull and the calf). A real link with a modest `teaches` is graded sound; the same link with an overreaching `teaches` is graded weak. In Wave 29 (`kg/themes/sangam_grading/wave29/opus-comparison/`) a blind Opus 5.5 grader downgraded 24 of the 55 links the Astra graders accepted, almost all for this.
  This rule is in every marking brief; copy the current brief into each new wave;
- `new_concepts`: `{id, tamil, gloss, label_source}`, only when nothing in `concepts.json` fits, and
  each must be placed in a category of `concept_categories.json`.

### 3.2 Grade blind, merge strictest

1. `make_sangam_packets.py` shuffles every proposed link of the chosen chapters into packets (at most
   `PER_PACKET` links each) and mixes in hidden **calibration links** of known grade. The answers go to
   `key.json`, never into a packet.
2. **Two graders per packet** (`g1`, `g2`), each blind (rule 7), grade every link `sound`, `weak`,
   `forced` or `wrong`, with `teaches_holds`, an optional `better_type` and a reason citing the Tamil;
   Part B is a blind re-tag of the field set's experimental fields.
3. `score_sangam_grades.py` reports grades, calibration (each grader against the known grades) and
   agreement (exact, Cohen's kappa).
4. `merge_sangam_grades.py` keeps the **strictest** grade per link. Only `sound` links are threads in
   Nilai and bright bridges in the atlas.

### 3.3 The `song` field set (new; for Thirumurai, Prabandham, Vallalar, Bharathiyar)

Per unit, in addition to SCHEMA.md's fields:

| Field | Required | Values |
|---|---|---|
| `voice` | yes | `poet` (the poet's own voice) / `nayaki` (the poet as the woman in love with the god) / `mother` / `friend` / `devotee` (a voice addressing other devotees) / `god` / `other` (+ `voice_note`) |
| `akam_frame` | when `voice` is `nayaki`, `mother` or `friend` | `{thinai, situation, line}`: the akam convention reused |
| `deity` | when named | the form named, as the Tamil names it (`அம்பலவாணன்`, `அரங்கன்`, `அருட்பெருஞ்சோதி`, `கண்ணன்`, `பராசக்தி`) |
| `place` | when named | the shrine or place (`தில்லை`, `திருவரங்கம்`, `வடலூர்`) |
| `claims` | when the unit argues | `[{claim, school, stance, line}]` with `school` from `SCHOOLS` in `book_marks.py` (extend it with `nationalist`, `reformist`, `smarta`, `siddhanta` if needed, and say so) and `stance` `asserted` / `refuted` / `reported` |
| `echoes` | when the unit quotes or echoes an earlier text | `[{b, kind, words, line}]`, `b` a graph key, `kind` `quote` or `echo` |
| `polemic` | when the unit attacks another group | `{target, line}`; recorded, never endorsed |

Part B for `song` (blind re-tag by graders, to measure agreement on the new fields): `voice`,
`akam_frame.thinai`, and whether the unit `claims` anything (and which school).

### 3.4 What to watch for (the failure modes graders found most often, adapted)

- **Stock praise is not a theme.** Siva's matted hair and the Ganga, the burning of the three cities,
  Vishnu's avatars, conch and discus recur in almost every hymn. Concepts and links mark what is
  distinctive in a unit.
- **Shared topic is not a link.** "Both praise the Lord's feet" or "both lament the body" is weak at
  best. A link needs one verse answering another, a doctrine moving between periods or traditions, or an
  image changing use. A `teaches` sentence that restates the shared topic in grander words is the
  commonest failure.
- **Test every `tension`.** The two verses must make incompatible claims about the same thing; state
  which reading the conflict depends on. It was the most overused type in every audit.
- **Bridal mysticism is akam in another key.** Nammalvar's Thiruviruttam, Andal, parts of the Thevaram,
  the Thirukkovaiyar and Bharathi's Kannan Paattu reuse akam conventions. These are the richest bridges
  in the graph: mark `akam_frame`, and link to the Ettuthogai and Kilkanakku akam books **only** where
  the specific convention (the friend's speech, the mother's lament, the messenger bird, the thinai) is
  reused.
- **Polemic is a claim.** Sambandar and Appar attack the Jains and Buddhists; Vallalar attacks caste
  and ritual; the Alvars contest other gods. Record it in `claims` and `polemic`; link to the Jain epics
  or the Siddhars only where the same doctrine is argued.
- **Saiva-Vaishnava pairs are the new bridge to test**; a pair counts only if it beats the within-group
  baseline.
- **Vallalar and the Siddhars.** Vallalar's sixth Thirumurai (the deathless body, the light, the refusal
  of caste and scripture) is the clearest descendant of the Siddhar critique: link where the claim is
  the same claim, not where both mention light.
- **Bharathi reuses everything.** He echoes the Kural, Avvaiyar, the Alvars and the Siddhars by design:
  use `echoes` for those, and `links` only where the reuse changes the meaning (Avvaiyar's Aathichudi
  against his Puthiya Aathichudi is the model case).
- **Places and deities are data**, not concepts.
- **Hagiography is not doctrine.** Periya Puranam: mark who acts and what is claimed, as for the epics;
  link a life to the saint's own hymn only where the story cites it.
- **Don't invent certainty.** A short true reading beats a full confident one.

---

## 4. Models and the quality bar

- Markers and graders: the strongest model available. Wave 6 used a weaker model (Sonnet) to mark the
  Jain minor epics and Soolamani; their links held at 7-14% sound (10.0% overall), against 18.3% for the
  Opus-marked Civaka Cintamani chapters in the same wave and 30-58% for most other books
  (`kg/groups/all_link_audit.json`: `summary`, `by_book`).
- **From Wave 31: the marker is Astra (GPT 6.2, high effort); the two graders are Claude Opus 5.5
  (`g1`, high effort) and Gemini 4 Neon (`g2`, high effort).** Astra no longer grades. Neither grader
  shares the marker's model family. Wave 29's comparison
  (`docs/report/wave29-model-comparison.html`, `kg/themes/sangam_grading/wave29/opus-comparison/`,
  `neon-comparison/`) chose this pair: over 62 proposals and 8 controls they agreed on the sound
  decision for 50/62 (κ 0.613); Gemini fell on the right side of the sound line for 8/8 controls and
  Opus for 7/8. The Astra–Opus pair (κ 0.226) and Astra–Gemini pair (κ 0.250) failed the gate. Waves
  8-30 stay as published, graded by Astra; do not regrade them.
- **Merge the stricter grade, as before.** Expect a lower sound rate than waves 8-30 (the pair accepted
  29/62 = 47% of Wave 29's proposals against Astra's 89%). That is the intended effect, not a fault. The
  "Claim no more than the lines show" rule (3.1) is meant to raise it again; report the sound rate per
  wave so its effect is visible.
- **Usage limits: wait and resume, do not stop.** When the Claude or Antigravity CLI reports a usage or
  rate limit (for example Claude's 5-hour limit), that is not a failure. Leave the wave's packets
  sealed and queued in `<run>/`, note the time and the reset time the client reports (or retry every
  30 minutes if it gives none), and **keep marking the next wave on Codex meanwhile**. When the limit
  resets, grade the queued packets oldest wave first, then commit each wave in order once its grading
  and gate pass. Marking runs on Codex and grading on Claude and Google, so the budgets take turns
  rather than blocking each other. Never let more than two marked waves wait ungraded: if a third is
  ready, pause marking until grading catches up. Log each pause and resume in `docs/astra-progress.md`.
- **If a grader cannot run for any other reason** (the CLI is signed out, a refusal, malformed output
  twice), retry it once, then pause that wave's grading and say so in the progress log. **Never
  substitute an Astra or other GPT grader** without the owner's approval, and never publish a wave
  graded by one model only.
- Record the model and effort of every marker and grader (Stage 0, step 6) in `<run>/models.json`.
- **What gets published: only links both graders grade sound.** The stricter grade still decides
  each link, so a link enters the graph only when `g1` and `g2` both grade it sound. Nothing else from
  a wave is published, and no third grader breaks ties.
- **The gate, per wave and per field-set pilot** (3-5 chapters before marking the rest of a new field
  set). A wave passes and is committed when:
  - each grader is on the right side of the sound line for all but at most one of the wave's controls
    (an exact four-way match is reported but not required, since weak and forced both reject a link);
  - the joint sound rate is at least 20%;
  - no proposal is graded sound by one grader and forced or wrong by the other. A sound/weak split is a
    judgment about how much a link adds; a sound/forced or sound/wrong split is a misreading.

  Sound κ between the graders no longer blocks a wave, since a link they disagree on is not published
  either way. Report the wave's sound κ and the rolling pooled κ over every proposal this pair has
  graded from Wave 31, in the progress log and the methods report. If the rolling κ over 100 or more
  proposals falls below 0.5, keep going but flag it at the top of the progress log for the owner.

  If a wave fails, do not commit it: read the failing links against the Tamil and revise the marking
  brief (usually the `teaches` sentences) before re-marking. Packets with κ under 0.5 inside a passing
  wave are listed in the progress log, not blocked.
- **Wave 31.** Publish the links that both graders graded sound in **both** `wave31-retry` and
  `wave31-regrade` (24 of 47). Retire the control `arutpa:4367 -> tiruvasagam:270`: it was keyed sound
  by the old Astra graders, and both new graders graded it weak in two of three runs. With it removed,
  both runs pass the control test. Commit the retry's marks with these 24 links as Wave 31; keep
  `wave31/`, `wave31-retry/` and `wave31-regrade/` as the record of the attempts.
- **Controls from Wave 33 on** come only from links both graders graded alike (both sound or both
  weak) in **two independent rounds**. One round of agreement was not stable enough: two Wave 29
  controls that both graders called sound came back weak from both in Wave 32. The first such set is
  Wave 31's 24 links sound in both rounds and 7 weak in both (`wave31-retry/`, `wave31-regrade/`);
  later waves add theirs when a link is regraded. Never key controls from Astra-graded waves 8-30.
- **Retire a control when both graders reverse it** with a reason the current briefs support (for
  example a `Teaches` sentence that claims more than the lines show). Record it as retired with both
  reasons in the wave's `gate.json`; it is not counted and is not used again. A reversal by one grader
  alone is a miss, not a retirement.
- **Wave 32.** Retire `arutpa:thani:1:27 -> tirumanthiram:331` and
  `arutpa:thani:1:56 -> acharakkovai:97`: both graders graded them weak, because the `Teaches`
  sentences place the scene at a hermitage and before a pupil's first lessons, details the verses do
  not give. Keep all 83 proposal votes unchanged. Then run **one blind calibration packet** per
  grader: 12 links from the Wave 31 set above, 8 sound and 4 weak, shuffled, with the same song grader
  brief, each grader in a fresh session as in 4a. Nothing marks the packet as calibration. Each grader
  must match the key on the sound line for at least 11 of 12. If both pass, commit Wave 32 with its 49
  jointly sound links and add its 18 splits to the contested queue. If either fails, do not commit;
  stop and report to the owner with both graders' reasons on every miss.
- **Contested links are logged, not graded.** A proposal graded sound by one grader and weak by the
  other stays out of the graph. Append it to `kg/themes/sangam_grading/contested/queue.json` with its
  wave, run, brief, packet block, both grades and both reasons. Do not grade the queue or send it to
  another model; the owner will decide later how to review and publish it. For Wave 31, the queue holds
  every proposal that any grader graded sound in either run and that is not among the 24. Report the
  queue's size in each wave's progress entry.
- **Tholkappiyam frame tags: all three must agree (owner's decision, 29 November 2026).** A grammar
  wave proposes no links, so the joint-sound and κ-floor checks above do not apply to it. Use this rule
  instead. Treat each frame field of each unit separately. Publish a field's value only when the
  marker, g1 and g2 give the same value. For a set field, such as the feelings and their causes or the
  comparison basis and type, all three sets must be equal. An empty value counts as a value. Leave any
  other field out of the graph. Log it in `kg/themes/sangam_grading/contested/frame-queue.json` with
  its wave, unit ID, field, the three values and the graders' notes. Do not grade that queue, do not
  break ties, and do not let two readers outvote the third. A unit with some withheld fields still
  publishes the fields all three agree on. The wave gate for grammar is the calibration rule alone:
  each grader must match all controls but one. Report κ and exact agreement for every field, plus the
  number of fields published and withheld, without blocking on them. Apply this rule to the sealed
  originals of Wave 36-pilot, verify the pilot and commit it. Then mark the remaining 72 chapters in
  waves under the same rule.

---

## 4a. Run markers and graders in parallel

There are about 580 chapters and 125 grading packets. One at a time, that is weeks of running; in
parallel it is days. You are the orchestrator: you do Stage 0, the briefs, the packets, the merges, the
rebuilds, the checks and every commit. Markers and graders are **workers** you start in parallel.

- **How to start workers.** Use sub-agents if your environment has them. Otherwise start each worker
  as its own non-interactive `codex exec` process in the background, with the prompt from section 8.2
  (marker) or 8.3 (grader), and wait for all of them before the next step. Check `codex exec --help` for
  the flags that set the working folder, the approval mode and the output file in your version; do not
  guess them. Log each worker's output to `/tmp/astra/<run>/<worker>.log` (outside the repository).
- **How many at once.** Start with 6 workers. Raise it to 8-10 if they finish without errors or rate
  limits; lower it at the first rate-limit error. Never more workers than chapters.
- **Markers:** one worker per 1-3 chapters of the same book. A worker writes only its own
  `kg/themes/<book>/chNNN.json` files and **never commits**, so workers cannot conflict. When a worker
  finishes, run `book_marks.py <book> check` on its chapters yourself; re-run a worker once whose
  chapters fail, then mark them yourself if it fails again.
- **Graders:** two workers per packet, each in its own empty temporary folder outside the repository
  holding only the packet and the grader brief (rule 7), started with the section 8.3 prompt:
  - `g1` Claude Opus 5.5: the `claude` CLI in print mode (`claude -p`) with the Opus 5.5 model and
    high effort, run from inside that folder, with tools limited to reading and writing files there and
    no web access.
  - `g2` Gemini 4 Neon: the Antigravity CLI `agy` in print mode (`agy --print`) with the Gemini 4 Neon
    model, `--effort high` and `--sandbox`, with that folder as its only workspace (a fresh project or
    `--add-dir`), no web access.
  Check `claude --help` and `agy --help` for the exact flag names and model ids in the installed
  versions; do not guess them. Confirm each run's model from its own output, and record the run time
  and any token counts each client reports. Run a one-packet smoke test of both before the first
  wave. Run **at most 3 Claude graders and 3 Gemini graders at once**, so a wave's usage spreads out rather
  than spiking inside one 5-hour window; go lower at the first rate-limit error, never higher. Copy each `packet_N.<g>.json` back into `<run>/graded/` yourself, and check
  it parses and its endpoints match the packet before scoring.
- **Links across parallel chapters.** A marker can only link to verses already marked. Chapters marked
  in the same wave do not see each other; that is acceptable (later waves link back to them). Do not
  hold a wave back to get those links.
- **Commit once per wave**, after all of the wave's workers are done, checked and graded, and the
  rebuild in 6.5 passes. Never let a worker commit.
- **Record** in `docs/astra-progress.md` how many workers ran per wave and the wave's wall time, so the
  pace can be judged.

## 5. Stage 0: engineering (one session, before any marking)

Do the steps in order. After each, run the regression check: rebuild with no new marks and confirm
`kg/groups/` and `viz/data_*.js` are byte-identical to before, except where a step says otherwise.

```bash
python3 -I scripts/merge_sangam_grades.py && python3 -I scripts/build_group_graphs.py && python3 -I scripts/export_viz.py
git status --short kg/groups viz          # must be empty for a pure refactor step
```

1. **Ingest Vallalar and Bharathiyar** (follow `docs/ingest-brief.md`; models: `scripts/parse_kural.py`,
   `scripts/parse_tiruvasagam.py`, `scripts/build_epics_core.py` for line units). Write
   `scripts/parse_arutpa.py` -> `kg/core/arutpa.jsonl` (+ `kg/core/arutpa_units.jsonl` for the Agaval) and
   `scripts/parse_bharathi.py` -> `kg/core/bharathi.jsonl` (+ `bharathi_units.jsonl` for Kuyil Paattu and
   Panchali Sabatham). Each record: `id` (`arutpa:<printed number>`, `bharathi:<collection>:<poem>`),
   `number`, the printed numbering, `thirumurai`/`collection`, `pathigam`/`poem` and its title, `tamil`
   (lines), and `source` (the pmuni file). Report the count per part against the printed ranges above
   and every gap or duplicate in the parser's output.
2. **Register the books** in `scripts/book_marks.py`: add each new book key to `NEW` with its field set
   and chapter scheme (`("key", (field,), min, max)` runs, `("units",)`, or a new `("pathigam",)`
   scheme for the Thevaram and Arutpa 1-5 that makes one unit per pathigam with its verses as lines),
   with the `thirumurai.jsonl` filters of 2.1. Add the `song` field set and make `check` validate every
   field of 3.3 (types, required-when rules, vocabularies, that `echoes.b` and link targets exist).
   Add the new books to `GROUP` in `scripts/make_sangam_packets.py`.
3. **Grader brief wiring**: add `song` to `BRIEF` in `make_sangam_packets.py` (-> `docs/song-grader-brief.md`),
   with its packet printing (Tamil with numbered lines, reading, voice, akam_frame, deity, place, claims,
   for each end) and its Part B; teach `score_sangam_grades.py` the `song` Part B (kappa on voice and
   on "claims", Jaccard on schools).
4. **Groups**: add `thirumurai` ("Thirumurai, the Nayanmars"), `prabandham` ("Divya Prabandham, the
   Alvars") and `modern` ("Vallalar and Bharathiyar") to `GROUP_NAMES` in `scripts/build_group_graphs.py`,
   to `docs/corpus-groups.md` (a row each, with core concern and frame) and to `scripts/gen_report.py`
   (`GN`). Teach `build_group_graphs.py` the `song` fields (nodes: `voice`, `akam_frame`, `deity`,
   `place`; edges: `CLAIMS`, `ECHOES`, `POLEMIC`, and `NAMES` for deity and place as Entity nodes).
5. **Calibration fix**: in `merge_sangam_grades.py`, keep a calibration link's regrade in its `grades`
   list but do not let it lower that link's merged grade (wave 7 demoted nanmanikkadigai:70 -> kural:83
   from sound to weak this way). Expected diff: that one link returns to sound; say so in the commit.
6. **Model provenance**: `merge_sangam_grades.py` hard-codes `grader_model()` and `marker_model()` (Opus,
   except wave 6's Sonnet) and `export_viz.py` flags only `sonnet`. Replace both with a record: each run
   directory gets a `models.json` (`{"marker": {...per book/chapter...}, "graders": {"g1": "...", "g2": "..."}}`)
   and the existing runs get one written from the current hard-coded facts, so nothing changes for them.
   The atlas then shows the marker model of any verse not marked by Opus.
7. **Atlas and site registries** (section 6.1): add every new book to `BOOKS` in `scripts/export_viz.py`
   and `BOOK_NAME` in `site/nilai/v4/build.py`, and to `story_ta.json`'s `books`; add the new groups to
   `GROUP_ORDER` and `GROUP_SHORT` in `viz/index.html`, to `GROUP_LABEL` in `site/nilai/v4/build.py`, and
   to `story_ta.json`'s `groups` and `trad`; add a `songFrame` to the atlas (6.2). With no new marks,
   nothing new appears yet, and the regression check must pass.
8. **Remove hard-coded counts** so the pages follow the graph (6.4).

**Stage 0 is done when:** both parsers run and report counts; `book_marks.py <book> chapters` lists
sensible chapters for every new book; `check` passes a hand-made valid sample chapter and rejects a bad
one (missing `voice`, unknown concept, link to a missing key); `make_sangam_packets.py` builds a packet
for the sample with the `song` brief and no in-copyright field in it (`grep -c hart packet_1.md` = 0);
the regression check passes (apart from step 5's one link); and one commit per step is on `main`.

---

## 6. Keeping the Tamil Corpus Atlas (and the other pages) current

The atlas is `viz/index.html`, a single page that loads `viz/data_core.js` and then every file in
`window.KG_FILES` (one per group, split by book if a group passes 16 MB). It shows only **marked**
verses: a book appears once its first chapter is built. Update it after **every** wave.

### 6.1 Registries (Stage 0, once per new book or group)

- `scripts/export_viz.py`, `BOOKS`: `book: (prefix, English name, Tamil name, hue, unit word)`. The
  prefix is the short id the atlas uses in links and search (`#verse-<prefix>:<key>`); it must be unique
  (an assert checks). Suggested: `tiruvasagam` `tvs`, `thiruvisaippa` `tvi`, `thirumurai11` `t11`,
  `thirukkovaiyar` `tko`, `thevaram` `tvr`, `periya_puranam` `ppr`, `prabandham` `dp`, `avvaiyar` `av`,
  `arutpa` `ar`, `bharathi` `bh`. Hues: pick ones not already used (0-360; list the used ones first).
  Unit words: `stanzas`, `pathigams`, `pasurams`, `decades`, `songs`, `poems`, `units`, `sayings`.
- `viz/index.html`: `GROUP_ORDER` (where the group sits in lists, the matrix and the graph) and
  `GROUP_SHORT` (its short label).
- New book names resolve in the atlas search by key, English and Tamil name automatically: the search
  builds its table from `KG.books` (`NAME_BOOK` in `viz/index.html`). Verse references like
  `<English name> 12` work once the book's prefix and key scheme are in `BOOKS`; test a few per book.

### 6.2 The verse detail frame for `song`

`viz/index.html` picks a frame by field set (`fs` in `KG.books`): `sangamFrame`, `ethicsFrame`,
`narrativeFrame`. Add `songFrame(v)` showing voice, akam frame, deity, place, claims (school, stance),
echoes (each a link to its verse) and polemic, with the same styles as the others. Export these fields
compactly in `group_book_verses()` of `export_viz.py` (short keys, as the other frames do: e.g. `vo`,
`af`, `dy`, `pl`, `cl`, `ec`, `pm`). Make deity, place, voice and school **clickable pivots** like the
existing poet and karu pivots (`#pivot-<kind>-<name>`), and add them to the full-text search's pivot
results. Never export a `hart`, `shanmuganar` or other modern field, nor the reference-only `ramabharathi` field.

### 6.3 Progress in the atlas

So the owner can see the work advance:
- add to each book in `KG.books` its total units from `kg/core` (`total`) beside `verses` (marked), and
  show "marked 120 of 661" in the book list and book header while a book is incomplete;
- show the group in the Bridges matrix as soon as it has graded links; the matrix's "ungraded" count
  must be 0 after every wave.

### 6.4 Counts that must follow the graph (no hard-coded numbers)

These say "forty", "40", "20,606" or "nine groups" today. Make each read the number from the data:
- `viz/index.html`: the `<h1>` ("40 books in nine groups") and the graph's `aria-label` ("forty Tamil
  books") -> from `KG.books` and `KG.groups`.
- `site/nilai/v4/build.py`: the guard `if N_BOOKS != 40` and the texts in `story.json` / `story_ta.json`
  that say "forty books" / "நாற்பது நூல்கள்" (`epilogue.E2.body`): replace with `{books}` filled from
  `N_BOOKS` (the `FMT` dict already fills `{sound}` and `{verses}`; add `books`), numerals in both
  languages. Nilai's walks do not change; only its counts and its constellation of books do.
- `scripts/build_publish.py`: the landing page's "forty books" and `20606` -> from `kg/groups/index.json`.
- `docs/report/index.html` via `scripts/gen_report.py` (group names `GN`).

### 6.5 After every wave, run in this order

```bash
python3 -I scripts/book_marks.py <book> check <chapters>          # every chapter of the wave
python3 -I scripts/score_sangam_grades.py kg/themes/sangam_grading/<run>
python3 -I scripts/merge_sangam_grades.py
python3 -I scripts/build_group_graphs.py
python3 -I scripts/export_viz.py                                   # prints books, verses, links, dropped, shard sizes
grep -c not_audited kg/groups/*/edges.jsonl                         # every count must be 0
python3 -I site/nilai/v4/validate_chapters.py                      # must print VALIDATION PASSED
python3 -I site/nilai/v4/build.py
python3 -I scripts/gen_report.py
python3 -I scripts/build_publish.py                                # must end "wrote public/: ..."
```

Then check the atlas in a browser, served from `public/` so its links to Nilai and the Research Atlas
work (`python3 -I -m http.server 8821 --bind 127.0.0.1 --directory public`, then
`http://localhost:8821/viz/index.html`):
- no console errors; the loading count reaches every file;
- the new book appears with its Tamil and English names, its marked/total count, and its shape;
- `#verse-<prefix>:<key>` opens a new verse, and clicking a verse sets that hash;
- searching the book's English name, its Tamil name, a distinctive Tamil word from a marked verse, and a
  deity or place returns results;
- the song frame shows voice, deity, place, claims and echoes, and the pivots list their verses;
- the Bridges matrix shows the new group with its sound % and no ungraded links;
- at 375px wide there is no sideways scrolling;
- Nilai v4 (`/site/nilai/v4/index.html`) still builds and its first graph beat shows the new books'
  clusters without labels colliding (screenshot it).

**Shard budget.** The atlas loads every shard at start (about 39 MB now). The new books may roughly
double that. If total `viz/data_*.js` passes 80 MB, or the atlas takes more than ~15 s to load on a
laptop, change the loader to fetch `data_core.js` first and each group's shard on demand (when the group
is shown, searched or linked to), keeping full-text search working by loading remaining shards in the
background with the existing progress count. Do this as its own commit with before/after load times.

---

## 7. Stages after Stage 0

### Stage 1: briefs

Write, modelled on the existing ones (same sections, same reply formats):
- `docs/song-marking-brief.md`: how to read a hymn, pathigam, decade or poem; the `song` fields; section
  3.4; per-book notes (form, voices, what is stock, what is distinctive) for Tiruvasagam, Thirumurai 9
  and 11, the Prabandham works, the Thevaram, Vallalar, Bharathiyar; link targets and how to find them
  (`book_marks.py index OUT` and `grep`); rule 4; the reply format.
- `docs/song-grader-brief.md`: Part A as `docs/sangam-grader-brief.md` with section 3.4's failure modes;
  Part B the blind re-tag of 3.3.
- Avvaiyar uses `docs/ethics-marking-brief.md` with a short addendum (Aathichudi's one-line sayings are
  units; Nalvazhi and Moodurai are venbas). Thirukkovaiyar uses `docs/sangam-marking-brief.md`'s akam
  rules with an addendum (the kovai's sequence of situations; the god as the hero's patron). Periya
  Puranam uses `docs/epic-marking-brief.md` with an addendum (the cast is the Nayanmars; mark the saint
  and the miracle as event, the claim as claim).

**Done when** a pilot marker follows the brief without questions (the pilot shows this).

### Stage 2: pilot of each new field set or brief

`song` (Tiruvasagam, 3-5 chapters), then Avvaiyar (ethics addendum) and the Tholkappiyam frame tags
when their turn comes (Thirukkovaiyar and Periya Puranam are deferred, 2.3). For each:
1. one marker per chapter; `check` passes;
2. `python3 -I scripts/make_sangam_packets.py kg/themes/sangam_grading/<run> <book>:<ch> ...`
   (run names continue the series: `wave8-pilot`, `wave8`, `wave9`, ...);
3. two blind graders per packet (rule 7): `g1` Claude Opus 5.5 and `g2` Gemini 4 Neon (4a); save to
   `<run>/graded/packet_N.g1.json` and `.g2.json`; write `<run>/models.json`;
4. score; read the scores and ten readings yourself; revise the briefs if section 4's gate fails.

### Stage 3: waves

Marking in parallel (section 4a: one worker per 1-3 chapters), then grading in parallel (two workers per packet), then section 6.5, then a commit:

```
Wave <n>: <book> chapters <a>-<b>

<units> units marked (<uncertain> uncertain), <links> links proposed.
Grades (strictest): <sound> sound, <weak> weak, <forced> forced, <wrong> wrong (<pct>% sound).
Calibration: g1 <x>/<y>, g2 <x>/<y>. Agreement: kappa <k> on grade, <k> on sound.
Markers: <model>. Graders: g1 <model>, g2 <model>.
New concepts: <ids>. Text problems: <n> (see chapter source_issues).
```

Keep `docs/astra-progress.md` current: one row per book (units total, marked, chapters, links, sound %,
last wave) and one line per wave.

### Stage 4: report

`docs/song-wave-report.md`: per book and per group units marked, links, grades and sound %, within-group
against cross-group sound %, the strongest new sound bridges (Saiva-Vaishnava, song-akam, Vallalar-
Siddhar, Bharathi-Kural/Avvaiyar, polemic-Jain), grader calibration and agreement, uncertain counts, text
problems, and what the briefs got wrong. Update `docs/corpus-summary.md` with the new totals.

---

## 8. Prompts (copy-ready)

### 8.1 Astra, the orchestrator (you)

> You are continuing a knowledge graph of Tamil literature at
> `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`. Read `docs/astra-brief.md` in full, then
> `kg/themes/SCHEMA.md`, `docs/corpus-groups.md`, `docs/next-books.md`, `docs/ingest-brief.md`,
> `docs/thiruppugazh-marking-brief.md`, `docs/epic-marking-brief.md`, `docs/sangam-grader-brief.md` and
> the docstrings of every script in section 1. Do Stage 0 (section 5) step by step with its regression
> check and one commit per step; then Stage 1; then the Stage 2 pilot of the `song` field set on
> Tiruvasagam. Stop after the pilot and report its numbers (grades, calibration, kappa), ten sample
> readings and any brief changes, before starting the waves. Follow section 0's rules without exception:
> `python3 -I`, standard library only; modern translations and commentaries are references only, never
> quoted, packeted or exported; no web search; Siddha content is history; graders blind and never in
> your own context; commit to `main`, never push, never rewrite history; report failures as they are.

### 8.2 Marker (one per 1-3 chapters)

> You are marking [BOOK] chapters [N, M] for a knowledge graph of Tamil literature at
> `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`. Read `docs/[song|ethics|sangam|epic]-marking-brief.md`
> and `kg/themes/SCHEMA.md` and follow them exactly; read the worked examples they name. Print your
> chapters with `python3 -I scripts/book_marks.py [BOOK] show [N M]`. Write `kg/themes/[BOOK]/chNNN.json`
> for each and run `python3 -I scripts/book_marks.py [BOOK] check [N M]` until it passes. Read the Tamil
> first; readings are in your own words; use `uncertain` whenever the sense is not secure. Links are few,
> each with a `teaches` sentence that says what the pair shows that neither shows alone; read the other
> verse before linking (`book_marks.py <book> show <chapter>`, or grep `[INDEX PATH]`). You may consult
> a modern translation in the record only to check a hard sense; never quote or closely paraphrase it.
> No web search. Edit only your chapter files; do not commit. Reply only with: chapters done, new
> concept ids, link counts by target book, units marked uncertain, and text problems.

### 8.3 Grader (two per packet, `g1` Claude Opus 5.5 and `g2` Gemini 4 Neon; each alone in an empty folder with two files)

> You are grading links in a knowledge graph of Tamil literature. Your folder holds a packet
> (`packet_[N].md`) and a brief (`[song|sangam|ethics|epic]-grader-brief.md`). Read the brief, then the
> packet, and nothing else: no other files, no web, no recalled modern translation or commentary. Grade
> every link on its merits from the Tamil; the readings were written by another agent and are a claim to
> check, not evidence. Do not aim for any share of passes or failures. Write the JSON the packet asks for
> to `packet_[N].[g1|g2].json` in this folder. Reasons cite the Tamil.

### 8.4 Ingest (one per book: Vallalar, Bharathiyar)

> Follow `docs/ingest-brief.md` and section 2.2 of `docs/astra-brief.md` to ingest [Vallalar's
> Thiruvarutpa | Bharathiyar's poetry] from the Project Madurai files listed there into
> `kg/core/[arutpa|bharathi].jsonl` (and `_units.jsonl` for the long poems), with
> `scripts/parse_[arutpa|bharathi].py` (standard library, `python3 -I`, reading only `data/text/`).
> Keep the printed numbering, the part, the pathigam or poem and its title, and the source file. Exclude
> prose. Store no modern translation or commentary. Report counts per part against the printed ranges,
> every gap, duplicate and corrupt line, and commit to `main`.

### 8.5 Stage 0 engineer

> Do Stage 0 of `docs/astra-brief.md` (section 5) in `/Users/harilakshmanan/Cursor/cosci_knowledge_graph`,
> steps 1-8 in order, each followed by the regression check and its own commit. Follow the patterns
> already in each file; keep every existing book's output byte-identical except step 5's one link. Then
> run every Stage 0 acceptance check and report each result.

---

## 9. Will this complete the Tamil corpus?

No, by the owner's decision of 29 November 2026. When Tholkappiyam is committed the graph will hold
all of the Sangam (Ettuthogai 8 of 8, Pattupattu 10 of 10), the Pathinenkilkanakku (18 of 18), the
five great and five minor epics, the Tirumanthiram, the Thiruppugazh, the Siddhars, Tiruvasagam,
Thirumurai 11, Thiruvisaippa and Thiruppallandu, the whole Nalayira Divya Prabandham, Vallalar's
Thiruvarutpa, Bharathiyar's poetry, Avvaiyar and the Tholkappiyam.

Left out: Thevaram (Thirumurai 1-7), Thirukkovaiyar and Periya Puranam (Thirumurai 12), which are
parsed in `kg/core/` but unmarked, and everything in sections 2.4 and 2.5 (Kamban, Villi, the
puranams, the minor genres, Kumaraguruparar, Thayumanavar, the Siddhanta sastras, the later grammars,
Bharathidasan) with the census. The Stage 4 report must say so plainly, so no reader takes the graph
for the whole corpus. Also outside it by design: prose, folk song, and writers still in copyright.

Overlaps to keep separate: Pattinathar appears in the Siddhar songs and in Thirumurai 11 (Pattinathu
Pillaiyar) with different attributions; Bharathi's Puthiya Aathichudi answers Avvaiyar's Aathichudi;
link them, never merge them.
