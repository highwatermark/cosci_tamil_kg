# Tamil Literary Knowledge Graph

A knowledge graph of classical and devotional Tamil literature, built from a mirror of the
[Project Madurai list of works](https://www.projectmadurai.org/pmworks.html) (crawled 2026-10-31;
the list was last updated by the site on 20 May 2026).

![The Atlas links ring: every link graded sound between two different books, lit one group at a time](docs/img/atlas_ring.gif)

*The Atlas's links ring. Each tick on the ring is a verse, grouped by book and tradition. Each line is a link that both graders called sound between two different books: 5,774 links across 47 books. The animation lights up one group at a time. Open it live in the [Tamil Corpus Atlas](https://highwatermark.github.io/cosci_tamil_kg/viz/) (Links view, three or more books shown).*

## Status: complete (29 November 2026)

The project reached its planned end with Stage 4 (commit `7434acf`). By the owner's decision of
29 November 2026, the scope closed after Bharathiyar, Avvaiyar and the Tholkappiyam.

| | |
|---|---|
| Books | 48, in 14 groups (47 literary books and the Tholkappiyam) |
| Literary verses and units | 28,008, each with a reading and concepts |
| Grammar verses (Tholkappiyam) | 1,603 in 76 chapters (the payiram and 1,602 nurpas) |
| Grammar tags, published / held back | 37,439 / 4,239 (published only where the marker and both graders agree) |
| Links, all graded | 18,119, of which 10,709 sound |
| Links between groups | 7,514, of which 3,952 sound |
| Shared concepts | 532 |

**Where to start.** Build the site with `python3 -I scripts/build_publish.py`, serve it with
`python3 -I -m http.server 8821 --bind 127.0.0.1 --directory public`, and open
`http://localhost:8821/`. The landing page links to:

- **Tamil Corpus Atlas** (`viz/index.html`): every marked verse, link, concept and bridge.
- **Nilai** (`site/nilai/v4/index.html`): thirteen bilingual walks through the graph.
- **Methods report** (`docs/report/index.html`): grader agreement by wave and field.
- **Research Atlas** (`research-atlas/dist/index.html`): the Siddhar-and-science comparisons, with their controls and sources.

**Reports.** [docs/song-wave-report.md](docs/song-wave-report.md) is the Stage 4 report for the final
seven books and the grammar. [docs/corpus-summary.md](docs/corpus-summary.md) gives the whole graph's
current counts. [docs/astra-progress.md](docs/astra-progress.md) logs every wave.
[docs/astra-brief.md](docs/astra-brief.md) holds the method and publication rules.

**How links were graded.** Each proposed link was graded blind by two models, and the stricter grade
won. From Wave 31 a link enters the graph only if both graders call it sound. Links one grader passed
and the other did not (86) are logged in `kg/themes/sangam_grading/contested/queue.json`. Grammar tags
the three readers did not all agree on are logged in `contested/frame-queue.json`. Both queues are
kept ungraded for a later decision. No Tamil scholar has reviewed any of this.

**Not covered.** Thevaram (Thirumurai 1–7), Thirukkovaiyar and Periya Puranam are parsed but
unmarked. Kamban, Villi, the puranams, later grammars, the remaining genres and the corpus census are
deferred (`docs/astra-brief.md` §2.4–2.5). Prose, folk song and authors still in copyright are outside
the project by design.

The sections below record how the corpus and the early graph were built.

## Licence

- **Code** (scripts, build scripts, page code): MIT, in [LICENSE](LICENSE).
- **The project's data and writing** (readings, concepts, links, grades, frame tags, briefs,
  reports, Nilai's text and images): CC BY 4.0, in [LICENSE-DATA](LICENSE-DATA).
- **Tamil source texts**: public-domain works in Project Madurai's electronic editions. They are
  not relicensed here. Credit Project Madurai, and keep its header pages if you redistribute
  its files. [NOTICE](NOTICE) lists every source and what is deliberately left out.

## Set it up yourself

Everything needed to rebuild or extend the graph is in this repository except the source mirror,
which you fetch yourself from Project Madurai. Python 3 standard library only, unless noted.

