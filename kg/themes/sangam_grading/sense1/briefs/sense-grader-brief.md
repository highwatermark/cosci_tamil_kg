# Deciding the sense of a concept tag

Read only this brief and your assigned packet. Use the printed Tamil as evidence. Give each item your own
judgment. Modern translations and commentaries are outside the evidence.

## What you are deciding

Each verse in the packet carries one or more concept tags. A tag names one sense of a Tamil word, the sense
its gloss gives. Several of these words have a second common sense: இரவு is asking or begging, and also
night; படை is an army, and also a weapon; உயிர் is life, and also the soul or a living being. A tag can
follow the word into its other sense, or sit on a verse where neither sense is what the verse is about.

For each QUESTION, read the whole verse in Tamil, then decide which of the listed senses the verse is about,
as far as this concept goes. The printed reading is another reader's English. It is a claim to check, not
evidence: decide from the Tamil.

## How to answer

Each QUESTION lists its options by letter. Option A is always the tag's own sense. The last option is always
"none of these".

- Choose **A** when the verse is about the glossed sense.
- Choose the letter of the **other sense** when the verse uses the word, or is about the matter, in that
  other sense.
- Choose **two letters** only when the verse is about both senses in its own words (an army and its
  weapons both named and both part of what the verse says). One sense in passing beside the other in
  substance is one letter.
- Choose **none of these** when no listed sense is what the verse is about: the word means something else
  here (a homonym, a fruit, a place name), or a listed sense is touched only in passing ("night and day I
  praise you" is not a verse about night), or the tag seems to rest on the English reading alone.

Mark what is distinctive in the verse, not stock phrasing. Do not choose A merely because the option is the
tag's own sense, and do not avoid it: aim for no share of any answer. If the Tamil is damaged or the sense
depends on a doubtful word split, still answer, and say so in the reason.

## What to return

Return one JSON object and nothing else:

```json
{"links": [], "senses": [
  {"q": "12a", "id": "ku:301", "concept": "iravu", "answer": ["B"],
   "reason": "One or two sentences citing the deciding Tamil words."}
]}
```

Give one entry per QUESTION, in packet order, with its exact `q`, `id` and `concept`. `answer` is a list of
one or two letters from that question's options. `links` is always an empty list. The reason quotes the
Tamil words that decide the sense.
