# Grading literary links and tagging the Tholkappiyam

Read only this brief and your assigned packet. Use the printed Tamil as evidence. Write your own English for each reading and reason. Give each item your independent judgment. Modern translations and commentaries are outside the evidence for both parts.

## Part A · Literary links

Each LINK gives two passages, a proposed relation, a Note and a Teaches sentence. Read both passages before assessing the claims. The printed readings give the proposer's interpretation. Where the packet includes a traditional colophon or a public-domain rendering, distinguish its evidence from the words of the verse.

Check the proposed relation as written.

- `agrees` requires a specific claim that both passages make.
- `develops` requires one passage to extend or apply the other's idea.
- `qualifies` requires a limit or condition that changes the reach of the other claim.
- `tension` requires incompatible claims about the same matter on a defensible reading.
- `same_image` requires a distinctive shared image whose use matters to the pairing.
- `parallel_domain` requires the same identifiable pattern in two different spheres.

Give `sound` when the type and note fit both passages and the pairing teaches something specific. Give `weak` for a real but thin connection, a generic lesson, an overstatement or a case that needs a different type. Give `forced` when the connection depends on stretching a word, supplying a scene or assigning a stock image significance the lines cannot carry. Give `wrong` for a material misreading, a wrong citation or a claim the text contradicts. Check any claim that one poet borrows, answers or explains another against the actual wording.

For each LINK return its exact `a`, `b` and `type`, plus `grade`, `teaches_holds` (boolean), `better_type` (lowercase relation or null), `reason` (two or three sentences citing the deciding Tamil from both passages) and `text_issue` (a brief account of damaged text or null). Set `teaches_holds` to false for an unsupported assertion or a restatement of the common topic. When the packet prints List adds, also give `list_adds_holds` as a boolean judging what the grouping contributes. For Gains, also give `gains_holds` as a boolean judging whether each side gains what the pairing claims.

## Part B · Tholkappiyam frame tags

Each FRAME identifies one complete unit in Project Madurai pmuni0100. The id gives the book, iyal and nurpa, or identifies the prefatory payiram. The header gives the iyal title, and the numbers at the left identify lines within the unit. Read the entire unit. A rule can name a landscape, a feeling or a figure while explaining a term. Decide separately whether its own language stages that situation, displays that feeling or makes that comparison. A preface or an example embedded in a rule may work differently. Give one object per FRAME, in packet order.

| Field | How to decide |
|---|---|
| `id`, `book` | Copy the complete FRAME id and use `"tholkappiyam"` for the book. |
| `akam_puram` | Use `akam` for a love situation voiced by or for its participants. Use `puram` for public action, reputation, impermanence or praise. Use `mixed` for a passage that works in both modes and `neither` where neither applies. |
| `frame_fit` | Use `native` when the passage instantiates the poetic convention, `extended` when the category applies by analogy, or `none`. |
| `thinai`, `thurai` | For akam use `kurinji`, `mullai`, `marutham`, `neythal`, `paalai`, `kaikkilai` or `perunthinai`. The lovers' situation can establish the thinai without a landscape. For puram use `vetchi` (raid), `vanji` (invasion), `uzhinai` (siege), `thumbai` (battle), `vaakai` (excellence), `kaanchi` (impermanence) or `paadaan` (praise or counsel). Use null for a category the unit does not support. Give the Tamil name of the sub-situation in `thurai` where clear. |
| `mutal`, `karu`, `uri` | Give `mutal` as null or an object with `nilam` and `pozhudu` arrays of the Tamil words for land and time, and a boolean `negated` for explicit denial. List the Tamil words for native things such as deities, animals, food or occupations in `karu`. Use `[]` when absent. For an akam situation choose `punarthal` (union), `pirithal` (parting), `irutthal` (waiting), `irangal` (lament), `oodal` (a lovers' quarrel), or null. Else use null for `uri`. |
| `meyppadu`, `meyppadu_cause`, `other_states` | List up to two visible feelings in order of prominence using the codes below. List the applicable Tamil cause words from Porul 6.4–11. List further states from Porul 6.12 in Tamil. Each field takes an array, including `[]`. |
| `layers` | Write one short English sentence in `stated` explaining what the words say. For `iraicchi`, use an object with `words` (an array of Tamil words in this unit) and `sense` if a native thing carries an unstated sense. For `kurippu`, use the same shape for an implication carried by double meaning or omission. For `ullurai`, supply `words` and the unstated `tenor` of a hidden comparison. Give null for each absent layer. |
| `comparisons` | List every comparison, with `vehicle` (the Tamil wording), `tenor` (what it describes), `marker` (the Tamil comparison word or the string `none`), `basis` (`vinai` action, `payan` effect, `mey` shape or size, `uru` colour or appearance) and `type` (`explicit`, `metaphor`, `juxtaposition` or `ullurai`). Choose the basis by what the two share. Two sides both stated without a marker can form a juxtaposition. Also record an ullurai comparison here when its tenor is unstated. Use `[]` for a unit without a comparison. |
| `uyir_mey` | For the text's relation between life and body use `dualist` for their separation, `union` for their working together, `identity` for an assertion of oneness, `transcended` for passing beyond the body's reckoning, or `absent`. Determine whether உயிர் and மெய் function as technical letter names in the passage. |
| `note` | In one or two sentences explain a difficult choice, an extension, or a textual doubt. Cite the deciding Tamil words or line numbers when helpful. An empty string is valid when no explanation is needed. |

Porul 6 gives the following feeling and cause vocabulary.

| Feeling | Causes |
|---|---|
| `nakai` (laughter) | எள்ளல், இளமை, பேதைமை, மடன் |
| `azhugai` (weeping) | இளிவு, இழவு, அசைவு, வறுமை |
| `ilivaral` (abjection) | மூப்பு, பிணி, வருத்தம், மென்மை |
| `marutkai` (wonder) | புதுமை, பெருமை, சிறுமை, ஆக்கம் |
| `accham` (fear) | அணங்கு, விலங்கு, கள்வர், தம் இறை |
| `perumitham` (pride) | கல்வி, தறுகண், புகழ்மை, கொடை |
| `vekuli` (anger) | உறுப்பறை, குடிகோள், அலை, கொலை |
| `uvagai` (delight) | செல்வம், புலன், புணர்வு, விளையாட்டு |

The further states in Porul 6.12 are உடைமை, இன்புறல், நடுவுநிலை, அருளல், தன்மை, அடக்கம், வரைதல், அன்பு, கைம்மிகல், நலிதல், சூழ்ச்சி, வாழ்த்தல், நாணுதல், துஞ்சல், அரற்று, கனவு, முனிதல், நினைதல், வெரூஉதல், மடிமை, கருதல், ஆராய்ச்சி, விரைவு, உயிர்ப்பு, கையாறு, இடுக்கண், பொச்சாப்பு, பொறாமை, வியர்த்தல், ஐயம், மிகை and நடுக்கு.

## Return

Return one JSON object using the two array names printed at the top of the packet. Fill `links` from the LINK blocks and `frames` from the FRAME blocks. When a section has zero items, use its requested empty array. Preserve item order, include all frame fields, and return the JSON alone.
