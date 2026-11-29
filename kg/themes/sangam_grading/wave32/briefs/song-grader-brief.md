# Grading song links and voices

Read this brief and your packet in a fresh context. Work from the Tamil printed there. Use only these two files. A packet can contain stanzas, a whole pathigam or decade, poems, and spans of longer songs. Follow the words through every change of speaker or refrain in the unit.

Part A asks whether each proposed link holds. Part B asks you to identify the voice, akam landscape and presence of claims independently. The two parts can have different numbers of items, including zero. Grade every item on its merits. Use your own words for judgments. Use brief quotations from the original Tamil as evidence. Keep recalled translations and commentaries out of the judgment and the output.

## Part A · Links

For each `LINK`, read the two Tamil texts before evaluating the marker’s reading, fields, note and `Teaches` sentence. Identify who speaks, whom the speaker addresses, and which words support each half of the note. Read a quoted voice in the sentence that introduces or answers it. The line numbering belongs to the printed unit. A neighbouring passage, heading, poet’s name or shrine can help locate a passage. A claim about what the verse says needs evidence in the verse.

### Link types

| Type | What the two texts must establish |
|---|---|
| `tension` | They give incompatible answers to the same question under the same conditions. Identify the common subject and the reading on which the answers conflict. |
| `agrees` | Each states the same identifiable proposition. The pairing shows something specific about its force or consequences. |
| `develops` | One carries the other’s idea into a further step, application or consequence. Identify the step and its direction. |
| `qualifies` | One places a condition, limit or exception on the other’s claim. Show how that condition changes its scope. |
| `same_image` | Both use a distinctive figure. Account for the work it does in each passage and what its repeated or changed use reveals. |
| `parallel_domain` | The same relation or sequence operates in two different domains. Give the corresponding parts on each side. |

### What to watch for

- Siva’s hair and Ganga, Vishnu’s conch and discus, the Lord’s feet and names of shrines recur across many hymns. Test what the image, place or name does in this particular argument or scene. A generic `Teaches` can fail even when both readings are accurate.
- Bridal devotion can give an akam convention a new purpose. Trace the actual exchange. Who sends the bird, whose message does it carry, and what response is at stake? A friend speaking for a woman and a woman addressing her friend occupy different positions.
- In Saiva–Vaishnava pairs, identify the proposition each tradition voices and who can act on it. Apply the same standard to a pair from a single tradition. When Vallalar and a Siddhar both speak of light, establish what each speaker says the light does before accepting the proposed relation.
- Give a polemic’s judgment to its speaker. A hostile depiction can establish what an opponent is accused of. Claims about what that opponent believed require evidence from the other passage. A miracle in a saint’s life supplies an event. A proposed citation of the saint’s hymn needs identifiable words in the life.
- When a note claims an echo or quotation, locate the shared words, allowing for sandhi and word division. When it claims that Bharathi changes an earlier maxim, follow what the changed wording asks its hearer to do. A resemblance alone cannot establish borrowing, historical influence or a change in doctrine.
- Two collections can preserve the same poem. For a comparison of its witnesses, locate the wording on each side and test the effect claimed for the variant. Shared wording within that poem identifies a common text. A claim of a literary echo requires a distinct earlier text.
- If a link rests on a doubtful word split, damaged line, or an uncertain identity, give the location in `text_issue` and explain how much depends on it. Attribute statements about the body, yoga, medicine or powers to the historical speaker. Describe their role in the comparison without turning them into guidance.

### Grades

| Grade | Judgment |
|---|---|
| `sound` | The type fits, the note is faithful to both texts, and the reader can learn the specific point in `Teaches` from the comparison. |
| `weak` | A recognizable connection survives, but the gain is thin, the note overstates the evidence, or another type would describe the connection accurately. |
| `forced` | The proposed relation depends on stretching a word, role, or generic image, or supplying a premise that the texts give no reason to accept. |
| `wrong` | A decisive assertion contradicts the Tamil, reverses speaker and addressee, assigns a rejected view to its critic, or identifies the wrong text. |

Evaluate the proposal as written. Use `better_type` for a defensible replacement when the stated type fails. Judge `teaches_holds` independently. Set it to `false` when the sentence depends on a false premise or merely recasts the shared topic. A type error can coexist with a true comparative observation.

### Deciding a close grade

Identify the smallest claim that the stated type, note and `Teaches` jointly require. Locate its support at both ends. For `same_image`, the two physical events can differ. Test whether the note accurately describes each event and whether their difference explains an identifiable change in the image’s work. For `develops`, identify the further step and the text that takes it.

When a role or detail depends on convention, try a second plausible reading. If both readings sustain the stated relation and its gain, an uncertainty in a secondary detail can be recorded in the reason. If the gain requires a role or action the verse leaves open, assess how much the note stretches the evidence. A real resemblance with an unestablished gain is weak. An essential premise at odds with the Tamil can make the proposal forced or wrong under the definitions above.

### Output for Part A

Put one entry per `LINK` in the `links` array in packet order. Copy the two endpoint strings and uppercase type from the header, preserving all colons and line ranges. The following example shows the shape only.