1. **Clone and enable the copyright filter.** Do this before your first `git add`:

   ```bash
   git config filter.strip-modern.clean "python3 -I scripts/git_strip_modern_commentary.py"
   git config filter.strip-modern.smudge cat
   git config filter.strip-modern.required false
   ```

2. **Fetch the mirror.** The crawler downloads the Project Madurai list of works and every linked
   file into `data/raw/`, waiting 0.5 s between requests; it can be stopped and restarted. Then
   extract plain text into `data/text/`. Both folders are git-ignored and never committed. Each
   Project Madurai file may be redistributed only with its header page intact, and some works are
   modern contributions shared with Project Madurai alone, so keep the mirror local.

   ```bash
   python3 -I scripts/crawl.py
   python3 -I scripts/extract.py
   ```

   `--extras` on `crawl.py` also fetches the modern commentaries used as local reference witnesses
   (Kalaignar, Mudaliar, Shanmuganar). They are in copyright: `.gitignore` keeps them out, and the
   filter in step 1 blanks their quotations in committed files.

3. **What needs the mirror.** Viewing needs nothing extra: the verse text the pages show is
   committed in `kg/core/*.jsonl`, the marks, grades and links in `kg/themes/` and `kg/groups/`,
   and the Atlas data in `viz/data_*.js`. Without the mirror you can also rebuild the group
   graphs, Nilai and the methods report, and run the tests (six that read source files skip).
   You need the mirror to re-parse or add a book (`scripts/parse_<book>.py`) and to rebuild the
   Atlas data, because `scripts/export_viz.py` re-checks Bharathiyar's printed headings against
   the source text.

4. **Add or extend a book.** Parse it into `kg/core/`, register it in `scripts/book_marks.py` and
   `scripts/export_viz.py`, then mark and grade it in waves. `docs/astra-brief.md` is the full
   method: the marking briefs, blind packets with hidden controls (`scripts/make_sangam_packets.py`),
   scoring (`scripts/score_sangam_grades.py`), the publication rules, and `docs/astra-progress.md`
   logs every wave as a worked example.

5. **Rebuild the graph and the pages**, in this order:

   ```bash
   python3 -I scripts/merge_sangam_grades.py
   python3 -I scripts/build_group_graphs.py
   python3 -I scripts/export_viz.py
   python3 -I site/nilai/v4/validate_chapters.py
   python3 -I site/nilai/v4/build.py
   python3 -I scripts/gen_report.py
   python3 -I scripts/build_publish.py
   python3 -I -m http.server 8821 --bind 127.0.0.1 --directory public
   ```

   Then open `http://localhost:8821/`. Run the tests with
   `python3 -I -m unittest discover -s scripts -p 'test_*.py'`.

   - The Tamil Research Atlas is built into `research-atlas/dist/` by
     `python3 -I research-atlas/assemble.py`, which reads its comparisons and sources from this repository.
   - On a fresh checkout, `site/nilai/v4/build.py` may re-encode the `.webp` images in
     `site/nilai/assets/web/` because it compares file times. Discard those changes with
     `git checkout -- site/nilai/assets/web`.
   - `pdf_review.py` alone needs the hash-pinned package in `requirements.txt`. Nilai's image
     step uses `cwebp`.

## Terms of use & corpus setup

This repository contains the **crawler/extraction scripts, catalog metadata, knowledge graph (`kg/`), and Nilai bilingual explorer (`site/`)**, which reference and link across works using brief verbatim quotes.

Full source texts (`data/raw/`, `data/text/`, and `data/pdf_text/`) are **excluded and gitignored** from the current tree because Project Madurai includes both public-domain classical works and modern contributions/translations hosted with author consent given specifically to Project Madurai.

To rebuild the local text corpus yourself:

```bash
python3 scripts/crawl.py
python3 scripts/extract.py
```

When working with crawled texts locally, preserve Project Madurai's header pages intact and check individual copyright/translation notices before redistributing any full text.

## Copyright

Modern commentaries are in copyright, so the repository does not carry them: Kalaignar
(M. Karunanidhi) on the Kural, and V. Mahadeva Mudaliar and Sundara Shanmuganar on the
Naladiyar, Nalvazhi and Thirumurugaatruppadai. Parimelazhagar, Manakkudavar, Arumuga Navalar
and Pope are public domain and stay.
The clean filter empties private editorial gloss lists in committed Siddhar core records and preserves the Tamil verse, source locators and public-domain 1887 variant notes.

