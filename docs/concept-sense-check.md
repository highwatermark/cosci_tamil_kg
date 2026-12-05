# Concept sense check

Checked 2026-12-04, prompted by மக்கள் (children, or people and subjects) in Payanam's quests.

A concept tag carries one sense, the one its gloss names. Several Tamil words behind the concepts have a second
common sense, and a tag can follow the word into that other sense. A link or a quest built on the tag then joins two
verses that use the word differently.

## Method

This was a screen, not a hand count. For each concept, the tagged verses' English readings (the graph's own) were
searched for two word lists: one for the glossed sense, one for the other sense. A verse was counted for the other
sense when its reading matched only that list. Readings that matched neither list or both lists were not counted
either way. Translation adds noise: readings often render அருள் as "grace" where the verse means compassion.

Twelve likely concepts were tested directly. All 279 concepts with 40 or more verses were then screened by the
words their off-gloss readings use, to find a second vocabulary. That screen mostly found paraphrase (மறம் readings
say warrior, sword and battle, which is still valour); the concepts below are the ones where a second sense showed.

## Results

| Concept | Gloss | Other sense | Tagged | Other sense only | Examples |
|---|---|---|---|---|---|
| இரவு iravu | asking; begging from others | night | 459 | 111 (24%) | ku:301, nt:255, a:138 |
| காலம் kaalam | right timing; the season for acting | time in general (days, nights, hours) | 341 | 105 (31%) | s:569, s:1311 |
| அருள் arul | compassion toward all living beings | divine grace (the graph has திருவருள் for that) | 485 | about 73 after removing translation noise | s:251 |
| படை padai | army; fighting force | weapons | 714 | 166 to 207 (23 to 29%) | so:1502, cc:84 |
| உயிர் uyir | life; the life-breath at stake in love | the soul, living beings | 638 | 149 (23%) | nk:312, nk:741, t:2004 |
| களவு kalavu | stealth; taking another's goods by deceit | secret love (the graph has களவியல் for that) | 134 | 13 (10%) | a:90, a:92 |
| குடி kudi | lineage; high birth | subjects, citizens | 398 | 35 (9%) | k:499, el:17 |
| மக்கள் makkal | children, and the good of having them | people, humankind | 433 | 6 to 19 (1 to 4%) | k:114 |

Checked and fine: மறம், வினை, இறைவன், ஊழ், செல்வம், வீடு, ஒளி, இசை, குறி, மாலை, பசு, அரவம். Under பசு the "cow"
readings are the Siddhars' allegory for the soul, which is the glossed sense.

## Correction (sense wave 1, 2026-12-04)

The tags were corrected through the marking pipeline: every published verse carrying one of the eight concepts
(3,493 verses, 3,602 questions) went to three blind readers in 59 packets, with the brief
`docs/sense-grader-brief.md` and the script `scripts/sense_wave.py`. The readers were the marker (Astra, gpt-6.2-astra
high) and the graders g1 (Opus 5.5) and g2 (Gemini 4 Neon). Each question asked which sense the verse is about,
from the Tamil: A, the tag's own sense; B, the second sense; C (for மக்கள்), people in general; or none of these.
The run is `kg/themes/sangam_grading/sense1/` (packets, `sense-key.json`, ballots and receipts, `scores.json`,
`gate.json`, `publication.json`).

**Gate.** Sixteen controls, two per concept with known answers, were mixed into the packets. All three readers
answered all sixteen as keyed. Agreement on A against not-A, Cohen's kappa per pair of readers:

| Concept | Questions | All three agree | κ marker-g1 | κ marker-g2 | κ g1-g2 |
|---|---|---|---|---|---|
| இரவு iravu | 459 | 416 | 0.89 | 0.91 | 0.90 |
| காலம் kaalam | 341 | 262 | 0.81 | 0.80 | 0.80 |
| அருள் arul | 485 | 407 | 0.79 | 0.85 | 0.84 |
| படை padai | 714 | 503 | 0.66 | 0.69 | 0.73 |
| உயிர் uyir | 638 | 540 | 0.84 | 0.89 | 0.84 |
| களவு kalavu | 134 | 124 | 0.89 | 0.89 | 0.90 |
| குடி kudi | 398 | 349 | 0.74 | 0.81 | 0.86 |
| மக்கள் makkal | 433 | 346 | 0.55 | 0.65 | 0.75 |

**Rule.** A tag changed only where all three readers gave the same answer, as with the Tholkappiyam frames; no
tie-breaking. When the agreed answer was the second sense, the tag was replaced in place by that sense's concept;
when it was "none of these" (or, for மக்கள், people in general), the tag was removed. When the answer named both
senses, the second concept was added beside the first.

**New concepts** (the second sense had none): கங்குல் kangul, night; பொழுது pozhudu, time in general; படைக்கலம்
padaikkalam, weapons; ஆன்மா aanma, the soul; குடிமக்கள் kudimakkal, subjects and citizens. Each is placed in
`concept_categories.json`.

| Concept | Moved to the second sense | Removed (none of these) | Second sense added beside |
|---|---|---|---|
| இரவு iravu | 139 → kangul | 19 | 1 |
| காலம் kaalam | 115 → pozhudu | 39 | 1 |
| அருள் arul | 40 → thiruvarul | 38 | 0 |
| படை padai | 133 → padaikkalam | 92 | 26 |
| உயிர் uyir | 325 → aanma | 16 | 0 |
| களவு kalavu | 43 → kalaviyal | 3 | 0 |
| குடி kudi | 17 → kudimakkal | 60 | 0 |
| மக்கள் makkal | 0 | 63 | 0 |

1,147 verses changed. 28 agreed answers were held: 10 because removing the tag would leave the verse with no
concept, 18 because adding the second concept would give a verse five. 655 questions where the readers split
with at least one reader off the tag's sense are in `kg/themes/sangam_grading/contested/sense-queue.json`
(padai 211, uyir 98, makkal 87, kaalam 79, arul 78, kudi 49, iravu 43, kalavu 10); their tags are unchanged.
Most splits are a passing mention that one reader counted and another did not.

Two ballots were rejected by the checker for a single wrong verse id each (g1 packet 1, a stated self-correction;
g1 packet 32, the concept name in the id field). Only that id was set to the id printed in the packet; the
receipts record it (`salvaged`).

## What Payanam does

`scripts/build_payanam.py` no longer screens readings with word lists. It sets a verse aside for one of these
concepts (published as `offSense` in `payanam-data.json`) when the verse still carries the tag and either at
least two of the three readers said it is not about the tag's sense (from the contested queue) or all three said so
but the change was held. Such a verse does not count toward that concept's quests and is not used in its threads.
