# Bharathi’s Tamil poetry

The seven Project Madurai witnesses yield 231 lyric marking units and 159 narrative marking units. The 242 records in `kg/core/bharathi.jsonl` include the eleven narrative source texts. Their 3,363 lines are covered exactly once by the 159 records in `kg/core/bharathi_units.jsonl`. The Tamil texts contain 11,513 lines across the nine collections.

| Collection key | Printed contents | Source records | Tamil lines | Marking units | Witness |
|---|---|---:|---:|---:|---|
| desiya | National songs 1–53 | 53 | 2,264 | 53 poems | pmuni0012_01 |
| deiva | Devotional songs 2–78 | 77 | 2,339 | 77 poems | pmuni0012_02 |
| gnana | Gnana songs 1–25 | 25 | 541 | 25 poems | pmuni0021 |
| palvagai | Miscellaneous songs 1–11 | 11 | 612 | 11 poems | pmuni0021 |
| suya_sarithai | Kanavu and Bharathi Arubathaaru | 2 | 919 | 2 poems | pmuni0021 |
| kannan | Kannan songs 1–23 | 23 | 1,149 | 23 poems | pmuni0049 |
| kuyil | Kuyil sections 1–9 | 9 | 750 | 31 spans | pmuni0049 |
| panchali | Parts 1–2, episodes 1–73 | 2 | 2,613 | 128 spans | pmuni0091, pmuni0888 |
| vinayagar | Vinayagar Nanmanimalai 1–40, also Deiva 1 | 40 | 326 | 40 verses | pmuni0245, pmuni0012_02 |

## Numbering and witnesses

`id` names the collection and local poem or verse. `number` gives its position in the complete ingest. `printed_number` records the primary witness’s number where it supplies one. `numbering` records internal verse labels and running line counts at the line where they occur. The one-based `source_lines` list points back to individual lines of the named mirror file.

- **Deiva 1 and Vinayagar.** The same forty verses open the devotional anthology and occupy the standalone edition. The parser checks their metres and aligns the Tamil letters of every pair. Thirty verses draw on the standalone text and ten on the anthology. Each records the other witness and its physical line span. The anthology prints 12 twice and omits 11. The metre cycle and the standalone number give 11 at that position. It also omits the agaval rubric before verse 32. The separately numbered national songs 18 and 19 share a heading and give distinct Tamil versions of Vande Mataram.
- **Puthiya Aathichudi.** In pmuni0021, the miscellaneous collection opens directly with an invocation and a sequence of 110 alphabetically arranged sayings. Its next poem is numbered 2. The first record has an editorial title and `printed_number: null`. The full poem and its invocation share one stable key. Kanavu has 49 numbered stanzas and Bharathi Arubathaaru has 66.
- **Paadalgal 3.** The body of pmuni0049 has a volume title, then Kannan and Kuyil. The catalogue has three entries pointing to this single file. Kannan 23 ends before the unnumbered Kuyil collection heading. The printed numbers restart at Kuyil 1.
- **Panchali.** Part 1 has episodes 1–38 and stanzas 1–204. Part 2 restarts the stanzas at 1 while continuing the episodes from 39 to 73. It prints the contents of cantos 3–5 before the actual text. The ingest follows the body headings, including its distinct title for canto 4. All 73 episode numbers and both stanza sequences are present once in the text. In Part 1 stanza 51 the final four lines repeat the end of stanza 50 with variant spellings. Both numbered stanzas are preserved.
- **Kuyil.** Sections 5 and 7 interrupt the numbered passage with the three sung lines beginning காதல். The next printed line count omits those three lines. The marking coordinates include the song, while `numbering` preserves the printed count. The Kuyil units follow the story and speakers. Panchali units favor canto, episode and stanza boundaries, then sentence endings within the longest stanzas. The spans are 15–30 lines and include the section’s or part’s final line.

## Text and rights

The author lived from 1882 to 1921. The original Tamil poetry is public domain. All seven source files carry a Project Madurai distribution notice in the header. The original files and notices are kept in `data/text/`. The 1940 edition named in pmuni0888 is the source of Part 2. Project Madurai reports OCR and subsequent proofreading for that volume.

| Witness or material | Treatment |
|---|---|
| Bharathi’s own Tamil songs, including poetic translations by him in the collections | Primary texts |
| Ve. Subramaniyan’s edition note in pmuni0245 and unsigned explanatory matter in the anthologies | Modern or undated editorial material, excluded |
| Later contributors to Vinayagar named by pmuni0245, Desika Vinayagam Pillai and Suddhananda Bharati | Attribution of individual supplies is unspecified. Possible supplied words in the anthology’s parentheses are represented by ellipses |
| T. N. Ramachandran’s English Bharathi, pmuni0992–pmuni1010 | Modern reference, zero translations aligned |
| Essays, stories, Gita translation, Gnanaratham and Chandrikaiyin Kathai | Outside the seven poetry sources |

The Vinayagar sources diverge at verses 1, 5, 6, 21, 33, 35 and 36 where the anthology puts letters or whole lines in parentheses. For these seven the anthology preserves the boundaries of the doubtful material. Its corresponding original line positions remain in the record. In 4–7 the standalone source also repeats verse 3’s closing words. In 30 its final clause breaks off. The anthology supplies the more complete or better-delimited text at each of these points.

Each record’s `text_flags` gives the affected source line or verse. Stray Latin letters occur on pmuni0012_01 lines 562, 564, 1074, 1874 and 2600, and on pmuni0012_02 lines 1087 and 1592. They were removed. A broken HTML line-break tag was stripped at pmuni0091 line 1290. A stray digit attached to a Tamil word remains flagged at pmuni0021 line 454 and pmuni0091 line 223.

Printed lacunae survive at pmuni0012_01 lines 1275 and 1419 and throughout the damaged fourth, sixth, seventh and eighth stanzas of Palvagai 9 (pmuni0021 lines 1457, 1466–1467, 1471–1472 and 1476–1477). Deiva 42 explicitly breaks off after the speaker proposes fixing a limit. Vinayagar 36 also prints a gap in the anthology at line 465. Physical lines consisting solely of omission dots keep their position. Melody and metre labels, instructions for singers, editorial glosses, the attributed epigraph to Kanavu, publication notes and tables of contents are outside the verse lines.

## Five checks against the Tamil

| Record | Check |
|---|---|
| `bharathi:gnana:1` | Pmuni0021 lines 28–45 begin and end with அச்சமில்லை. The refrain runs through the examples of hostility and loss, and the song closes before the next numbered title. |
| `bharathi:palvagai:1` | The invocation occupies lines 792–801 of pmuni0021. The first saying is அச்சம் தவிர் at 805 and the final count of 110 appears at 935. |
| `bharathi:kannan:8` | The first verse line is the address சின்னஞ் சிறு கிளியே at pmuni0049 line 779. Musical notation and performance instructions end at 777. The tenth stanza closes at 827. |
| `bharathi:panchali:2` | The contents list is over before the sculptor and his two stones appear at pmuni0888 line 84. The elemental witnesses answer the vow in the final stanza at lines 1328–1335. |
| `bharathi:vinayagar:11` | The stanza beginning தவமே புரியும் in pmuni0245 lines 129–132 asks the deity to speak reassurance. The anthology’s parallel verse ends at line 154 under the erroneous first 12. |

Rebuild with `python3 -I scripts/parse_bharathi.py`. A second build to an empty directory reproduced both JSONL files byte for byte. Every marking span’s lines and source-line map match the corresponding slice in its parent, with consecutive boundaries from the first to the final line.
