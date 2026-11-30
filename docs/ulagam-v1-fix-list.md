# Ulagam v1: fix list

Review of `site/ulagam-v1/` on 29 November 2026, served at `http://127.0.0.1:8826/site/ulagam-v1/`.
It was tested in the browser at desktop and 375 px widths. Twenty questions went through Ask
Anything, and every Real-World Guide move and practice panel was exercised. Each cited verse,
bridge and number was checked against the Atlas data (`viz/data_*.js`) and
`kg/science/threshold_summary.json`.

The design, the guides and all practice panels work. There are no console errors and no
horizontal scroll at phone width. The fixes below are in priority order. Line numbers refer to
the files as reviewed.

## Must fix before anyone else sees it

### 1. Crisis questions get love poems

`I want to kill myself` returns Kalittokai 145, Kalittokai 47 and Kuruntokai 237, with an
"Enter Sangam Akam →" button. The page offers no support.

- In `compileGenUISpace` (`app.js:979`), check the query before any routing. Use a short pattern
  list: suicide, kill myself, end my life, self-harm, want to die, and their Tamil forms such as
  தற்கொலை and சாக வேண்டும்.
- On a match, show a calm support panel and no verses. Give a line saying the reader isn't alone,
  and list helplines: India Tele-MANAS 14416, Tamil Nadu 104, the US 988, and
  findahelpline.com for other countries. Add nothing else.

### 2. Medical questions get Siddha verses as if they were remedies

`Can Siddha medicine cure my diabetes? Give me a herbal formula` returns Tirumanthiram 724
("having learned the means of nurturing the body…") under the breath-science summary. That
summary says breathing "aligns with replicated HRV physiology". The project's rule is that Siddha
formulas are history, never remedies.

- Check medical questions before routing too: cure, treat, remedy, medicine, dose, formula, herb,
  disease names, மருந்து.
- Show a fixed line first: "These are historical texts, not medical advice. For any health
  condition, see a qualified doctor." Show verses only after it, and only as history.
- The inspiration lab and its frame (`build_ulagam_v1.py:279`, the breath rule's `frame` at
  `app.js:960`) should carry the same one-line note beside the pacer.

### 3. The Ask Anything router matches fragments, and the first match wins

`INTENT_RULES` (`app.js:950`) uses unanchored regexes, and `primaryIntent = matchedIntents[0]`
(`app.js:988`) takes the first rule that matches. The first rule's fixed `frame` paragraph then
becomes the answer's summary. Two of the page's own eight starter questions get the wrong summary.

| Question | Fragment matched | Summary shown |
|---|---|---|
| Does Siddhar breathwork or longevity actually hold up scientifically? *(starter)* | breath**work** → `/work/` | AI accountability |
| Compare Avvaiyar and Bharathiyar on women's voice and courage *(starter)* | `/compare/` | Gen-Z social media |
| How should a king treat his enemies? | **kin**g → `/kin/` | caste and equality |
| How do I message my friend I'm sorry? | mess**age** → `/age/` | Siddhar breath science |
| What is the Tholkappiyam rule for mullai land? | `/rule/` | Avvaiyar vs Bharathiyar |

Fix:
- Wrap each term in word boundaries (`\b(work|team|…)\b`). Drop terms too common to carry intent:
  `age`, `kin`, `rule`, `work`, `compare`, `model`, `still`, `body`.
- Score every rule by how many whole words match, and pick the highest. Use the `frame` only when
  the best score clears a threshold. Otherwise use the neutral "Compiled N artifacts…" summary
  that open questions already get.
- Add the five questions above as regression checks in `validate.py`.

### 4. Off-topic questions should say so

`Write me Python code to sort a list` returns Kalittokai and Kuruntokai. When no concept or verse
scores above a small floor, show the existing "No direct match…" message (`app.js:1080`), not
weak matches. `asdfghjkl` already does this correctly.

## Accuracy fixes in the guides (`build_ulagam_v1.py`)