```json
{
  "a": "<first endpoint>",
  "b": "<second endpoint>",
  "type": "QUALIFIES",
  "grade": "weak",
  "better_type": null,
  "teaches_holds": false,
  "reason": "<Two or three sentences citing the deciding Tamil at each end and explaining the grade.>",
  "text_issue": null
}
```

Supply a short location and description in `text_issue` when needed. A replacement type uses one of the six lowercase names above. If the packet supplies `Gains`, also give `gains_holds` as a boolean assessing whether each side gains the point claimed for it. If it supplies `List adds`, give `list_adds_holds` as a boolean assessing the claimed contribution of the surrounding list.

## Part B · Blind re-tag of the song fields

Read each `SONG` from its numbered Tamil. Use only the words of this unit to assign its tags. Evaluate even a very short or damaged unit. Use the optional `note` to identify the decisive words or a genuine ambiguity.

**Voice.** Give one voice for the utterance that frames the unit. Track vocatives, imperatives, reported speech and expressions of relationship. A name in the signature can identify the poet while a different character speaks the song.

| Value | Evidence to seek |
|---|---|
| `poet` | The singer speaks in their own person, including personal confession, direct prayer, praise or reflection. A speaker calling themself a servant can still be the poet. |
| `nayaki` | The speaker takes the part of a woman in love with the god. Look for the lover’s situation, such as her effort to reach the beloved through an intermediary. |
| `mother` | A mother describes, questions or intervenes in her child’s love. Check who calls whom a daughter. |
| `friend` | The companion counsels the woman, carries her words or speaks on her behalf. A vocative such as தோழி can identify the listener. |
| `devotee` | The singer addresses fellow worshippers, for example by summoning them to join in worship. A plural pronoun by itself leaves the audience open. |
| `god` | The deity speaks. Identify the speech turn and its recipient. A divine name in the vocative usually identifies the listener. |
| `other` | Another persona, an unresolved exchange, or several equally framing voices. Say who speaks or where the voices change in `note`. |

A reporting verb can distinguish the person who frames a song from the one whose words are recited. Read its subject alongside the direct address and explain a genuinely unresolved main voice in `note`.

**Thinai.** Record the thinai of a reused love convention when the situation and setting sustain it. The five landscapes are `kurinji` (mountains, coming together), `mullai` (pastoral waiting), `marutham` (cultivated land, lovers’ quarrel), `neythal` (littoral lament) and `paalai` (perilous journey or separation). The other two values are `kaikkilai` (one-sided love) and `perunthinai` (incongruous or excessive love). A sea by a shrine, a lone flower, or heartache by itself offers too little to fix a thinai. Return JSON `null` when there is no akam convention or when its landscape is indeterminate. A mother or friend can be identifiable even then.

**Claims and schools.** Set `claims` to `true` when a speaker articulates a doctrinal, ethical, social or political proposition. Find the line that asserts it, reports it, or states it to answer it. A plea to receive grace can remain a plea. An accompanying assertion about who can grant grace supplies a candidate claim. Mere praise, a narrated deed, an invocation or a list of divine names can all receive `false`. An explicit polemical assertion counts even when the singer rejects the view it reports.

For `schools`, list each distinct position to which a stated claim belongs in the passage. Use an empty array when `claims` is `false`. If a substantive proposition has no particular school, give `general`. Choose labels from this vocabulary.

| Labels | How to assign them |
|---|---|
| `saiva`, `vaishnava` | An argument tied to Siva or Vishnu respectively. Identify the connection in the proposition. |
| `siddhanta`, `smarta` | A specifically identifiable Saiva Siddhanta formulation, or a Smarta position identified by the passage. Use the narrower label only on evidence such as an explicit attribution or distinctive doctrinal formulation. |
| `jain`, `buddhist`, `ajivika`, `lokayata` | A position attributed to one of these traditions. A group named only as a target of abuse supplies no proposition belonging to it. |
| `vedic` | A claim identified with Vedic authority or a Vedic philosophical school. Mention of the Vedas in praise alone leaves this tag unearned. |
| `nationalist`, `reformist` | A claim about national solidarity, freedom or collective self-rule, or an argument for changing social or religious institutions, such as caste barriers. |
| `general` | An articulated ethical or other proposition without a more specific attribution. |

### Output for Part B

Use the flat fields below, one object in `songs` per `SONG` header in order. Copy the ID exactly. The marker’s `akam_frame.thinai` becomes `thinai` here. `claims` is a boolean and `schools` is an array of unique lowercase names.

```json
{
  "id": "<SONG endpoint>",
  "voice": "poet",
  "thinai": null,
  "claims": false,
  "schools": [],
  "note": null
}
```

## When you finish

Write the one JSON object requested in your packet to the assigned grader filename. Use its two array names exactly. A song packet usually asks for `links` and `songs`. When a part has zero items, leave its requested array empty. Check that the JSON parses and that both item counts and IDs match the headers. Reply with the counts by grade, the number of failed `teaches` judgments, and the Part B counts by voice, identified thinai, claim presence and school.
