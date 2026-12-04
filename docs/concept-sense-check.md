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

## What Payanam does

`scripts/build_payanam.py` sets these verses aside for the concept concerned (`SENSE_GUARD`, published as
`offSense` in `payanam-data.json`): a verse whose reading uses the other sense and not the glossed one does not count
toward that concept's quests and is not used in its threads. The Atlas tags are unchanged.

## What the graph needs

The tags should be corrected through the marking pipeline, not by these word lists. Two kinds of fix fit:

- Retag to an existing concept where one exists: night readings out of இரவு; divine grace out of அருள் into
  திருவருள்; secret love out of களவு into களவியல்.
- Add a concept where the second sense has none: weapons (படை as weapon), the soul (உயிர் as soul), time in general
  (காலம்), subjects (குடி as citizens).

Each change should go through the usual blind grading before it is published.