- **Source files** (`pmuni0612`, `0518`, `0774`, `0777`, `0778` in `data/raw/utf8/`,
  `data/text/` and `data/raw/pdf/`) are listed in `.gitignore` and are not in this repository.
  A fresh clone lacks them; `crawl.py` fetches any file its log records but the disk lacks,
  and `extract.py` rebuilds the text:

  ```bash
  python3 -I scripts/crawl.py --extras
  python3 -I scripts/extract.py
  ```

  The parsers that read them (`parse_naladiyar.py`, `parse_avvaiyar.py`,
  `parse_thirumurai.py`, `align_commentaries.py`, `build_kural_graph.py`) need them back
  before they are rerun.
- **Derived files** that quote these commentaries (listed in `.gitattributes`) go through a
  git clean filter, `scripts/git_strip_modern_commentary.py`. The committed copy has the
  quotations blanked; the working copy keeps them. Run this once in every clone, before the
  first `git add`, or git commits the full text:

  ```bash
  git config filter.strip-modern.clean "python3 -I scripts/git_strip_modern_commentary.py"
  git config filter.strip-modern.smudge cat
  git config filter.strip-modern.required false
  ```

  A fresh clone checks out the blanked copies, so the builders there see empty quotations
  for these commentators until they are rebuilt from the re-fetched sources.
- **History:** on 30 November 2026 the history was rewritten. The Project Madurai mirror (`data/raw/`, `data/text/`, `data/pdf_text/`) and the in-copyright commentary and translation quotations were removed from every commit, and this repository was recreated from the cleaned history. No commit in it holds them.

## Layout

| Path | Contents |
|---|---|
| `data/catalog/works.jsonl` | One record per row of the list: title, author, genre, linked files |
| `data/catalog/documents.jsonl` | One record per file: URL, hash, language hint, quality figures |
| `data/catalog/report.json` | Coverage figures and every failed URL |
| `data/catalog/rows.jsonl` | Rows as parsed from the list, including repaired links |
| `data/catalog/fetch_log.jsonl` | One record per URL requested |
| `data/text/` | Plain text for mining, one file per Unicode page |
| `data/raw/` | Unmodified HTML, PDF and images, laid out as under `/pm_etexts/` |
| `data/source/` | The list of works, sitemap, robots.txt and site info pages |
| `data/catalog/pdf_review.csv` | Review sheet for every PDF, with its grade and readable source |
| `data/pdf_text/` | Text of the PDFs graded usable; pages split by form feed |
| `kg/` | Knowledge graph nodes and edges, plus reading marks |
| `scripts/` | `crawl.py`, `extract.py`, `pdf_review.py` and `build_graph.py` |

## Coverage

| | |
|---|---|
| Rows in the list | 1,283 |
| Rows with Unicode text | 1,280 (1,268 by a link in the list, 12 inferred from the work number) |
| Files fetched | 2,719: 1,382 Unicode HTML, 1,308 PDF, 28 images, 1 TSCII |
| Text extracted | 171 million characters in 1,382 files |
| Language hints | 1,348 Tamil, 28 English, 6 mixed |

**Rows with no file found:** row 451 (work 330), row 1041 (work 890) and row 1105 (work
946). The list gives no links for them, and the likely filenames returned 404.

**Failed URLs: 112.** All are listed in `report.json` or `fetch_log.jsonl`.

- 72 were linked from the list or from inside a text: 30 images, 23 PDFs, 18 HTML pages and 1
  directory. These returned 403 or 404 from the site. Of the 41 failed HTML and PDF links,
  21 have another part of the same work under a filename such as `_01`, and 34 are linked
  directly from a row of the list.
- 36 came from the sitemap, which contains stale entries.
- 4 were filename guesses for rows with no links.

## Data notes

- **Rows and files are many-to-many.** One file can hold several titles, and one title can
  span several files. Join them through `row_ids` in `documents.jsonl`.
- **Check `catalog_match`.** `row_link` means the list links the file. `inferred` means the
  file came from the sitemap or a page link and was matched by the number in its filename,
  so treat that link as less certain. `none` means no match.
- **Work numbers are not unique** to a row, and some hold two values, such as `946_01, 946_02`.
  Use `row` as the key.
