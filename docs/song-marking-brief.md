# Marking Tamil songs

Read the Tamil of each unit in its chapter order. Identify who is speaking, whom the speaker addresses, and what changes between the opening and the last line. A repeated vocative may belong to the addressee. A hymn signed by a poet can give its entire speech to someone else.

## Read first

Read `kg/themes/SCHEMA.md`, `docs/corpus-groups.md` and the relevant book's local ingest report. Compare the turns within a hymn in `kg/themes/thiruppugazh/ch004.json`, the doubtful allusion in `kg/themes/tirumanthiram/ch004.json`, and the treatment of incompatible claims in `kg/themes/kural/ch038.json`. The opening chapters of the Siddhar songs and Manimekalai show how to handle a refrain, a named speaker and an attributed belief. Use the vocabulary in `kg/themes/concepts.json` and its placements in `concept_categories.json`.

## Commands and unit boundaries

    python3 -I scripts/book_marks.py tiruvasagam chapters
    python3 -I scripts/book_marks.py tiruvasagam show 5
    python3 -I scripts/book_marks.py tiruvasagam check 5

The orchestrator creates a reading index with `python3 -I scripts/book_marks.py index OUT` before dispatch. Search that snapshot with `rg`. Confirm the Tamil of every target with `python3 -I scripts/verse.py <full-id>` where supported, or look up the printed chapter with `book_marks.py <book> chapters` and `show`. A worker may propose links only to units present in the pre-wave index. Concurrent workers write their own chapters independently.

Use every key exactly as printed by `show`. A Thevaram pathigam, an Arutpa pathigam in books I–V, or a Prabandham decade is one unit. Each numbered line in such a unit represents a member stanza. Follow the movement through its members and identify which one changes the sense of the refrain. A single stanza or poem uses its own numbered verse lines. An Agaval span uses the parent poem's line numbers. Preserve damaged text and the supplied boundaries. Record a break that affects meaning in `source_issues`.

## Chapter and unit fields

Write `kg/themes/<book>/chNNN.json`. Give the chapter its integer `chapter_no`, a one- or two-sentence `chapter_theme`, and a `verses` object keyed by the displayed keys. Add a `structure_note` for an observable progression. Include `links`, `new_concepts` and `source_issues` as lists, empty where appropriate.

For each unit give a `reading` of one to three sentences in your own words and one to four `concepts`, in order of importance. A concrete verb often identifies the distinctive action. Use `nuance` for the precise word, shift of address or possible second sense on which an interpretation turns. Set `uncertain: true` if the reading depends on a damaged glyph, word division, unidentified allusion or disputed speaker.

| Field | What to enter |
|---|---|
| `voice` | Choose `poet` for the lyric voice's own address, confession or reflection, `nayaki` for the woman in love with the god, `mother` for a mother speaking about or for her child, `friend` for the companion who speaks within that love situation, `devotee` for an address to fellow worshippers, `god` for speech given to the deity, or `other`. With `other`, identify the speaker or dialogue in `voice_note`. |
| `akam_frame` | Required for `nayaki`, `mother` and `friend`. Give `{thinai, situation, line}`. Describe a convention the words enact, for example the heroine commissioning a bird to take a message. Cite its numbered line. Choose `kurinji`, `mullai`, `marutham`, `neythal`, `paalai`, `kaikkilai` or `perunthinai`. Use JSON null for thinai when the convention is identifiable and its landscape or defining situation remains indeterminate. |
| `deity`, `place` | When the unit names the form addressed or the place, give its Tamil as it occurs in the text. Choose the focal form and shrine where several appear. A shrine in an edition heading may be useful context but cannot establish that the unit names it. |
| `claims` | For each doctrinal, ethical, civic or reform proposition the speaker advances or attributes, give `{claim, school, stance, line}`. Write the proposition in your own words. A plea for grace can stand alone. If the speaker argues who can receive grace, record that argument. |
| `echoes` | Give `{b, kind, words, line}` when distinctive wording recurs in a specific earlier text. Read both ends. Use a run of four words or a whole line, allowing for spacing and sandhi. Copy the local Tamil words and the line where they begin. Supply the full marked target ID. A quotation is introduced as someone else's words (`quote`). Other clear verbal recurrences are `echo`. |
| `polemic` | Give `{target, line}` for an attack on a group, position or institution, and record the claim it makes. Attribute the attack to its speaker. |

For a conversation, assign the voice responsible for the main address. Use `other` and a voice note for alternating voices that organize a whole unit. A daughter who calls out to her mother can be the nayaki. A plural prayer addressed to the god alone does not establish an address to fellow devotees.

The schools are `jain`, `buddhist`, `vedic`, `saiva`, `vaishnava`, `ajivika`, `lokayata`, `general`, `nationalist`, `reformist`, `smarta` and `siddhanta`. Use the specific school only where the claim identifies it. `asserted` belongs to a proposition the speaker upholds, `reported` to another position recounted, and `refuted` to a proposition this text actually answers. Give the line of the proposition. Worship of a particular god by itself does not identify a philosophical school. Record social exclusion, religious conflict and the promise of an immortal body as statements made in the texts. Describe historical yogic, Siddha and medical beliefs in reported speech.

## Particular books