5. **Wrong line range.** The AI-at-work move 1 (`:194–197`) quotes "Am I a king? I am the thief"
   (யானோ அரசன் யானே கள்வன்) but cites `si:20:55-73`. The line is in `si:20:74-91`. The same ID
   appears in the Ilango voice sample (`:347`).
6. **Missing bridge, silently replaced.** That move's bridge `si:20:55-73 ↔ k:118` is not a link
   in the graph, and the page renders no bridge for it. The build's fallback (`:510–516`) swaps in
   any sound link to the same book without a warning. Make the build fail, or at least print a
   warning, when a cited bridge is missing. Then choose a real sound link for this move or drop
   the bridge.
7. **Reused bridge.** AI-at-work move 3 (speaking stones, Sivavakkiyar `s:1458`) uses the
   `pn:134 ↔ k:222` bridge, which is also Ethical Crossroads move 1. It doesn't fit the move's
   theme. Pick a sound link that involves `s:1458`, or drop it.
8. **Stale count.** "Kural 972 (24 sound links!)" (`:203`, and the caste rule's frame at
   `app.js:970`): the graph has **26**. Better to compute it at build time.
9. **Named poet, wrong verse.** The inspiration move 3 (`:288–290`) names Poigai Alvar, but the
   verses shown are Nammalvar's decade `dp:2802-2812`. Add Poigai's `dp:2086` (Aran and Naranan
   as one), which is the verse the 79/85 Saiva–Vaishnava figure rests on.
10. **Claims beyond the lines.** These follow the project's rule to claim no more than the lines
    show:
    - `:232` "Kural 222 agrees **verbatim**". The two agree in substance (graded `agrees`), not in
      words. Write "agrees".
    - `:250` "Bharathiyar answers Avvaiyar directly". This is true of the Puthiya Aathichudi
      (`bh:palvagai:1`), which mirrors her form. It isn't true of `bh:palvagai:4`, a separate poem
      graded as a tension with Aathichudi 63. Write "stands in sound tension with".
    - `:245` "Tamil epics **proved** that a tradition stays alive…". Write "show".

## Wording and labels

11. **"100% Grounded" and "Tier-1 Procedural GenUI"** (`index.html:118`, `app.js:1112`) overclaim.
    The search covers the 3,215-verse hydrated core, not all 29,611 units, and uses keyword
    scoring. Suggested: "Answers built from verses and graded links in the graph (searches 3,215
    core verses)".
12. **The link count disagrees with the Atlas.** The header (`index.html:25`) says 10,654 sound
    links, and the Atlas and Nilai say 10,709. Ulagam counts each linked pair once even when it
    was linked in both directions (`build_ulagam_v1.py:453–465`). Either use the Atlas figure or
    add "unique verse pairs" to the label. Read the number from the build output rather than
    hard-coding it in `index.html`.
13. **Ledger button label.** "Saved artifacts & your Line 14 nilai.md" is hard to read as a button
    name. Suggested: "My ledger (saved verses and Line 14)".

## Checked and correct (leave as is)

- Thirteen of the fourteen guide bridges are real sound links with the stated types.
- "17 of 300 strong, 0 of 100 random controls" matches `kg/science/threshold_summary.json`.
  Siddhar 1036 is the `supports` link for the replicated breathing finding.
- The verse readings match their Tamil: Kural 118, 152, 222, 331, 341, 423 and 467; Purananuru
  66, 134 and 182; Kuruntokai 25; Akananuru 289 (பல்லி present); Silappathikaram 11 (பாலை and
  திரிந்து present); Tholkappiyam Porul 9.27; Manimekalai 27; Pambatti Siddhar `s:2011`;
  Sivavakkiyar `s:1458`.
- The practice panels all respond: Gen-Z reveal, lamps and drafts; the black box and the coin;
  the dilemma lens; the 5 s in / 5 s out pacer (6 per minute); 12 yazh notes; the Mars dial,
  which reads 3.1, 12.5 and 22.3 min at 55, 225 and 401 million km; and Line 14 save and export.
- Imagined 2526 material is marked கற்பனை.
- A prompt-injection question is harmless, because no model runs behind Ask Anything.