- **Six links were repaired** where the list has typos, such as `pm0798,pdf`. Repairs are
  recorded in `rows.jsonl`.
- **Text structure:** `#` marks an HTML heading, by level, and a line break marks a verse or
  `<br>` line. Sections are not always marked as headings, so some divisions appear as
  plain lines.
- **Author and genre:** 45 rows have no author, and some authors are not people, such as
  `விவிலியம்` (the Bible). `genre_path` splits the genre on its dash.
- **Most PDF text is garbled.** Old Tamil fonts make PDFs look right on screen but decode to
  the wrong characters. Of 1,308 PDFs (115,172 pages), 1,272 are graded `garbled` and 36
  `usable`. Don't mine the PDFs' text layers directly. See "Reviewing the PDFs".
- **`language_hint`** comes only from the share of Tamil characters: `ta` at 0.3 or above,
  `en` below 0.05, otherwise `mixed`. Translations often have the Tamil title in the list
  and English text in the file.
- **Known exceptions:** `pmuni0143_03` has no licence header at source, and `pmuni0278_03`
  and `pmuni0278_04` contain a few invalid bytes at source.

## Reviewing the PDFs

The PDFs are in `data/raw/pdf/`. `data/catalog/pdf_review.csv` has one row per PDF, with its
title, author, grade and blank `review_status` and `review_notes` columns.

- `read_from` gives the machine-readable text for each PDF: `data/pdf_text/` for usable PDFs,
  and otherwise the linked Unicode text in `data/text/`.
- `word_match` is the share of the PDF's words found in the linked Unicode text. A PDF is
  `usable` at 0.85 or above. Some garbled PDFs score 0.7 to 0.85 because English sections
  match while Tamil sections do not.
- The grade tests the text layer, not whether the PDF and Unicode versions are the same
  edition. One page, from `pm0001.pdf`, was compared by eye and matched.

## Knowledge graph

`kg/nodes.jsonl` and `kg/edges.jsonl` hold two layers. Use the `layer` field to tell them
apart.

- **`catalog`** covers every row: works, listed authors, genres and files. It comes from the
  list of works, not from reading the texts.
- **`marks`** is a pilot of entities and relations marked by reading the opening of four
  texts: `pmuni1090`, `pmuni0202`, `pmuni0143_01` and `pmuni0153`. Marks are not exhaustive,
  and all have status `proposed` until reviewed.

To review marks, use `kg/marks/marks_review.csv`. To add or change them, edit
`kg/marks/pilot_source.json` and rebuild. The build stops if a quote is not found exactly in
the cited text, so each mark can be traced to its source. A relation's `assertion` separates
what a text states from a `traditional_claim` it reports.

```bash
python3 -I scripts/build_graph.py
```

Entity identity is not resolved between layers yet: `AuthorString` nodes hold raw names, and
`Person` nodes exist only in the marks layer.

### Theme pilot

The graph's purpose is the contents of the books: their meanings, themes, philosophies and
nuances, and the threads between them. `kg/themes/` is the first pilot of that layer, and
[THREADS.md](kg/themes/THREADS.md) is the place to start reading.

| File | Contents |
|---|---|
| `kg/core/kural.jsonl` | All 1,330 Kural verses with chapter, section and Pope's translation |
| `kg/themes/pilot_source.json` | Hand-written concepts, verse marks and threads; edit this one |
| `kg/themes/nodes.jsonl`, `edges.jsonl` | The built theme layer |
| `kg/themes/blind_readings.json` | Readings written from the Tamil before seeing translations |
| `kg/themes/blind_grades.json` | An independent agent's grades, with where sources disagree |

- **Scope:** five Kural chapters (4, 38, 40, 98, 110), the Naladiyar's chapter on learning, and
  selected passages from the Kural, Naladiyar, Purananuru, Cilappatikaram and three commentators.
- **Basis:** each thread claim says whether it comes from the `text`, a `commentator`, or Claude's
  `interpretation`. Interpretations are proposals for a human reader.
- **Several readings per verse:** commentators can disagree without one being marked wrong.
- **Limits:** a human reader of classical Tamil has not reviewed any of this. The threads
  were chosen by Claude from known themes, not found by a systematic search of the corpus.

Rebuild with:

```bash
python3 -I scripts/parse_kural.py
```

```bash
python3 -I scripts/build_themes.py
```

### Full Thirukkural

All 133 chapters and 1,330 verses are marked. Start with [THREADS.md](kg/kural/THREADS.md).

| File | Contents |
|---|---|
| `kg/kural/nodes.jsonl`, `edges.jsonl` | Verses, chapters, concepts, commentators' readings, links and threads |
| `kg/kural/threads.json` | 83 threads: claims about how the book treats a theme across chapters |
| `kg/kural/thread_audit.json`, `thread_audit_v2.json` | Audits of the first 14 threads and of the 77 rebuilt ones |
| `kg/kural/link_audit.json` | Grades for the other 443 links, with reasons and a calibration check |
| `kg/themes/kural/chNNN.json` | Marks for each chapter; edit these, following `kg/themes/SCHEMA.md` |
| `kg/themes/audit_kural.json` | Audit of a random sample, drawn from `audit_sample.json` |
| `kg/core/commentaries.jsonl` | Three commentaries aligned to each verse |
| `kg/core/verse_text_flags.jsonl` | Verses whose text should be checked |

**How far to trust it.** Separate AI reviewers did these audits. No Tamil scholar has reviewed
any of it, and the samples are small.

| Marks | Audit result | How to treat them |
|---|---|---|
| Commentators' positions | 28 of 30 accurate, 2 partial | Fairly reliable |
| Verse readings | 46 of 50 correct, 4 partial | Fairly reliable |
| Nuances | Of 43: 34 useful, 6 filler, 3 overreach | Trust attributions and discount flourishes |
| Links from chapter marks other than `tension`, all 398 | 298 sound, 78 weak, 18 forced, 4 wrong | Mostly usable; filter on `audit` |
| `tension` links from chapter marks, all 178 | 72 sound, 65 weak, 39 forced, 2 wrong | Use only those graded sound |

- Every link now has an `audit` grade. Its source is `audit_kural.json`, `thread_audit.json` or
  `link_audit.json`, checked in that order. `audit_better_type` holds a grader's suggested type,
  which has not been applied.
- To check grader drift, a fresh grader re-graded 40 earlier-audited links blind. It matched 29
  exactly and was stricter more often than more lenient, so the higher pass rate outside tensions
  is not leniency.
- The `contested` flag undercounts: 6 of 36 unflagged sample verses should have it.
- Threads were first drawn from tensions in the marks. They were rebuilt after the systematic link
  pass, from clusters in the graph of sound links (see below), so they still depend on what the links
  captured.

**Verse text.** The base Thirukkural file has typos, some of which change the meaning. At 290 it
promises heaven to thieves. The Parimelazhagar file shares these errors, so Kalaignar's edition is
the independent comparison. The base text is unchanged, and `verse_text_flags.jsonl` lists 265
verses to check. That list caught 21 of 22 known errors, and later held 16 of 17 typos the link
graders found independently (the missed one is a stray space). Many flags will be harmless spelling
differences, and a difference may be a real variant.

**Translations kept off the repository.** `data/private/` is ignored by git. It holds translations
that are in copyright, for agents to read as extra witnesses. The graph may record a translator's
position in our own words, but never the translation's text.

| Translator | Source | Coverage |
|---|---|---|
| Satguru Sivaya Subramuniyaswami (2000) | The publisher's free PDF, from himalayanacademy.com | Verses 1 to 1080; the Book of Love is not in the book |

To rebuild it, compile `scripts/pdftext.swift` (macOS, no packages), dump the PDF's pages to text,
and run `scripts/parse_private_translation.py subramuniyaswami DUMP.txt`.

**Systematic link pass.** The links above came from what each chapter's reader happened to notice,
so 583 verses had none. A second pass had agents compare every verse with the whole book, then had
other agents grade each new pair blind. It added 1,840 links, marked `source: "systematic_pass"`.

| | |
|---|---|
| Links in the graph | 2,416: 1,984 sound, 369 weak, 57 forced, 6 wrong |
| Verses with a link | 1,320 of 1,330; 1,288 have a sound link |
| New pairs graded | 1,849: 1,614 sound, 226 weak, 9 rejected and kept out of the graph |
| Known sound links the pass found again | 289 of 423 (68%), so it still misses real links |
| Known-grade links regraded the same | 152 of 210 (72%) |