- **Tiruvasagam.** Follow the first-person verbs in the opening akavals and the changes from incapacity to petition or praise. In the Thiruchathakam read a stanza inside its own decad. In the women's songs, listen for a summons, an unanswered question, a reported voice or a refrain sung together.
- **Thiruvisaippa and Thiruppallandu.** The poet and shrine can change between pathigams. Identify what the place or festival contributes to the address. Read the blessing of long continuance in its own voice.
- **Thirumurai 11.** Work boundaries and attributions matter. Trace an andadhi's specific return of a word, Ammaiyar's speaker at the cremation ground, or a body image's local argument. Distinguish Pattinathu Pillaiyar here from the attributions in the Siddhar collection. When both collections preserve the same poem, record both IDs in `source_issues` and keep each attribution. A difference in wording can support a literary link if it changes what can be read. An `echo` requires a distinct earlier text.
- **Prabandham.** Thiruvaimozhi develops a situation across a decade. The Mudhal Alvars' andadhis turn a closing word into a fresh beginning. In Thiruppavai, distinguish the girl who wakes her companions from those she calls. In Nachiyar Thirumozhi test who sends a messenger and what she asks it to carry. Periyalvar can voice a child's mother. In Periya Thirumozhi ask how a named place changes the speaker's predicament. Read each other work under its own heading. Use the individual pasuram where the work has no decades.
- **Thevaram.** Read the whole pathigam. Follow a particular promise, objection, change of speaker or repeated shrine-name. Mark a Jain or Buddhist target only when the words identify the target. An epithet about hair, Ganga or the three cities can serve as the premise of an argument, but by itself need supply no concept.
- **Vallalar.** In the sixth Thirumurai distinguish the addressee as light, a speaker's report of transformation, and a criticism of caste or ritual. Read the Agaval across its paired lines. Compare a Siddhar verse only where both state a particular claim. Books I–V are marked by pathigam. The independent songs retain their own numbering.
- **Bharathiyar.** Read the philosophical, national and devotional songs as poems. Follow the relationship named in each Kannan poem, where the god may appear as child, servant or beloved. Test an answer to Avvaiyar or an Alvar against the exact earlier line. The narrative sections of Kuyil Paattu and Panchali Sabatham follow the epic brief and use its cast and events.

## Links

Each `{a, b, type, note, teaches}` names the local unit, an existing target, and two different pieces of evidence. The note states what each passage does. The teaches sentence explains what a reader learns only by putting them together. Prefer no link to an empty comparison. Three per unit is the limit.

**Claim no more than the lines show.** The note and `teaches` state only a relation that words in the two passages establish. Do not write that one passage explains, answers, replies to, causes, justifies or is the reason for something in the other, or that a poet borrows, corrects or changes another, unless a line says so or shared words prove it; then quote those words. When the shared phrase is one epithet in a list, say so and do not make it the poem's argument. Do not stretch a word's sense ("already felt" for உறு) or supply an image the verse lacks (a horn where the verse names only the bull and the calf). A real link with a modest `teaches` is graded sound; the same link with an overreaching `teaches` is graded weak. In Wave 29 a blind Opus 5.5 grader downgraded 24 of the 55 links the Astra graders accepted, almost all for this.

Use `tension` only if the claims cannot both hold under a stated reading. Use `qualifies` for a limiting condition, `develops` for an extension, `agrees` for the same specific claim, `same_image` for a distinctive shared figure whose use matters, and `parallel_domain` for a shared argument across subjects. Singing the same god's praise, mentioning feet or light, and the divine couple's common emblems do little on their own. For an akam bridge, identify the role of the messenger, friend or mother in each text. For a polemical bridge, compare the actual disputed proposition. For a Saiva–Vaishnava bridge the subsequent audit tests the pair against the within-group baseline.

## Reading a disputed comparison

For each proposed comparison, name the two short Tamil expressions on which it turns in the note, with the relevant action or relation in each text. Say which detail carries the comparison. In a poem with a vocative or a report of speech, distinguish the person speaking, the person addressed and the person who frames the report. If a role rests on a convention or a heading, say where the inference comes from and test whether the comparison survives another plausible assignment. In a unit with quoted speech, identify the subject of the reporting verb before choosing the main voice. Explain an unresolved division of voices in `voice_note`.

In an image comparison, trace what happens to the image on each side. If the effect changes, state the change precisely. When the physical events differ, let each text supply its own event. In a proposed development, name the additional step and which text takes it. If the pairing depends on a doubtful premise, give the evidence and the conditional reading in the note. Continue to choose links on their literary merits.

For a `parallel_domain` link, name who acts, what they do, and who or what receives the action in each passage. Keep the roles distinct when a threat changes direction, when one speaker wishes and another vows, or when bereavement and separation have different causes. For `same_image`, identify the feature that does the work in both passages. A fort's defensive strength and the things placed within its walls can support different claims. Two adjacent addresses to a god support a statement about their juxtaposition. A claim about one address preparing the other needs further words. For `develops`, locate the added thought in a specific line. Verse numbering alone gives no date or direction of influence. If the gain survives but the proposed relation does not, change the type or leave out the link.

## Rights and reply

The mirrored Tamil is the source. Write every reading from it. Pope and Navalar can help check a difficult sense. Hart, Shanmuganar, T. N. Ramachandran and other modern or undated witnesses are reference-only, and so is Ramabharathi's public-domain reworking of the Aathichudi. Keep their wording and paraphrases out of readings, reasons, packets and publications. The marking view exposes only primary text and source facts. Use local files alone. Declare a genuinely missing concept with `id`, `tamil`, `gloss` and `label_source` and report its proposed taxonomy placement to the orchestrator.

Run the checker. Reply with the chapters, new concept IDs and proposed placements, counts of links by target book, uncertainties, and text problems. The orchestrator handles shared registries and commits.