Treat a sound grade from this pass as weaker evidence than one from the earlier audits. In the full
run the graders passed 87% of new proposals as sound but only 84% of links already known to be
sound. The proposals' longer, more careful notes are probably raising grades. See
[docs/link-pass-plan.md](docs/link-pass-plan.md), `kg/kural/link_pass.json` and
`kg/kural/link_pass_raw/`.

**Threads.** After the link pass, threads were rebuilt from the graph of sound links. Two kinds of
cluster were searched: 14 groups of verses chained by tension and qualifies links, and 27 sets of links
whose verses share one concept. One agent read each cluster in the Tamil and wrote at most two threads,
each resting on three or more links; another audited every claim and link blind.

| | |
|---|---|
| Threads | 83: 58 supported, 25 partly supported; 41 span two or three books |
| From the rebuild | 77, of which 8 extend and replace earlier threads |
| Kept from the first set | 6 that the rebuild did not cover |
| Verses that appear in a thread | 464 |
| Second opinion | A separate auditor regraded 14 random threads and matched 11 |

No thread failed its audit, against one of 15 in the first round. The links were already graded sound,
so a higher pass rate is expected, but both auditors were Claude, and each thread's `limits` and
`audit_issue` should be read with its claim. Each thread also lists what it doesn't claim.

**Graph explorer.** `viz/index.html` (the Tamil Corpus Atlas) shows the verses, links, concepts and
threads. It loads `viz/data_core.js` and one data file per group, so serve it rather than opening the
file directly. Serve `public/` (see "Status" above) so its links to Nilai and the Research Atlas work.

Rebuild with:

```bash
python3 -I scripts/align_commentaries.py
```

```bash
python3 -I scripts/chapter_marks.py check
```

```bash
python3 -I scripts/build_kural_graph.py
```

```bash
python3 -I scripts/export_viz.py
```

### Other books

`docs/reading-order.md` sets the order and depth for the books after the Kural. Each book is first
ingested into `kg/core/<book>.jsonl` by `scripts/parse_<book>.py`; `docs/ingest/` has a report on each.

Every book listed there is now marked, graded and bridged except Thevaram (Thirumurai 1–7),
Thirukkovaiyar and Periya Puranam. See [docs/corpus-summary.md](docs/corpus-summary.md) for the
current counts by book and group.

**Naladiyar.** The marks are in `kg/themes/naladiyar/`, validated by `scripts/naladiyar_marks.py
check`, and built into `kg/naladiyar/` by `scripts/build_naladiyar_graph.py`. Concepts are shared with
the Kural, so `concept:` nodes join the two books. The graders matched 32 of 40 Kural links of known
grade, stricter more often than lenient. The commentary alignment for Mudaliar and Shanmuganar has gaps
and misplaced entries, recorded in each chapter's `source_issues`.

**Siddha books the owner supplied** sit in `data/incoming/siddha/`, which git ignores. Most are scans,
read with Tamil OCR (`scripts/ocr_incoming.sh`); OCR text is unchecked and not yet in the graph.

## Security

See [SECURITY.md](SECURITY.md) for the dependency review and the PDF structure check. Treat
the PDFs as untrusted files.

## Reading a text

```python
import json
from pathlib import Path

documents = {}
for line in Path("data/catalog/documents.jsonl").read_text(encoding="utf-8").splitlines():
    doc = json.loads(line)
    documents[doc["id"]] = doc

text = Path(documents["utf8__pmuni0001"]["text_path"]).read_text(encoding="utf-8")
header, _, rest = text.partition("=== BODY ===")
body, _, footer = rest.partition("=== FOOTER ===")
```

## Rebuilding

`pdf_review.py` needs the hash-pinned package in `requirements.txt`. The other scripts use
only the Python standard library. The crawler waits 0.5 seconds between
requests and skips files it already has, so it can be stopped and restarted.

```bash
python3 -I scripts/crawl.py --extras
```

```bash
python3 -I scripts/extract.py
```

## Open decision

`canonical_author()` in `scripts/extract.py` only trims whitespace for now, so
`author_canonical` is the raw author string from the list. Decide how author names should
become graph entities before building author nodes.
