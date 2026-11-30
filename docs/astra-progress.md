# Astra progress

## Completion

**Stage 4 is complete. Work stopped at the owner’s November 29 scope boundary.** The sealed Tholkappiyam pilot was committed as `4f64284`, Wave 37 as `46fa118` and Wave 38 as `5d760c7`. The Atlas has all 1,603 grammar units in 76 chapters, alongside 28,008 literary units and 18,119 literary links. The three readers agreed on 37,439 grammar field values. The frame queue records the other 4,239. The literary queue contains 86 pairs. [Stage 4 report](song-wave-report.md) · [Corpus summary](corpus-summary.md) · [Owner’s stopping point](astra-brief.md#23-order-of-work)

The final Chrome run passed all 280 applicable checks across the seven literary additions and the grammar. Four checks were inapplicable. All 69 repository tests passed. The completed report records the initial Arutpa URL failures and their fresh-session repeat. [Final Atlas check](song-wave-report.md#final-atlas-check) · [Browser evidence](report/stage4-check/checks.json)

## Book ledger

For literary books, “Units” counts the texts a marker receives. A pathigam or decade can contain multiple printed verses. The Tholkappiyam row counts grammar units with a published three-reader field record. “Sound” is the percentage of proposed literary links graded sound across each book’s accepted waves. A dash means the book has no graded literary proposals.

| Book | Units | Marked | Chapters done / total | Proposals | Sound | Last wave |
|---|---:|---:|---:|---:|---:|---|
| Tiruvasagam | 661 | 661 | 64 / 64 | 255 | 92.2% | wave9 |
| Thirumurai 11 | 1,419 | 1,419 | 92 / 92 | 481 | 91.1% | wave12 |
| Thiruvisaippa and Thiruppallandu | 301 | 301 | 29 / 29 | 133 | 91.7% | wave13 |
| Prabandham | 1,341 | 1,341 | 90 / 90 | 781 | 92.2% | wave21 |
| Arutpa | 3,016 | 3,016 | 248 / 248 | 1,327 | 92.6% | wave29 |
| Bharathiyar | 390 | 390 | 69 / 69 | 227 | 52.0% | wave33 |
| Avvaiyar | 274 | 274 | 16 / 16 | 114 | 57.9% | wave35-retry |
| Thirukkovaiyar | 400 | 0 | 0 / 34 | 0 | — | — |
| Thevaram | 790 | 0 | 0 / 103 | 0 | — | — |
| Periya Puranam | 4,286 | 0 | 0 / 217 | 0 | — | — |
| Tholkappiyam | 1,603 | 1,603 | 76 / 76 | 0 | — | wave38 |

## Engineering baseline

At the end of Stage 0 the published Atlas contained 40 books, 20,606 marked units and 14,947 links with zero dropped. Across the 6,936 audited proposals, 2,459 are sound, 3,849 weak, 593 forced and 35 wrong. There are 1,914 sound bridges among 4,955 cross-group links (38.6%). The other 8,011 links come from the five earlier graphs. Correctly separating calibration regrades changed 138 historical strictest grades, including 119 restored to sound. The full regrade histories are preserved. The other seven engineering rebuilds reproduced all graph and data-shard bytes from the previous step.

Arutpa has 5,813 of 5,818 numbered verses. The mirrors omit 698 and 997–1,000. Supplementary material brings the source-record count to 5,976. The Agaval’s 1,596 lines are accounted for in 67 units. Bharathiyar has 242 source records yielding 231 song units and 159 narrative units. Edition gaps, repeated witnesses and source boundaries are documented in `docs/ingest/arutpa.md` and `docs/ingest/bharathi.md`. The Thevaram input contains 787 canonical pathigams and three separately retained appendix units. The full printed canon counts differ from the available witnesses.

## Pilots and waves

Each entry records the exact chapters, strictest grades, calibration, both kappas, uncertainties, workers and elapsed time, followed by ten readings and any brief changes.

### wave8-pilot · tiruvasagam chapters 5, 25, 30

40 units, 8 uncertain, 5 source issues. 15 proposals received both grades. 13 sound, 2 weak, 0 forced, 0 wrong (86.7% sound). Calibration g1 3/3 and g2 3/3. Agreement on proposals was 13/15 exact, κ -0.071 on grade and -0.071 on sound.

3 chapter markers, 4 independent graders for 2 packets. About 8 minutes elapsed to scoring. All concepts were already registered.

Gate failed on kappa on sound.

#### Ten readings

- **tiruvasagam:5** (chapter 5). His skin prickles and shakes, his hands rise to his head, and tears brim as his heart gives up falsehood and repeats its praise. He vows to hold to this and asks the one who owns him to look on him.
- **tiruvasagam:9** (chapter 5). He has done no austerity, kept up no offering of cool flowers, and missed the fortune of reaching the Siva-state his Lord's lovers attain. From a birth he calls wasted he asks for a birth fit to serve those feet.
- **tiruvasagam:14** (chapter 5). He deems himself unfit to enter the company of those who love the Lord, yet the Lord has taken him for his own. He sees the lowly raised high and the heavenly ones made to bow, and finds himself the figure one could laugh at in this play the Lord has staged.
- **tiruvasagam:258** (chapter 25, uncertain). A woman calls attention to the permanent scars he has left on Brahma, the bodiless Love, a third figure and the moon. Her companion turns to the woman with the long falling hair and asks whether punishment from the three-eyed lord is itself a victory for the gods.
- **tiruvasagam:262** (chapter 25). Was it clever of him, the first woman asks, to drink the poison that rose from the roaring sea? Her companion counts the cost of leaving it undrunk. Even Ayan and Mal would have perished along with all the other high gods.
- **tiruvasagam:267** (chapter 25). Why, asks one woman, did he marry the radiant daughter of the mountain king before a fire for all the world to see? The other repeats the words about public witness: had he omitted the rite, everything taught in the world's books of learning would have fallen into confusion.
- **tiruvasagam:271** (chapter 25). Why approach a man who dances in the hall and begs for his meal and call him a god? Her partner says to listen to the four Vedas themselves calling out to this very beggar as their own Lord.
- **tiruvasagam:338** (chapter 30). She tells her mother of a red-bodied figure with white ash, Vedic speech and a sounding drum. Taking up the drum again, she identifies its bearer as lord even to the four-faced one and Mal.
- **tiruvasagam:343** (chapter 30). The lord of Uttaramangai is so great that thinking of him is difficult, yet he has taken up permanent residence in her heart. She asks her mother to marvel that Mal and Ayan cannot see the very one who stays there.
- **tiruvasagam:347** (chapter 30). She tells her mother how the konrai, the moon and other plants crowd his head. One flower, the datura, comes back in her mouth as the name for the madness that has come upon her this very day.

A subsequent rights audit found a modern commentator’s interpretation embedded in the optional legacy note for Naladiyar 93, a control endpoint in packet 1. Both first-attempt graders received the original. The current archival packet explicitly marks the redaction. This failed attempt is excluded from the accepted graph. The retry’s three packets were checked separately against the local reference witnesses and showed no comparable exposure.

Both graders called 14 of the 15 proposals sound. The two weak decisions fell on different proposals, leaving no shared weak decision. In one case the graders differed on how much the proposed comparison required knowing the identity of a speaker. In the other they differed on what a change in the use of a river image established. Neither calibration data nor Part B items enter the gate’s kappa calculation.

Across 40 blind re-tags, between-grader κ was 1.000 for voice and 0.925 for the presence of a claim. The intersection of school tags was 32 of 34 (Jaccard 0.941). Both graders left every thinai indeterminate, so a chance-corrected thinai κ is undefined. Both grader roles used separate ephemeral GPT-6.2 Astra sessions with file tools and web search disabled. The local Claude CLI was signed out.

**Brief revision for the retry.** Both briefs now distinguish the part of a comparison that the Tamil must support from an incidental uncertainty. They ask readers to identify the speaking and reporting roles, trace the action of an image at both ends, and state which text takes the additional step in a development. The revised grader brief gives a shared rule for assessing a comparison under two plausible readings. The numeric gate is unchanged.

### wave8-pilot-retry · tiruvasagam chapters 5, 25, 30

40 units, 10 uncertain, 9 source issues. 22 proposals received both grades. 20 sound, 2 weak, 0 forced, 0 wrong (90.9% sound). Calibration g1 3/3 and g2 3/3. Agreement on proposals was 22/22 exact, κ 1.000 on grade and 1.000 on sound.

3 chapter markers, 6 independent graders for 3 packets. Wall time to scoring 9 min 33 s. All concepts were already registered.

All four gate checks passed.

#### Ten readings

- **tiruvasagam:5** (chapter 5). His skin prickles and trembles, his hands go to his head and tears fill his eyes. As his heart gives up falsehood he cries praise twice over, vows to hold to this way of worship and asks his master to look at him and take account of him.
- **tiruvasagam:9** (chapter 5). He has done no penance and has failed to bow with fresh flowers without interruption. Saddled with the deeds of a life spent in vain, he has missed the good fortune of attaining Sivam that belongs to those who love the Lord. He asks for a birth that can be put to use at the Lord’s feet.
- **tiruvasagam:14** (chapter 5). He could scarcely qualify for admission among those who love the Lord, yet the Lord has already claimed him. Addressing his Lord as a jewel and as nectar, he marvels that the lowly can be lifted so high that the heavenly ones must bow. The drama the Lord has made of his own case is enough to provoke laughter.
- **tiruvasagam:258** (chapter 25, uncertain). The first woman draws attention to marks that will never fade on Brahma, Kama, a third named figure and the moon. The second turns to her long-haired companion and asks how a penalty imposed by the three-eyed lord could be anything but a victory for the gods.
- **tiruvasagam:262** (chapter 25). One woman asks what ingenuity there can be in eating the poison that rose from the roaring sea. The reply leaves her to count the lives at risk that day. Had he left it there, even Brahma and Mal would have perished with the gods above.
- **tiruvasagam:267** (chapter 25, uncertain). One woman asks why the marriage of the mountain king's golden daughter was performed with fire for all the world to witness. Her partner asks what would then become of the principles taught in the world's arts and texts if Siva himself had omitted the public rite.
- **tiruvasagam:271** (chapter 25, uncertain). How can anyone approach as a god, one woman asks, a man who dances in a hall and waits on alms for a meal? Her companion has her listen to the four Vedas themselves hailing that very man as their sovereign lord.
- **tiruvasagam:338** (chapter 30). She tells her mother of the red-bodied man in white ash whose speech is Veda and whose drum resounds. Having made her hear the drum, she identifies its player as lord to both the four-faced one and Mal.
- **tiruvasagam:343** (chapter 30). His excellence is hard even to conceive, she tells her mother, yet the one of Uttaramangai has settled in her own heart. She marvels that Mal and Ayan cannot see the very one who stays there.
- **tiruvasagam:347** (chapter 30, uncertain). She names the konrai, moon, vilva and datura crowded together on his head. Out of them she picks the datura and tells her mother what it has become for her today, the madness of love.

All 22 proposals connected Thirumurai to an earlier group. Both graders independently placed the same two proposals in the weak category. For the 40 re-tags, between-grader κ was 0.686 on voice and 0.857 on claim presence. School-tag Jaccard was 31/33 (0.939). Both left every thinai indeterminate. The grader family and blind isolation were as in the first attempt. The second shuffle used seed 20261128. One grader repeated the JSON property label `"b":` in one row. The original output is retained in `raw/packet_1.g1.txt`; removing that duplicate label was the only repair. Endpoint and grade counts were checked against the packets, and binary kappa was recomputed directly from both raw grade lists.

**Publication.** The Atlas has 41 books, 20,646 marked units, and 14,969 links. No target was dropped. All group edge files contain zero unaudited links. Nilai validation and all public-site links passed. Chrome loaded all ten group shards in 0.52 s (39.27 MB including the core file). The first Nilai graph beat displayed 845 dots across ten groups, with no label collisions. English and Tamil searches, pivots, links and the 375-pixel layout passed. With no attributed echo in these 40 stanzas, an additional browser-only test exercised the song renderer with the existing Manimekalai 22.59 quotation of Kural 55, verifying the words, line and destination. Browser evidence and the constellation screenshot are in the run’s `browser/` directory.

**Brief changes.** The retry used the single revision recorded above. The accepted versions are the ones used for Wave 8.

### wave8 · tiruvasagam chapters 1–4, 6–24, 26–29, 31–43

434 units marked (124 uncertain), 158 links proposed.
Grades (strictest): 143 sound, 15 weak, 0 forced, 0 wrong (90.5% sound).
Calibration: g1 5/16, g2 5/16. Agreement: kappa 0.879 on grade, 0.879 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: ammaanai, athisayam, oosal, palliyezhuchchi, porsunnam, thasaangam, thellenam, tholnokkam, thuyilezhuppal, urukkam. Text problems: 119 (see chapter source_issues).

15 markers and 44 independent graders across 22 packets. Elapsed through publication checks 37 min 7 s.

#### Ten readings

- **tiruvasagam:1** (chapter 1). The poet blesses Siva's feet, then says that Siva already stood in his mind and gave him the grace to bow and speak his old deeds to an end (17–20). Tired of births as grass, stone, human and even god, he sees the gold feet today (26–32). He tells Siva how he came to earth for one who lacked even the goodness to melt with love (56–61), cries that he cannot bear this body, and promises a place at Siva's feet to those who understand the song they recite (84–95).
- **tiruvasagam:59** (chapter 10). To Siva of southern Tillai, who shares himself with Uma and came here to take him, he speaks words for things he might taste, honey, nectar and clear cane juice. Those who come into accord with the Lord's purpose reach his anklets. How has he come to be standing here protecting this flesh-packed nest of worms?
- **tiruvasagam:107** (chapter 15). Among dark-eyed women he has put down roots like a tree on the bank of the river of the five senses. From that precarious footing he calls to the lord who dwells at Arur, shares his form with a woman and has been bringing him up.
- **tiruvasagam:155** (chapter 20, uncertain). The singers ask their wide-eyed companion how she can still be asleep when she can hear their song. Then they tell of a girl on a flower-strewn bed who heard the praise coming down the street, sobbed, rolled over and lay beside herself. What looks like deep sleep has acquired a second explanation.
- **tiruvasagam:203** (chapter 22, uncertain). Let all the earth be the mortar and set Mount Meru upright as the pestle. Into it the women heap turmeric, apparently identified with truth, singing the red feet of Perunturai's lord. Then a right hand takes the gold pestle to pound for him who lives in beautiful Tillai.
- **tiruvasagam:252** (chapter 24). Even should sky, wind, fire, water and earth perish, the one addressed knows neither destruction nor disturbance. The singer answers that vision of the elements falling away with a list closer to home, flesh, life, food and inward mind, and ends by asking the others to sing of the loss of ‘I’.
- **tiruvasagam:320** (chapter 28, uncertain). The singer charges the religions beginning with the Buddha with narrow understanding, each stuck in its own teaching. She invites the women to dance for the father who makes the mind Siva and turns what people do into tapas.
- **tiruvasagam:378** (chapter 34). The Lady dwells within Siva and he within her. If both dwell within this servant, the singer asks the beginning without end to stand before him and grant him a place in turn, this time among Siva’s servants.
- **tiruvasagam:426** (chapter 38). He pictures flinging the wretched body away and entering Siva’s city, where his eyes would feast on the light. What he asks the incomparable one to let him see there is the gathering of those who have long served him.
- **tiruvasagam:474** (chapter 43, uncertain). He recalls the lord’s gift of eight qualities to the sixty-four iyakkis. In his own case, sunk in the three impurities and the weight of old deeds, Siva cut through his distress, claimed him and gave him the pure flower-like feet. The appearance at Kazhukkundru took place before the devotees.

Between the two blind graders, 434 song re-tags gave κ 0.985 for voice, undefined for thinai and 0.897 for claim presence. School-tag Jaccard was 0.908.

The rebuilt Atlas contains 41 books and 21,080 marked units. Chrome loaded all 10 group shards in 0.53 s. Nilai’s first graph beat displayed 863 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for tiruvasagam echo example.

Both graders marked all four historically forced controls weak. Of the eight historically sound controls, g1 graded one sound and g2 graded two sound. They also differed on one historically weak control. On the new proposals they agreed exactly 155 times out of 158. The sound percentage uses the stricter judgment for each pair. The song briefs were unchanged.

The 44 scored returns came from separate GPT-6.2 Astra sessions. Two earlier packet 3 sessions were withdrawn after a modern interpretation attributed collectively to the commentators of Naladiyar 42 was found in an optional note. A byte comparison isolated the change to that packet. Two fresh workers graded the revised input. Each replacement return doubled a property label in one row. Both original returns and both input fingerprints are retained. All IDs, grade values and booleans were verified. The Tamil originals and permitted Pope lines remained available to the graders.

A review of 189 archived packets found 734 fields needing full or partial redaction across 177 packets. The manifest records the original field digests. All 34,927 headers, 186,638 primary and context lines and 3,588 Pope lines matched the originals. The initial failed pilot included the annotation described above under that attempt. The three accepted retry packets needed no changes.

The public Atlas now withholds 301 restricted commentator positions, 427 nuances, and one chapter theme. Across the 85 historical threads it withholds 13 limits, five claims and 12 issues. It labels 90 historical link notes as withheld. Two readings, Kural 1268 and Naladiyar 319, were written afresh from their Tamil. Unarvu’s published copy withholds the note on Naladiyar 6 and Kural 269 while retaining all 33 verses and ten links. An eight-word overlap with the modern witness was also found in the first draft of the reading for Tiruvasagam 245. Its reading was written afresh from the Tamil. It appeared only as unannotated Tamil in blinded grading, and has no proposed link. A check against the exact dispatched packets confirmed they contained none of the old reading. These counts compare the export before and after screening on the same 20,646-unit graph. Older grades and the protected authored Unarvu page were retained. New chapters increased the Atlas to 15,127 links, with zero dropped. Tiruvasagam supplies no tagged echo through chapter 43. A separate Chrome check exercised the song frame with the attested Manimekalai 22.59 quotation of Kural 55.

The final packet check matched 348 link endpoints against primary text and verified the contents of all 434 blind re-tags. The first pass screened against 381,434 short passages found only in restricted witnesses. Extending the screen across line breaks in the Bharathiyar translation brought the final count to 462,287 after excluding 30,403 matches in the original or permitted witnesses. All 22 packets passed the extended check. The two occurrences of the common expression in Tiruvasagam 219 were reviewed against a different verse. The marked text and packet share the same independent wording.

### wave9 · tiruvasagam chapters 44–64

187 units marked (68 uncertain), 75 links proposed.
Grades (strictest): 72 sound, 3 weak, 0 forced, 0 wrong (96.0% sound).
Calibration: g1 4/8, g2 5/8. Agreement: kappa 1.000 on grade, 1.000 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: yaathirai. Text problems: 43 (see chapter source_issues).

8 markers and 20 independent graders across 10 packets. Elapsed through publication checks 15 min 1 s.

#### Ten readings

- **tiruvasagam:475** (chapter 44, uncertain). Under the sway of his senses the poet wandered towards a fatal fall. At adorned Tillai he saw endless bliss itself, the one who had cleared his mind, made him Siva and taken him into service.
- **tiruvasagam:496** (chapter 46). When the sickness of old, cruel deeds wears him down, the poet begs Uma’s husband to guard him and asks what assurance his own exertion can give. If a servant errs, should his master forgive him, and if he cries out against his treatment, how can the master withhold grace?
- **tiruvasagam:516** (chapter 48, uncertain). The blade-bright snake in its mound and the truth on a liar's lips leave the poet steady. What makes him cry out in fear is meeting someone who has approached the forehead-eyed lord's feet and can still give allegiance elsewhere.
- **tiruvasagam:537** (chapter 50). Lying in a reeking hut of worms, the speaker sees what age and a return to earth hold for his body. The lord who delights in the bull guarded him from coming to that wretched end and took him for his own. The speaker answers that ocean of mercy with a grip that admits no interval.
- **tiruvasagam:558** (chapter 52). He gives up his claim on kin, town and reputation, the company of the learned and further things to learn. What he still wants from the dancer at Kutralam is for his heart to soften at the ringing anklets as a cow's heart softens for her calf.
- **tiruvasagam:578** (chapter 54, uncertain). What filled his thoughts were the tricks and pettiness he attributed to women with thick hair, and their beautiful fish-like eyes. He had spared no thought for birth. His lord showed his boundless pair of flower-feet and gave him the knowledge with which he now looks back in wonder.
- **tiruvasagam:599** (chapter 57). The singer asks Siva both to end the births that give him earthly form and to give him devotion. Addressing him as nectar and likening his form to a red lotus, he asks Siva to show his grace in the midst of the gathered servants and take him too into safety.
- **tiruvasagam:620** (chapter 60). The compassionate lord of Perunturai has stood before him after cutting both earlier kinds of deed at the root. He can cut off the birth that would come next, and the poet calls him medicine for the sorrow that presses upon him.
- **tiruvasagam:640** (chapter 62). White ash shines on a golden body, ascetics shower flowers, women disclose what is in their minds and a vina sounds. In the midst of this welcome the poet imagines the feet of the lord's own servants flourishing on his head, then lets the music fill every place if the father who claimed him long ago should appear.
- **tiruvasagam:661** (chapter 64, uncertain). He recalls passing the night and using the day to find food for himself, caught in pain and on the point of burning up and falling. The primordial one severed caste, lineage and birth and took him into service for the world to see.

Between the two blind graders, 187 song re-tags gave κ 0.977 for voice, undefined for thinai and 0.835 for claim presence. School-tag Jaccard was 0.924.

The rebuilt Atlas contains 41 books and 21,267 marked units. Chrome loaded all 10 group shards in 0.46 s. Nilai’s first graph beat displayed 868 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for tiruvasagam echo example.

**Brief changes.** The song marking and grading briefs stayed at the accepted pilot revision. Eight markers read the last 187 stanzas. The new concept யாத்திரை, the devotees’ journey together in chapter 58, is placed under devotion and service. Of 75 proposals, 31 go to earlier Tiruvasagam stanzas, 20 to Tirumanthiram, 14 to Kural, six to Siddhar, three to Thiruppugazh and one to Pazhamozhi Nanooru.

**Source checks.** A short shared sequence with the modern English witness prompted a fresh reading of stanza 547 before dispatch. A check allowing one intervening word to differ identified a passage in the earlier reading for stanza 210. The earlier local Wave 8 Atlas included that wording. Stanza 210 was written anew from the Tamil for the Wave 9 release. Neither stanza supplied a Wave 8 proposal, and the exact earlier readings were absent from all 22 Wave 8 packet files. The updated checker verified the 40 Wave 8 chapter files and then all 21 Wave 9 files. It matched the 166 Wave 9 endpoint occurrences against the primary text and verified that the 187 blind re-tags contained only their allowed source material. Packet and brief fingerprints for each of the ten pairs are in the run directory.

The graders agreed on the grade of every new proposal, including the same three weak links. Against eight historical controls, g1 matched four exact grades and g2 matched five. Each matched six on sound versus other grades. All twenty responses parsed as returned. Across Tiruvasagam’s accepted pilot and two waves, the stricter grade was sound for 235 of 255 proposals (92.2%).

The full book has no marked verbal echo. A separate Chrome test again followed the attested Manimekalai quotation through the song frame and landed on Kural 55. The Atlas now has 15,202 links and dropped zero targets. All ten group shards and the core file occupy 40.18 MB.

### wave10 · thirumurai11 chapters 1–40

553 units marked (168 uncertain), 184 links proposed.
Grades (strictest): 169 sound, 15 weak, 0 forced, 0 wrong (91.8% sound).
Calibration: g1 14/20, g2 16/20. Agreement: kappa 0.834 on grade, 0.834 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: anthaathi, aravam, attamurthi, ezhukootrirukkai, marul, minnal, pey, pirai, poothappadai, sankaranaaraayanan, siledai, thiruvuruvam, thuyilaamai, uvamai, vannam, venpaa, vettai. Text problems: 55 (see chapter source_issues).

18 markers and 56 independent graders across 28 packets. Elapsed through publication checks 36 min 57 s.

#### Ten readings

- **thirumurai11:1** (chapter 1). Siva identifies himself at Alavay in the towered city of Kudal and bids the Chera read his words. Panapattiran, a player of the yal who loves Siva as the king himself does, has come to see the king. Siva asks the king to give him wealth worthy of the visit and send him back.
- **thirumurai11:62** (chapter 6, uncertain). What Mal and the four-faced one could never measure then is easy for us to see today. What has become easy is the knowing by which one sees the lord who wears the unaging moon and becomes all three times seven worlds.
- **thirumurai11:124** (chapter 9). We have beaten Death, slipped clear of cruel hell and cut both sorts of deed off at the root, the speakers declare. They say how only at the end, by holding to the lotus feet of the archer who burned down the fortresses.
- **thirumurai11:185** (chapter 12). Sitting, standing, roaming, lying down and wandering have all been ways of wearing out this life. The poet urges his heart to leave that suffering behind. When the heart turns aright, the trident-bearing lord who shares his side with the woman will himself uproot their evil deeds.
- **thirumurai11:246** (chapter 16). The highest one lives inside those who clear out deceit and learn to serve. Now attend to his tall crown, says the speaker. White foam gathers in the flood there and a serpent reaches out to seize the great crescent.
- **thirumurai11:308** (chapter 21). The one takes many forms and remains hard to apprehend. Yet the poet can name a place where he sits, the mountain called great Kailai, where the celestials keep coming to bow with flowers in their hands.
- **thirumurai11:369** (chapter 24). Anangan strings flower shafts and aims at the dancer of Kalatti. A single look in answer sets anger's fire about the archer until, with nothing to hold on to, he drops as white powder.
- **thirumurai11:430** (chapter 27). One untaught monkey shows fruit in a crystal. All the monkeys crowd together and at once scrape at the stone with their strong claws, on the mountain of the lord who wears a snake against his body.
- **thirumurai11:492** (chapter 34). Lightning spreads and rises everywhere like the locks of the lord who has tied a serpent at his waist. The snakes below run for shelter in fear as the raincloud booms like a conch sounded in the hand.
- **thirumurai11:553** (chapter 40). Will the alms you collected suffice for you, the garlanded Kumara and the lotus lady, the poet asks. He makes the god’s provision for a household depend on what comes into the mouth of a bald white skull, in the ground of the dead where a jackal tugs with its mouth.

Between the two blind graders, 553 song re-tags gave κ 0.936 for voice, 0.929 for thinai and 0.967 for claim presence. School-tag Jaccard was 0.902.

The rebuilt Atlas contains 42 books and 21,820 marked units. Chrome loaded all 10 group shards in 0.46 s. Nilai’s first graph beat displayed 895 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The accepted song briefs were used throughout. In the Kailaya procession (Thirumurai 11.300), the fifth portrait cites Kural 752 on the honour paid to wealth and the seventh cites Kural 1101 on the five senses in the beloved. The Tamil anchors occur at lines 277 and 354 of the local source. The spelling in the second citation limits the exact shared anchor. The guide poem at 501 is also preserved in Pattupattu. Its presence in two collections is recorded as a shared text. The later venbas in the chapter can be compared on how they use its mountain and six-face imagery.

One terminology reviewer compared the independently proposed concepts across all 40 chapters. The 19 proposed IDs yielded 17 new concepts. Eight stanza tags for snakes worn as an ornament were consolidated under `aravam`. Four tags for mistaking one perceived thing for another were consolidated under `marul`. Verses 415 and 456 both show observers responding to gems as though they were fire. The description of land and its work now includes hunting in the hill country. The metre `venpaa` and the chain structure `anthaathi` remain distinct, both named in verse 144.

The claim at 489.33 about the heart as Siva’s dwelling was reworded from the Tamil after a wording match. A separate review of an anonymous editorial reference on Siddhar 866 established its source in A. Ramaswamy’s 1887 edition, pmuni0270, line 1056. The ingest record identifies that edition’s apparatus as public domain. The optional note was retained, and the checker recognizes its exact verified wording. The final 28 inputs included 20 hidden controls, 408 verified source endpoints and 553 source-only re-tags.

The two graders agreed exactly on 180 of 184 proposed links. Both marked 169 sound, each marked two additional links sound that the other graded weak, and both marked the remaining 11 weak. The 20 historical calibration links gained fresh review metadata without changing their merged strictest grades.

**Siddhar source corrections.** Comparison with the local witnesses corrected five core records. Sivavakkiyam 505 (Siddhar 1469) has four verse lines. Its former fifth line belongs to the modern editorial apparatus. The neighbouring notes were assigned to their proper verses. The 1887 Pattinathar text at Siddhar 851 has 34 verse lines. A note to its thirteenth line is now recorded separately as a public-domain variant. Two full parses agreed byte for byte. The corrected local core has 2,702 records, 11,321 verse lines, 35 public-domain variant notes and 70 private glosses. Git’s existing clean filter removes those 70 glosses from the new core blob. The preserved historical graphs are projected through the same two verified primary repairs for publication and packet preparation.

A separate witness review identified 39 old verse nuances, nine chapter source issues and one link note that use modern Siddhar glosses, and two additional nuances credited to editors whose dates could not be established. The export and packet guard now withholds the 51 field values. The earlier Atlas shard and its published copy carried 41 confirmed affected fields each, counting the misparsed modern line. Five fields in five historical science packets also contained four of the affected nuances. The archive now records those redactions, with its 400 original readings, findings and sampling key and all 20 returns preserved. The historical science graders saw the earlier copies. Replaying the generator reproduced the original sampling key and withheld all five fields. An independent comparison checked 53 entire fields in 398 packet, brief and key copies spanning both song pilots and Waves 8–10. It found zero occurrences of these Siddhar fields, including on the failed pilot. The separate Naladiyar exposure in that pilot remains on its record.

The rebuilt Atlas and its public copy carry both corrected verse arrays and still show the 1887 annotation on Siddhar 866. The audit found no affected modern field on the 34 rebuilt or published surfaces checked. All 11 Atlas data files were byte-identical to their published copies. The 120 Research Atlas assets matched their source bytes, and its index matched the documented publication transformation. The witness review, packet exposure check, public comparison and original archive hashes accompany the wave.

The first Chrome screenshot showed the new book’s 27 dots while its label was hidden by a neighbouring label. Nilai now tries nearby positions for crowded book names. On the final screenshot 50 labels were visible without overlap, including Thirumurai 11. Both Kural quotation links opened their own target. All 36 browser checks passed.

### wave11 · thirumurai11 chapters 41–80

713 units marked (288 uncertain), 209 links proposed.
Grades (strictest): 190 sound, 19 weak, 0 forced, 0 wrong (90.9% sound).
Calibration: g1 14/24, g2 16/24. Agreement: kappa 0.836 on grade, 0.836 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: maathorupaagan, mutharkurippu, oviyam, pathikam, sappaani, senkeerai, valam. Text problems: 89 (see chapter source_issues).

21 markers and 72 independent graders across 36 packets. Elapsed through publication checks 41 min 37 s.

#### Ten readings

- **thirumurai11:554** (chapter 41). At Valañcuḻi the father’s feet stir honey in the fresh flowers on the gods’ crowns and show the colour of a red lotus. Will the sweet flowers his servants hurry up and put down reach those feet too?
- **thirumurai11:633** (chapter 45). Elephants, chariots and fighting horses are there for those who have become his servants to ride. The master himself rides the bull, and the verse turns from these mounts to the pleasure of dancing out the trusted one's sacred name.
- **thirumurai11:712** (chapter 49, uncertain). The First puts on fragrant datura and white bones and takes poison into himself. What wellbeing can there be for those who never reach the good ankleted feet of this poison-drinker, the poet asks.
- **thirumurai11:791** (chapter 54, uncertain). The husband of the female among the old burning ground's troop of spirits is addressed at his feet. Those who reach the water where a bright-petalled garland trails about his straight anklets, the singer says, will never sink in the great sea of grief.
- **thirumurai11:870** (chapter 58). The light in the speaker’s heart bears a deer, an axe, the darkness in its throat and a crescent. The speaker follows that same light from its appearing to the gods in the flood to its seat at Kazhumalam and its standing within him.
- **thirumurai11:950** (chapter 63, uncertain). The lover addresses the cool field where he delighted in the dark-eyed girl. He asks whether the creeper-like one came there with instructions to leave him prey to care, on the very mountain of the three-eyed god praised for carrying worshippers across the sea of birth.
- **thirumurai11:1029** (chapter 67). From the lotus-born one down, embodied lives differ in their tasks, powers and fortunes, each inseparable from its deeds. The poet watches their several courses rise and change like great waves in one enduring sea, then asks who could know how the lord mingles with them all and still stands apart unless he grants that knowledge.
- **thirumurai11:1108** (chapter 71). The singer fills out the figure of Tillai’s king, down to the eight shoulders and elephant-hide covering, before saying who can house him in a temple inside the mind. He challenges the ‘book-ghosts’ to say where they could find Hara’s golden feet.
- **thirumurai11:1187** (chapter 76). Vayilar of Mayilai seated Hara in the temple of his mind and lit it with a knowledge that never goes out. The flower he gave was his own inward blossoming, and the nectar he offered was love.
- **thirumurai11:1266** (chapter 80, uncertain). Recalling Sambandar who grants grace to those who think of him, a man reassures a parrot-voiced woman of Sanbai. He boasts of making a row of stakes of the approaching bodies, but if this is her kin’s war band he will climb into the thick branches of a marutam tree and hide.

Between the two blind graders, 713 song re-tags gave κ 0.923 for voice, 0.934 for thinai and 0.937 for claim presence. School-tag Jaccard was 0.926.

The rebuilt Atlas contains 42 books and 22,533 marked units. Chrome loaded all 10 group shards in 0.54 s. Nilai’s first graph beat displayed 909 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** Markers began with the song brief from Wave 10. Before grading, both song briefs were clarified to distinguish a second witness of the same poem from an echo of a different text.

A marker compared Thirumurai 11 verses 896–910 with the parallel sequence in Siddhar 812–826. The two collections keep their own IDs and attributions. The shoulder count in verse 905 and the damaged phrase about poison in 908 illustrate differences between the witnesses. Their shared text alone was not used as evidence for borrowing. Before grading, an independent reader rewrote verse 909 directly from its four Tamil lines after the source screen flagged wording in its original mark.

The comparison of Thirumurai 11.924 with Siddhar 825 was independently reworded from both primary texts before packet assembly. The first speaker makes silent recollection sufficient for the faults to depart. The second speaker questions the expectation of reaching the feet when recollection and offerings alike have been neglected.

Earlier working readings at 1082 and 1217 were also independently rewritten from the Tamil after the wording screen found an overlap. The readers documented the four lines of 1082 and the five phrase anchors in 1217.

The primary concordance identified 152 stanzas shared across four works and their separate Siddhar records. The 14 identical-poem references initially entered as echoes were replaced by source notes. Nine chapter entries now identify the corresponding witness ranges. The original 209 proposals still include the specific comparison at 919 with Siddhar 835, where the wording affects the reading.

Eight concept IDs were proposed and seven were registered. At 1113 the title of a kovai is cited to ask whether its reader understood it. The existing concept `arivu` covers that question. At 966–969 the contrasted sides of one body have different burdens, dress and actions. The definition of `maathorupaagan` now specifies this use. The infant’s clapping at 804 and swaying dance at 816 have separate terms. Verse 1214 recalls an eleven-stanza hymn through its line openings, each checked against the corresponding Thevaram stanza.

The last preflight held a candidate after a historical reading at Siddhar 825 shared wording with Hart. A reader who saw only that Siddhar witness supplied a replacement. It was used in packet 4 before either grader saw the packet. The final 36 sealed packets passed all 466 endpoint and 713 source-only re-tag checks.

The legacy Siddhar 825 reading had a nine-word sequence also present in Hart. Its source history establishes the overlap, while the rest of the reading has no such established derivation. Five historical Atlas payloads and the two pre-rebuild Atlas files contained the complete old reading. A separate search found neither the reading nor its two eight-word fingerprints in 450 historical packet path-versions or 268 current earlier packet inputs. Its four-line primary remains the Siddhar witness’s own text.

The packet generator now validates the rendered primary, editorial and blind re-tag fields in memory for every brief before it writes any packet or key. A replay of all 36 packets and the key reproduced the exact 37 files used for this wave. A mixed-brief regression rejected a synthetic restricted field in the second brief before it wrote any file.

The graders agreed exactly on 204 of 209 proposals. Both accepted the variant comparison between 919 and Siddhar 835. On 924 and Siddhar 825 they agreed that the comparison teaches something. One grader preferred `develops` because remembrance has a consequence in 924 which 825 does not specify. The proposed `qualifies` link therefore carries a strictest grade of weak. The 89 chapter source entries include nine cross-references to parallel witnesses and two additional specific notes on the wording and numbering differences.

All 713 new verse rows, their 4,465 primary lines and every strictest proposal grade matched the published data. All 36 Chrome checks passed. The corrected Siddhar 825 reading also matched in both Atlas copies.

### wave12 · thirumurai11 chapters 81–92

153 units marked (64 uncertain), 88 links proposed.
Grades (strictest): 79 sound, 9 weak, 0 forced, 0 wrong (89.8% sound).
Calibration: g1 5/9, g2 3/9. Agreement: kappa 0.586 on grade, 0.586 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: kalambakam, sambiratham, ulaa. Text problems: 20 (see chapter source_issues).

10 markers and 16 independent graders across 8 packets. Elapsed through publication checks 20 min 9 s.

#### Ten readings

- **thirumurai11:1267** (chapter 81, uncertain). At Pukali the Veda sounds and the field workers beat their drums. The speaker warns a visitor about a different uproar on his way here, where an elephant bellows at the water and a lion makes the bright rock ring. If he comes by that way, he will bring grave blame.
- **thirumurai11:1284** (chapter 82, uncertain). The Vedas praise the lord of the long fields of Kāḻi with a promise of wealth, virtue, pleasure and release. A woman languishes like those who fail to worship him, then bows at the feet of the man she associates with river water sprinkled and the words ‘fear nothing’.
- **thirumurai11:1301** (chapter 83, uncertain). At Sanbai the tide carries conches up to the open lotus petals and they spill white pearls. Thinking of a very different stretch of country, the speaker wonders whether their earringed girl will drink the brackish seepage from a hole hunters scraped out for drinking water.
- **thirumurai11:1318** (chapter 84). Sambandan received the grace of the woman who shares the mountain-bowman’s body when he was still too young for the fragrant dressing of his hair. The swelling sea reaches the freshly fragrant punnai, and a conch rests beneath it in the fields of the people he guards.
- **thirumurai11:1335** (chapter 85). Nampi pictures Jain ascetics going idly about with mats tucked under their arms and no thought of blame. He tells his own heart to go on remembering the bee-loud feet of the one he says drove those ascetics to ruin.
- **thirumurai11:1351** (chapter 86). The chariot with green horses has disappeared from the bright sky. Darkness deepens, even the fowl are wakeful, and nobody understands the woman's plight. Gnanasambandar gives her no lotus garland either, and she asks how she can keep her conch bangles on.
- **thirumurai11:1368** (chapter 88). Alone on earth, the speaker praises the two resounding anklets of Sambandar, lord of Kochchai, and grows faint thinking of his grace. Dusk has brought the whole night with it, and the speaker can no longer tell when it will be light.
- **thirumurai11:1385** (chapter 89, uncertain). The speaker belongs in true service to the Tamil master of Kochai. From that declaration the verse turns to a furious bull, the men who can claim the young woman’s embrace, and the thunder of a great drum announcing the taking of the bull.
- **thirumurai11:1402** (chapter 90). Who has received grace as we have, the singer asks. He counts as grace the chance he has been given to serve at the ringing anklets of the lotus-garlanded Tamil master of Kochai.
- **thirumurai11:1419** (chapter 92, uncertain). Speaking as ‘we’, the poet has found only one means of surviving, to cherish the lotus feet of the king of the tongue. The singers want none of the other means and refuse the round in which people enter and perish between this world and the next. Even if they enter it, the closing proviso questions what purchase the senses still have on them.

Between the two blind graders, 153 song re-tags gave κ 0.951 for voice, 0.975 for thinai and 0.946 for claim presence. School-tag Jaccard was 0.887.

The rebuilt Atlas contains 42 books and 22,686 marked units. Chrome loaded all 10 group shards in 0.52 s. Nilai’s first graph beat displayed 911 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** Markers and graders used the song briefs clarified in Wave 11.

The 286-line procession at 1358 counts as one stanza. Nampi follows Sambandar through Pukali and lets several women give different reasons for wanting his garland. This poem supplies the term `ulaa`. The changing metres and speakers beginning at 1359 supply `kalambakam`. At 1375 the rubric names `sambiratham`, the performer's boast about the marvels they can accomplish.

The 20 source notes include missing text at 1394.7, 1408.23 and 1414.6. At 1414 the damaged phrase still mentions a stone. A parallel elsewhere in the book supports the allusion to Appar without supplying the missing words. The single Tamil numeral at 1358.170 remains in the primary witness.

Before dispatch the eight packets passed checks on 194 primary endpoint occurrences and 153 blind re-tags. Each proposed link points to one of the 22,533 units in the frozen pre-wave index.

Both graders accepted all three comparisons proposed for 1358. In Ainthinai Aimpathu 33 a watcher sees a girl give up her doll, ball and parrot and wonders whether she will leave with her lover. In Nampi's procession a woman teaches words to a doll as if it were a parrot, and another puts her ball at her waist. The confusion makes desire visible in a crowd. In 1358 the women also ask whether losing their bangles after bowing to the saint is just government. The parallel in Thirumurai 11 stanza 300 gives the complaint to an individual addressing Siva.

The graders agreed exactly on 83 of 88 proposals. Calibration was lower. Of five controls historically graded sound, the first grader called three weak and the second called four weak. On the distinct question of what each pairing teaches, both said yes on 84 proposals. Each grader said no twice, on different proposals, giving κ −0.023 for that question.

Thirumurai 11 closes at 1,419 stanzas in 92 chapters. Its three waves produced 481 links, of which 438 are sound (91.1%). In the closing wave, 52 of 60 cross-group links and 27 of 28 within-group links were sound. The published shards matched every new stanza, all 1,385 primary lines and all 88 strictest grades. The rebuilt graph has 15,683 links, including 2,394 sound bridges. All 35 Chrome checks passed, including the two Kural quotation links in stanza 300 and the mobile deep link to the procession in stanza 1358.

### wave13 · thiruvisaippa chapters 1–29

301 units marked (111 uncertain), 133 links proposed.
Grades (strictest): 122 sound, 11 weak, 0 forced, 0 wrong (91.7% sound).
Calibration: g1 11/16, g2 10/16. Agreement: kappa 0.830 on grade, 0.830 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: elimai, karpagam, paathaathikesam, pallaandu, thamarukam, ullamkudikollal. Text problems: 70 (see chapter source_issues).

13 markers and 32 independent graders across 16 packets. Elapsed through publication checks 20 min 54 s.

#### Ten readings

- **thiruvisaippa:1** (chapter 1, uncertain). The servant calls the dancer a lamp whose light grows, an awareness beyond the reach of awareness, then honey sweet on the mind and fruit ripening in a tender heart. When he comes to the dance in the open hall, he asks the dancer himself to tell him how to speak of it.
- **thiruvisaippa:34** (chapter 3). The girl calls out to the one who brings joy to the heart. He can gladly take charge of the steadfast three thousand of this Siva-world on earth and of her too. To the lord who shares his body with a woman she adds that he bears with his servants' faults.
- **thiruvisaippa:68** (chapter 6, uncertain). Milk, nectar and honey give the speaker a way to describe how the destroyer gives joy and sustains life from within. Amid the fish-filled waters of Avaduturai the voice connects the young woman's rapture with the king himself. It ends in the plural, affirming that they now know the girl speaks truly.
- **thiruvisaippa:101** (chapter 10). Anklets ring on feet bright as young leaves. As the dancer spreads his locks, waves of Ganga fling drops that bud like pearls and his face opens like a flower. Amid the hum of bees and the clamour of Kilkottur he dances in the jewelled hall and mingles with the singer's mind.
- **thiruvisaippa:134** (chapter 13). He has never stood on earth shouting for help as heart and body softened, set the tinkling feet on his head with a garland of words, melted or done service. How can the three-eyed lord have entered this sinner's very life and stayed in his sight ever since?
- **thiruvisaippa:168** (chapter 16, uncertain). If birth is a shoot and death a falling leaf in the life of the one great being who encompasses all, the speaker asks, how can the heart break and melt even without reaching the one so hard to conceive? Around his shrine the mansions cast light over pools of water lilies.
- **thiruvisaippa:201** (chapter 20). The lord who broke the twenty shoulders of Lanka's spear-bearing king when he lifted the mountain gave that same man a sword and length of days. The archer who shot the three cities now holds a young deer in his golden hand. When can the poet see him in the red-gold hall?
- **thiruvisaippa:234** (chapter 23). She tries out what she will call him, youth who owns heaven, milk-white one of the spreading locks bathed with the five offerings that include milk and ghee. At the jewel-adorned chest of the dancer in honey-groved Tillai her cry becomes personal, asking him to come and show grace to her.
- **thiruvisaippa:268** (chapter 27, uncertain). At the gods’ request he swallowed the swelling poison. Would that very one take the bright bangles from her unblemished hand? Amid the hum of bees at Tillai he goes on with his dance while she waits for a word.
- **thiruvisaippa:301** (chapter 29, uncertain). ‘Our father, our mother, all our kin, our lord who is nectar to us’ are words Siva’s devotees keep turning over. Sendanar calls himself the dog at their feet and speaks of the lord who claimed him and cared that the bond on his precious life should come loose. This is the worshipper who takes up ‘let us wish him many years’ one last time.

Between the two blind graders, 301 song re-tags gave κ 0.941 for voice, 0.795 for thinai and 0.953 for claim presence. School-tag Jaccard was 0.948.

The rebuilt Atlas contains 43 books and 22,987 marked units. Chrome loaded all 10 group shards in 0.54 s. Nilai’s first graph beat displayed 931 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for thiruvisaippa echo example.

**Brief changes.** Markers and graders used the song briefs clarified in Wave 11.

The ninth Thirumurai has 288 Thiruvisaippa stanzas in 28 pathigams and 13 Thiruppallandu stanzas in the last pathigam. Nine poets are named across the two works. All 301 registered units match the 1,900 source lines, the poet, shrine, hymn and canonical number. The chapter sections and grading headers now use the work title from the source, so the last 13 stanzas are identified as திருப்பல்லாண்டு. The volume keeps its registered verse numbers 1–301.

Two markers independently identified the ascent from the feet to the head in stanzas 12–21 and 215–224. The heading of the second hymn names the form, பாதாதி கேசம். At 112, Siva settles both in the singer and in the shrine at Mukattalai to relieve his loneliness. At 130, another speaker addresses the god who has settled in the hearts of those who love him. These passages ground the concept `ullamkudikollal`.

At Puvanam, the closing stanza 151 calls the composition ten songs. The source supplies eight, 144–151. The registered sequence and the chapter note preserve both facts. All 16 sealed packets passed two source checks covering 298 primary endpoint occurrences and 301 blind re-tags.

Both graders accepted two cross-group readings. In Purananuru 91, Avvai wishes a mortal giver a life as enduring as that of blue-throated Siva. Sendanar gives the blessing to Siva himself at 292 and acknowledges that the god exceeds the years the devotees can wish for him. At 137, Karuvur extends a list of divine forms to those conceived by worshippers. In Paripadal 4.49–56, a singer addressing Tirumal uses the worshipper’s conception to explain why the god has no fixed form of his own.

The graders agreed exactly on 130 of 133 proposals. They matched the historical sound versus other distinction on 15 of 16 controls each. On all four historically forced controls, the second grader chose weak. The first grader chose weak on three. Their strictest grades accepted 58 of 62 cross-group links and 64 of 71 within-group links.

The markers and graders disagreed more about thinai than about who speaks. The markers supplied a named thinai on four stanzas. Both graders supplied `kaikkilai` on five additional stanzas and `perunthinai` on one. Both left the thinai open at 126, where the marker chose `kaikkilai`. Marker-to-grader κ for thinai was 0.455 and 0.257. The published tags and both blind judgments are retained.

All 301 published stanzas, 1,900 primary lines and 133 strictest proposal grades matched the run. The Atlas has 15,816 links and 2,452 sound cross-group bridges. Chrome passed 63 checks. The ninth volume had no marked verbal echo to open, so the same browser run exercised both attested quotations in Thirumurai 11 stanza 300. The new book’s 20 representative dots and its label were visible on the Nilai screenshot.

### wave14 · prabandham chapters 1–10

100 units marked (28 uncertain), 102 links proposed.
Grades (strictest): 100 sound, 2 weak, 0 forced, 0 wrong (98.0% sound).
Calibration: g1 9/12, g2 9/12. Agreement: kappa 1.000 on grade, 1.000 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: avathaaram, maayappiravi, sonmaalai, theivameruthal, vaikuntham. Text problems: 41 (see chapter source_issues).

10 markers and 10 independent graders across 5 packets. Elapsed through publication checks 20 min 35 s.

#### Ten readings

- **prabandham:2791-2801** (chapter 1). The poet tells his mind to bow and rise at the feet of the one who first cleared its bewilderment. He points to people and things here, there and yonder, names movement and its absence, and tries out both saying that the lord exists and denying it. In the end he finds him hidden in each stretch of sea water and in each thing that occupies even the smallest space.
- **prabandham:2912-2922** (chapter 2). The poet asks who could stand above Mal when he holds the bull-rider, the lotus-born one and the flower-lady within himself. Even the four-faced maker of the gods had first to be made on a flower. In member 10 the gods themselves bow and address the bird-rider as the one in whom they and the seven worlds came into being.
- **prabandham:3035-3045** (chapter 3). At the hill loud with waterfalls the singer asks that we stay beside the father of our fathers and serve him without a fault or a break. Calling him lord of heaven seems scant praise in member 4, where the wonder is that he set his affection on someone who says he has nothing to offer. The hill itself gives release in 7, and by 10 the singer is urging his listeners to reach its wooded lower slopes before their strength gives out.
- **prabandham:3156-3166** (chapter 4). A mother tells the bangled women how her daughter fingers the earth and calls it Vamana's land, then looks up and points out his Vaikuntha. A calf draws her embrace because Govindan tended cattle, and a moving snake draws her after it because it is his bed. After so many cries of recognition the girl looks all around and calls to Kannan to come.
- **prabandham:3277-3287** (chapter 5). Scolded for her tears and her fixed gaze, the daughter asks the mothers to look with her heart and see what has filled it since she saw Nambi of Tirukkurungudi. His ornaments stand before her wherever she turns, his weapons stay in her eyes and heart, and his mouth and eyebrows seem to rest upon her very life. Her mother forbids another look for fear of disgrace, but in member 10 the form rising from a flood of light rises within the daughter herself.
- **prabandham:3398-3408** (chapter 6). A mother reckons what her daughter has lost to Māl, beginning with a shell bangle, then her colour and bearing, and reaching her chastity in member 5. Each loss supplies a word for the next description of him. The mother still calls her a chaste girl in member 10, even as she says the last thing the girl has lost is her restraint.
- **prabandham:3519-3529** (chapter 7). Are these two deaths that eat women's lives, the girl asks her friends and mothers, or Kannan's two eyes? Each feature appears by itself until stanza 8 gathers the lotus, coral, bow, pearls and crescent into one radiant face that takes her life. The mothers can ring her round and tell her to stay in the courtyard, but her heart has already joined the crown whose light spreads over the three worlds.
- **prabandham:3640-3650** (chapter 8, uncertain). The singer lodges the red-eyed lord in his awareness and immediately credits even that act to the lord's grace. He asks what release can mean when pleasure, pain and the very grip of attachment fall away, then pictures a dying person's kin crying out while love wells up and the heart may join the lord. He ends with someone dwelling inside him, able to put both bewilderment and clarity to rest.
- **prabandham:3761-3771** (chapter 9). Evening brings jasmine on the wind, music and red clouds to the cowherd woman whose lover Kannan has left. When the cattle come in, his flute cuts her and even her companions are failing for him, so she turns to the mothers to ask whom she can tell. Evening has arrived and he still has not, and the closing singer asks devotees themselves to cry the cowherd women's evening lament aloud.
- **prabandham:3882-3892** (chapter 10, uncertain). The solitary singer swears by the woman on the lord's chest and asks the one who has already taken him as one life with himself to come and call him. He asks what ‘I’ and ‘mine’ could mean if the lord sent him away, then bids him drink his life as iron drinks water. In 10 it is the lord who surrounds him until longing comes to an end, and in 11 Satakopan's release coincides with the close of the thousand.

Between the two blind graders, 100 song re-tags gave κ 1.000 for voice, 0.949 for thinai and 1.000 for claim presence. School-tag Jaccard was 1.000.

The rebuilt Atlas contains 44 books and 23,087 marked units. Chrome loaded all 11 group shards in 0.52 s. Nilai’s first graph beat displayed 943 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for prabandham echo example.

**Brief changes.** Markers and graders used the song briefs clarified in Wave 11.

All 1,102 pasurams of Thiruvaimozhi, numbered 2,791–3,892, are present once in the 100 decades. A packet line represents one member pasuram. Packet headings now show the whole decade range and the Tamil work title. Readers can also look up a single printed pasuram number and open its containing decade in the Atlas. The source supplies 3,961 records covering all 4,000 traditional numbers. Siriya Thirumadal is one continuous poem spanning 2,673–2,712. A lookup of any of those 40 numbers opens the single poem when it is marked. The resolver was checked against all 4,000 numbers with both the full register and only Thiruvaimozhi marked.

Two chapter markers proposed `avathaaram`, an editorial name for the god taking a body to act in the world. Pasuram 3,062 makes a more specific claim. It calls the one born in many forms birthless in the same line, and calls this his `maayappiravi`. At 3,117 the singer says the god’s earlier radiance continues through his birth among people. Both distinctions are searchable. In 5.6, a mother hears her daughter claim to have made and swallowed the world. The mother’s question about the god coming upon her grounds `theivameruthal`.

All 102 proposals cross group boundaries. Both graders accepted 22 of the 23 pairings with the Thirumurai. At 3,464–3,474, the mother repeats her daughter’s words and then asks the lord at Arangam what she herself can do. The mother in Thiruvisaippa 69 preserves her daughter’s intimate name for Murugan. Both graders accepted the shift from reporting a lover’s speech to questioning its addressee.

The independent returns agree on all 102 grades. Both graders accepted what the comparison with Tiruvasagam 397 teaches about repayment, but questioned the proposed `parallel_domain` relation. Both judged the word-garland comparison with Thiruppugazh 299 weak on what the pairing adds. Their five pairs of return files have distinct contents. Both matched nine of twelve calibration grades. They each graded two historical forced controls weak and one historical weak control sound. All 100 decade readings, 1,102 member pasurams and 102 strictest grades matched the published shards.

In the first browser run the local HTTP server reported that it had exhausted its socket buffer and truncated several shard responses. Atlas initialization failed. With the same published files and a fresh server and Chrome process, 65 checks passed. The new corpus contained no marked verbal echo, so the browser also exercised the two quotations in Thirumurai 11 stanza 300. Pasurams 2,791, 2,796 and 2,801 each opened the first decade. Chrome displayed the new Prabandham group and loaded all eleven shards in 0.52 s. The graph has 15,918 links and 2,552 sound cross-group bridges. Both browser results are retained.

### wave15 · prabandham chapters 11–25

300 units marked (92 uncertain), 154 links proposed.
Grades (strictest): 143 sound, 11 weak, 0 forced, 0 wrong (92.9% sound).
Calibration: g1 9/16, g2 10/16. Agreement: kappa 0.604 on grade, 0.604 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: niralnirai, thazhumbu, ulagalaththal, vilakku. Text problems: 33 (see chapter source_issues).

15 markers and 30 independent graders across 15 packets. Elapsed through publication checks 27 min 50 s.

#### Ten readings

- **prabandham:2082** (chapter 11). The poet makes the earth his lamp bowl, the vast sea its ghee and the fierce sun its light. He lays a garland of words at the bright discus-bearer's feet and wishes that a sea of troubles might recede.
- **prabandham:2115** (chapter 12, uncertain). The poet asks the cloud-coloured one, once alone on a banyan leaf with seven worlds swallowed, what anyone could call true about his feeding. A demon-mother offered her breast, and so did a wide-eyed cowherd mother. The resemblance makes even the familiar mother's nursing something he wants explained.
- **prabandham:2148** (chapter 14). The river seeks the dark sea, a bright flower faces the rising sun, and life looks toward Dharuman, the judge of the dead. The poet gives understanding a direction of its own. It looks to the lotus lady’s consort alone.
- **prabandham:2182** (chapter 16). Love supplies the bowl of the lamp, ardour its ghee and the mind that melts with joy its wick. The poet lights this flame of knowledge for Narayana and identifies himself as the one who fashioned Tamil imbued with knowledge.
- **prabandham:2215** (chapter 17). You asked for the earth and measured it. Before those feet the poet offers incense and fragrant flowers, makes the offering an act of deep love, and accounts it his own good fortune that he has now become the god's servant.
- **prabandham:2248** (chapter 19, uncertain). In a dream the poet sees the sacred body, then the burning discus in its hand. His third ‘I saw’ reaches beyond the visible weapon to the lord’s power, which he credits with driving off affliction and deeds and striking down affliction still to come.
- **prabandham:2281** (chapter 20). The poet calls Māl by name after name, from lord above the celestials to the cowherd who felled the viḷā fruit with a calf. At last he speaks of himself, finding that the love he calls his own exceeds his power to measure it.
- **prabandham:2315** (chapter 22, uncertain). Might it have tired him to measure this world long ago? The poet reads that question into the lord's standing, sitting and reclining, names Velukkai, then tells his heart to look at the one who overcame Kamsa.
- **prabandham:2348** (chapter 24). The bright lotus bud at the lord's navel opens and folds up again. The poet lets the bud do the looking. To it the discus in the lord's hand signals the sun, and the white conch signals the moon in the sky.
- **prabandham:2381** (chapter 25). Our refuge for all time is Tiru, the long lotus-eyed woman on the honey-filled flower. The poet lets us see her first in the discus-bearer's embrace against his mountain-like chest and its cool tulasi garland, flashing like lightning in a rain-laden sky.

Between the two blind graders, 300 song re-tags gave κ 1.000 for voice, undefined for thinai and 0.932 for claim presence. School-tag Jaccard was 0.944.

The rebuilt Atlas contains 44 books and 23,387 marked units. Chrome loaded all 11 group shards in 0.46 s. Nilai’s first graph beat displayed 954 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for prabandham echo example.

**Brief changes.** The three andadhis use the song marking and grading briefs used for Thiruvaimozhi.

All 1,200 Tamil lines match the printed source at the recorded locations in pmuni0007. Each poet’s hundred stanzas form a circle. Poigai ends by telling his heart to keep the lord in mind, ending on வை and opening again on வையம், the world he takes for a lamp. Bhoothathalvar closes on his own அன்பு and opens with அன்பே, using that affection as the lamp. Peyalvar closes on திரு, the figure on the flower, and opens by saying திருக்கண்டேன், that he saw her. The source receipt records the printed spans and the exact boundary words.

A pre-dispatch check flagged an English overlap in three fields concerning pasuram 2,180. The orchestrator reread the four Tamil lines and Tirumanthiram 299 and independently replaced the reading, claim and link note. The record preserves field fingerprints. No grader received the earlier wording.

In pasuram 2,135, cattle, a tree, wrestlers and a hill occur among ten objects in a row. The verbs follow in another row, in the order needed to match each one with its object. The chapter calls this நிரல்நிறை, a construction the grammar names in Tholkappiyam, Col 9.8–9. In 2,103 the rope that bound the butter thief leaves a mark said to be known throughout the world. The next stanza takes up தழும்பு and uses the god’s palm, foot and fingers to recall different deeds.

Peyalvar 2,321 repeats the opening of Poigai 2,180 in the Tamil, then takes the argument outward to Vengadam and the earth its king measured. A fresh reader supplied only with the twenty Tamil stanzas wrote a new chapter theme. Its first English reading also triggered a wording check, and the orchestrator wrote the final account of the three calls to the heart from the primary lines. The two poems keep separate identities. The comparison is recorded here because both stanzas entered in this wave.

The printed Tamil has eleven underscore gaps across nine pasurams. Each affected stanza has both a note and an uncertainty flag. Two further stanzas have damaged-looking spellings in both local witnesses. The inventory gives the printed line and source location for each. No verse line was lost between the printed HTML, the text extraction and the corpus.

The two opening lamps share a concept in the index. In 2,082 the earth and sea supply the bowl and fuel for Poigai’s word-garland. In 2,182 Bhoothathalvar draws the material from his own affection and the movement of his mind. The terminology review applied the newly declared விளக்கு to both.

Both graders accepted 49 of the 50 proposals to an earlier Prabandham unit (98.0%) and 94 of the 104 proposals to another group (90.4%). Fifteen of the 17 proposals to the Thirumurai passed (88.2%). This falls below the within-Prabandham rate. In one accepted pair, Poigai 2,086 assigns destruction and preservation to two gods and ends with one body. Thirumurai 11 stanza 174 lets the reader see how their emblems can occupy that body, putting the discus and deer on opposite sides of the dancer. In the proposed tension between 2,096 and Tirumanthiram 109, both graders found that the extra premise about the identity of the two givers of grace had to come from a third stanza. They graded the link weak.

Each grader rated 146 proposals sound, with 143 of these judgments in common. They gave the same grade on 148 of 154 links. Agreement on whether the proposed lesson held was lower (κ 0.269). Both readers graded all four historically forced controls weak and two historically sound controls weak. The first grader also marked one historical weak control forced. On the 300 blind re-tags both assigned exactly the same voices and left every thinai indeterminate. Their agreement on whether a stanza made a claim was κ 0.932.

The Atlas now gives each of the four marked Prabandham works its Tamil heading. A song’s poet and its speaking voice have separate rows. Chrome opened each of the four poet pivots and found the originating stanza. The 300 new readings, 1,200 source lines and all 154 strictest grades matched the published shards. The complete graph now has 16,072 links and 2,646 sound cross-group bridges.

The first desktop screenshot showed fourteen labels crossing 81 plotted dots. After correcting the constellation layout, all 44 book names and eleven group names were visible in both languages at desktop size. At 375 px, 40 English and 37 Tamil book names fit. All 954 dots remained visible in both languages and at both widths. No label touched a plotted dot or another label. Chrome passed 75 checks, with one skip for the Prabandham’s lack of a marked verbal echo. It followed both actual quotations from Thirumurai 11 stanza 300. The initial and final screenshots and browser measurements are retained.

### wave16 · prabandham chapters 26–27

30 units marked (5 uncertain), 18 links proposed.
Grades (strictest): 17 sound, 1 weak, 0 forced, 0 wrong (94.4% sound).
Calibration: g1 2/2, g2 2/2. Agreement: kappa 1.000 on grade, 1.000 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: parai. Text problems: 5 (see chapter source_issues).

2 markers and 4 independent graders across 2 packets. Elapsed through publication checks 17 min 31 s.

#### Ten readings

- **prabandham:474** (chapter 26). On the full-moon day of Margazhi a girl calls the jewel-wearing girls of Ayppadi to come and bathe. Nandagopan's son, Yashodai's young lion, is the dark, red-eyed Narayanan who will give them the parai, and she bids them take part so the world will praise them.
- **prabandham:477** (chapter 26). The girls call on the rain to hold nothing back. It must draw water from the sea, rise roaring and dark as the first lord, flash like the discus, thunder like the conch and pour like a volley from the Sarnga bow, so the world can live and the girls can enjoy their Margazhi bath.
- **prabandham:480** (chapter 26). The callers ask a girl whether she has heard the birds chattering to one another and the cowherd women's ornaments rattling as their churns beat the curd. Can she have lain there even through the singing of Kesavan? They ask her to open up.
- **prabandham:484** (chapter 26). The callers hail a girl as the golden creeper of cowherds who milk great herds and go out to fight their enemies, then call their field peacock to come. All her friends have entered her courtyard and are singing the cloud-coloured lord's name. What can it mean that she sleeps on without stirring or speaking?
- **prabandham:487** (chapter 26, uncertain). In the pool in the girl's own back garden the red water lilies open their mouths and the ambal lilies close theirs. The girls point to ascetics going to their temple to sound the conch, then remind the sleeper that she had boasted of waking them first. They call on the girl with the ready tongue to get up and sing the lotus-eyed bearer of conch and discus.
- **prabandham:490** (chapter 27, uncertain). The girls wake Nandagopala by recalling the clothing, water and cooked rice he gives, then call Yasoda the lamp of the clan. They rouse the lord who rose through the sky to measure the world, and finish at Baladeva’s red-gold anklets with a call meant for him and his younger brother.
- **prabandham:493** (chapter 27, uncertain). The girls call the champion who goes ahead of the thirty-three gods and stills their trembling to wake, then make the same call to Nappinnai. They ask her for a fan, a mirror and the company of her husband, and urge her to bathe them this very moment.
- **prabandham:497** (chapter 27). The girls acclaim the feet that measured the world, the strength that overcame southern Lanka, the kick that destroyed the cart, the calf hurled as a throwing stick, the hill lifted as an umbrella and the spear that defeats enemies. They have come today for the drum and ask for his pity, promising to praise his prowess always.
- **prabandham:500** (chapter 27). The girls imagine the honours that will follow when they sing Govinda and receive the drum. They will put on fine clothes and ornaments for their arms, ears and feet, then sit contentedly together over milk-rice covered in enough ghee to run down their elbows.
- **prabandham:503** (chapter 27, uncertain). Andal names herself as Pattar Piran’s Kōtai of Puduvai and tells how the moon-faced girls went to worship Madhava, Kesava who churned the sea, and received the drum. Those who say her whole Tamil garland of thirty songs without missing any will receive Tirumal’s grace wherever they are and rejoice.

Between the two blind graders, 30 song re-tags gave κ 0.596 for voice, undefined for thinai and 0.930 for claim presence. School-tag Jaccard was 0.917.

The rebuilt Atlas contains 44 books and 23,417 marked units. Chrome loaded all 11 group shards in 0.53 s. Nilai’s first graph beat displayed 955 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for prabandham echo example.

**Brief changes.** The two chapters used the song briefs used for the three andadhis.

All 30 pasurams retain the eight verse lines printed in pmuni0005_02. Twenty-eight stanzas end in எம்பாவாய். The same witness prints எம்பாயாய் at 481 and என்பாவாய் at 482. The three spellings remain in their numbered stanzas. The final song names Kothai, Puduvai and the whole garland of thirty Tamil songs.

In 474 the girls name Narayanan as the one who will give them the parai. At 499 a great drum takes its place beside the conches, lamp, flag and canopy they ask for. At 502 the girls tell Govinda why they came so early. A drum given today cannot exhaust their request to belong to him and serve him through seven times seven births.

Both markers independently proposed பறை and placed the instrument under the arts. The shared entry also indexes its roles in a group observance and in devotion, with the argument in 502 anchored to lines 5–7.

The two readers agreed on all eighteen grades and both calibration links. All fourteen cross-group proposals were sound, including six with the Thirumurai. Three of four proposals within Prabandham were sound. In the one weak link, the girls in 501 rely on their lasting kinship with Govinda when asking pardon for their pet names. In Thiruvaimozhi 3,354–3,364 another girl invokes kinship to hold him to account for taking her doll. Both readers accepted what the comparison adds but found that the second use left the original claim of lasting kinship intact.

At 497 Andal’s girls praise the feet of the god who threw the calf. In Bhoothathalvar 2,200 the same feat earns blame. Both graders accepted the tension in the speakers’ judgments, including the possibility that the second poet rebukes Tirumal affectionately. The target belongs to the preceding wave.

For eight stanzas one reader labelled the chorus “other” and the second “poet”. Both chose “devotee” for thirteen, “other” for eight more, and “poet” for the signature. They agreed that none supplied a determinate thinai. Marker-to-grader voice κ was 0.873 with the first set of returns and 0.495 with the second.

Chrome opened the new Tamil work heading and followed ஆண்டாள் back to the first stanza. The Atlas search opened 502 directly. The two real Kural quotations in Thirumurai 11 stanza 300 supplied the echo-navigation check. Seventy-six browser checks passed and one had no Prabandham echo to exercise. All 44 book names remained visible at desktop size. The English and Tamil constellations had no overlaps between names or with plotted dots at either width. All 30 readings, 240 printed lines and 18 strictest grades matched the rebuilt site. The graph has 16,090 links and 2,660 sound cross-group bridges.

### wave17 · prabandham chapters 28–29

14 units marked (4 uncertain), 18 links proposed.
Grades (strictest): 18 sound, 0 weak, 0 forced, 0 wrong (100.0% sound).
Calibration: g1 1/2, g2 1/2. Agreement: kappa undefined on grade, undefined on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: sittril, valampuri. Text problems: 3 (see chapter source_issues).

2 markers and 4 independent graders across 2 packets. Elapsed through publication checks 18 min 37 s.

#### Ten readings

- **prabandham:504-513** (chapter 28, uncertain). The woman spreads fine sand, bathes before dawn and fasts for Kama so that he will shoot her into the target she names, the sea-coloured lord who split the bird’s beak. Her breasts have been pledged to him since youth, and the mere suggestion of a human match would be like a jackal sniffing the gods’ sacrificial portion. By member 9 she calls Kama to account for her offerings if he leaves her unable to live in the beloved’s service, like a plough ox driven away unfed.
- **prabandham:514-523** (chapter 28). The cowherd girls ask Govinda to look at the little houses they have spent all day bending over, sifting white sand with bangled hands. They say that even if he wrecked their work their hearts would still melt for him, then ask what he gains by hurting children. Once he smiles in the courtyard, their question is whether he means to wreck their thoughts along with their houses, and what the bystanders will say if he catches them in his arms.
- **prabandham:534-544** (chapter 28). The woman asks the koodal to come together if the bridegroom of Maliruncholai will let her tend his feet, if Vamana will take her hand, if the dancer on Kaliya will come. Even after the cowherd is said to dwell already in the hearts of those who love him, his coming to her stays an open condition. The result she can announce in the last member is what learning the songs will do for others.
- **prabandham:545-555** (chapter 28, uncertain). Loving Madhavan has cost the woman her bangles, and the lord who entered her heart still withholds the sight of himself. She appeals to the cuckoo singing beside its mate to call him to her, offering the friendship of the parrot she fed by hand. By member 9 the bird must call him or fetch her gold bangles back, and by member 10 she threatens to drive it out of the grove if it fails to call Narayanan today.
- **prabandham:567-576** (chapter 28, uncertain). The woman asks the white conch how sweet Madhavan’s coral lips taste and whether they smell of camphor or lotus. Born in the sea, the conch now sleeps in his hand and can bathe in the holy water of his mouth without going anywhere. Wonder gives way to a grievance when she pictures sixteen thousand wives watching it drink what they should all share.
- **prabandham:577-586** (chapter 29). The woman asks the clouds whether Tirumāl came with them from Vēṅkaṭam (577). As they climb and water his hill, she gives them her own words for him, asking after the bangles he took (581) and telling him that one day in his embrace would keep her alive (583). By 585 she wants to know how the world will speak of its refuge if he lets one woman die.
- **prabandham:597-606** (chapter 29). The woman asks the flowers where the lord who sent them armed against her has gone (597), and tells the cuckoos she can listen to them when he comes to join her (601). In 605 it is the sea she asks to carry her complaint to his serpent couch, since the god who churned and drained its depths has reached inside her too. She ends by telling her friend they may yet see him if Viṭṭucittar of Villipuduvai can bring his own god to them (606).
- **prabandham:607-616** (chapter 29). Before the ornamented women she sets what the lord loves in his hand, a conch, beside what she loves in hers, the shell bangle that slips away (607–608). Might the dwarf who took all the worlds still have to come begging for her bangle in this very street (610–611)? In 612 she counts what he has taken from her hand and then from her very self, and in 616 asks who can uphold his promise to love those who love him if it fails in his own case.
- **prabandham:627-636** (chapter 29, uncertain). The woman says that talk from her onlookers stings like sour juice in a wound and asks for something Kannan has touched. They can fan her with his yellow garment (627), give her moisture from his mouth to drink (630), cool her face with water from his flute (631) or rub her with dust from his footprint (632). In 634 she imagines what she could do herself if she saw him, wrenching away her breast and flinging it at his chest to ease her burning, before asking in 635 for one truthful word face to face.
- **prabandham:637-646** (chapter 29). A woman asks if anyone has seen the young bull who made her ache by parting from her (638). The witnesses say that in Vrindavan they saw him turn the cattle back to water them (637), walk beneath the wing that Vinatai’s son spreads to shade him (639), and sweat at play in his pearl-studded shirt (640). In 646 the repeated ‘we saw’ becomes a report that readers can hold in their hearts as medicine.

Between the two blind graders, 14 song re-tags gave κ 1.000 for voice, 0.859 for thinai and undefined for claim presence. School-tag Jaccard was 1.000.

The rebuilt Atlas contains 44 books and 23,431 marked units. Chrome loaded all 11 group shards in 0.49 s. Nilai’s first graph beat displayed 955 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for prabandham echo example.

**Brief changes.** The Nachiyar Thirumozhi chapters follow the same song marking and grading briefs as Thiruppavai.

The fourteen decades contain 143 pasurams. Decades 4, 5 and 6 have eleven each, and the other eleven have ten. The two chapters account for 984 printed lines across 103 eight-line and forty four-line stanzas. The saved comparison locates every block in the Project Madurai HTML. The text mirror inserts a blank after the numbers of 573 and 574 and leaves a space before the final period in 616.

The printed eighth line of 586 ends with a period followed by the local stanza number `10:`. The parser had treated that number as part of the verse. Re-parsing all 3,961 source records restored `10:` to `printed_ref` in 586. Every other verse and field matched the local source copy.

The preceding Git snapshot contained 1,092 populated Hart reference fields in the Prabandham core. Prabandham now uses the repository’s existing clean filter for modern references. An independent check of the staged Git blob found zero populated Hart fields and preserved every other field apart from the verified correction at 586. All 1,092 local reference values are still available for the private source checks. Earlier commits retain their original contents.

The exporter's passage check also now includes Hart’s Prabandham. Before this wave was dispatched, a separate literal comparison across all twelve current Atlas data files and 331 earlier grading packets found zero twelve-word English runs from those 1,092 translations. Five rights-regression tests passed. The packet writer already screened this source using shorter exclusive fingerprints and an aligned near-copy check.

In the wedding decade the woman tells her friend what she dreamed. In the following decade she asks the conch about a closeness it experiences awake. The new entry for சிற்றில் indexes the girls’ sand houses under play and courtship. வலம்புரி indexes the god’s right-whorled conch, which sounds against his enemies in 568 and draws the wives’ jealousy in 575.

Viṭṭucittar has two distinct roles. In 606 the woman hopes he might bring his own god to her. In 616 she says he heard the god promise to love those who love him. The last decade gives the answers to unnamed people who say they saw him in Vrindavan. The final signature turns what they saw into something the reciter can carry in the heart.

The split in 554 leaves open whether the woman calls him her husband. The stanza endings in 589 and the instruction to the women in 621 have difficult word divisions. At 635 the woman could be asking for an answer or for leave to go.

Both blind graders judged all eighteen proposals sound, including all four within Prabandham and all fourteen outside it. Five connect to the akam collections and three to the Thirumurai. Exact agreement was 18/18. Grade κ and sound κ are undefined because neither grader used a second grade on the proposals. Both matched one of two historical controls. Each graded Sirupanchamoolam 66 and 68 weak, observing that 66 tests an ascetic’s forbearance and then considers household life, while 68 moves from four discarded practices to restraint of the five senses. The archived proposal grade on that control is sound.

The sand house in Kalittokai 51 identifies the boy in a girl’s account to her friend. When he catches her wrist later, she gives her mother an explanation. In Andal’s 514–523 the girls ask Govinda himself what their neighbours will say if he catches them. Both graders also upheld the pairing of 597–606 with Tiruvasagam 350. Manikkavasagar asks the cuckoo to call the lord to him. Andal’s woman tells the cuckoos she will listen to their song when the god comes to her.

The graders agreed on the framing voice in all fourteen decades and on claim presence throughout. They chose different thinai for 627–636, one reading unreturned love (kaikkilai) and the other excessive love (perunthinai). Their agreement on thinai was κ 0.859, but each grader’s agreement with the markers was κ 0.286. Both left the cuckoo and conch decades without the specific landscapes assigned by the marker, and both heard mullai in the final witnesses’ account.

Chrome opened the wedding dream on desktop and at 375px. Searches for 556, 561 and 566 all opened the same complete decade. The Tamil work heading led to ஆண்டாள் and back to its opening stanza. Seventy-seven browser checks passed. Prabandham has no marked verbal echo, so the echo check followed both of the published Kural quotations in Thirumurai 11 stanza 300. All 44 book labels remained visible on desktop, with zero overlaps in either language on desktop and mobile. The independent public-file check found zero twelve-word English matches to Hart’s Prabandham across 333 packet files and all twelve rebuilt Atlas data files. The graph has 16,108 links and 2,674 sound cross-group bridges.

### wave18 · prabandham chapters 30–34

43 units marked (11 uncertain), 33 links proposed.
Grades (strictest): 33 sound, 0 weak, 0 forced, 0 wrong (100.0% sound).
Calibration: g1 2/4, g2 2/4. Agreement: kappa undefined on grade, undefined on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aaniraimeyththal, aappoochi, adaiyaalam, ambuli, ilachchinai, kaathukuththuthal, manjanam, mulaiyoottal, thaalaattu, thalarnadai, thirukkaappu, unthiparaththal. Text problems: 10 (see chapter source_issues).

5 markers and 6 independent graders across 3 packets. Elapsed through publication checks 17 min 24 s.

#### Ten readings

- **prabandham:13-22** (chapter 30). Oil and powder turn Kannan's courtyard to mud. Among the people hurrying to see the newborn, a woman cleaning his tongue sees seven worlds when he opens his mouth, and the women call him a rare divinity. After the herders celebrate his twelfth day, one woman tells another how he kicks through his cradle and wears her out whenever she picks him up.
- **prabandham:75-85** (chapter 30, uncertain). The adult holding Kannan asks him to climb down from her hip and clap on the cowherd chief's hip. As the calls go on, the hands she wants to see clap are the hands that drove the chariot for the five, drew the bow against the sea, tore Iraniyan's chest and churned the ocean. In the last member the desire with which the poet made these songs becomes the desire asked of those who repeat them.
- **prabandham:118-127** (chapter 31). The envoy who failed to win ten towns and then stood at the front of Arjuna’s chariot comes up to play at giving someone a fright. A cowherd voice remembers how Nanda’s wife tied him for stealing ghee, wonders whether Yasoda took her little lion in or bore him herself, and recognizes in the same playmate the rescuer who flew to the elephant’s cry.
- **prabandham:172-181** (chapter 31). A mother wants a staff that fits her son’s conch-bearing hand when he goes behind the cattle. Even the envoy who drove Arjuna’s chariot needs a stick to herd his calves. At Chitrakuta he once took an eye, she reminds her listener, so the crow had better hurry with the staff while it still has the other one.
- **prabandham:223-233** (chapter 32). The cowherd mother tells the boy she has seen through his crawling and sobbing. The mouth that asks for milk has sucked the life from a deceitful woman, and the child whom others call her son now draws the village girls after him. By 232 he has spent much of the night with one of them and she admits she can scarcely scold him, though she can still refuse him the breast.
- **prabandham:264-274** (chapter 32). When the king of the gods sends seven days of rain, herders, women and cattle cry to the discus-bearer for shelter. He lifts Govardhana into a royal parasol, with five fingers for its supports and his long arm for its shaft. Life goes on upon the hill itself, where a cow elephant stands over her calf to face a young lion and monkeys cradle their young to songs about Hanuman.
- **prabandham:318-327** (chapter 32). Hanuman asks Vaidehi to hear the signs he brings, from the breaking of Janaka's bow and a jasmine garland tied one evening to the order that sent Rama into exile with Lakshmana. He recalls Guhan's friendship on the Ganges, Bharata bowing at Chitrakuta, the crow and the pursuit of the golden deer before he names the king of Ayodhya as his source and produces his ring. Sita says the sign agrees and joyfully raises it to her head.
- **prabandham:371-380** (chapter 33). The poet asks his listeners to picture a household pressing a dying person to say where the valuables are hidden, when the mouth can no longer answer. Before that hour, they can make a temple of the breast, install Madhava and offer eagerness as its flower. As the scene moves on to the bier and the fire, even kinship changes meaning in member 9, where one can stand as kin to the red-eyed lord.
- **prabandham:412-422** (chapter 33). Rama leaves his brother wooden sandals as a pledge and returns to rule. At Arangam his gaze toward Lanka for Vibhishana prompts the poet to imagine him answering even the lotus lady herself if she accuses a devotee. By member 10 the lord of night, day and seven worlds is ‘the one who rules me’, asleep in the shrine where the poet says those who can speak these verses will stay at his feet.
- **prabandham:463-473** (chapter 34, uncertain). The singer of Vengadam offers himself and all he owns under the discus seal and asks what the lord now intends. As gold leaves its colour on a touchstone, so speaking the lord leaves a trace on his tongue, and when he has written the lord's exploits along the walls of his heart he asks where his guest could go. The sleeper leaves the cool sea for the sea of his mind, and the closing verse extends the cowherd's intimacy to those who can sing of him.

Between the two blind graders, 43 song re-tags gave κ 0.966 for voice, 1.000 for thinai and 1.000 for claim presence. School-tag Jaccard was 0.977.

The rebuilt Atlas contains 44 books and 23,474 marked units. Chrome loaded all 11 group shards in 0.52 s. Nilai’s first graph beat displayed 956 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for prabandham echo example.

**Brief changes.** Periyalvar Thirumozhi used the song marking and grading briefs that governed the preceding Prabandham works.

All 461 printed stanzas matched the local HTML and the text mirror. They occupy 2,380 physical verse lines. Of the 43 marking units, 24 have ten stanzas and 17 have eleven. In 23–43 the final stanza explicitly counts twenty plus one, and the edition numbers it 21. In 139–151 the signature calls the preceding chain twelve and the edition numbers the closing stanza 13. Both complete sequences are preserved.

The one underscore within the printed Tamil occurs in 324. The first line addresses a woman, with a gap inside the description of her waist. The next three lines still identify the scene with the golden deer, the bow and Lakshmana leaving. The printed HTML and its text mirror carry the same gap. A blank follows the stanza numbers in 118 and 328, and the printer left a space before the final period in 14.

The lullaby, the address to the moon and the invitation to walk belong to a run of songs about the child at successive ages. The clapping song asks Kannan to leave one hip for the cowherd chief’s hip. It leaves his first caregiver unnamed. In 80 the refrain has சப்பாணி and சப்பானி in the same stanza. At 95 the image of droplets has a difficult word division. The marker preserved that uncertainty even though the comparison with the Ganges is clear.

The fourth chapter of the wave holds a different kind of household scene. People press a dying relative to say where the valuables are. Decade 371–380 asks its hearers to make a temple in the breast while they can still speak. In the final chapter the southern king’s seal gives way to the lord’s authority, and the singer offers himself and his possessions under the discus seal. The new இலச்சினை entry records an impressed mark of authority, distinct from the existing முத்திரை entry for a gesture used in worship and yoga.

All 33 proposals received two sound grades, with 19/19 sound across groups and 14/14 within Prabandham. The three Thirumurai comparisons therefore matched the within-group rate. Exact agreement was 33/33. Grade and sound κ are undefined because each grader used a single grade for these proposals. Calibration was 2/4 each. Both judged the elephant comparison between Naga Kumara Kaviyam 57 and Tirumanthiram 2023 weak against its historical forced grade. Both also judged the trees in Purananuru 119 and Kural 216 weak against the historical sound grade. They recognized the relief afforded by Pari’s solitary tree and found insufficient evidence that the giver’s worth depends on how many other givers exist.

Both graders accepted the pairing of the nursing song and Kural 70. Bystanders ask what the Kural’s father did to deserve such a son. In Periyalvar they ask it of the mother, and she tells the child what his gift has meant to her as she offers to nurse him. Both readers also accepted the lifted Govardhana hill beside the king’s parasol in Purananuru 35. The older poet describes the ruler’s duty to his suffering subjects. In Periyalvar the cattle cry out alongside their keepers and receive shelter too.

The two graders differed on the speaker of one decade, the lullaby (44–53). Its signature calls the singer a cowherd woman. One grader chose “other”, while the second and the marker chose “mother”. The markers found a claim in all 43 decades, including the last stanza of 349–359, which identifies the hill’s lord with the nectar of the four Vedas. Both graders left that decade without a claim. Their agreement on claim presence is κ 1.000, and each has κ 0.000 against the markers.

The new Tamil work heading led to பெரியாழ்வார் and back to his opening decade. Searches for pasurams 23, 33 and 43 all opened the full feet-to-hair description of the child. Chrome passed 78 checks. Prabandham had no marked verbal echo to open, so the echo check used the two published Kural quotations at Thirumurai 11 stanza 300. All 43 readings, 461 stanza texts and 33 strictest grades matched the published files. The Atlas has 16,141 links and 2,693 sound cross-group bridges. Desktop and mobile label checks found no overlaps in either language.

### wave19 · prabandham chapters 35–45

108 units marked (41 uncertain), 105 links proposed.
Grades (strictest): 96 sound, 9 weak, 0 forced, 0 wrong (91.4% sound).
Calibration: g1 9/12, g2 9/12. Agreement: kappa 0.865 on grade, 0.865 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: kuzhamanithooram, saazhal. Text problems: 58 (see chapter source_issues).

11 markers and 12 independent graders across 6 packets. Elapsed through publication checks 18 min 36 s.

#### Ten readings

- **prabandham:948-957** (chapter 35, uncertain). The speaker remembers calling women his life and his nectar, then wasting whole days in pursuit of them. Worshipping at Kudandai, he discovers something his tongue can do for him, and even when his voice catches and his body streams with tears he will call Narayana day and night. In 7 he summons poets who praise people they hardly know to sing this name themselves, and in 10 he gives the devotees words for times of sorrow and ease alike.
- **prabandham:1068-1077** (chapter 36). At Tiruvallikkeni in Mylai the poet has seen the one who stood before Partha’s chariot. A woman ordered into servitude cries for his grace, and an elephant caught by a crocodile raises its trunk and cries out. After telling how the lord spoke for the Pandavas, the poet calls him his own help.
- **prabandham:1188-1197** (chapter 37, uncertain). The speaker tells Āli’s lord what has happened since he came into his servant’s mind. The one who reclined on the ocean has made his own red feet unforgettable, yet the worshipper who says twice that he will never let his guest leave ends by asking for a single word in answer to a thousand names.
- **prabandham:1308-1317** (chapter 38). The speaker begins with a broad request to the dark lord of Tiruveḷḷakkuḷam to lift his distress. The keeper of cattle is asked to undo the singer’s own hard deeds in member 7. By member 9 the singer can give the lord the very words he longs to hear, a word of pity acknowledging him as his servant.
- **prabandham:1428-1437** (chapter 39). The poet explains how he came through by praising the name of the serpent-bedded lord at southern Tirupper. He hears others praising there, and speaks the name every day himself, remembering the butter thief who sat within reach of a cowherd woman's short cord. By member 9 the lord of the ascetics' minds is in the poet's own mind.
- **prabandham:1538-1547** (chapter 40, uncertain). At first each adventure of Nampi, from raising the earth as a boar to eating a cowherd woman’s butter, ends with the words for naming him, நமோநா ராயணமே. In member 6 the singer says it himself and asks his own people to say it too. The cowherds’ cry of refuge under the hail gives that invitation urgency before he asks his listeners to speak so that ‘our deeds’ may pass away.
- **prabandham:1658-1667** (chapter 42). The mother asks the lord what her girl has stolen to deserve having her wrist bangles taken. From the moonlit courtyard the child points towards Kaṇṇapuram, and the mother follows the effects of that worship in her lost sleep, appetite and colour. By member 9 she is asking whether anyone who sees this worshipper can still reckon her a child.
- **prabandham:1778-1787** (chapter 43). She tells a companion that the anril’s cry cuts worse than the iron of an arrow, though she has already bowed to Pullāṇi. She commissions the birds of the salt lagoon to tell him what hearing his story has done to her, and waits for the heart that followed him. By the ninth member all that keeps vigil with her is the tide.
- **prabandham:1898-1907** (chapter 44). The singer asks his hearers if they have ever seen such a marvel. The one who swallowed seven seas, seven mountains and seven worlds, who strode across the earth and forbade Death's messengers to question his people, is the child the cowherd women have tied up today for eating butter. He stays there for all to see.
- **prabandham:2022-2031** (chapter 45, uncertain). The speaker risks a rebuke to ask the lord whether he means to send him back into human birth. Fear moves from a tree on a riverbank to an ant caught in a stick burning at both ends, but at the flowering fields of Ali the speaker finds words to ask for grace, and the worm that will eat only neem gives him a figure for his own fidelity. At Arangam he asks the lord himself to tell him how to survive, before the signature promises that deeds cannot fasten on those who learn the ten.

Between the two blind graders, 108 song re-tags gave κ 0.938 for voice, 0.952 for thinai and 0.795 for claim presence. School-tag Jaccard was 0.973.

The rebuilt Atlas contains 44 books and 23,582 marked units. Chrome loaded all 11 group shards in 0.55 s. Nilai’s first graph beat displayed 959 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The eleven Periya Thirumozhi chapters used the same song marking and grading briefs.

The two printed volumes contain 1,084 pasurams and 7,341 verse lines in these chapters. Of the 108 marking units, 107 have ten pasurams. The remaining unit, 1,908–1,921, has fourteen. Its signature calls the songs ஈரேழும் (twice seven), and the printed local numbering runs from 10.7.1 to 10.7.14.

The edition prints 1287 between 1486 and 1488, with the local sequence 6.4.9, 6.4.10 and 6.5.1. The existing canonical number 1487 is supported by both neighbours. In 1581 a malformed HTML break falls between the sixth and seventh verse lines. The core already preserves both lines. The number of 1748 shares a line with the work title. Once those layouts were accounted for, all 1,084 numbered blocks matched the HTML as well as its text mirror.

The source has 48 literal Latin f characters, one Latin a and 23 underscores among 69 pasurams. The location list preserves the exact stanza and verse line of each occurrence. The words remain as printed, including where the missing or stray character leaves the reading doubtful.

The five elements at 1,200 and 3,816 appear in the same Tamil sequence. At 1,200 a woman asks a bird to speak for her because the lord who is present in those elements withholds his tulasi. At 3,816 the discus-bearer receives praise from the immortals. At 1,316 and 3,756 two singers at different shrines give the lord the same line they want to hear from him, acknowledging “this one” as his servant. Each shared sequence occurs in exactly two of the 3,961 Prabandham records when spacing and punctuation are set aside. The echo references identify a verbal recurrence in an earlier registered work. The local witnesses establish its wording and the different speakers’ uses. The direction of historical borrowing is undetermined.

Before any packets were dispatched, the source check found an English overlap with Hart in one proposed claim on 1,094. The new claim follows the Tamil in naming both places where the singer finds the bird-rider, at Talasayanam and within whoever thinks of him. The correction record identifies the original and its replacement by digest. The original wording reached no grader.

In the clapping songs the whole fifth line of 1,894 also closes stanza 83 of Periyalvar Thirumozhi. A further shared signature line appears in 626, 1,127 and 1,767. It identifies a song as a garland of well-made words set to sweet music. The Atlas links the two named works at 626 and 1,127. The printed comparison also records 1,767 as a recurrence in Thirumangai’s own sequence. The source notes for this wave explicitly locate all 69 pasurams that have stray Latin characters or underscores.

The two graders agreed on 103 of 105 proposals. Within Prabandham, 55/61 were sound (90.2%). Across groups, 41/44 were sound (93.2%). All seven comparisons with the Thirumurai were sound, above this wave’s within-group rate. One pairs the two voices of 1,992–2,001 with Tiruvasagam 257. A companion observes a bound cowherd child or a solitary god. Her respondent grants the observation, then asks what it tells her about the god’s power.

Both graders accepted the word-for-word petition at 1,316 and 3,756. They divided on the charioteer’s staff in 1,148–1,157 and 172–181. One reader thought the father’s royal service illuminated the mother’s choice of a herding staff. The other pointed out that the mother has already explained what the staff is for when she tells the crow about the chariot. The recorded grade is weak. The two also divided on the proposed comparison of disillusion with family ties at 1,808–1,817 and Siddhar 14.

Each grader matched nine of twelve historical grades and all twelve sound versus unsound decisions. Both moved the same two forced controls to weak and one weak control to forced. They agreed that the fourteen-member exchange in 1,908–1,921 uses several voices, including the child’s. They also agreed on the framing mother in the clapping song while differing on whether it makes a claim.

All 85 Chrome checks passed. The five echo chips displayed the quoted Tamil and member number, and each opened the intended target. The new Tamil work heading linked to திருமங்கையாழ்வார். Searches at the start, middle and end of 1,888–1,897 opened the correct decade. All 108 readings, 1,084 pasurams and 105 strictest grades matched the published files. The graph has 16,246 links and 2,734 sound cross-group bridges. The full published directory is 80.2 MB, of which the twelve Atlas data files occupy 46.02 MB.

### wave20 · prabandham chapters 46–67

364 units marked (127 uncertain), 183 links proposed.
Grades (strictest): 169 sound, 14 weak, 0 forced, 0 wrong (92.3% sound).
Calibration: g1 17/20, g2 16/20. Agreement: kappa 0.710 on grade, 0.710 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aravanai, ettezhuthu, kadalkadaithal, piththu, seedam, ulagamundal, varam. Text problems: 59 (see chapter source_issues).

20 markers and 38 independent graders across 19 packets. Elapsed through publication checks 23 min 19 s.

#### Ten readings

- **prabandham:1** (chapter 46). The singer wishes the jewel-coloured lord many years, stretching the count from thousands into crores. His shoulders have already prevailed in wrestling, yet the singer asks that the lovely red feet should come to no harm.
- **prabandham:770** (chapter 48). The discus-bearer once became a bird to recite the four Vedas and once split a bird’s beak. He bears a bird on his banner and rides a bird, so the poet wants to know why he chose to lie in the sea on the bird’s sworn enemy.
- **prabandham:811** (chapter 50). At Vengadam the tall bamboo falls under a heavy fall of dew, dries and springs up to strike the sky where the god stands. The poet asks that standing figure whether he is also Māl lying at Kudandai among honeyed flowering groves and great flourishing pools.
- **prabandham:851** (chapter 52, uncertain). The poet asks for the hard-to-obtain devotion to the lord’s feet that can get someone out of the whirlpool of birth and distress. He pictures even people poor in understanding being brought up onto the bank, and asks the wondrous giver for that very means of crossing.
- **prabandham:891** (chapter 55). In the current-swept Arangam the wondrous one sleeps on a serpent. The poet lingers over chest, emerald form, shoulders, eyes and coral mouth, then asks whether the splendour of that crowned figure could ever leave his devotees.
- **prabandham:932** (chapter 58). The father at Arangam relieved the distress of the one who wears the white crescent. His throat swallowed the worlds, the great earth and all seven great mountains. Look, says the poet, that very throat has taken this servant into its care and saved him.
- **prabandham:2056** (chapter 61). One foot stands planted through water while the other exceeds even the demon's reckoning, rises through the heavens, and sweeps past sun, moon and stars. When the poet finally bows to those flower-like feet, the entire earth is already within their reach.
- **prabandham:2396** (chapter 63, uncertain). Many gods praise the one who strode across the earth. If the hearers too can send flowers to those feet, bow and praise, the state seen by Nirkandan will come to them in the manner Markandan witnessed.
- **prabandham:2437** (chapter 65). The poet tells his listeners that no one can stand against the father of the god of love. Even the one who drank the salt sea's poison stood alongside Vāṇan out of a sense of obligation and went down in defeat with him.
- **prabandham:2477** (chapter 67). Now I know you, the poet says to his lord, as the god of Isan and the Four-faced One. He calls Narayanan the one of good deeds and the cause of things, finding him in everything already learned and everything still to learn.

Between the two blind graders, 364 song re-tags gave κ 0.940 for voice, 1.000 for thinai and 0.928 for claim presence. School-tag Jaccard was 0.931.

The rebuilt Atlas contains 44 books and 23,946 marked units. Chrome loaded all 11 group shards in 0.56 s. Nilai’s first graph beat displayed 967 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The remaining Prabandham works use the song marking and grading briefs already piloted on Tiruvasagam.

The ten works contain 459 printed pasurams in 364 marking units. Nine works are marked by individual stanza. Kulasekhara Alvar’s Perumal Thirumozhi supplies the ten grouped units, covering 105 members. Every pasuram was located in the mirrored HTML. Across the 459 stanzas there are 3,017 printed verse lines.

In Thiruchanda Viruttam, the source prints 753 twice and sets the labels 780 and 781 between 799 and 802. The local stanza numbers give the intervening sequence as 2–4 and 48–51. In Thirumalai 913 occurs twice, with local stanza numbers 42 and 43. The four established canonical numbers 754, 800, 801 and 914 retain the readings at those positions.

Thirukurunthandakam 4 (pasuram 2035) had been counted as seven lines. The original HTML has an unfinished `<br` on line 99. The Tamil `வேட்கைமீ தூர வாங்கி` survives on the following line, between the speaker’s enumeration of his faculties and the final act of swallowing. The parser now recovers that line by matching the Tamil on both sides. A full reparse changed only the Tamil of 2035 among 3,961 records. The raw HTML and plain-text mirror retain their original layouts.

Thirumazhisai Alvar’s Nanmugan Thiruvandhadi crosses all four chapter boundaries by carrying a sound or word from the previous stanza. At 2,461–2,462 the stanza that sets a gate beside the threat of hell gives its last word to the next speaker’s thought about the heart. He goes on to name good Tamil as the seed sown there. At the outer join his closing first-person நான் meets the opening நான்முகனை, the four-faced one whose origin he is about to recount.

The last verse line of 921 at Arangam is also the whole last line of Tiruvasagam 368 at Perunturai, down to the address to “our lord” before the request to rise. At Arangam the singer sees the immortals arrive with their garlands. At Perunturai the singers bring their own flowers. The same complete refrain appears at 370–374 in the Saiva hymn. The two local poems establish a shared wake-up formula. The direction of historical borrowing is undetermined.

At 2,401 the whole third line and all but the last word of the fourth repeat Peyalvar’s wording at 2,319, from the fire and mountains through the eight directions and the two lights above them. These are the only two Prabandham stanzas to carry that full stretch of words. Peyalvar repeats “he himself” as he names what the god is. Thirumazhisai Alvar turns and addresses the god as “you”.

The source has six underscores across five stanzas (818, 822, 2,081, 2,409 and 2,421). All five are identified in the chapter notes. Before grading, the source screen found English overlaps in the readings of 773, 2,059 and 2,467 and the claim at 2,059. Each field was rewritten from the Tamil. The screening record preserves the before-and-after digests.

One grader repeated the JSON label `b` before an endpoint in packet 5. The archived raw return and the parsed return differ only by that repeated label. Both the endpoint order and every literary judgment were retained.

The two graders agreed on 177 of 183 proposed links. Inside Prabandham 97/103 were sound (94.2%). Across groups 72/80 were sound (90.0%). The 16/18 sound pairings with the Thirumurai (88.9%) fell below this wave’s within-group rate. All seven pairings with the Eight Anthologies’ akam poems were sound. Both graders accepted the link between Kulasekhara Alvar’s rain and sceptre at 688–697 and Kural 542. Both also accepted Devaki’s unfulfilled wish to nurse the child at 708–718 beside the intimate nursing scene in Periyalvar’s 128–138.

At the two awakening hymns (921 and Tiruvasagam 368), both graders heard the flowers, the feet and the closing petition. They also agreed that the speaker’s position changes. One graded the proposed `parallel_domain` sound. The other chose weak and preferred `same_image`, since both speakers already participate in the same rite. The strictest link remains weak. Both graders accepted the linked argument at 2,401 and 2,319. Both marked the proposed agreement between the two Pallandu choruses at 3 and Thiruvisaippa 290 weak. The Vaishnava singer singles out service undertaken for food, while the Saiva chorus distinguishes the obstinate from the true devotees.

Both graders matched 19 of the 20 control decisions on sound versus unsound. Exact four-grade calibration was 17/20 and 16/20. Both changed the historical sound comparison of Kainnilai 51 with Natrinai 167 to weak. They independently graded the weak Yasodhara Kaviyam 196–Kural 259 control wrong. Both graders heard Devaki as the mother and Dasaratha as a speaking father. They divided between mother and poet in the lullaby at 719–729, where Kausalya is named in the third person and the signature credits Kulasekhara with the song. The marking retains its uncertainty.

All 95 Chrome checks passed. The search for 2,035 opened all eight printed lines, including the recovered seventh. Each of the ten newly represented works showed its own Tamil title and correct poet. The four new verbal echoes opened their intended verses. The Atlas contains 23,946 units and 16,429 links, including 2,806 sound cross-group bridges. Its twelve data files occupy 46.73 MB. The check of 1,092 private Prabandham witnesses found zero matching English twelve-word passages in the twelve public shards or 361 archived packets.

### wave21 · prabandham chapters 68–90

382 units marked (133 uncertain), 168 links proposed.
Grades (strictest): 144 sound, 23 weak, 0 forced, 1 wrong (85.7% sound).
Calibration: g1 14/20, g2 15/20. Agreement: kappa 0.668 on grade, 0.667 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: kali, kudakkoothu, soodikkoduththal, thuzhaay. Text problems: 80 (see chapter source_issues).

18 markers and 40 independent graders across 20 packets. Elapsed through publication checks 25 min 29 s.

#### Ten readings

- **prabandham:2478** (chapter 68). The servant asks the lord of the immortals to stand and hear a petition. Having named the falsehood in our knowing, our bad conduct and our unclean bodies, the servant appeals to the one who has himself taken birth in every kind of womb to give life.
- **prabandham:2520** (chapter 70). Red lotuses will serve for his eyes, his hands and even his feet, and a dark mountain comes to mind for his colour. But try thinking past the sky and those who dwell above it, the speaker says, and who anywhere can encompass the beauty of that hue in thought?
- **prabandham:2563** (chapter 72). The lord once relieved Aran of feeding from the foul vessel made of the lotus-born one's head. He carries discus and conch as weapons, yet over a matter of butter he let a cowherd woman beat him with stout cords. What words can the singer find for a lament about such a master?
- **prabandham:2605** (chapter 75). To keep the poet from ending in scorching hell over there, the cloud-dark lord's foot allows itself to be squeezed into his heart right here today. It is the foot he once raised until earth and the waters encircling it disappeared from view.
- **prabandham:2647** (chapter 77). A rain-heavy cloud loses the wind that drove it from behind, moves on and comes to rest among strong waves. The poet sees in that arrival the discus-bearer who once cut off the fierce demon-woman's nose and large ears.
- **prabandham:2729** (chapter 81). With jewel-bright bees following, the young flower breeze enters and dries the sandal paste on young breasts. Its touch gives way to a hand resting on a lightning-slender waist.
- **prabandham:2771** (chapter 83). She calls him our great gem at Arangam, Pinnai's bridegroom at Vallavāḻ and the birthless one at Pēr. From his radiance as a gem resting in the ancient sea she comes to Māl in her own mind and names the lord of Iṭaventai.
- **prabandham:3915** (chapter 86). Good lovers keep Ramanuja in their hearts at all times as a treasure worth laying by. The poet puts him in his own deceitful heart and blesses him three times a day, then wonders what such praise from a man peerless in accumulated wrongdoing can mean for Ramanuja’s great name.
- **prabandham:3958** (chapter 88). Madhavan gives heaven to people whose understanding has ripened and who pine day after day. Ramanuja, who cut the baseness from this burdened poet’s mind, gives that same place to those who reach him by giving them his own compassion as refuge.
- **prabandham:4000** (chapter 90). Amudanar calls on his heart to flourish with devotion and join him in praising the lady of the great lotus who abides on the breast of the lord of southern Arangam, where fish leap in the fields. His wish is for the flowers that are Ramanuja's feet to stay upon their heads.

Between the two blind graders, 382 song re-tags gave κ 0.918 for voice, 0.850 for thinai and 0.942 for claim presence. School-tag Jaccard was 0.943.

The rebuilt Atlas contains 44 books and 24,328 marked units. Chrome loaded all 11 group shards in 0.48 s. Nilai’s first graph beat displayed 973 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The final Prabandham works used the existing song marking and grading briefs.

The final seven works cover 382 source records and 421 traditional numbers. Thiruviruttam has 100 stanzas, Thiruvasiriyam seven, Periya Thiruvandhadi 87, Thiruvezhukutrirukkai one, the smaller madal one, the larger madal 78 and Ramanuja Nootrandadi 108. All 1,747 Tamil verse lines matched the mirrored HTML. The source comparison distinguished commas before stanza numbers in 53 records and a second full stop before the local number in 19.

The smaller madal is a continuous poem of 155 lines under the single printed heading 2712. It has 77 numbered couplets and a closing line. Its local numbers go from 1 through 76, with 44 printed twice. The corpus retains both couplets and opens every traditional number from 2,673 to 2,712 at this poem. The opening labels 2673 and 2674 of the larger madal were already aligned to 2,713 and 2,714. Their closing numbers are 1 and 2. In Thiruviruttam the edition repeats 2576. Local stanzas 98 and 99 distinguish 2,575 and 2,576.

The first twenty stanzas of Ramanuja Nootrandadi come from the complete copy in pmuni0007. Five have external numbers, 2791–2795, and the closing local numbers run from 1 to 20. Stanza 21 continues in pmuni0008_02 at 3,913. The source record preserves which volume supplied each stanza.

Older ingest notes contained excerpts of modern witnesses. In five reports the alignments are now documented with primary Tamil, edition numbers, match scores or earlier public-domain evidence. The 13 ingest reports have zero remaining matches against the restricted-source fingerprint index. The five edited reports were outside the published site.

Across the full corpus the 1,341 marking units comprise 275 decades and 1,066 individual source records. The five works that supply decades account for 43, 14, 10, 108 and 100 respectively in Periyalvar Thirumozhi, Nachiyar Thirumozhi, Perumal Thirumozhi, Periya Thirumozhi and Thiruvaimozhi. The twenty-five printed work headings carry thirteen author attributions. Beside the twelve Alvars, Thiruvarangathu Amudhanar is credited with the Ramanuja Nootrandadi.

At the join between the two Nootrandadi witnesses, stanza 20 ends `மாநிதியே` and stanza 21 opens `நிதியைப் பொழியும் முகில்என்று`. This source note traces the word for treasure across the change of volume. The two consecutive stanzas entered the same wave. At the poem’s outer join the closing `பூமன்னவே` leads back to `பூமன்னுமாது` in the first stanza. Periya Thiruvandhadi closes by urging the heart to try (`முயல்`). The opening addresses the heart already exerting itself (`முயற்றி`).

Three markers independently proposed the same term for the tulasi that Tirumal wears. Their readings at 2,481, 2,497 and 2,504 identify its scent reaching the separated woman, her companion asking the mothers to bring it, and a change in how the north wind feels when she wears it. The registry entry `thuzhaay` covers those uses. In 3,908 Andal’s own act of first wearing the offered garland has its own entry, `soodikkoduththal`.

Nineteen stanzas contain the twenty-three underscores and one Latin f in these works. All nineteen are located in the chapter notes. This wave records attributions to previous singers without inferring a quotation where the words do not recur. A comparison of complete printed lines of at least 26 Tamil characters found no exact occurrence in earlier marked material, with spaces and punctuation ignored.

All three links from the smaller madal were sound for both graders. At Kural 1137 a woman’s restraint in the face of sea-sized love is praised. At the close of the madal the daughter openly resolves to ride despite the townspeople’s scorn. The other two accepted comparisons point to the palmyra horse in Kalittokai 141 and the lover’s public resolve in Thiruvaimozhi 3,255–3,265.

The strictest grade for 2,622 and 862 is wrong. Both graders saw a relation between the heart’s invitation to spend even a moment speaking of the god and the saying about those who revile him. One accepted the development. The other identified a specific error in its note. Stanza 862 reports what people say about revilers also being able to reach the god. The proposed note attributed the admission to the revilers themselves. The proposed wording and both independent judgments remain in the audit.

In this wave 81 of 92 internal Prabandham comparisons were sound (88.0%), as were 63 of 76 across groups (82.9%). Seven of the eight comparisons with the Thirumurai graph group were sound (87.5%), just under this wave’s within-group rate. Eighteen of 21 links to the Eight Anthologies’ akam poems were sound, along with the sole link to the Kilkanakku akam group. The graders agreed on 157 of 168 exact grades. On controls they matched 14/20 and 15/20 historical grades, and 18/20 and 19/20 sound decisions. Four historically forced controls came back weak from the first grader. The second graded three weak and one wrong.

Across all eight Prabandham waves, 720 of the 781 proposals were sound (92.2%). The within-group rate was 303/328 (92.4%), compared with 417/453 across groups (92.1%). Proposals to the Thirumurai books marked so far, including Tirumanthiram as Thirumurai 10, reached 111/118 (94.1%), above the Prabandham baseline. The repository’s Thirumurai graph group alone was 79/85 (92.9%). Extending the comparison to include Thiruppugazh yielded 127/139 (91.4%), below that same baseline. The run archive has the per-target-book counts.

The first browser check opened the correct 155-line madal at the requested deep link. At a 375-pixel viewport its longest unbroken Tamil word made the document 399 pixels wide. Four book-heading counts also extended past the grid’s right edge. The verse panel now wraps a word when necessary, and a heading can put its count on a second line. The first failing check is preserved alongside the final browser results.

After that change all 107 Chrome checks passed. The page, verse detail and book grid fit the 375-pixel viewport. Searches for the beginning, interior and end of the smaller madal opened its 155 Tamil lines. The next printed number opened the larger madal. The last published work and the 4,000th pasuram opened at their own verse. All 25 work sections linked to the right poet. Independently, the shipped resolver passed 5,624 checks against the complete dataset and 4,000 against the earlier partial dataset. All 382 new readings, 1,747 lines and 168 grades matched the published shards. The graph now has 24,328 marked units, 16,597 links and 2,869 sound cross-group bridges. The twelve Atlas data files occupy 47.40 MB.

The sealed chapter files contain 133 uncertain readings. The interim count of 132 was taken before the last markers signed their checks.

### wave22 · arutpa chapters 1–6

67 units marked (34 uncertain), 58 links proposed.
Grades (strictest): 53 sound, 4 weak, 0 forced, 1 wrong (91.4% sound).
Calibration: g1 4/6, g2 4/6. Agreement: kappa 0.735 on grade, 0.731 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aimpootham, ponnudambu, saagaakkalvi, saagaavaram, sachchithaanandham, thiraimaraippu, viththu. Text problems: 33 (see chapter source_issues).

6 markers and 8 independent graders across 4 packets. Elapsed through publication checks 19 min 55 s.

#### Ten readings

- **arutpa:4615:1-24** (chapter 1). Four utterances of the name lead to a light that stands above the crowns of Veda and Agama and rules a space beyond speech and mind. The singer credits it with giving him strength, awareness and a luminous body, carrying him across the sea of births and showing him the six sixes. After trying out one, two, and one-and-two as names for it, he says this same light let him understand without reciting and became his support.
- **arutpa:4615:169-192** (chapter 1, uncertain). Wherever a living being wants something, the singer finds the light already there. He names it in the letters ci, va, u and a and in the lotus of the heart, then calls body and enjoyment its gifts to its servants and the bliss of Siva’s fourth state its gift to those who love it. He ends with what he says it gave him personally, a form made of Om and a gift that answered his own thought exactly.
- **arutpa:4615:361-384** (chapter 2). After measuring fire, wave-bearing water and earth, the light gives earth its firmness and its capacity to lie in place. Smell already has many varieties there. The poet counts five natures with many uses, then distinguishes powers of earth's nature from powers of its activity.
- **arutpa:4615:529-552** (chapter 2, uncertain). The poet traces a series of middles outward, then locates the source of the inner middle in an indivisible full centre beyond telling. After joining ends to beginnings at several levels, the light places wind in sky, fire in wind, water in fire and earth in water. The terms change once more when the poet places fire above water.
- **arutpa:4615:697-720** (chapter 3, uncertain). The poet counts kinds of knowing from one through five and six, then turns to the male in the female and the female in the male. He pairs feminine nature with mind and masculine nature with understanding, yet says that the distinct forms each carry male and female natures. He closes by including seven kinds of life among all that the Light has ordered.
- **arutpa:4615:881-904** (chapter 4). What shines within the poet makes a true path visible for the world. He locates it at the summits and centres of successively numbered levels, from the sixfold level through the twice-eight, then finds it present at every level, lighting up flesh and life and dancing in the common space.
- **arutpa:4615:1063-1086** (chapter 4, uncertain). The guru makes the poet eat, teaches him the degrees of deathless learning and, in his account, confers Siva’s powers on him. When he turns to the good mother who bore him, nourishment comes whenever he is hungry and clarity whenever he falters. He closes by counting her nectars in groups of five, seven, eight and nine.
- **arutpa:4615:1225-1254** (chapter 5). Consciousness lights up kinds of life and body, then the poem pairs different forms of knowing, remembering, seeing and doing. At the change to bliss, the list of distinctions breaks off. Bliss passes beyond all states and still fills every state, from the joy of the liberated and the siddhas to every joy that any living creature feels.
- **arutpa:4615:1409-1426** (chapter 6, uncertain). The poet follows the sweetness of cane through juice, jaggery syrup, sugar and candy, then savours honey, milk and melted ghee. The scent of an unwilting flower delights beings in every world, the harp sounds its notes, and the last two addresses are to a woman and to the pleasure of union with her.
- **arutpa:4615:1577-1596** (chapter 6, uncertain). The poet says the light entrusted the five acts to him so that all living beings could reach the path of light, and gave him what even the gods, the liberated and the Siddhas had never received. He praises the light for disclosing the powers and granting him the state of truth, then quotes its charge to go and remove the hindrances that afflict beings, rejoice and flourish in the pure Sanmarga. After his fourth refrain of praise, only the name of the great light of grace is heard, four times.

Between the two blind graders, 67 song re-tags gave κ undefined for voice, undefined for thinai and 1.000 for claim presence. School-tag Jaccard was 0.824.

The rebuilt Atlas contains 45 books and 24,395 marked units. Chrome loaded all 12 group shards in 0.54 s. Nilai’s first graph beat displayed 982 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for arutpa echo example, arutpa akam frame example.

**Brief changes.** The Arutperunjothi Agaval used the previously piloted song field set.

The standalone Tamil printing in PM0031 supplies all 1,596 verse lines, in 67 spans ending at couplet boundaries. Its 160 printed line counters agree with the transcription. Twenty lines contain unassigned Unicode characters. The same lines have legible Tamil in the second printing, PM0146_01. The archive records both physical locations so a reader can check each case. In that second printing the counter for line 400 follows an editorial note. Line 520 is labelled 530 and line 600 is labelled 6000. The Atlas follows the standalone printing’s numbering.

Two readings turn on a single vowel or consonant. At line 967 the standalone printing reads கொல்ல நெறியே, while the second prints கொல்லா நெறியே, a way of refraining from killing. At 1122 one printing has பிறவிலா and the other பிறிவிலா, bringing birth and separation into different possible readings of the term. The notes identify which witness supports each sense.

The title pages of the six numbered books name இராமலிங்க அடிகள் (வள்ளலார்). Their graph records now carry that attribution, so a reader can follow the poet from the Agaval in the Atlas.

All 58 links cross graph groups. This was the first wave in the modern group, so it has no within-group comparison yet. Both graders accepted all ten links to Siddhar songs, including the question of whether life can return to the body in Agaval 217–240 and Siddhar 1011. The Agaval speaker reports being invited to investigate the possibility. The Siddhar verse compares the return with milk or fallen fruit going back to its source. Four of four links to Prabandham and 13 of 14 to Tiruvasagam were sound. Both control sets had 4/6 exact matches and 5/6 matches on sound versus other grades.

The three comparisons with Kural 666 follow the relation between an intention and its fulfilment. Both graders accepted the comparisons at 145–168 and 1279–1302. Both graded the one at 1337–1360 wrong. They agreed that the gold promises its continuing presence. At 1355, however, it instructs the poet to carry out what he conceives. The link note assigns that action to the gold. The chapter reading identifies the speaker and listener correctly. The proposed note and both judgments are preserved.

The Agaval names an art of deathlessness at 51, learning at 955, 1065 and 1567, and a boon at 1568. The registry distinguishes learning from the grant itself. The markers recorded 213 claims in 66 spans and identified the poet as the principal voice in all 67. The blind voice and thinai comparisons each had a single value, so neither κ is defined. The two graders agreed on claim presence in every span. For each grader, agreement with the markers on claim presence was κ 0.385. No formal verbal echoes were marked.

The new modern group appears in the Atlas and Nilai. The 75 applicable browser checks passed. The Agaval contains no akam frame or formal echo to click. The comparison book supplied both controls. English, Tamil and short-prefix references opened the beginning, the middle and the end of the poem, and all 1,596 line numbers resolved to their source span. The graph now has 45 books in 12 groups, 24,395 marked units, 16,655 links and 2,922 sound cross-group bridges. Its 13 Atlas data files occupy 47.70 MB.

### wave23 · arutpa chapters 7–45

513 units marked (113 uncertain), 208 links proposed.
Grades (strictest): 189 sound, 18 weak, 0 forced, 1 wrong (90.9% sound).
Calibration: g1 19/24, g2 16/24. Agreement: kappa 0.803 on grade, 0.835 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aruludal, iraikadan, muchchukavadivam, pillaippaangu, sanmaarkkasangam, sevili, suthantharam, thanikkadavul, thiruvulam, thookkam, vatti, vinnappam. Text problems: 33 (see chapter source_issues).

23 markers and 52 independent graders across 26 packets. Elapsed through publication checks 32 min 7 s.

#### Ten readings

- **arutpa:3267** (chapter 7). The singer gives his word that every undertaking can come to fulfilment and tells his hearer to praise the one in the hall who can do all things.
- **arutpa:3324** (chapter 13). People call the hooded snake cruel, yet the dark-throated dancer once took pity on it. Still wasting away under the weight of his deeds, the poet takes the delay in his own case as a verdict on himself and cries that he has become crueler than the snake.
- **arutpa:3381** (chapter 17, uncertain). When he went to see the dance in the hall, a queen named Siddhi took his hand. Buddhi, the woman already joined to him, might welcome the sight or leave him in anger. He asks whether the women will come to love each other or quarrel every day, and whether there will be offspring for both.
- **arutpa:3438** (chapter 21). Delicious food made the poet’s mind recoil both when he saw it and when he ate it. When people dear to him invited him to stay and eat at their celebrations, he answered them affectionately, found words to slip away and hid nearby, still afraid.
- **arutpa:3495** (chapter 24). He calls the father all the principles of existence and other than them, the light and the expanse in which lights appear, then follows him beyond the widest expanse to the little hall where grace reigns. To this just father he declares that he will never again be born, will never die and will never leave him, and still asks why his child should wither.
- **arutpa:3551** (chapter 27, uncertain). The nurse sets rough lads in disguise, desire and its companions, on the child to frighten him over and over. He says she thinks his light of understanding wanes and has never recognized its undiminished worth. He tells his parent he has had enough of being left in her hands.
- **arutpa:3608** (chapter 31). The light of grace endured all his errors, singled him out to receive good qualities, and filled him by mingling with him so that the Sanmarga, the true path, might shine. He twice pledges never to part from the giver even for an instant, then declares that he has gained deathlessness and come to great joy.
- **arutpa:3665** (chapter 36). From the seed of a body, be it as minute as an atom or as large as a mountain, he follows life into the life within it and awareness into the light by which it is aware. The light becomes Chidambaram, its halls and the Siva who dances there. As guru, the dancer speaks directly to the singer and bids him perform every siddhi.
- **arutpa:3722** (chapter 41). The dancer gives unspent bliss as the life within life, and the little dog fears being without his grace. He asks for the body that now goes to sleep to gain, in this very life, a body of ease that will never go to sleep.
- **arutpa:3779** (chapter 45). The poet likens his arrogant thought to a rutting elephant doing harm and asks the giver to clear the bewilderment he traces to the faults of his own mind. Swearing by the lord’s feet that his life cannot hold out if help does not come, he closes with a request for kindness.

Between the two blind graders, 513 song re-tags gave κ 0.888 for voice, 1.000 for thinai and 0.937 for claim presence. School-tag Jaccard was 0.821.

The rebuilt Atlas contains 45 books and 24,908 marked units. Chrome loaded all 12 group shards in 0.57 s. Nilai’s first graph beat displayed 1,001 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for arutpa echo example.

**Brief changes.** These chapters used the song briefs piloted on Tiruvasagam.

All 513 numbered stanzas were independently located in the Tamil HTML of PM0130. The Tamil characters in each of the 3,853 verse lines agree with the core. The printing labels 3330 as a second 3320 between 3329 and 3331. It divides 3763 as “3 763”. Two verse lines contain unassigned characters in the HTML itself, at 3600 line 2 and 3662 line 2. The run archive locates each stanza in the raw file.

Three markers independently identified விண்ணப்பம், the petition the poet asks the god to hear though the god knows his case already. Two markers described the child’s right to speak to a parent. The registry takes its name பிள்ளைப் பாங்கு from 3509 and uses it for the earlier appeals to a father’s obligations. In 3724 and 3727 the speaker asks for his present body to take on the nature of grace. At 3764 he calls the body he asks for இயற்கை உடம்பு. These petitions share a concept while each reading keeps its own wording. At 3756 the poet explicitly numbers three blissful forms and names only the first.

The markers proposed no formal verbal echoes. An independent search compared 2,551 distinct complete Tamil lines of at least 26 Tamil characters with the 24,395 previously accepted units. None of those lines recurred in a target line after removing spacing and punctuation.

Both graders accepted 35 of 38 comparisons with the earlier Agaval (92.1%), and 154 of 170 links across graph groups (90.6%). They accepted 15 of 19 Vallalar–Siddhar links (78.9%). In Vallalar 3380 the fruit has formed after a sight of the dance, but the speaker wonders whether he will ever hold or swallow it. Siddhar 821 follows the fruit all the way to a harvest shared with others. Both graders accepted this comparison. Both graded 3649 → Siddhar 304 weak. The proposal treats divine forbearance as something Vallalar is asking for, while he addresses someone who has already borne with him and claimed him.

The one wrong link runs from 3319 to Agaval 97–120. Both graders accepted that caste and religious affiliation trouble the first speaker and fall away in the description of the light. Both rejected the proposal’s claim that the speaker is asking for admission to the dancing hall. He asks whether he can know the dancer’s intention, then asks where he can enter in a world of strangers. The graders assigned wrong and weak. Their explanations and the original proposal are preserved.

The graders agreed exactly on 202 of the 208 proposals. On the 24 historical controls, g1 matched 19 exact grades and 22 sound/other positions. G2 matched 16 exact grades and 20 sound/other positions. Three and four controls respectively were graded weak where the historical grade was forced.

The markers recorded 379 claims in 267 stanzas, including 25 reformist claims, and marked polemic in 23. They assigned 498 poet voices, 14 devotee voices and one bridal voice. Both blind graders recognized the bride in 3755 and independently assigned perunthinai at 3763, where the marker recorded the poet without a landscape. Their agreement with the markers on voice was κ 0.390 and 0.251. On named schools their Jaccard scores against the markers were 0.423 and 0.407.

An initial, undispatched packet candidate included an old calibration note for Neelakesi 74 → Siddhar 295 and its target reading. An eight-word English sequence in each also occurred in the modern witness to a different Tiruvasagam stanza. The public Atlas had the same sequence in a third field at Civaka Cintamani 3041. The new grading packets used a different historical control and passed the source check before all 52 sessions began.

A review of the preceding Atlas found 15 distinct fields requiring a source comparison. Three preserve Tamil that can be read directly in the cited primary verse, at Tirumanthiram 81 line 3, Kural 270 line 1 and Purananuru 166 line 14. The public edition keeps all three. Five older readings were written afresh from the Tamil, at Siddhar 31 and 295, Thiruppugazh 259 and 1028, and Civaka Cintamani 3041. Two optional Tirumanthiram nuances and five old link explanations were withheld from publication and future packets. The record identifies the exact fields and word matches. A wording match alone does not establish how a marker came to use it.

Across 411 archived and current packet files, five old field occurrences had the full affected field and the cited endpoints. They were in four older packets. These five passages now carry an archival redaction label. Six surviving independent past returns saw the original input and assigned the affected links weak. Two returns echoed the same short Tamil sequence and four private answer-key rows retain the relevant historical fields. Grader returns, keys, original input digests and scores remain available for reconstructing those decisions. None of the five passages was dispatched in Wave 23.

The rebuilt public shards passed a further check on 540,571 strings of annotation and metadata, with 158,481 original Tamil verse lines counted separately. Besides the three cited Tamil quotations, the scan recognized the previously examined common English expression at Tiruvasagam 219. There were zero unresolved matches. The exporter now runs that check before writing its shards.

Chrome opened both 3320 and the correctly positioned 3330, both stanzas containing damaged letters, and 3763 from the spaced printed number. The bridal frame at 3755 was present. The earlier Thirumurai 11 comparison supplied two formal echoes to click. The 76 applicable checks passed. The rebuilt Atlas contains 16,863 links and 3,076 sound cross-group bridges, and its 13 data files occupy 48.73 MB.

The same 12 field digests and 13 distinct wording fingerprints were checked against 22 source and published site files, including Nilai, the methods report and the landing page. None appeared there. The run archive records their locations and file hashes.

### wave24 · arutpa chapters 46–85

483 units marked (111 uncertain), 190 links proposed.
Grades (strictest): 178 sound, 12 weak, 0 forced, 0 wrong (93.7% sound).
Calibration: g1 15/20, g2 15/20. Agreement: kappa 0.789 on grade, 0.789 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: kaaranakaariyam, kaatchikkalippu, kalvan, kanneru, paangi, pillaivilaiyaattu, seththaaraiyezhupputhal, thirukkaatchi, valarthal, varunam. Text problems: 22 (see chapter source_issues).

22 markers and 50 independent graders across 25 packets. Elapsed through publication checks 27 min 3 s.

#### Ten readings

- **arutpa:3780** (chapter 46). The dancer has helped the poet up every step, brought him to the city and shown him the flag-hung temple at its centre. At the tower gate he had the sacred door opened for the poet to see, then had it shut again. The poet asks him to open it once more, saying that even half a moment is too long.
- **arutpa:3834** (chapter 51). The singer seeks the joy of drinking what he calls the deathless nectar of grace. He calls to Nataraja surrounded by serpent lords, then to the One and the supreme beyond the supreme, before the intimate ‘our Siva, open the door’.
- **arutpa:3887** (chapter 55). Three addresses on truth give way to three on the eternal, the last calling the dancer the path that grants eternal life. The singer then finds in the same one the blissful form, source and inmost attainment of siddhi, before recognizing what he has personally received in the clarity of his mind and the gift of fresh nectar.
- **arutpa:3941** (chapter 60, uncertain). The poet celebrates the imperishable light of grace as three lights, two and one, before and after. Concealed in a benighted heart, the lord comes into view and gives the poet birth so that the pure Siva Sanmarga may shine. The poet can say of this lord both that he is all and that he exceeds all.
- **arutpa:3994** (chapter 65). In a station hard even for the gold-adorned one and Ayan to speak of, the lord shines as bliss with grace. Five carry out the five acts in his court while he alone reigns. Now that he has stepped into the hut called love, who could turn him away?
- **arutpa:4048** (chapter 70). The shrine worshipped by the whole world gives the speaker truth and insight and bids him create all things and guard precious life with grace. He sees it mingling with the pure Sanmarga fellowship where quarrelling has ceased and standing as the earth’s brow-mark.
- **arutpa:4101** (chapter 74). Even the lord does not know his own greatness, the singer says, though he can taste this lord within his life. Mal, the four-faced god, the Agamas and the Vedas cannot fathom him either, yet they adorn him with a few words. Their practice gives the singer a way to address the king who took him without weighing his maturity.
- **arutpa:4155** (chapter 77). Siva drew all the poet's desire to his own form of grace and seated him by his side. Then he placed all his own desire in the poet's heart and stayed there with him. The poet calls him mother, father and life, and offers him a wreath whose flowers are words.
- **arutpa:4208** (chapter 80). The girl asks for a place to be made ready for the one already mingled with her life, in case he comes. The companion watches her forget her own body, unable to stay seated or lying down, rising again and again to wander alone and deaf to a call to eat. The other women marvel, but the answer the friend seeks must come from him.
- **arutpa:4262** (chapter 85, uncertain). The shining lord of the hall of knowledge surpasses what the opening calls ‘four’ and is himself the golden hall. The poet grants that there is nothing he can accomplish for this father. That admission gives him his last reason for asking to be taught, since it is by the father that he lives.

Between the two blind graders, 483 song re-tags gave κ 0.990 for voice, 1.000 for thinai and 0.917 for claim presence. School-tag Jaccard was 0.884.

The rebuilt Atlas contains 45 books and 25,391 marked units. Chrome loaded all 12 group shards in 0.65 s. Nilai’s first graph beat displayed 1,010 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for arutpa echo example.

**Brief changes.** These chapters used the song briefs piloted on Tiruvasagam.

The printed Tamil for all 483 stanzas was checked in the local Project Madurai HTML. The first 92 stanzas (3780–3871) comprise 616 verse lines in PM0130. The following 391 stanzas (3872–4262) comprise 2,788 lines in PM0135_02. Stanza 4067 opens with two lines of printed dots. The archive records their positions in the HTML and the number of dots in each. Only the last two lines supply words to read. The check includes those two gaps among the 3,404 source lines.

A search of 2,681 distinct complete Tamil lines at least 26 letters long found no whole-line recurrence in the 24,908 earlier marked units. It disregarded spaces and punctuation.

Four markers independently proposed terms for raising people who have died. Nine stanzas now share one concept, named from 3821. The readings distinguish what the poet says is drawing near (3821), what the god does (3909, 3911), what the shrine does (4050, 4053), and what the poet asks to be allowed to do here (4082). The earlier concept for the boon of deathlessness remains available for the different claim that a living person can escape death.

Two recurring endings provide grounds to keep sight and the delight that follows it distinct. At 3939, 3948 and 3951 the singer closes by saying he continues to rejoice in what he saw, echoing the title காட்சிக் களிப்பு. The next hymn, இறை திருக்காட்சி, closes its stanzas with his attestation that he has seen. At 4010 he sees a thief who hid in the very thoughts of those searching for him. The distinct word order of the later hymn at 4243–4252 pairs two names around “grows”, reverses them, then joins them to form a further address to Siva.

The later love poems distinguish speakers even when the daughter’s words take up much of a stanza. At 4190 the mother reports what her daughter says. At 4200 the companion reports the woman’s words and turns to the dancer for his answer. At 4210 the woman herself calls her own mind a companion who has turned against her. In 4224–4225 she fears what the gaze of onlookers might bring upon the husband she hopes will come.

The markers recorded 474 claims in 336 stanzas, including 47 reported claims and one refutation. They identified 429 poet voices, 31 bridal voices, ten mothers, ten friends, two devotees and one divine voice. Eighteen stanzas contain a polemic. The Tamil of the closing leaves of the wave names four varnas in 4174 and plays on rank and colour. At 4173–4174 calling a system a child’s game is part of the poet’s criticism.

Both graders accepted 55 of 59 links to earlier Arutpa (93.2%) and 123 of 131 across groups (93.9%). The Siddhar comparison was 11/13 (84.6%). At 4056 and Siddhar 124, the iron and magnet do different work. The Siddhar asks when he will be drawn to the divine feet. Vallalar says the great magnet has already drawn his iron heart and removed what bound him. Both graders also accepted 4174 → Siddhar 1003. Sivavakkiyar asks where caste difference can be seen in flesh, skin or bone. In Vallalar the guru makes the poet look at the claim to rank, and the closing address turns the term for rank toward the condition to which the dancer raises people.

The ten sound links to Prabandham stand alongside one weak comparison, 4216 → 3409–3419. In the Prabandham a mother quotes her daughter finding Kannan even in food and water. Vallalar’s bride answers an invitation to eat by saying what she already drinks at the beloved’s feet. The proposed explanation makes this answer the cause of the friend’s withdrawal. Both graders pointed to the bride’s repeated question about which of her utterances, if any, caused it.

The two graders matched on 186 of 190 proposals and each matched 15/20 exact historical grades and 20/20 sound/other judgments. Each called four forced controls weak and a fifth wrong. Their agreement with the markers on voice was κ 0.940 and 0.930. At 4207 both graders read perunthinai in the friend’s speech. The marker left the landscape open. School-tag Jaccard against the markers was 0.307 and 0.309, compared with 0.884 between the graders. In 107 stanzas the marker used only the general category and both graders identified a Saiva claim.

The graph now contains 25,391 marked units, 17,053 links and 3,199 sound cross-group bridges. Its 13 Atlas data files occupy 49.72 MB.

Of the 78 Chrome checks, 77 applied to the published examples and passed. The mother, friend and bride each opened their own voice pivot. The search for 4067 displayed both printed gaps in place. Thirumurai 11 again provided the formal echoes for the browser check.

### wave25 · arutpa chapters 86–125

483 units marked (109 uncertain), 163 links proposed.
Grades (strictest): 149 sound, 14 weak, 0 forced, 0 wrong (91.4% sound).
Calibration: g1 16/20, g2 15/20. Agreement: kappa 0.870 on grade, 0.870 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: abayam, aththuvitham, orumai, punniyam. Text problems: 25 (see chapter source_issues).

16 markers and 50 independent graders across 25 packets. Elapsed through publication checks 27 min 53 s.

#### Ten readings

- **arutpa:4263** (chapter 86). The poet calls the king who dances a fragrant golden flower and the red honey that dwells in it. He finds him again in the three fruits and in what their taste yields, until he can say to that inward light, ‘You gave me the nectar of grace.’
- **arutpa:4317** (chapter 90). The master in the hall clears away the faults that encumber a person and gives wealth in their place. The poet specifies what that wealth consists of when he calls it the wealth of grace.
- **arutpa:4370** (chapter 93, uncertain). The singer invites a great light difficult to see even beyond the heights associated with the ādhāras. The last invitation finds the same guest in the sweetness one tastes in sugarcane.
- **arutpa:4424** (chapter 97, uncertain). The poet searches his thoughts and can find no thought of his own apart from the lord’s. He invites the one to whom he also owes his வண்ணம், the colouring or character he has been given.
- **arutpa:4477** (chapter 100, uncertain). She calls the light of grace that wanted love and put an end to suffering. It is time for the answering song, she says to the one who takes alms and who has already accepted her song.
- **arutpa:4531** (chapter 106). His lord gladly gives him its own golden body. The singer tries to say what belongs to whom when the medicine is self-knowledge, has given him his very self and can be called his own.
- **arutpa:4584** (chapter 109). The light wholly of Siva crowns the singer with a jewelled crown of light. He sings of its mercy in letting him rule as its very self, then gives the last three lines entirely back to the call ‘சிவசிவ’.
- **arutpa:4639** (chapter 115). The poet says grace has made a person of consequence of him so that all who suffer may become happy, leave the harmful path and receive Sanmarga. He calls that grace his kinsman and companion, then marvels that the giver lives beside him and he beside the giver.
- **arutpa:4692** (chapter 120). The poet rejects his first low estimate of himself. He is like a worm bred in excrement, lower even than the worm bred in earth. Yet the father he calls his treasure of mercy has given him leadership in a company that heaven praises and delights to dwell in his heart.
- **arutpa:4746** (chapter 125). The poet says he has put away every evil so that, from today onward, only deeds of well-being and joy may shine. All the true siddhis desire him, mingle with him and dance, while the lord of the compassionate dance comes to dwell in his heart. He vouches for this as true.

Between the two blind graders, 483 song re-tags gave κ 0.909 for voice, 0.666 for thinai and 0.917 for claim presence. School-tag Jaccard was 0.835.

The rebuilt Atlas contains 45 books and 25,874 marked units. Chrome loaded all 12 group shards in 0.55 s. Nilai’s first graph beat displayed 1,018 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The song marking and grading briefs used in the earlier Vallalar waves also apply to this section.

All 483 stanzas and 2,120 line positions agree with the two Tamil HTML printings. PM0135_02 supplies 352 stanzas, 4263–4614. PM0146_01 supplies 131, 4616–4746. The long Agaval at 4615 has already been published in 67 spans. In the earlier volume, 287 printed stanzas put a short piece of the refrain in a cell to the right of the final line. Thirteen songs print their opening refrain again in an unnumbered final row. All thirteen sets of Tamil words match the openings. In 4481 the word note numbered 312 belongs to the following row and is excluded from the verse. The stored Tamil preserves the musical repetitions and their position.

A search of 1,467 distinct complete Tamil lines at least 26 Tamil characters long found no match in an earlier published line among 25,391 units. The search compared letters irrespective of spacing and punctuation.

The nine marked echoes are shorter than this whole-line screen. Eight stanzas (4617–4624) close by addressing the great light of grace as “my king,” அருட்பெருஞ் சோதிஎன் அரசே. Its 22 Tamil characters appear together in just one earlier published unit, as the entire eighth line of 3757. At 4371.1 the three-word opening ஆதியும் அந்தமும் இல்லா also opens Tiruvasagam 155 and Tirumanthiram 2453. Vallalar and the Tiruvasagam continue by naming a great light, which gives the proposed echo its closer context. The opening alone cannot establish a single source.

The first source check stopped at 4706. Vallalar calls the deity கருணாநிதி, “treasure of compassion,” in the first line. A modern commentator bears the same name. The check now accepts a homonymous deity label only when the complete Tamil label occurs in that verse. The reading, link notes and other fields still undergo the attribution checks. The candidate stopped before packet assembly. All 25 dispatched packets passed, and 19 packet-source and witness-rights regression tests passed.

Four new concepts have primary-line support. In 4298 the singer tells others that as soon as they grieve, the one in the hall will say “do not fear.” At 4313 he identifies this protector by the feet already laid upon their heads. At 4443 he sets twoness within oneness. In the bridal hymn the favoured woman wonders what merit could account for what she has received (4487 and 4495). Three markers independently named nonduality. Vallalar calls his reciprocal becoming with the dancer அத்துவிதம் at 4515.2, and the later hymn names the light as nondual bliss.

The markers assigned 402 stanzas to the poet, 52 to the woman addressing the beloved and 29 to someone addressing fellow devotees. They marked 409 claims in 314 stanzas, including 30 reported claims and one refutation. Fourteen stanzas contain a polemic. In 4421 the narrator expressly attributes a judgement on the religions to his teacher. The singer takes responsibility for the attacks on inherited rank and stages of life in 4503 and on the distinctions people carry in thought in 4508.

Both graders accepted 53 of 56 links within Arutpa (94.6%) and 96 of 107 across groups (89.7%). Twelve of fifteen Vallalar–Siddhar links were sound. At 4607 the speaker attributes the objection to the world and answers by calling on people to see the dead recovered. Sivavakkiyar 1011 denies that a life returns to the body, comparing such a return to milk going back into the udder. The graders accepted the tension on the stated reading of recovery as bodily restoration. All 29 proposals to the Thirumurai graph group were sound.

In 4488 the sacred horn speaks the beloved’s arrival into the woman’s ears. In Natrinai 287 a girl listening at night wonders whether a birdcall might be the bell of a chariot. Both graders accepted that difference and graded the link weak. The proposed account added a mother to whom the woman supposedly relays the message. The two printed lines of 4488 give no such listener.

Of the 163 proposals, the graders agreed on the exact grade for 160. Their calibration scores were 16/20 and 15/20 on four grades, and 19/20 each on sound versus other. Both passed one historical weak control as sound. The marker–grader school Jaccards were 0.275 and 0.296, compared with 0.835 between graders. The markers left thinai open in all 483 stanzas. Both graders identified marutham at 4499, where the beloved who left has returned to the door and the woman orders it shut to keep him there. One also proposed perunthinai at 4461. With a landscape assigned to only two distinct stanzas across both returns, the between-grader κ of 0.666 depends on very few instances.

The rebuilt graph has 25,874 units, 17,216 links and 3,295 sound cross-group bridges. Its 13 Atlas data files occupy 50.47 MB. All 90 Chrome checks passed. Each of the nine echo chips opened the cited verse. The first and last Agaval spans retained all their printed lines between the surrounding songs. Both the deity and poet-voice pivots from 4706 led back to its opening address.

### wave26 · arutpa chapters 126–165

538 units marked (151 uncertain), 173 links proposed.
Grades (strictest): 163 sound, 10 weak, 0 forced, 0 wrong (94.2% sound).
Calibration: g1 13/20, g2 13/20. Agreement: kappa 0.944 on grade, 0.944 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: arutpaattu, ezhnilaimaadam, mangalakkolam, panthaadal, poruththam, pothunalam, sakunanikunam, sangoodhal, santham, thookkiyeduththal. Text problems: 34 (see chapter source_issues).

18 markers and 54 independent graders across 27 packets. Elapsed through publication checks 24 min 15 s.

#### Ten readings

- **arutpa:4747** (chapter 126). The servant swears by the one whose two feet he has grasped that he will neither suffer nor fear again, listen to others’ words nor let himself be tricked into letting go. With the dancer’s light in his heart he ventures the last refusal, to die, and credits grace with his having become himself.
- **arutpa:4807** (chapter 131). The poet calls his father the treasure he can draw on when his strength gives out. He says it was this father who brought him into the world, gave him unfailing tantra and mantra, lifted its burning distress and appointed him to perform the five acts.
- **arutpa:4866** (chapter 135). Calling to Sivam in the Little Hall, the singer follows the light into the very flesh of those who practise austerity. He addresses it as true awareness and as the life of his own life, then calls upon the one who will make him into himself as king, mother and father. With that one he takes refuge.
- **arutpa:4926** (chapter 140, uncertain). On the last of the seven levels, the singer gathers all the jewels named into one view and calls what appears there crystal. After so many separate colours, படிகம் fills the answering line by itself.
- **arutpa:4986** (chapter 145). His eyes twitch to see the treasury of compassion, and just thinking that he will see makes his skin prickle. He hurries to sing and dance in praise of the feet that enact the play of grace, and thinking of their dancing hall melts his heart.
- **arutpa:5045** (chapter 148). The singer calls the giver nectar for ending his fear, taking him into service, bearing every fault and settling within. He then calls the same indwelling one his teacher, who has fulfilled his desires and given him the learning of never dying.
- **arutpa:5105** (chapter 152). The singer hails the ruler of the country at sound's end. His next breath gives that ruler two names, Nataraja and lord of the assembly.
- **arutpa:5165** (chapter 155, uncertain). What the singer first calls the supreme dance he identifies as Siva's dance at Chidambaram. The holy dance is the supreme guru's dance, and the sky itself figures in its last naming as நவநடமே.
- **arutpa:5224** (chapter 159, uncertain). The singer calls the king of the hall an enemy to the realm of the senses and its renunciation. He then claims this same king as the austerity and the Siva of his own people, and calls him the Brahmins' lord.
- **arutpa:5284** (chapter 165). All four messages for the conch are now in the poet’s own first person. He has left falsehood behind, become a person of merit, touched what is real and stood there, and seen the expanse above.

Between the two blind graders, 538 song re-tags gave κ 0.798 for voice, undefined for thinai and 0.907 for claim presence. School-tag Jaccard was 0.722.

The rebuilt Atlas contains 45 books and 26,412 marked units. Chrome loaded all 12 group shards in 0.58 s. Nilai’s first graph beat displayed 1,025 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The Vallalar markers and graders used the song briefs established in the Tiruvasagam pilot.

The 538 stanzas (4747–5284) contain 2,212 printed lines. PM0146_01 supplies 317 stanzas and 1,624 lines. PM0146_02 supplies 221 and 588. All lines match the Tamil text in those two printed volumes. In 146 stanzas of the first volume, the printer put a short refrain in a separate cell on the last line. Three songs repeat their opening exactly at the end (4913, 4946 and 5063).

The fourth refrain changes. At 4951 both lines repeat the call to play ball. The two lines printed after numbered stanza 4961 bring back that invitation in the first line. The second asks the listener to see the great light of grace and play. The following four lines are separately numbered as 4962, under a change of metre. The source check initially missed the adjacent cells and final refrains in 150 stanzas. Reading the complete table rows reconciled all 150. The differing opening and closing lines are preserved.

A search of 1,628 distinct whole Tamil lines at least 26 Tamil characters long found no match in the 25,874 previously published units. It compared letters regardless of spacing and punctuation.

Of 151 uncertain readings, 106 occur in the 221 short songs from PM0146_02. The marker left 15 of the 18 readings in chapter 153 uncertain. In couplets such as 5130–5131, repeated and varied syllables are audible even where their word divisions remain doubtful. The ten divine speeches belong to chapter 134, where a father tells his son to prepare for a wedding to the lady of grace. The other voices were 512 poet and 16 devotee. The markers identified 336 claims in 248 stanzas, including 14 reported claims, and marked 21 polemics.

The selection includes ball play as a sung exchange, wedding dress, grace as a hand that lifts someone from where he lies, and a conch commanded to announce particular news. At 4962 the singer turns directly to the ball. At 5098 a two-line wordplay on அருட்பாட்டு and மருட்பாட்டு makes the song of the hall the singer’s criterion for a song of grace. At 5200 the singer applies paired terms for possessing and lacking attributes to the same refuge.

Two separate markers read the same two-line question about the accord between the singer and his addressee, once as the opening of a song at 4963 and once as its closing refrain at 5063. Both readings noticed the repeated question. During vocabulary review both received the term பொருத்தம், verified against all the Tamil words in both lines. At 4909 and 4913 the named Hall of Knowledge belongs in the place field. The common concept is Sanmarga, expressly named in both stanzas.

At 4848 the poet tells the personified power of concealment that the night has dawned, then limits his dismissal to his own case. Siddhar 82 still asks when that power will show the way to grace. Both graders judged the qualification sound. They also accepted 4853 → Siddhar 1495. The Siddhar who cannot still himself wonders whether Death would flee before someone who could. Vallalar’s speaker orders Death to flee and invokes his guru as witness.

Two weaker comparisons show what a stanza can support on its own. At 4918 the singer sees a seven-storeyed mansion above the hall. The Jain epic Naga Kumara Kaviyam 11 places seven divisions around a sacred seat. Both graders marked the link weak. The successive views upstairs come in the later stanzas of Vallalar’s song. At 5278 the conch is told to announce both deathlessness and capacity as gifts. Kural 269 names the strength acquired through austerity. Both graders found the claim that Vallalar names the giver of that same ascetic strength went beyond the conch song’s words.

The graders agreed on 172 of 173 proposal grades. They accepted 82 of 85 links within Arutpa (96.5%) and 81 of 88 across groups (92.0%), including 12 of 13 to the Siddhar songs and all seven to Prabandham. Each grader matched 13/20 exact historical calibration grades. On sound versus other the scores were 18/20 and 17/20. Both independently called one historical sound control wrong, Paripadal Thirattu 12 → Purananuru 38. The fragment praises the giver and the receiver. The royal praise locates people thinking of the king’s country even in enemy territory. Both graders found that the control had placed them in the gods’ grove and inferred a historical transfer neither poem establishes. The audit retains both regrades alongside the historical grade.

The voice of a quotation affected the experiment. The marker attributed all ten stanzas of chapter 134 to the divine father whose marriage instructions they quote. In eight, both graders assigned the voice to the poet reporting what his father said. Against the markers, voice κ was 0.484 and 0.395, compared with 0.798 between the graders. On thinai, both graders and every marker left all 538 stanzas open. The unanimous answers leave κ undefined.

The rebuilt graph contains 26,412 units, 17,389 links and 3,376 sound cross-group bridges. The 13 Atlas data files occupy 51.28 MB. All 79 Chrome checks passed. The live search displayed the differing refrains at 4951 and 4961, followed by the new metre at 4962. Arutpa’s earlier formal echoes remained available as live navigation controls.

### wave27 · arutpa chapters 166–204

534 units marked (122 uncertain), 254 links proposed.
Grades (strictest): 241 sound, 13 weak, 0 forced, 0 wrong (94.9% sound).
Calibration: g1 20/28, g2 20/28. Agreement: kappa 0.688 on grade, 0.688 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aanandhaatheetham, akappunarchi, chinnampidiththal, kanganam, karanasaththi, kodi, murasaraithal, narumanam, oththurimai, pinamputhaiththal, punithakulam. Text problems: 26 (see chapter source_issues).

25 markers and 54 independent graders across 27 packets. Elapsed through publication checks 30 min 33 s.

#### Ten readings

- **arutpa:5285** (chapter 166). The singer calls on a bearer to signal that the lord of the hall has come and is working wonders. The last two calls announce what has come of his arrival, a good fruit bestowed and a state of siddhi attained.
- **arutpa:5344** (chapter 170). All Siva's lovers have a place there. Here, if Siva still withholds compassion from him, the speaker asks where he could go, with whom he could grieve, and what he could do. The questions run straight into his cry to Siva with the moon in his red locks.
- **arutpa:5403** (chapter 173). The poet follows the god from the sky to the light at its centre and to the one dancing there. The same god is honey and clear nectar sweet within the followers of Sanmarga, until the poet speaks his wonder directly to him, ‘You have become me and dwell within me.’
- **arutpa:5463** (chapter 177). His harsh mind went the way the senses drew it, but the goddess recovered him before he followed. She set him down in the land of the compassionate Sanmarga. He now calls to her in the jewelled hall where the powers of knowledge shine forth.
- **arutpa:5522** (chapter 182). He took my body, possessions and life, the singer says, and gave me his own body, possessions and life. After so exact an exchange, the cry that brings him joyfully near is simply ‘Father of the little hall of grace.’
- **arutpa:5581** (chapter 187, uncertain). He remembers the lord counting all his wrong as good and giving even him the clear nectar of grace. Calling this giver the light of grace shining in the hall, who dispels affliction and dwells within those whose form he describes, he urges the world to draw near together while the good hour lasts.
- **arutpa:5640** (chapter 192). The woman tries to count the powers that appear, those that bring things into appearance, and those that gather and send powers out to their several tasks. Her husband has authority over them all. How, she asks her friend, could anyone describe him dancing as bliss itself in the jewelled hall?
- **arutpa:5700** (chapter 196, uncertain). The friend asks whether speaking of Brahman and speaking of Siva mark any difference at so high a stage. The bride directs her to enter the state of Samarasa Sanmarga. She describes a single reality shining as the expanse of grace, becoming all and exceeding all, and appeals to Veda and Agama for the relation between the two names.
- **arutpa:5759** (chapter 200, uncertain). Her friend has picked up the jibe about lineage and learning and about the dancer the bride has garlanded. The bride asks what would become of the five great divine figures, of living things, and even of the friend's own flashing and tossing about if her husband ceased to dance.
- **arutpa:5818** (chapter 204, uncertain). The woman tells her slender-waisted listener that the lord of her life comes today to sit where she is. Within two and a half nāḻikai he will mingle in her body and stay inseparably in her heart. Once that time has passed, she says, the listener herself will know the truth of the promise.

Between the two blind graders, 534 song re-tags gave κ 0.982 for voice, 1.000 for thinai and 0.920 for claim presence. School-tag Jaccard was 0.918.

The rebuilt Atlas contains 45 books and 26,946 marked units. Chrome loaded all 12 group shards in 0.60 s. Nilai’s first graph beat displayed 1,032 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The markers and graders used the song briefs established in the Tiruvasagam pilot.

All 534 stanzas from 5285 through 5818 agree with the 3,638 metrical lines of the local PM0146_02 Tamil HTML printing. This completes the numbered sixth Thirumurai of Vallalar’s collection. The 1,596-line Agaval at 4615 was already counted as 67 sense spans.

In 3,028 distinct complete Tamil lines of at least 26 Tamil characters, nine recurred in the 26,412 earlier published units. Three examples are the first three lines of 5397, repeated from stanza 4675. The two fourth lines differ. Earlier the singer drank nectar and saw the true state. Here he asks who can reckon the sovereign’s art.

A fresh comparison corrected the wording of the previously published Arutpa 4371 → Tiruvasagam 155 echo. Wave 25 recorded three words. The complete first line has four in each stanza. Vallalar prints அரும்பெரும் before ஜோதி, while the Tiruvempavai prints அரும்பெருஞ் before சோதி on the next line. The checker now recognizes this word-final nasal assimilation at a printed word boundary. The primary text and the historical grading packet preserve their printed forms. The full line meets the song brief’s echo criterion. The shorter wording alone had fallen below it.

The 25 chapter markers were joined by a primary-source reader who compared the 23 opening stanzas of *Anubhava Malai* (5714–5736) with the full earlier sequence *Thalaivi Varunthal* (4211–4233). Eighteen pairs have at least four recurrent words or an entire line. Sixteen have a literal match once spacing is set aside. Two preserve the same words through sandhi. At 5721.3 the earlier printing joins போகம் and எலாம் as போகமெலாம். At 5725.1–2 and 4222.1–2 the bride’s கண்டது joins உண்டு and அலால் respectively. The latter juxtaposes a denial that she drank with her later declaration of what she drank in the Little Hall. The texts exchange the order of two arrivals, 5732 corresponding to 4230 and 5733 to 4229.

Five further stanzas develop the corresponding situation with different wording. At 5719 and 4216 the companion invites the bride to eat. At 5723 and 4220 the bride recognizes the smell of camphor on her body. At 5726 and 4223 she makes the dancer’s beauty a test for depiction. The last two pairs, 5735 with 4232 and 5736 with 4233, ask what the woman can bear while waiting for him. Their verbal evidence falls below the formal echo criterion. The archived pair-by-pair receipt gives the textual grounds for all 23 comparisons. The 26 wave-wide echo fields include a second, independently attested earlier stanza at 5716. These fields describe a relation between texts and carry no implied blind grade.

The eleven concept entries include the proclamation by drum, a common claim with every living being, burial in Vallalar’s dispute over funerary rites, and the fine gold bracelet the bride receives. The visual or ceremonial object called சின்னம் remains unidentified. A primary check distinguished the bride’s inward union in 5811 from the embrace she describes through taste. Its secondary placement records her marriage to the divine husband.

One of the chapter markers also checked every final echo against both printed primary passages. Eight cover complete numbered lines, and eighteen quote at least four words. The source review gives physical line locations for all 26 and records fuller context for nine short quotations. At 5728 the comparison extends to a whole line with one glide in the earlier text.

Within the modern group 106 of 109 links were sound (97.2%). Across groups 135 of 145 were sound (93.1%). Seventeen of eighteen Vallalar–Siddhar links were sound. At 5563 the singer rebukes his audience for seeing a hungry face and withholding food. Siddhar 348 tells the speaker’s own heart to look at the hungry. Both graders recognized the movement from attention to the meal. On 5456 and Siddhar 3 the graders divided. Both recognized the change from a hoped-for state of sleep to a present experience. One accepted the pairing, and the other questioned its classification as a parallel across domains since both passages concern spiritual experience. The strictest grade is weak.

The graders each matched 20 of 28 historical control grades and 26 of 28 on sound versus other. Both called the previously sound Purananuru 191 and Naladiyar 11 comparison weak. One poem explains why a particular man has yet to grey through the conduct of those around him. The other uses the prospect of grey hair to urge early renunciation. The control keeps its earlier grade alongside these fresh judgments.

On the 534 blind re-tags, the graders agreed with each other on the sole named thinai, kaikkilai at 5336. The marker had left that stanza open and assigned kurinji to 5680, where both graders refrained from naming a landscape. The marker–grader thinai κ is −0.001 for both comparisons. Marker–grader agreement on schools was also lower than agreement between the two graders, with Jaccard 0.416 and 0.417 against 0.918. The markers recorded 593 claims in 419 stanzas and 57 polemics.

The rebuilt Atlas shows 26,946 units, 17,643 links and 3,511 sound bridges across groups. Its 13 data files occupy 52.43 MB. All 98 Chrome checks passed, including the 26 new echo destinations and the corrected Tiruvempavai destination from stanza 4371. After this release all 2,618 graph units of the sixth Thirumurai are marked, including the Agaval’s 67 spans. Each grader and marker used GPT-6.2 Astra in a separate session. A second model family was unavailable.

### wave28 · arutpa chapters 205–236

235 units marked (87 uncertain), 219 links proposed.
Grades (strictest): 201 sound, 18 weak, 0 forced, 0 wrong (91.8% sound).
Calibration: g1 16/24, g2 18/24. Agreement: kappa 0.902 on grade, 0.902 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: aarezhuthu, anubavam, jeevasaatchi, kommi, kurisollal, pirasaadham, sothidam, thamizhmarai, vanjappugazhchi. Text problems: 104 (see chapter source_issues).

22 markers and 92 independent graders across 46 packets. Elapsed through publication checks 31 min 32 s.

#### Ten readings

- **arutpa:pathigam:1.1** (chapter 205, uncertain). The poet asks when Kandavel's feet, kin to every living being, will flourish in his own heart (1). He asks for companions whose words agree with their thoughts (8), sees that his body is like writing on water while admitting he still clings to it (17), and declares that Yama will hardly dare approach him now that he has shared in grace (27). In 31 poverty runs off like a dog with the fruit of his vow to seek help only at those feet, and he lacks the strength to wield the stick he calls steadfastness.
- **arutpa:pathigam:1.27** (chapter 208). Having taken a rope for a snake, the poet asks what he can possibly bring to the king of Taṇikai to gain access to him. Each fresh description of his heart leads back to that question, even when he can call Guha his mother, father, master and support. In the last member a man who says he knows only falsehood still addresses the giver as the one who keeps him alive.
- **arutpa:pathigam:2.1** (chapter 212, uncertain). The best of the good and the worst of the bad are each alone in their degree. The singer asks Siva to count this as kinship, then asks what people would say of a mother who let her child drown. He recalls that Siva knew his ignorance when he helped him before and asks to be lifted out of trouble again.
- **arutpa:pathigam:2.27** (chapter 215). The poet asks the skull-garlanded dancer of Otriyur whether someone engrossed in women can taste grace when even the gods and the Vedas cannot fathom him. His own mind disobeys him in 5, yet in 6 he asks Siva to make even such a wrongdoer a servant to his servants. He vows in 8 to live with those devotees, bow to these feet and go round this shrine, then lays protection at Siva’s door as his duty and calls being saved his own.
- **arutpa:pathigam:2.53** (chapter 218). One worldly thought multiplies into a crore and the petitioner's heart goes blundering after its pleasures and pains like a blind monkey. It will hear nothing he says, declares things its own doing and its own property, and drags him through other people's houses taking present pleasure for liberation. In the last member he has told the monkey all his troubles without softening it, so he asks his living companion at Otri to put his faults out of mind and give him grace.
- **arutpa:pathigam:2.79** (chapter 221). The woman tells a companion she garlanded Oṟṟi's lord and has yet to know his embrace. As the garlanding is retold he puts the flowers on her, yet he neither visits her house (16) nor answers when she goes to him as her bridegroom (21). In 29 they have exchanged garlands and she has sought him out herself, but he still holds apart, leaving her to fear rejection by her own kin and to ask again, ‘To whom can I tell my want?’
- **arutpa:pathigam:3.2** (chapter 225). After the elephant-faced one takes his place within, a long petition calls on Siva at shrine after shrine, from Tillai’s little hall past the place where he gave a child golden cymbals to Kayilai and the temple in the petitioner’s own mind. At ‘உள்ள படியே யுரைக்கின்றேன்’ the singer who can praise all those shrines admits to neglecting worship, barking at beggars and stopping other people from giving. He recalls Siva nursing bereaved piglets and treating faults as merits, and asks to be forgiven, spared another plunge into birth and joined to the servants.
- **arutpa:pathigam:4.1** (chapter 229). Tracing the colours of Siva from his locks to his golden feet, the singer wants his mind of two colours to become one. By member 5 the mind itself is a hooded snake, illusion plays the snake-charmer, and he is the child frightened by the performance. He will accept even another birth if he can remember the paired feet (6), and by the last address he credits the dancer himself with setting this wanderer on the higher way.
- **arutpa:pathigam:4.27** (chapter 232, uncertain). The singer asks the white moon for a way to know the self and share its station above sound, where day and night cease. The moon is asked whether the lord will come in secret, then what people mean by breath, three becoming one, and five held in a silent letter. The question of how he fills an atom and the worlds gives way to the singer’s own experience of the dancer above making someone dance here below.
- **arutpa:pathigam:5.12** (chapter 236, uncertain). The poet asks Manikkavasagar to let him experience the Tamil Veda that flowered from his mouth and traces the saint’s passage from a form of love through grace to bliss. When he sings the saint’s words himself, cane juice, honey, milk and fruit seem to mingle with his flesh and life, and he asks what further practice he needs if even one word unites him with his lord. By the end he can account for his own attraction to true knowledge by the birds and hunting beasts that he says felt it too on hearing those words.

Between the two blind graders, 235 song re-tags gave κ 0.986 for voice, 0.946 for thinai and 0.907 for claim presence. School-tag Jaccard was 0.945.

The rebuilt Atlas contains 45 books and 27,181 marked units. Chrome loaded all 12 group shards in 0.56 s. Nilai’s first graph beat displayed 1,034 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The chapter markers and independent graders used the accepted song briefs. The marker view included the printed stanza IDs and original metrical lines for all 235 grouped hymns. The fields retain the member ordinal as their line reference.

The five Thirumurai contain 3,261 available stanzas and 21,000 metrical lines. Each member and its position in the hymn matched one of seven local Tamil HTML files. The continuous count omits 698 and 997–1000. The edition also reports loss within stanza 2505 and the next four stanzas of its hymn, without giving them independent running numbers. Of 42 passages flagged between numbered stanzas, nineteen were numbered editorial notes, fourteen indicated metres or a change of metre, six were musical section headings, two named an invocation or literary genre, and one closed a hymn. The receipt locates each in both the HTML and text mirrors. Three editorial notes quote or identify older songs. Their words were excluded from Vallalar’s stanzas and the grading inputs.

A comparison of 15,967 distinct complete metrical lines of at least 26 Tamil characters with the 26,946 published units found ten recurrent lines. They concentrate in three cross-volume pairs. II 1492 and VI 3770 repeat the speaker’s desire for food or clothing and his uncertainty about the lord’s intention. One closing couplet names coastal Ottiyur, the other Vadal and the hall of truth. III 2500 and VI 3268 move through the dancer’s light at Tillai before their last lines name Arunagiri and the jewelled public hall respectively. IV 2735 and VI 3740 share five complete lines once spaces and punctuation are set aside. The printed forms of their closing questions differ. Line 6 of II 1492 appears in VI 3770 and then at line 4 of all nine remaining stanzas, 3771–3779. A further complete line, shorter than the search threshold, describes the medicine dancing in the expanse of knowledge in III 2435 and VI 4524. The witness records their positions in the collection. Their dates of composition remain open.

In the Atlas, a running Arutpa stanza number now resolves to its published pathigam through the constituent IDs. The same lookup supports Thevaram’s traditional volume, hymn and stanza addresses. The combined regression exercised 11,435 attested members, 1,131 absent-member queries, and ambiguity in the printed numbering of Thevaram I. Five repeated printed numbers retain two different traditional destinations. Wave 28’s Chrome evidence records what actually appeared in this release.

The primary reader of III.3 found Kural 151 and 302 quoted in member 3 (1965), a single printed member with 1,406 metrical lines. At 865–870 the singer turns anger and the earth’s forbearance into questions for his own heart. Four further identifiable references have changed wording or shorter opening phrases. The crowd leaving a performance invokes Kural 332 at 821–822. Guarding anger invokes Kural 305 at 867–868, with காக்கில் in the hymn and காக்கின் in the couplet. Forgetting the comparison to sleep and forgetting the man present yesterday name Kurals 339 and 336 at 931–934. The source receipt gives the six passages alongside the corresponding couplets. A literal search of all 3,866 complete Kural lines or couplets with at least sixteen Tamil characters found no exact full-line match in the wave.

The two Tamil editions of the Vadivudai Manikka Malai align at 101 of its 102 registered members. In the standalone printing 1465 is absent, and 1456 (label 71) has just three lines. Its third line moves directly from எண்ணப் to the golden form and closing jewel address. The numbered edition retains a fourth line and the intermediate image of a painting. Of the 404 numbered-edition lines and 403 standalone lines across paired members, 313 complete line pairs have the same Tamil letters. All four lines agree in 46 stanzas.

An independent reader traced a four-word question in IV.10 member 14 (2676) to the fourth line of Tiruvasagam 40. Here a disobedient mind is a monkey drawing the speaker toward distress. In Tiruvasagam the speaker asks why the heart fails to soften. The opening இ of இதற்கு attaches to the preceding connective மற்று in the older printing. Both printed forms and all four shared words are preserved. This brings the wave to three formal fields, including the two quotations from the Kural. The four repetitions across Vallalar’s own volumes are documented in their printed order. A date or direction of borrowing would require further evidence.

The original assignment of the real proposals produced 12 packets, the largest 461,230 characters. The optional packet size setting divides a packet between complete grading items. Its limit here was 96,000 characters, and the 46 sealed packets ranged from 37,926 to 87,179 characters. Every Tamil passage, proposal, control and re-tag survived, and every field re-tag remained separate from that packet’s link endpoints. The grader’s brief is additional to these counts. Legacy packets retain their original bytes when the option is absent.

Of 29 comparisons within Vallalar, 28 were sound. Of 190 across groups, 173 were sound, including 10 of 11 with the Siddhar songs. Both graders accepted II.76 with VI 3770. The speaker professes confidence that the lord knows what he needs and asks what the lord intends to do. The nearly identical words put that question to the lord of Ottiyur in one place and the lord of the hall of truth in the other. Both readers also accepted III.6 member 193 against Kural 77. The couplet puts a boneless creature in the sun to show what virtue does to a person without love. Vallalar takes the creature’s place and asks Siva to receive him. Both graders marked III.3 against Kural 332 weak. They recognized the departing audience in both texts. The difficulty was the proposed lesson about finding a hiding place for gold. The image of the departing crowd shows how readily wealth leaves its possessor.

The two graders gave the same grade on 216 of the 219 proposals. On the 24 historical controls, they agreed with the sound or non-sound classification on 21 and 22 respectively, and matched the exact grade on 16 and 18. Three links previously graded forced were called weak by each grader. The historical grades stand. Both grader roles and the chapter markers used GPT-6.2 Astra. The graders’ agreement with each other on landscape (κ 0.946) exceeded their agreement with the markers (κ 0.325 and 0.455). The markers gave three hymns a named landscape, while the graders assigned a named thinai to nine and ten hymns. Eleven hymns have an identical blind judgment on voice or thinai that differs from the published marking. The two raw returns remain available for each.

All 95 Chrome checks passed on the published site. The new book total is 2,853 marked Arutpa units. All 3,261 stanza texts matched their published hymn members and all 219 strictest grades matched the data shards. The Atlas ships 17,862 links, of which 3,684 are sound cross-group links. Its startup data occupies 55.22 MB.

### wave29 · arutpa chapters 237–248

163 units marked (43 uncertain), 62 links proposed.
Grades (strictest): 55 sound, 7 weak, 0 forced, 0 wrong (88.7% sound).
Calibration: g1 6/8, g2 6/8. Agreement: kappa 0.816 on grade, 0.816 on sound.
Markers: gpt-6.2-astra. Graders: g1 gpt-6.2-astra, g2 gpt-6.2-astra.
New concepts: achchuppathippu, avaiyadakkam, piramasariyam, poomaalai, saatrukkavi, thirumukam, upanayanam. Text problems: 25 (see chapter source_issues).

10 markers and 22 independent graders across 11 packets. Elapsed through publication checks 29 min 6 s.

#### Ten readings

- **arutpa:thani:1:1** (chapter 237). The poet invites us to praise the five-handed divine elephant who makes a heaven of the great ascetics’ hearts, the six-faced nectar whom the three worlds praise, and the three-eyed king. He expects our own afflictions from past deeds to yield as we give them voice.
- **arutpa:thani:1:19** (chapter 237, uncertain). The place takes hold of everyone who sees it and possesses the calm of a cool Tamil poem. The poet invokes the stations of Vishnu and Ayan as a measure of its desirability, then pictures immeasurable austerity reigning there.
- **arutpa:thani:1:37** (chapter 238, uncertain). The boy asks what he can call the Sivaguru before him. Is he an ocean of compassion, the god seated beneath the banyan, the six-faced teacher who graced Arunagiri, nectar, a medicine against rebirth, or the jewel of the boy's own eye? The boy turns from these questions to address Sivaguru directly just where the surviving words break off.
- **arutpa:thani:1:55** (chapter 239). The guru turns to the pupils and asks them to teach the boy kindly each day, without treating him as a stranger to their company. Ignorance is the darkness inside him that their teaching can dispel. Sanchalan hears the instruction with joy.
- **arutpa:thani:1:73** (chapter 240). Sañcalan's hair rises all over his body, his heart melts, his eyes well with a whole sea of joy, and his hands and feet tremble. As delight opens his face like a flower unfolding all its petals and the mass of bonds falls away, he stands ready to praise, with love itself for his form.
- **arutpa:thani:1:91** (chapter 241). Going outside, Sanjalan inspects the ground beyond the temple wall, around the sacred tank and along the street of mansions. He removes thorns, stones and grass that might catch a foot, then lovingly undertakes errands for Siva’s devotees, whose worship cuts attachment and whose conduct follows virtue.
- **arutpa:thani:1:109** (chapter 242, uncertain). Seated with a string of sacred beads, Sanchalan recites the mantra called the root of the path. He completes the count set for his recitation and holds it in thought.
- **arutpa:thani:2:11** (chapter 243, uncertain). Where is their service, the poet asks. When the guru speaks, the pupils stand like a palmyra that will not bend, then talk deceitfully, disparage and swagger away laughing. The damaged middle brings a claim to finished learning into contact with this performance.
- **arutpa:thani:6:1** (chapter 247). The writer reminds Sundaram how well he knows the good of learning and of love growing strong for the lord in the hall. Then he calls him his friend, demands his attention and twice adjures him on the writer's own account to stop hitting the children.
- **arutpa:thani:7:12** (chapter 248, uncertain). Saminathan of Erakam tells the pupil that if he recognizes his own condition through the teacher's grace and subsides in it, he will reach the teacher's condition in that very state. The pupil names the speaker only after the instruction has been given, calling him my true guru.

Between the two blind graders, 163 song re-tags gave κ 1.000 for voice, undefined for thinai and 0.889 for claim presence. School-tag Jaccard was 0.774.

The rebuilt Atlas contains 45 books and 27,344 marked units. Chrome loaded all 12 group shards in 0.56 s. Nilai’s first graph beat displayed 1,036 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

**Brief changes.** The markers and blind graders used the published song briefs.

The separate miscellany contains 163 pieces in seven sections. Every one of its 1,810 physical text lines matched the local Tamil HTML. Its longest piece is a single poem in section 3. The mirror joins some metrical lines on the same physical line, and the printed checkpoint 410 has two closing lines after it. The graph preserves the 371 physical lines for stable citations. Section 4 has a single 71-line piece. The apparatus in section 5.2 quotes a verse from the Naladiyar between pieces of Vallalar’s poem. It is outside the graded text.

The closing venba is also stanza 570, member 21 of I.52. Swaminathan of Erakam speaks within a poem in which the singer names him as his true teacher. All four lines recur in the same order with the same Tamil letters. The source receipt records the place in each printing. A full-line comparison against 27,181 eligible earlier units found the first three lines independently. The fourth, the short signature naming Swaminathan, fell below the search length and was checked directly against the two printed endings. A separate scan of 3,866 complete Kural lines or couplets of at least sixteen Tamil characters found no literal full-line matches.

Nine pieces in section 2 contain 38 places where the later editor supplied a conjectural reading. The bracketed ellipses in the Tamil preserve those locations. One piece has seven gaps across five physical lines. The last two pieces of section 5 separately retain the dots that the printing relates to damaged leaves.

In section 7’s long commendation of the Chidambara Puranam, the poem itself names the Naladi at line 42. Lines 40–41 adapt Naladiyar 11’s account of people who renounce in childhood at the thought of grey hair. The hymn has என்றெணி where the earlier verse has என்றெண்ணி, and adds இரைவுறு before குழவி யிடத்தே துறந்தார். Those three consecutive words fall short of the formal echo threshold. The complete Naladiyar stanza printed after the commendation belongs to an editorial note. The verse and the note are distinguished in the source receipt.

In 5.5 the speaker calls himself an instance of the teaching that begins பொன்னே கொடுத்தும். These two words identify Naladiyar 162. They are present in Vallalar’s verse, distinct from the editor’s fuller quotation. The graph can compare how each text treats the chance to meet someone precious, while the short incipit stays below the formal echo threshold.

Two markers independently distinguished letters as material objects. In 5.1 the worshipper bows to a letter from his teacher, then reads it. In 6.4 the sender’s letter is held, crowned, kissed and worshipped before it is read. The editions call both sections திருமுகம். They share the genre tag `thirumukam`. The latter poem’s own word கடிதம் remains in its line commentary.

The production graders agreed on 60 of 62 proposed links. Both put all eight hidden controls on the historical side of the sound threshold, and both matched six exact historical grades. All eight within-group comparisons and 47 of 54 cross-group comparisons were sound, including all three Siddhar links. Both graders accepted the two specific Naladiyar comparisons in sections 5 and 7. In 5.5 a general warning about wasting the chance to meet another person becomes a pupil’s admission that he already has access to his teacher and still delays. In 7.3 the printed-book editor becomes a named instance of the maxim about early renunciation. In the long household allegory of section 3, the poet’s daily payment of food for his rented body gave both readers grounds for the comparison with Thirumurai 11 stanza 240.

The eleven complete packets preserve the same grading items as the original nine-packet layout. The longest packet declined from 138,910 to 69,649 characters. All 104 Chrome checks passed, including the boundaries of the seven miscellany sections, the shared venba’s echo link and the 375-pixel view. The rebuilt Atlas contains 17,924 links and 3,731 sound bridges. Its startup data occupies 55.59 MB. This completes all 3,016 Arutpa units in 248 chapters.

**Independent Sol regrade.** At the owner’s request a Sol subagent coordinated two fresh GPT-6.2 Sol graders per packet. All 22 isolated Sol sessions returned on their first attempt. They worked from the same packet and brief hashes as the 22 Astra sessions, at the same high reasoning setting. The Sol pair gave 48 sound, 14 weak, zero forced and zero wrong (77.4% sound). Both Sol graders matched six of eight exact calibration grades and all eight sound thresholds, just as the Astra graders did. Within Sol, 59/62 proposal grades matched and κ was 0.850 for grade and for sound. Within Astra, 60/62 matched and κ was 0.816. Across the two models’ strictest grades, 55/62 matched (κ 0.608). All seven differences were Astra sound and Sol weak. All four readers accepted the proposed insight in five of those seven cases. Speaker re-tags matched on 163/163 poems within Astra and 144/163 within Sol. Neither model assigned a landscape in this wave, so landscape κ is undefined.

Across the 22 grader turns, Astra recorded 664,746 input tokens and 94,725 output, including 35,048 reasoning tokens. Sol recorded 672,548 input and 163,797 output, including 107,640 reasoning tokens. The combined totals were 759,471 and 836,345, so Sol used 10.1% more. Its visible output was 3,520 tokens shorter. The [HTML comparison](report/wave29-model-comparison.html) gives all 62 pairs, the four judgments and both original Tamil texts. It also compares the share of cached input and the disputed relationship types. The paired results and grader-session provenance are under `kg/themes/sangam_grading/wave29/sol-comparison/`. The production graph uses the original Astra grades. The comparison warrants keeping Astra at high effort when conserving tokens. A lower-effort Sol grading trial and Sol-authored chapter readings would answer separate questions. The owner requested a review of the report before Wave 30’s model choice.

### wave29 · blind Opus 5.5 grader pilot

Before dispatch we selected the lowest numbered original packet with exactly three hidden controls (packet 2). The packet contained 15 real proposals and 10 blind song re-tags. One fresh tool-disabled Claude Opus 5.5 worker took 204.4 seconds. It used the two recorded input hashes and the archived brief. Astra G1’s original return was reused. The first installed terminal client was rejected before inference and reported zero tokens. The already installed 2.1.331 client completed the request.

Strictest grades were 8 sound, 7 weak, 0 forced, 0 wrong (53.3% sound). Exact calibration was Astra 3/3 and Opus 1/3. Agreement was 9/15 exact, κ 0.151 on the four grades and κ 0.151 on sound. This sample fell short of the Section 4 numerical thresholds. For the song tags, voice κ was 0.194, thinai κ was undefined, claim-presence κ was 0.600, and school-tag Jaccard was 0.571. The comparison is preserved outside the production grade merge. The published Wave 29 grades remain the original Astra pair.

The archived first Astra grader used 47,952 tokens and the former second grader used 47,844 on this packet. Opus recorded 40,557 input tokens including cached input and 22,101 output tokens (62,658 total). The providers count tokens independently. The marking and grading briefs used their archived Wave 29 wording.

These ten Arutpa readings follow the first ten distinct proposal sources in packet order.

1. `arutpa:thani:7:6` — The Madurai teacher distinguishes the Lord as sat, the soul as sat-asat and obstructing impurity as asat. He tells the pupil to turn his gaze from the lower to the higher and dwell in the Lord's fullness. The pupil calls the teacher the luminous jewel that corrects his understanding and credits him with bestowing the eight attainments.
2. `arutpa:thani:1:114` — Even in dream, the very names of desire, anger and harsh speech never approach Sanchalan. He flourishes wearing qualities such as steadiness, good conduct and composure as one would wear a garland and a jewel.
3. `arutpa:thani:2:13` — The pupils speak of having no freedom, of submitting to this guru, walking behind him and keeping to his indications in connection with the Veda. They propose to slip quietly away from all these ties. The poet asks the holy dancer to consider this novelty among students.
4. `arutpa:thani:1:106` — Sanchalan bathes in holy water, puts on ash and gladly takes up his bead necklace. He praises his guru's feet for relief from distress, bows before the temple tower and praises the one called மா முகனை.
5. `arutpa:thani:2:16` — The guru shoots an arrow and the pupil picks up a stone and throws it. Deceit meets derisive laughter, abuse brings a rough response, and even the guru's act of relieving himself in the road has a pupil running to do likewise. The poet asks the crescent wearer what he is to make of the pair.
6. `arutpa:thani:1:56` — Sanchalan says that he has been saved and wonders what great austerity he could ever have done to earn such a gracious look. Reassured, he bows his head again and again, draws in his body and garment, and stands before the guru with his mouth covered as custom requires for speaking.
7. `arutpa:thani:5:2` — The poet recalls Tandavaraya teaching the nature of the Lord and of the soul that reaches him, answering questioners about Tirukkovaiyar and judging even a person's eyes by whether they have seen Siva's festival. After a thousand prostrations the pupil sets his own accomplishments beside those of the teacher's devotees, so that each new resemblance betrays how little detachment he has attained. He asks Tandavaraya to hold on to him and vows that even if the teacher lets him go he will press his claim to a place beside him.
8. `arutpa:thani:5:1` — The poet addresses the Gnanadesikan of the Madurai monastery through the deeds of the child Sambandar, who drank wisdom at three, sat in a pearl palanquin and called bones into a woman's form. While other devotees live where they can see the master, the poet at a distance bows to the letter the master has sent, touches it and reads it until body and life revive and he dances. Admitting that shame and fear have delayed his own letter, he asks for the gift of remembering and praising the teacher's feet day and night.
9. `arutpa:thani:1:48` — Sanchalan begs the guru to look at him and weeps. The guru does look, calls him அப்பா, and puts a question to him about the people who live here. If he too is willing to eat rice obtained by begging at noon, he may stay.
10. `arutpa:thani:1:33` — A Vedic book shines in a soft hand, the feet appear as lotuses, and sacred ash dusts the body with light. At the sight even stones and trees could melt.

[HTML comparison](report/wave29-model-comparison.html#opus-pilot) · [Score and provenance](../kg/themes/sangam_grading/wave29/opus-pilot/)

### wave29 · extended Opus comparison

Three independent Claude Opus 5.5 workers graded packets 1, 3 and 4 with the original blind brief. They were selected because they were all the remaining packets with hidden controls. The last worker finished in 263.7 seconds. Astra’s frozen G1 answers were reused. These 47 proposals gave 23 sound, 23 weak, 1 forced and 0 wrong under the stricter grade (48.9% sound). Exact calibration was Astra 3/5 and Opus 5/5. Both were 5/5 on the sound boundary. There were 28/47 exact proposal grades in agreement, κ 0.208 on the four grades and κ 0.246 on the sound boundary.

Including the original packet, all 62 proposals gave 31 sound, 30 weak, 1 forced and 0 wrong under the mixed pair (50.0% sound). Exact controls were 6/8 for both graders, on different items. Binary controls were Astra 8/8 and Opus 7/8. Exact agreement was 37/62, four-grade κ 0.196 and sound κ 0.226. Opus moved 24 Astra-sound grades to weak and one Astra-weak grade to forced. The original Astra pair kept 55 sound and the Sol pair kept 48. On 40 independent song re-tags, voice κ was 0.750, thinai κ was undefined, claim-presence κ was 0.538 and school Jaccard was 0.500. The other seven packets were re-tag-only and had already supplied the full Astra–Sol comparison.

The additional Claude calls recorded 209,732 tokens, giving 272,390 across all four. Astra G2’s archived count for these four packets was 191,909. The existing project briefs and calibration key were used verbatim. The owner’s challenges to the horn supplied in the Neelakesi note and to the intertextual answer proposed for Prabandham 2580 are recorded next to both calibration measures in the HTML. The published Wave 29 audit uses its original two graders.

These ten readings come from ten distinct proposal sources in the three additional packets, spread across their ordered contents.

1. `arutpa:thani:1:93` — Sanjalan gladly plucks fragrant koṉṟai, jasmine, tumpai and many other blossoms, along with aruku grass and fragrant kūviḷam leaves. True devotion rises in his heart as he gathers them in bodily purity, keeping the five letters in mind there in the garden.
2. `arutpa:thani:1:73` — Sañcalan's hair rises all over his body, his heart melts, his eyes well with a whole sea of joy, and his hands and feet tremble. As delight opens his face like a flower unfolding all its petals and the mass of bonds falls away, he stands ready to praise, with love itself for his form.
3. `arutpa:thani:1:83` — While Sanjalan still spent his days running and playing with the other children, the one he now praises had already settled within him and given him a little capacity to seek him in love. Sanjalan thanks that same presence for becoming his teacher here and giving him the means to sing as he thinks of him.
4. `arutpa:thani:7:7` — What the Vedic path lays down generally and the Agama particularly is union with Siva in which both deficiency and fullness fall away. To show the pupil how to take that as his aim, the sage appears with the matted hair and the dark throat hidden. The pupil hails the ray of grace that removes the impurity holding him captive.
5. `arutpa:thani:1:111` — In the temple of the generous lord whom Mal and Ayan find hard to reach, Sanchalan attends to what the night requires. In particular he sees to the burning of the sacred ghee lamp, one of the basic services he performs there.
6. `arutpa:thani:1:70` — Sañcalan calls Ganapati the first one who breaks obstructions. Compassion bursts a sluice like the musth of a mountain-sized elephant, and the breaking continues within the worshipper as the five-handed lord lifts sorrow, gives joy and breaks through the barrier of maya.
7. `arutpa:thani:1:105` — Sanchalan studies with relish, inwardly as glad as someone who has drunk clear nectar. Still marvelling, he sets out when his teacher releases him and makes his way back to the temple precinct.
8. `arutpa:thani:1:91` — Going outside, Sanjalan inspects the ground beyond the temple wall, around the sacred tank and along the street of mansions. He removes thorns, stones and grass that might catch a foot, then lovingly undertakes errands for Siva’s devotees, whose worship cuts attachment and whose conduct follows virtue.
9. `arutpa:thani:1:76` — While the Vedas, Ayan and Māl keep searching, the lord never leaves the flower within the hearts of those who love him, even for an instant. Sañcalan praises Oṟṟi's lord as a cool moon that never wanes and a radiant gem that no one has threaded.
10. `arutpa:thani:1:20` — Here stands an establishment of blameless practice called the Nandi hermitage. The poet traces its standing to the grace of the dusk-coloured lord who accepted Vanti's food and ate it.

[Read all five judgments and both Tamil sources](report/wave29-model-comparison.html#readings) · [Grading records and measured token use](../kg/themes/sangam_grading/wave29/opus-comparison/)

### wave29 · Gemini 4 Neon sample

One fresh Gemini 4 Neon High worker graded the same sealed Wave 29 packet 2 used for the initial Opus trial. The Google Antigravity project held the archived brief and packet. Its visible activity covered all 118 lines of the brief and all 964 packet lines. Worker time was 9 minutes (rounded by Antigravity). The five original Astra, Sol and Opus judgments were reused. The Antigravity receipt supplied no per-assignment token total. Astra G2 had used 47,844 Codex tokens on this packet.

Among 15 real proposals, Astra G1 kept 14 sound, each Sol grader kept 12, Opus kept 8 and Gemini kept 10. The stricter Astra G1–Gemini grade was 10 sound, 5 weak, 0 forced, 0 wrong (66.7% sound). Exact calibration was Astra 3/3 and Gemini 3/3. Sound-boundary calibration was Astra 3/3 and Gemini 3/3. Their exact proposal agreement was 11/15, with four-grade κ 0.250 and sound κ 0.250. The Astra–Neon pair cleared the calibration and sound-rate checks and fell below the 0.5 agreement threshold. For ten song re-tags, voice κ was 0.783, thinai κ was undefined, claim-presence κ was 0.600, and school-tag Jaccard was 0.571. The archived briefs and the historical key retain their original wording. Published Wave 29 grades still come from the original Astra pair.

These ten marked readings follow the packet’s ten blind song re-tags in order. The voice alongside each reading is Gemini’s independent assignment.

1. `arutpa:thani:7:11` · poet. The blessing moves from the four Vedas and Hara's twenty-eight Agamas through the wearers of white ash and the four ends of life to rulers exercising justice in every quarter. The poet wishes the adherents of nondual Saiva Siddhanta and those who utter works of grace every good. The final blessing names the poet Muttusami himself.
2. `arutpa:thani:1:47` · poet. Sanchalan asks what will become of him if he goes back to noisy Chennai for his parents' consent. He compares the errand to a story about someone who went to see a red-eyed fighting tiger in a deep cave, then appeals to the guru who would take him in.
3. `arutpa:thani:1:116` · other. The ascetics look on Sanchalan with inward delight, and the guru turns his heart towards him. The narrator leaves him settled there, studying the faultless arts and carrying on in this way day after day.
4. `arutpa:thani:1:77` · other. Sañcalan comes before the dancer and sees both the flower-foot held aloft and the golden flower-foot planted on maya. His eyes cool and the flower within his mind opens at the sight. He bows again and again and calls the dancer the great jewel whose dance brings joy.
5. `arutpa:thani:2:9` · poet. Among the disciples the poet hears people saying they have had enough and asking to be told about household conduct instead. Others call for a halt, and yet another answer has only a tail getting in. He offers Siva these scraps of pupil talk as specimens of the age.
6. `arutpa:thani:1:84` · other. With a tongue worn by repeated praise, Sanjalan approaches the lord who granted a sight of his wedding guise. Before Kalyana Sundarar with Sundari, he calls the bridegroom the friend of Sundaran, and his heart grows cool.
7. `arutpa:thani:2:6` · poet. Some protest that they cannot manage it. A fragment naming the Veda stands beside their account of crying out, of heat that persists even when they drink ghee, and of something aching. The poet turns from their voices to praise the order of Kali with evident irony.
8. `arutpa:thani:1:95` · other. Back inside for the midday worship, Sanjalan adorns the lord, circles him, bows, praises, dances and sings. He extends his praise to the whole divine retinue before taking leave and going outside, still longing to stay.
9. `arutpa:thani:1:70` · other. Sañcalan calls Ganapati the first one who breaks obstructions. Compassion bursts a sluice like the musth of a mountain-sized elephant, and the breaking continues within the worshipper as the five-handed lord lifts sorrow, gives joy and breaks through the barrier of maya.
10. `arutpa:thani:7:2` · other. This single line announces praise of the feet of the sage Chidambara for his care in correcting the Chidambara Puranam.

[Read the 15 link comparisons](report/wave29-model-comparison.html?grade=neon#readings) · [Blind return, scores and provenance](../kg/themes/sangam_grading/wave29/neon-pilot/)

### wave29 · four-packet Gemini–Opus comparison

Three independent Gemini 4 Neon High workers graded the remaining link-bearing packets (1, 3, 4) in parallel in Antigravity. The first sample, packet 2, and the four Claude Opus 5.5 High returns came from their original blind sessions. All four models’ archived input seals matched. The three new desktop receipts showed packet 1 9 min, packet 3 9 min, packet 4 11 min, rounded. From the first dispatch to the last new JSON file took 17.3 minutes, including staggered starts. The Antigravity CLI catalog now exposes `gemini-4-neon-high`. The three returns came from the desktop sessions.

| Packet | Proposals | Opus grades (sound / weak / forced / wrong) | Gemini grades | Exact controls (Opus / Gemini) | Sound-boundary controls (Opus / Gemini) | Same grade | Sound κ | Both sound |
|---|---:|---|---|---|---|---:|---:|---:|
| 1 | 16 | 6 / 9 / 1 / 0 | 11 / 5 / 0 / 0 | 1/1 · 1/1 | 1/1 · 1/1 | 10/16 | 0.429 | 6/16 (37.5%) |
| 2 | 15 | 8 / 7 / 0 / 0 | 10 / 5 / 0 / 0 | 1/3 · 3/3 | 2/3 · 3/3 | 13/15 | 0.727 | 8/15 (53.3%) |
| 3 | 17 | 9 / 8 / 0 / 0 | 10 / 6 / 1 / 0 | 1/1 · 0/1 | 1/1 · 1/1 | 15/17 | 0.881 | 9/17 (52.9%) |
| 4 | 14 | 8 / 6 / 0 / 0 | 8 / 6 / 0 / 0 | 3/3 · 2/3 | 3/3 · 3/3 | 10/14 | 0.417 | 6/14 (42.9%) |
| New packets | 47 | 23 / 23 / 1 / 0 | 29 / 17 / 1 / 0 | 5/5 · 3/5 | 5/5 · 5/5 | 35/47 | 0.577 | 21/47 (44.7%) |
| All | 62 | 31 / 30 / 1 / 0 | 39 / 22 / 1 / 0 | 6/8 · 6/8 | 7/8 · 8/8 | 48/62 | 0.613 | 29/62 (46.8%) |

The stricter of the two grades was 29 sound, 31 weak, 2 forced, 0 wrong. Sound decisions matched on 50/62, and four-grade κ was 0.560. Only Opus accepted 2 links and only Gemini accepted 10. On the initial three hidden controls, Opus matched 1/3 exact grades. The review retains the eight historical grades and separately reports matches across the sound boundary. For 40 re-tags, voice κ was 0.526, thinai κ undefined, claim-presence κ 0.793, and school Jaccard 0.571.

For the same four packets the two Astra roles originally used 386,882 Codex tokens and Opus used 272,390 Claude tokens. The Gemini receipts had no token total. Brief changes for this comparison were zero. The archived Wave 29 brief was used in all four packets. Wave 30 G2 awaits owner review. All four Wave 30 Astra G1 returns are available.

#### Ten readings from the three additional packets

These original Wave 29 readings are sampled from the blind re-tag units. The two voice assignments come from the independent returns, in Opus / Gemini order.

1. `arutpa:thani:1:97` · other / other. On reaching the hermitage, Sanjalan bows at his guru’s feet with his head to the earth, then joins his hands above his head. Addressing his teacher as Sivaguru and Kumaraguru, he presents what he has received in alms in obedience to the teacher’s gracious word.
2. `arutpa:thani:1:1` · poet / poet. The poet invites us to praise the five-handed divine elephant who makes a heaven of the great ascetics’ hearts, the six-faced nectar whom the three worlds praise, and the three-eyed king. He expects our own afflictions from past deeds to yield as we give them voice.
3. `arutpa:thani:6:6` · poet / poet. The writer calls the growing child a jewel and twice reassures the carer about a swelling on the child's thigh that he expects will open. He has put sacred ash inside the letter. His account of care then distinguishes the applications he envisages before and after the swelling opens.
4. `arutpa:thani:6:7` · poet / poet. The writer cherishes the learned and affectionate addressee like his own two eyes, then extends the blessing to the addressee's family. He wishes them long life, growing means, health and a good name, as well as knowledge of Siva and attainment. The repeated வாழ்க sustains the blessing after the list has ended.
5. `arutpa:thani:1:42` · poet / poet. Youngest in his family, Sanchalan calls himself last in learning too. Sent to buy provisions, he finds a third sense for the name he gives himself. Meanwhile, with all that feeding and tending, his body has shot up like the ōti tree.
6. `arutpa:thani:2:12` · poet / poet. Instead of offering courtesies to their guru, the pupils make a joke of his title, asking whether their guru is a sweat bump or a pimple on the face. The poet tells Siva that their muttered abuse sounds like Vedic recitation, before likening their noise to the chatter of sparrows.
7. `arutpa:thani:1:29` · poet / poet. Last come those who have put away every kind of bewilderment and approach the four states spoken of in the books of wisdom and grace. With the praise of the paired feet, the people enumerated at such length can finally be seen gathered round someone.
8. `arutpa:thani:5:4` · poet / poet. Imagine the medicine the gods laboured to churn coming of its own accord to a little dog. Tandavaraya, the jewel of Turaisai, has likewise come within the poet's reach, and the poet calls himself a sinner for failing to draw any benefit from the encounter.
9. `arutpa:thani:7:10` · poet / poet. The poet calls to people who go from forge to forge to melt iron. A single sugarcane-sweet song that Devanathan of Kudal sings in love of the Supreme, he says, can melt even an unyielding stone in an instant. He invites the listeners to sing one aloud and see for themselves.
10. `arutpa:thani:2:18` · poet / poet. Seeing a teacher doze sitting up, the pupils stretch out to sleep. The teacher rests his eyes on a woman's breasts and, watching him, the pupils lay a broad hand there. By the time the teacher starts talking, his pupils are playing, and the poet calls on the three-eyed lord who has taken his heart.

[Full matched comparison](report/wave29-model-comparison.html#opus-neon) · [Read the disagreements](report/wave29-model-comparison.html?grade=opus-neon-different#readings) · [Original returns, scored cohorts and receipt hashes](../kg/themes/sangam_grading/wave29/neon-comparison/)

### wave30 · bharathi chapters 1–10

48 units marked (12 uncertain), 31 links proposed.
Grades (strictest): 20 sound, 10 weak, 1 forced, 0 wrong (64.5% jointly sound).
Calibration: g1 2/4 exact and 3/4 on sound, g2 2/4 exact and 2/4 on sound. Agreement: kappa 0.194 on grade, 0.187 on sound.
Markers: gpt-6.2-astra high. Graders: g1 gpt-6.2-astra high, g2 gemini-4-neon-high high.
New concepts: karpanai, mugaththirai, penviduthalai. Text problems: 18 (see chapter source_issues).

6 markers and 8 independent graders across 4 packets. Elapsed through publication checks 250 min 6 s.

Wave 30 retained its completed Astra G1 grades. The new gate starts with Wave 31.
Packets below the 0.5 sound κ threshold: packet_1 (0.485, 17 proposals), packet_2 (-0.135, 14 proposals).
Sound κ was undefined in packet_3 (0 proposals), packet_4 (0 proposals).
The mirror contains 1,382 text files. The file-by-file census is scheduled after the remaining §2.1 books.

#### Ten readings

- **bharathi:gnana:1** (chapter 1). The singer answers each imagined trial with the same declaration of fearlessness. Public contempt and having to beg give way to dangers closer to home, including poison fed by friends, until even the sky falling on one’s head gets the same answer.
- **bharathi:gnana:6** (chapter 2). Seeing heaven on earth, the singer asks why the hands cannot grasp what the eyes can see. Addressing the power already present in eye and thought, the singer recalls the sages’ promise of victory to whoever conquers the self, and asks how we can know this fully and still stand unable to govern ourselves.
- **bharathi:gnana:11** (chapter 3). A single flood gives rise to what one sees and thinks, becoming even the one who sees, the seeing and its object. After describing the few who know it as wanting nothing, the speaker turns to a younger brother and asks him to think and say that the ever-present flood of Siva pours into his own heart.
- **bharathi:gnana:17** (chapter 4). A younger voice asks an elder about robbers on the forest road. The elder promises protection from their household goddess Veerammai. When the younger voice imagines the robbers already ordering the cart to stop, the elder replies that even Death fears the dark Mari’s spoken name.
- **bharathi:gnana:22** (chapter 5). The speaker blesses the mind as a woman, then catches her both craving and fearing novelty, returning to old things like a bee to nectar, and rushing to grief like a crow to a corpse. This same woman guards the speaker’s life and makes sight and hearing possible, yet can pursue pleasure straight into pain. At the second blessing the speaker admits how little they know of living with her and promises to seek release and praise the Sivam they see, so that her own joy may grow.
- **bharathi:kannan:2** (chapter 6). The child of a mother named Kannan drinks from life itself and sits on her lap, the earth. She gives him both victory and defeat as stories suited to his growing understanding, rivers and stars as toys, and even the creatures of the sea as friends. Confident she will give before he asks and make him like his elder brother Arjuna, he takes singing her grace as his lifelong work.
- **bharathi:kannan:7** (chapter 7). A seeker sent by an old man on the Yamuna doubts a busy young king who dances can teach him truth. In private Kannan describes lives as bubbles of one sea and rays of one sun, and the wise as people who work, make art and relieve others’ distress. At the end the seeker sees for himself the single light of awareness and the world as its dance.
- **bharathi:kannan:13** (chapter 8). She asks the companion she calls தங்கமே to find out Kannan’s mind. The friend is to mention other princes, demand to know what fault he has found, and threaten to have his private words by the river beaten out on the town drum. For all the threats at her disposal, the woman who heard him play one tune on the flute still spends the whole day thinking of him and begs for one definite word today.
- **bharathi:kannan:18** (chapter 9, uncertain). The lover tells the woman that cloth over the waist and breasts leaves their beauty visible, then asks how love can thrive with the light of the face hidden. He attributes face-veiling to the Turks of Delhi and uses her praise of earlier Aryan ways to ask whether those women wore veils. Treating her shyness as a show, he asks who could stop him from pulling the veil off by force and compares his impatience to peeling a fruit.
- **bharathi:kannan:23** (chapter 10). The singer takes refuge in Kannamma while still wanting gold, distinction and praise, and asks her to expel the poverty and fear that have taken up residence in the heart. Doing her work would bring fulfilment where fretting over one’s own acts brought distress. The prayer for virtues to grow along the path of love ends in the plural, asking the mother to establish good and drive evil away because ‘we’ cannot tell the two apart.

Between the two blind graders, 48 song re-tags gave κ 0.769 for voice, 0.489 for thinai and 0.429 for claim presence. School-tag Jaccard was 0.500.

The rebuilt Atlas contains 46 books and 27,392 marked units. Chrome loaded all 12 group shards in 0.46 s. Nilai’s first graph beat displayed 1,044 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for bharathi echo example.

The 25 Gnana poems and 23 Kannan poems cover 1,690 Tamil lines in the two printed witnesses. Bharathiyar’s Tamil version of John Scurr’s poem carries both credits in the Atlas. Three concept labels were added from these poems: `penviduthalai` (women’s freedom), `karpanai` (imagination) and `mugaththirai` (face veil). The source check found zero disqualifying overlaps with the indexed modern witnesses.

The markers completed these chapters under the earlier song brief. The revised wording applies to marking from Wave 31. For the two-provider smoke on packet 1, Opus and Gemini jointly accepted 9/17 proposals (52.9%, sound κ 0.638). Opus matched 3/3 control sound decisions and Gemini 2/3. Each matched 2/3 exact grades. Opus took 209.2 s and reported 75,958 tokens, including its input cache write. Gemini took 426.1 s and reported 94,453 tokens, including thinking within output. Both returned all seven song re-tags. This was one additional Opus worker. The Gemini session also supplied the production G2 return. The production table and graph use Astra G1 for all four packets. The individual receipts and actual model IDs are in `models.json`.

Applied retrospectively to the transition pair, the Wave 31 gate fails. The joint sound rate clears 20%. Pooled sound κ (0.187) falls below 0.5, and Gemini matches two of the four control sound decisions where three would be required. The recorded Wave 30 production grades stand under the owner’s transition instruction.

The methods report now publishes each wave’s joint sound rate, pooled κ, both sets of control counts and both grader names. The first Chrome check exposed an absent encoding declaration. Adding UTF-8 to the report template fixed the displayed κ and Tamil text.

The following three attempt entries preserve the results and publication decisions under the gates in force on those dates. The Wave 31 release entry below records the owner’s subsequent decision and the recalculated control counts.

### wave31 · Bharathiyar national songs, first attempt (unpublished)

The nine Astra 6.2 High markers read 53 poems in chapters 11–21 (2,264 printed lines). They proposed 43 links, marked 23 poems uncertain and recorded 29 chapter source issues.

Both blind graders completed all five packets, including 53 song re-tags. The stricter grades were 28 sound, 15 weak, 0 forced and 0 wrong. Joint sound was 28/43 (65.1%). Both sound and four-grade κ were 0.718. The two graders agreed on 38/43 proposals. Packet 2 had sound κ 0.211 across 10 proposals. Packet 5 contained only re-tags. Opus 5.5 matched 4/6 controls both exactly and across the sound boundary. Gemini 4 Neon matched 5/6 exactly and 6/6 across the sound boundary. Both ran at high effort. The wave failed the requirement of at least 5/6 correct control sound decisions for each grader.

The two misses were earlier links keyed sound. Opus graded both weak. At Arutpa 4367 and Tiruvasagam 270 the poems share the teacher under the banyan. Opus questioned whether calling to a teacher and a dancer in successive lines in itself establishes a contrast between stillness and movement. At Arutpa 4771 and 3629, both singers recall an interrupted sleep. Opus accepted the present effect of recollection but questioned the proposed direction of development. Gemini accepted both relations. The original control grades are preserved.

The marking revision asks markers to check the roles in a parallel, the shared feature of an image, and the actual additional thought behind a development. Five new proposals split across the sound boundary. Among them, Kural 765 confronts Death while Bharathiyar depicts Death fearing a particular formation; Kural 421 uses a fort for its resistance to entry while Bharathiyar populates Tilak’s fort with a moat, temple and flag. The retry retains the original six hidden controls. Its graders receive the sealed packet and the same grader brief in fresh contexts.

#### Ten readings

- **bharathi:desiya:1**. The singers salute the mother of their land and ask who could turn the Paraiyars who live among them into foreigners. Even children who quarrel came from one womb. All thirty crores will live or fall together, and the singers spit out the servitude they once maintained.
- **bharathi:desiya:7** (uncertain). The poet blesses the mother who holds to right when other lands hail her and when she is impoverished. Even as weapons and books fall away she guards a book that can do good, and though plunderers take from her daily her wealth keeps rising. The last blessing is for her present act of awakening a desire for freedom, after her gifts of useful work and many faiths.
- **bharathi:desiya:13**. The singer repeatedly calls a parrot close and supplies what it is to say about the Mother's ten royal attributes, from her name to her victory flag. Some answers locate her on the land, with Kashi for her city and the Ganga for her river. Others teach the bird how to recognize her rule by ear as well as by sight, down to the words sounded by her drum.
- **bharathi:desiya:18**. The singer hails the Mother in the spread of green fields, cool wind and sweet water, then asks who could call her powerless when thirty crore mouths acclaim her and twice as many shoulders rise to serve her. Having found her in the strength of those shoulders, in devotion, and in the forms honoured in temples, the singer returns to water and fruit and hails the mother who bears and protects “us”.
- **bharathi:desiya:24** (uncertain). The poet asks Fate whether the Tamil people can change with their circumstances and keep their dharma, or keep their outward practices and perish within. The Silappathikaram, the Kural and Kamban sustained his confidence, and even reports of Tamils beaten, separated and dying far from home did not shake his faith in those who fulfil their duty. Two sets of intellectual leaders do alarm him, each prescribing a way of life and declaring it impossible to follow, and Fate bids the people take up good and knowledge from whoever shows them.
- **bharathi:desiya:30** (uncertain). The cry of freedom names the Paraiyar, Tiyar, Pulaiyar, Paravar, Kuravar and Maravar in turn, then gathers everyone into a pledge of skilled, blameless work and learning. The singers deny that caste makes anyone poor, enslaved or base. They pledge to burn up the folly that demeans women and to live together as equals, women alongside men.
- **bharathi:desiya:36** (uncertain). Asking his companions what they can do, the speaker blames Tilak for a world in which even the boys have lost their fear. Titles command no respect, reporting people to the government gets him nowhere, and the very mention of foreign cloth makes people boil. He can still call their words base, but the refrain leaves his own side asking what to do.
- **bharathi:desiya:41**. The poet greets Gandhi as the man who came to restore an impoverished India to life. What draws his wonder is Gandhi’s willingness to carry regard for the life of someone bent on his destruction into the conduct of politics. The last blessing widens from Gandhi himself to a world that might give up enmity.
- **bharathi:desiya:47**. The sun is in the sky and its rays reach the eye. So too, the poet tells Lajapati, the men who expelled him can do little about his growing place in people’s thoughts. Remembering what Hiranyan’s son suffered for loving Narayanan, he asks who could be surprised at the troubles of those devoted to India.
- **bharathi:desiya:53**. In the cane fields the women’s hands and feet give out as they work like bullocks drawing an oil press. The poet asks God whether their tears will simply soak into the earth, then asks the wind to say back what it heard them sob. As even their strength to weep fails, the poet names the sexual coercion and deaths they endure without refuge and calls on Kali to let this go on no longer.

Nine markers and ten external grader sessions ran. Elapsed from opening the wave to the last return was 25 min 13 s. The Atlas stays at its Wave 30 release. The mirror contains 1,382 text files.

### wave31-retry · Bharathiyar national songs, revised attempt (unpublished)

Six fresh Astra 6.2 High marker assignments reread all 53 poems in chapters 11–21. They recorded 29 uncertain readings, 33 source issues, 11 proposed concepts and 47 proposed links. The source check covered all 2,264 Tamil lines and the packet screen reported zero disqualifying findings across 106 endpoint occurrences. The revision to the song marking brief required markers to trace who acts on whom, locate the feature that carries a shared image and identify the added step in a proposed development. The graders received the same grader brief and the same six hidden control texts and keys. [Source check](../kg/themes/sangam_grading/wave31-retry/source-check.txt) · [Retained controls](../kg/themes/sangam_grading/wave31-retry/retained-controls.json)

| Measure | Revised result |
|---|---|
| Jointly sound | 29/47 (61.7%) |
| Stricter grades | 29 sound, 18 weak, 0 forced, 0 wrong |
| Agreement | 36/47 identical grades (76.6%). Four-grade κ 0.409 and sound κ 0.409 |
| Controls on the sound boundary | Opus 5/6, Gemini 5/6 |
| Exact control grades | Opus 5/6, Gemini 4/6 |
| Packet sound κ below 0.5 | Packet 1, −0.200 on 12 proposals. Packet 4, 0.120 on 11. Packet 5 contained only re-tags. |
| Independent song re-tags | 53. Voice κ 0.709, claim-presence κ 0.851, school-tag Jaccard 0.648. Thinai κ was undefined. |

Opus and Gemini each graded five packets at high effort. Both reached three simultaneous sessions at their peak. The ten sessions completed without a reported usage limit. Elapsed time from reopening the wave to the last grader return was 20 min 46 s. Opus reported 321,124 tokens including cache writes. Gemini reported 417,057 total tokens including thinking within its output. The first attempt consumed 295,408 Opus tokens and 419,739 Gemini tokens on the same reporting basis. Each receipt identifies the model from that run’s own output. [Revised model receipts](../kg/themes/sangam_grading/wave31-retry/models.json) · [First model receipts](../kg/themes/sangam_grading/wave31/models.json)

The retry cleared both control thresholds and the joint sound threshold. It failed the 0.5 requirement for pooled sound κ. All eleven splits were between sound and weak. In ten the graders both accepted the `Teaches` sentence. For example, both saw that Kural 1062 curses the creator while the national song pledges collective action if anyone lacks food. Opus accepted a parallel across the speakers’ situations. Gemini understood a development within the same ethical question. In national song 27 and Kural 1147, both accepted the opposition between nurturing a cherished crop with tears and feeding lovesickness with hostile words. They differed on what that observation added. The existing briefs already ask for distinct domains, the work an image does, and a comparative gain grounded in both passages. Review of the eleven returns yielded no further change to the marking brief that resolves these judgments while preserving the graders’ independence. Both attempts stay uncommitted. [Full review](../kg/themes/sangam_grading/wave31-retry/gate-review.md) · [Scores and re-tags](../kg/themes/sangam_grading/wave31-retry/scores.json)

#### Ten readings

- **bharathi:desiya:1** (chapter 11). The singers salute their motherland and ask how the Paraiyars who live alongside them could be foreigners. A quarrel between children of one womb leaves them siblings, and all thirty crores will live or fall together. Remembering their years of servitude with shame, the singers cast it off with a cry of disgust.
- **bharathi:desiya:7** (chapter 12, uncertain). The poet blesses the mother who keeps to virtue when victorious and when reduced to poverty, and bows to one abiding truth through changes in the fortunes of learning. She guards a book capable of good even as weapons and writings fall away, and her wealth keeps rising while plunderers take from her daily. Having established many faiths, she now awakens a desire for freedom.
- **bharathi:desiya:13** (chapter 13). The singer repeatedly calls a parrot close and supplies what it is to say about the Mother's ten royal attributes, from her name to her victory flag. Some answers locate her on the land, with Kashi for her city and the Ganga for her river. Others teach the bird how to recognize her rule by ear as well as by sight, down to the words sounded by her drum.
- **bharathi:desiya:18** (chapter 14). From the cool wind and green fields the singer turns to thirty crore mouths acclaiming the Mother and twice as many shoulders raised in her service. Who could call her powerless with that sight before them? The singer finds her in the strength of those shoulders, in devotion and in the goddesses worshipped in temples, then returns to water and fruit to hail the Mother who bears and protects the singers.
- **bharathi:desiya:24** (chapter 15, uncertain). The poet asks Fate whether the Tamil people can change with their surroundings and keep their dharma, or preserve their outward practices while decaying within. The Silappathikaram, the Kural and Kamban’s attempt to show the boundless through signs had convinced him the people could endure, and his faith held even through news of beatings, separation and deaths abroad. What shakes him is hearing two parties of leaders each prescribe a way to live and pronounce it closed, until Fate bids the people embrace goodness and knowledge from whoever shows them.
- **bharathi:desiya:30** (chapter 16, uncertain). The cry of freedom goes out by name to Paraiyar, Tiyar, Pulaiyar, Paravar, Kuravar and Maravar, then the singers say how all will live in this country, with skilled and blameless work, education and knowledge. They deny that caste fixes anyone’s place as a pauper or a slave. They vow to burn up the folly that demeans women and picture women and men living as equals once servile status gives way.
- **bharathi:desiya:36** (chapter 18, uncertain). An alarmed speaker asks his companions what they can do now that Tilak has stirred things up and even the boys have lost their fear. Titleholders go unregarded, an appeal to the government has proved useless, and the mention of imported cloth makes people seethe. Though he can still deride what they say, his refrain leaves his own side without an answer.
- **bharathi:desiya:41** (chapter 19). Bharathi wishes long life to the man who came to give life back to an impoverished India (1–4). He praises Gandhi for taking the care one owes even a person intent on one’s destruction into a politics entangled with killing and punishment (17–24). When he names the practice as non-cooperation, the blessing widens from one man to a wish that the world give up enmity (29–32).
- **bharathi:desiya:47** (chapter 20, uncertain). The sun is in the sky and its rays reach the eye. So too, the poet tells Lajapati, the men who expelled him can do little about his growing place in people’s thoughts. Remembering what Hiranyan’s son suffered for loving Narayanan, he asks who could be surprised at the troubles of those devoted to India.
- **bharathi:desiya:53** (chapter 21). The poet sees the women in the cane fields labour like oxen at an oil press and asks whether their tears will merely mingle with the soil. Wondering if they think of their mothers’ homes, he asks the wind to repeat what it heard them sob. He names sexual coercion in terms of the கற்பு the women are forced to lose and asks whether their dying without refuge can be allowed to continue even this instant, ending on Kali’s names.

The released Atlas remains at Wave 30. The mirror contains 1,382 text files.

### wave31-regrade · fresh grading of the sealed revised packets (unpublished)

Ten fresh external sessions regraded the five sealed song packets from `wave31-retry`. The 47 proposals, six control keys, 53 re-tag assignments, 2,264 primary Tamil lines and grader brief matched the prior revised attempt. The six original Astra High marker assignments supplied the same 53 readings from chapters 11–21, including 29 uncertain readings and 33 recorded source issues. This round changed no marking or grader brief.

| Measure | Fresh result |
|---|---|
| Jointly sound | 27/47 (57.4%) |
| Stricter grades | 27 sound, 20 weak, 0 forced, 0 wrong |
| Agreement | 35/47 identical grades, 35/47 on the sound boundary. Four-grade κ 0.391, sound κ 0.391. |
| Controls on the sound boundary | Opus 4/6, Gemini 5/6 (minimum 5/6 each) |
| Exact control grades | Opus 4/6, Gemini 5/6 |
| Sound splits | 12 sound/weak, 0 sound/forced or sound/wrong |
| Rolling κ | Pending. The candidate supplies 47/100 eligible proposals. Earlier failed attempts were excluded. |
| Packets below 0.5 sound κ | packet 1 (-0.125, 12 proposals), packet 3 (0.471, 12 proposals), packet 4 (0.035, 11 proposals). Undefined for packet 5 (0 proposals). |
| Independent song re-tags | 53. Voice κ 0.854, thinai κ undefined, claim-presence κ 0.843, school-tag Jaccard 0.706. |

Opus matched 4/6 control sound decisions. Five of six were required. The wave’s sound κ of 0.391 fell below 0.5. On these same five packets, the preceding attempt had 29/47 jointly sound and sound κ 0.409. Of the 29 links jointly accepted in the preceding round, 24 retained that verdict and five lost it. Three other links became jointly sound. The fresh graders both accepted the comparative sentence in ten of their twelve sound/weak disagreements. The fresh sound/weak splits have been copied to the contested queue with their wave, grader brief, exact packet block and both passages. The queue currently holds 12 entries. The project is on its first wave under the new tier and the 40-link batch threshold has not been reached. [Complete gate](../kg/themes/sangam_grading/wave31-regrade/gate.json) · [Scores](../kg/themes/sangam_grading/wave31-regrade/scores.json) · [Contested queue](../kg/themes/sangam_grading/contested/queue.json)

Opus graded two historical sound controls weak. In Thirumurai 11 1080 the speaker wonders whether leaves and buds will suffice beside a shower of celestial flowers. Purananuru 106 moves from a god accepting the erukkam flower to Pari’s duty toward humble petitioners. Opus accepted the observation about the offerings and questioned whether the proposed comparison maps the hymn onto patronage. Arutpa 4367 names the seated banyan teacher and then invites the dancer. Tiruvasagam 270 sets the teacher against the destroyer of three cities. Opus accepted the shared teacher and questioned how much the juxtaposed addresses in Arutpa establish about stillness and dance. Gemini also graded the banyan-teacher control weak. The historical keys remain in the audit. [Packet 1 Opus return](../kg/themes/sangam_grading/wave31-regrade/graded/packet_1.g1.json) · [Packet 4 Opus return](../kg/themes/sangam_grading/wave31-regrade/graded/packet_4.g1.json)

Opus 5.5 High and Gemini 4 Neon High ran five sessions each. The measured concurrency peaks were 3 and 3. Opus reported 331,895 tokens including cache writes and reads. Gemini reported 440,329 total tokens including thinking within output. Elapsed from preparing the wave to the last return was 15 min 21 s. Every return matched its client’s observed model, receipt hashes, sealed inputs and prescribed item order. The Atlas remains at 27,392 units and 17,955 links across 46 books. [Model receipts](../kg/themes/sangam_grading/wave31-regrade/models.json) · [Independent verification](../kg/themes/sangam_grading/wave31-regrade/regrade-verification.json)

#### Ten readings from the sealed marks

- **bharathi:desiya:3** (chapter 11). The speaker asks how his own mouth could fail to bless the land where his parents were happy and his forebears' thoughts took shape. He follows the mothers from their first babble through moonlit play to nursing children in their arms. The last return of the salute comes after the land has received the dust of their bodies.
- **bharathi:desiya:8** (chapter 12). Whose bow struck Lanka's demons, whose hand wrote the Vedas, and whose mouth spoke the Gita on the battlefield? The singer gives them all to Bharata Devi, calls Sakuntala's lion-playing child her child and identifies the Buddha's words as hers. At the end, Janaka's mind in burning Mithila and the poetry of the play Sakuntala belong to her too.
- **bharathi:desiya:14** (chapter 13, uncertain). The singer calls people to bow before the Mother's flag and look up at its inscription, then down the pole at the fighters ready to give their lives for it. Each contingent comes into view by name before சேர்ந்ததைக் காப்பது காணீர் (39) asks the onlookers to see what they do together. The blessing falls on the courage of the guards and on the flag they guard.
- **bharathi:desiya:19** (chapter 14, uncertain). The singer blesses the Mother whose cool waters, green groves and smiling speech give delight, then challenges anyone who would call her weak while countless arms bear weapons before her. She is strength in the shoulder and love in the heart. The last verb belongs to the singers themselves as they bow at the feet of the Mother who sustains their lives.
- **bharathi:desiya:23** (chapter 15). Rhythmic syllables lead into a wish for long life to “our Tamil,” a language whose fragrance the singers would have spread across the world of the seven seas. For a moment they address the world itself and then Tamil Nadu, bidding each shine as troubles pass. When they return to Tamil, they bless a language still growing as it comes to know all the sky has known.
- **bharathi:desiya:28** (chapter 16, uncertain). The singer asks when our thirst for freedom will be quenched, our attachment to servitude die and the fetters fall from our mother’s hands. Asking whether famine and sickness are the faithful’s portion, the singer appeals to the protector as a mother who could hardly push away her child. The final challenge is whether the one hailed as a champion owes those in his refuge the words “Fear not.”
- **bharathi:desiya:33** (chapter 17, uncertain). At the sight of Morley’s dance, Gokhale feels his heart flower and set a fruit. He wonders whether it will ripen, whether even a sound fruit will reach his hand, whether the monkey named Curzon will snatch it or the governing squirrel take a bite. Even if he gets it, can he swallow it?
- **bharathi:desiya:38** (chapter 18). Winch tells his listener he has planted the desire for freedom and threatens to put him in jail. His accusations credit the man with running a ship, emboldening poor people and showing those accustomed to service a way to learn a trade. At the mention of self-rule Winch asks if a little hare can do a lion’s work, then ends in first-person threats.
- **bharathi:desiya:43** (chapter 19, uncertain). When India, the mother who bore Rama and Gautama, has grown old and fallen into contempt, Naoroji vows to wipe away her tears or give up his life (1–12). Past eighty, he still works for her, fighting with truthful words and speaking gently even to those who disregard her cry (13–30). The poet asks that he live on, that those who wrong the country change their minds, and that sons like him be as numerous as stars (33–40).
- **bharathi:desiya:49** (chapter 20, uncertain). The poet tells his imprisoned friend that he will soon hear an extraordinary story about himself. The Vellalan who went into prison has returned as king of the Tamil people. From this imagined report the poet turns to his friend directly, bidding him undertake austerities before God and ask that his companions be endowed with generosity.

### Wave 31 · Bharathiyar national songs, accepted under the revised §4

The 53 poems in chapters 11–21 cover 2,264 printed lines. The six retry markers flagged 29 uncertain readings and recorded 33 source issues. The published marks reproduce that revision. Their 47 proposals earned 24 sound, 23 weak, zero forced and zero wrong when merged across all four votes. **24/47 (51.1%) entered the graph.** Sixteen other proposals received at least one sound vote and seven received four weak votes. The queue now holds 16 distinct proposals, each with its printed passages, four judgments and four reasons. [Publication decision](../kg/themes/sangam_grading/wave31-regrade/publication.json) · [Contested queue](../kg/themes/sangam_grading/contested/queue.json)

| Blind round | Jointly sound | Sound κ and four-grade κ | Active control decisions, Opus / Gemini | Exact active controls, Opus / Gemini | Severe splits |
|---|---:|---:|---|---|---:|
| First marking | 28/43 (65.1%) | 0.718 | 4/6 · 6/6 | 4/6 · 5/6 | 0 |
| Revised marking | 29/47 (61.7%) | 0.409 | 5/5 · 5/5 | 5/5 · 4/5 | 0 |
| Fresh regrade of the revision | 27/47 (57.4%) | 0.391 | 4/5 · 5/5 | 4/5 · 5/5 | 0 |

The first marking failed calibration. Both rounds on the revised marks passed after the owner retired the banyan-teacher control, Arutpa 4367 to Tiruvasagam 270. The original six-control keys and ballots remain available. Rolling sound κ is **0.5003 over 137 paired ratings** from the three independently graded rounds. They cover 89 distinct proposal texts. The warning threshold is below 0.5. On the revision, packet 1 had κ −0.200 and packet 4 had 0.120. On the fresh regrade, packets 1, 3 and 4 had −0.125, 0.471 and 0.035 respectively. Packet 5 contained only re-tags in both rounds. [First marking](../kg/themes/sangam_grading/wave31/section4-gate.json) · [Revision](../kg/themes/sangam_grading/wave31-retry/section4-gate.json) · [Regrade and pooled observations](../kg/themes/sangam_grading/wave31-regrade/section4-gate.json)

Nine Astra 6.2 High markers worked on the first marking and six fresh markers on the revision. Each of the three blind rounds used five high-effort Opus 5.5 sessions and five high-effort Gemini 4 Neon sessions. The revised round took 20 min 46 s through the last return, and the fresh regrade took 15 min 21 s. Applying the owner’s publication decision used those existing returns. The marking brief changed once, after the first attempt, to require evidence for the roles in a parallel, the shared feature of an image and the extra thought in a development. The grader brief stayed the same. Starting with Wave 32, the generator draws hidden controls first from the agreed Wave 29 comparison ballots and then from accepted waves. [Marker revision](song-marking-brief.md) · [Retry sessions](../kg/themes/sangam_grading/wave31-retry/models.json) · [Fresh sessions](../kg/themes/sangam_grading/wave31-regrade/models.json)

The poems introduced eleven concepts, covering motherland, freedom, common ownership, translation, equality, self-rule, unity, non-cooperation, republic, patriotism and exile. Bharathiyar now has 101 of 390 units marked. Its two accepted waves contain 78 proposals, 44 sound in the audit (56.4%) and 55 published links under their respective publication rules. The file census remains scheduled after §2.1. [Concept placements](../kg/themes/sangam_grading/wave31-retry/proposed-concepts.json) · [Printed line locations](../kg/themes/sangam_grading/wave31-retry/bharathi-source.json)

The Atlas contains 27,445 units and 17,979 links across 46 books, with zero dropped or unaudited edges. Twenty of the 24 new links cross group boundaries. All 2,264 new Tamil lines matched the source, all 9,944 previous audit grades and all 17,955 previous Atlas link grades matched the preceding release. The 13 data files total 56.15 MB. Chrome passed all 46 browser checks, including the published fruit echo, exclusion of all 23 withheld links, the three Methods rows, mobile navigation at 375px and Nilai’s English and Tamil labels. Mobile interaction used a pointer after a synthetic touch event timed out. Restoring the accepted marks, rebuilding and finishing the browser checks took 10 min 57 s. [Release verification](../kg/themes/sangam_grading/wave31-regrade/verified-release.json) · [Browser checks](../kg/themes/sangam_grading/wave31-regrade/browser/checks.json) · [Methods screenshot](../kg/themes/sangam_grading/wave31-regrade/browser/methods-wave-agreement.png) · [Nilai screenshot](../kg/themes/sangam_grading/wave31-regrade/browser/nilai-G0.png)

#### Ten readings of published links

1. **National song 1 and Purananuru 45.** The older poet reminds two rival rulers that whichever one loses, their own house will suffer defeat. Bharathiyar’s singers reckon kinship from birth in the same land. Their quarrel puts everyone’s future at stake.
2. **National song 5 and Kural 972.** The couplet begins with what people share at birth and leaves their deeds to distinguish them. The song offers one way of judging a deed. A person who helps another along the path of justice earns a claim to rank.
3. **National song 13 and Tiruvasagam 363.** Each singer asks a parrot to identify a royal mount. In the hymn the answer is a horse. Bharathiyar puts the horse into the question and lets the bird’s answer disclose the Mother’s lion.
4. **National song 16 and Kural 391.** The couplet asks what kind of conduct should follow learning. Bharathiyar lets his hearers recognize someone who praises books lavishly and lives at odds with their teaching.
5. **National song 24 and Kural 19.** In the couplet, giving and austerity depend on rain. Bharathiyar imagines a people surviving the decline of those two practices, then asks what could sustain them if wisdom failed as the sky can fail.
6. **National song 26 and Kural 968.** The couplet asks what bodily survival is worth when dignity gives way. Bharathiyar puts a posture to the question. Can people who have lost freedom go on earning their bread with folded hands?
7. **National song 28 and Prabandham 688–697.** Bharathiyar’s singer asks whether a protector could push away a child seeking reassurance. The Alvar imagines being just such a child, still crying for its mother’s grace even after being pushed away.
8. **National song 33 and Arutpa 3380.** Vallalar follows a fruit from the heart toward the speaker’s hand, where a monkey might seize it. Bharathiyar keeps the anxious succession of questions, gives the monkey Curzon’s name and introduces a governing squirrel that might take a bite.
9. **National song 40 and Kural 664.** The couplet separates saying what should be done from carrying it out. In the song people can name the very goods they call for while knowing little about how anyone would make them.
10. **National song 51 and Purananuru 330.** The older poem measures a defender’s achievement by the sea of men he holds back. In Bharathiyar’s address to Belgium the wave enters. His praise goes to those who stood in its way even as they fell.

### Wave 32 · Bharathiyar song chapters 22–49

#### Original control check

The 28 chapters contain 130 songs, including 77 Deiva songs, 40 Vinayagar songs, 11 miscellaneous songs and two autobiographical works. All 4,196 metrical lines matched the local printed Tamil. The markers flagged 48 uncertain readings and 62 source issues. The frozen packets contain 83 proposals, nine hidden controls and 130 independent re-tags per grader. The source check covered 184 endpoint occurrences with zero disqualifying findings. [Frozen packets](../kg/themes/sangam_grading/wave32/blind-inputs.json) · [Source findings](../kg/themes/sangam_grading/wave32/source-check.txt)

| Measure | Result |
|---|---|
| Jointly sound | 49/83 (59.0%). Zero proposals admitted. |
| Stricter grades | 49 sound, 33 weak, 1 forced, 0 wrong |
| Agreement on proposals | 64/83 exact and 65/83 on the sound boundary. Four-grade κ 0.465, sound κ 0.488. |
| Hidden controls | Opus 5/9 and Gemini 7/9 on the sound boundary. Minimum 8/9 each. Exact four-way matches were Opus 5/9 and Gemini 7/9. |
| Split decisions | 18 sound/weak, including 12 given sound by Gemini and six by Opus. Zero sound/forced or sound/wrong. The review queue holds 34 proposals. |
| Cumulative agreement from Wave 31 | Rolling sound κ is 0.4957 across 220 paired ratings. |
| Packet sound κ below 0.5 | 1 (0.118, 5 proposals), 4 (0.143, 8 proposals), 6 (0.286, 15 proposals), 9 (-0.235, 7 proposals). |
| Packet sound κ undefined | 11 (0 proposals), 12 (0 proposals), 13 (0 proposals), 14 (0 proposals). |
| Independent song re-tags | 130 songs. Voice κ 0.634, thinai κ 0.496, claim-presence κ 0.808, school-tag Jaccard 0.802. |

The two graders both accepted 49 proposals, both rejected 16 and split across the sound boundary on 18. Five controls came from links both readers had graded sound in Wave 29 and four from links both had graded weak. The packets reproduce the nine earlier link blocks and the same grader brief. Both readers now questioned the unprinted hermitage in one teaching sentence and the time of a pupil’s first lessons in another. Opus alone changed two more decisions, one in each direction. These four controls and both sets of reasons are recorded together. [Control review](../kg/themes/sangam_grading/wave32/gate-review.md) · [Original gate](../kg/themes/sangam_grading/wave32/initial-gate.json) · [Full scores](../kg/themes/sangam_grading/wave32/scores.json) · [Contested blocks and votes](../kg/themes/sangam_grading/wave32/contested.json)

Fifteen GPT-6.2-Astra High markers worked in parallel, followed by 14 Opus 5.5 High and 14 Gemini 4 Neon High sessions. Concurrency peaked at 3 Opus sessions and 3 Gemini sessions. Grading took 25 min 54 s. Wave preparation through the last return took 37 min 8 s. Opus reported 676,715 tokens including cache writes and reads. Gemini reported 942,152 total tokens, with thinking already included in output. Twelve marker clients reported 10,181,527 input tokens (9,620,992 cached) and 121,433 output tokens. The three native marker sessions exposed no token count. The original Opus packet 12 response included its requested count summary after a valid fenced ballot. The collector verified that original response and its hashes and extracted the ballot without an additional paid session. [Model receipts](../kg/themes/sangam_grading/wave32/models.json)

The song marking and grader briefs carried forward from Wave 31. The eight proposed concept placements are archived with the marks. The source review found four repeated lines between the autobiography and Gnana 20 and recorded the echo at autobiography 2.250 and Gnana 20.3. The complete-line screen found no Kural match. The source note for Vinayagar 19 gives both Tamil witnesses’ printed line numbers. [Archived chapters](../kg/themes/sangam_grading/wave32/marks) · [Concept placements](../kg/themes/sangam_grading/wave32/proposed-concepts.json) · [Reviewed recurrence](../kg/themes/sangam_grading/wave32/reviewed-recurrences.json)

The rebuilt Atlas contains 46 books, 27,445 units and 17,979 links. All 13 data shards and the link audit matched the Wave 31 release byte for byte. Chrome passed all 43 checks, including all 130 held poems and 83 proposals absent from the Atlas, the Wave 32 Methods row, 375-pixel navigation, and the Tamil and English labels in Nilai. [Verification](../kg/themes/sangam_grading/wave32/verified-hold.json) · [Browser checks](../kg/themes/sangam_grading/wave32/initial-browser/checks.json) · [Methods screenshot](../kg/themes/sangam_grading/wave32/initial-browser/methods-wave-agreement.png) · [Nilai screenshot](../kg/themes/sangam_grading/wave32/initial-browser/nilai-G0.png)

#### Supplementary calibration and release · 29 November 2026

Both graders reversed the earlier sound judgment on Arutpa Thani 1.27 with Tirumanthiram 331 and on Arutpa Thani 1.56 with Acharakkovai 97. The original control count was nine. Retiring the two pairs under §4 left Opus 5/7 and Gemini 7/7. The frozen 28 original ballots contain 166 individual votes on 83 proposals. Their bytes, including both reasons on each link, match the hashes recorded before the supplementary sessions. [Original votes](../kg/themes/sangam_grading/wave32/original-votes.json) · [Retirements and both reasons](../kg/themes/sangam_grading/wave32/gate.json)

Each reader received one fresh, unlabelled 12-link packet. Eight links had been graded sound by both readers in two earlier Wave 31 rounds and four had been graded weak by both twice. The sample and order came from the digest of the Wave 31 publication. Opus matched 12/12 on sound and 12/12 exactly. Gemini matched 12/12 on sound and 11/12 exactly. On national song 49 and Kural 613, Opus graded the link weak and Gemini graded it forced. The shared words were present, and both readers questioned whether the song established the couplet’s relation between exertion and helping others. Both passed the 11/12 sound threshold. The concurrent check took 3 min 59 s. Opus reported 55,251 tokens and Gemini 65,490. The complete wave used 15 Astra marker assignments and 15 independent sessions for each external grader. The marking and grader briefs carried forward. [Packet selection](../kg/themes/sangam_grading/wave32/calibration-check/selection.json) · [Grader receipts](../kg/themes/sangam_grading/wave32/calibration-check/models.json) · [Reasons on the exact-grade difference](../kg/themes/sangam_grading/wave32/calibration-check/review.md)

The accepted wave contributes 49 sound links, 34 of them across group boundaries. Its 18 sound/weak splits retain their original packet blocks and both reasons. The queue holds 34 distinct entries. The other 16 proposals were rejected by both readers. The 83 proposals have four-grade κ 0.465, sound κ 0.488 and joint sound 59.0%. The 12 supplementary controls add zero proposal ratings to the rolling κ of 0.4957 across 220 ratings. The source check covered 208 Tamil endpoint occurrences across all 15 packets. [Publication decision](../kg/themes/sangam_grading/wave32/publication.json) · [Queue](../kg/themes/sangam_grading/contested/queue.json) · [Supplementary source check](../kg/themes/sangam_grading/wave32/calibration-check/source-check.txt)

The rebuilt Atlas contains 46 books, 27,575 units and 18,028 links. The 9,991 prior audited proposal grades and 17,979 prior Atlas link grades were verified. All 13 data files matched their published copies. At 375 pixels, a long Tamil word in a link note on the autobiography initially pushed the page to 455 pixels. The link note now wraps, and Chrome measured a 360-pixel document inside the 375-pixel viewport. Chrome passed all 44 checks, including the 49 admitted links, absence of all 34 withheld proposals, the autobiographical echo opening Gnana 20, the Methods row and both languages in Nilai. [Release verification](../kg/themes/sangam_grading/wave32/verified-release.json) · [Browser results](../kg/themes/sangam_grading/wave32/browser/checks.json) · [Methods screenshot](../kg/themes/sangam_grading/wave32/browser/methods-wave-agreement.png) · [Nilai screenshot](../kg/themes/sangam_grading/wave32/browser/nilai-G0.png)

#### Ten readings from the released chapters

- **bharathi:deiva:3** (chapter 22). Velan raises his brows and a mountain crumbles. Valli speaks and he stands still as a tree. The onlooker follows these changes until Velan’s six shining faces and his raised hand give him joy.
- **bharathi:deiva:16** (chapter 24, uncertain). The singer praises the youth and beauty of an earthly maiden, asks Bhagavati for favour, then addresses the ruler of the worlds as the queen of the god of love. By the close the singer asks to belong to her.
- **bharathi:deiva:31** (chapter 27). The singer credits Kali with good and ill alike and asks her to guard him amid human falsehood. Once sunlight and moonlight have tested his powers of description, he asks for a heart joined to her and for the strength of a yali.
- **bharathi:deiva:45** (chapter 30, uncertain). Kannan’s commands sound like thunder, and the Gita falls as rain that keeps the land alive. The singers ask for grace to carry into their own acts the word first spoken to Partha.
- **bharathi:deiva:59** (chapter 33). Poverty has made the singer’s efforts seem like a lamp dropped into a well. In calling others to Tirumakal’s feet, the singer finds her in the cattle shed and in work that draws sweat, then asks the company to seat her in their tongues and minds.
- **bharathi:deiva:74** (chapter 36). The invitation to tend a fire also asks the company to grow love. The fire burns fear away without leaving ash. When milk, ghee, rice and fruit are laid before him, that same flame is a guest who eats.
- **bharathi:vinayagar:10** (chapter 39). The poet acknowledges the powers of renouncers. He gives still greater weight to devotees who feed people in need and pray that the woman and children of their household may live long.
- **bharathi:vinayagar:24** (chapter 42). Even the breaking of the cosmos gives the speaker nothing to fear. He counts food, companionship, song and Ganapati’s name among the things already here, then asks his own poor heart to take courage.
- **bharathi:palvagai:8** (chapter 47). The people addressed melt iron, press cane, dive for pearls, build houses and make clothes. By the time poets and dancers join their company, the singer can point to a deity visible in the people before him.
- **bharathi:suya_sarithai:2** (chapter 49, uncertain). The poet who says Sakti writes from within him asks people who call all life divine to recognise the wife beside them. Later Kullachami’s question about carrying rubbish turns the poet’s attention to what he carries inside.

### wave33 · bharathi chapters 50–69

159 units marked (28 uncertain), 66 links proposed.
Grades (strictest): 25 sound, 33 weak, 8 forced, 0 wrong (37.9% jointly sound).
Calibration: g1 7/7 exact and 7/7 on sound, g2 6/7 exact and 7/7 on sound. Agreement: kappa 0.604 on grade, 0.695 on sound.
Markers: gpt-6.2-astra high. Graders: g1 claude-opus-5-5 high, g2 gemini-4-neon-high high.
New concepts: none. Text problems: 47 (see chapter source_issues).

15 markers and 20 independent graders across 10 packets. Elapsed through publication checks 34 min 14 s.

The wave passed the pooled Section 4 gate.
Packets below the 0.5 sound κ threshold: packet_1 (0.474, 15 proposals).
Sound κ was undefined in packet_5 (0 proposals), packet_6 (0 proposals), packet_7 (0 proposals), packet_8 (0 proposals), packet_9 (0 proposals), packet_10 (0 proposals).
The mirror contains 1,382 text files. The file-by-file census is scheduled after the remaining §2.1 books.

#### Ten readings

- **bharathi:kuyil:1:1-16** (chapter 50). On a festival morning when the hunters stay away, the female cuckoo sits high in their usual hunting grove while the male cuckoos tremble and the gathered birds forget their morning duties.
- **bharathi:kuyil:2:1-30** (chapter 51). The cuckoo sings love's departure as death, then makes the ear hear a series of losses in the same three-line pattern, from the failure of a rhythm to the wilting that follows a young lover's departure.
- **bharathi:kuyil:3:51-75** (chapter 52). While the cuckoo's refrain fills the poet's heart like the sound of a veena, the other birds return and her voice turns to an appointment, the four days before it already stretching in her imagination to ten ages.
- **bharathi:kuyil:5:58-83** (chapter 54, uncertain). The monkey answers the cuckoo’s song by beating time and declaring his love, until the listening narrator throws his sword and loses sight of both animals.
- **bharathi:kuyil:9:247-262** (chapter 58). The woman and grove disappear together, and the narrator recognises his own room by his writing things before asking Tamil poets whether his imagining admits a Vedantic reading.
- **bharathi:panchali:1:445-460** (chapter 60, uncertain). Sakuni offers his nephew a way to bring the Pandavas to the gaming floor by inviting them to see a magnificent hall, and stakes his promise of their servitude on his own skill at dice.
- **bharathi:panchali:1:1139-1162** (chapter 63, uncertain). Dharuman finds a duty waiting in each moment for worm, king and beggar alike, then presses his brothers on the particular obligation a royal son owes his elders.
- **bharathi:panchali:2:547-566** (chapter 68, uncertain). Prepared to risk his life, the charioteer resolves to await an answer before summoning Panchali again and tells the court of her condition, while the king looks to the shaken Pandavas.
- **bharathi:panchali:2:815-830** (chapter 69). Vikarna puts Panchali’s question about what an enslaved man can still possess to the assembled kings, and some rise to denounce Shakuni, oppose her humiliation and warn of bloodshed in battle.
- **bharathi:panchali:2:975-998** (chapter 69). Arjuna swears to kill Karna in battle, and Panchali swears to leave her hair unbound until she has anointed it with the mingled blood of Dushasana and Duryodhana and bathed. The gods voice Om, the five elements testify to Dharman’s lordship, and the narrator ends by wishing the world joy.

Opus and Gemini agreed on sound for 56 of 66 proposals. Rolling sound κ is 0.5709 across 286 paired proposals. The Atlas gained 25 sound links, including 22 across group boundaries. The contested queue holds 44 entries, including 10 from this release. [Grading results](../kg/themes/sangam_grading/wave33/scores.json) · [Publication](../kg/themes/sangam_grading/wave33/publication.json) · [Release checks](../kg/themes/sangam_grading/wave33/verified-release.json)

The independent narrative re-tags gave κ 0.775 for the presence of a claim. On matched claims, κ was 0.835 for school and 0.828 for stance.

The rebuilt Atlas contains 46 books and 27,734 marked units. Chrome loaded all 12 group shards in 0.55 s. Nilai’s first graph beat displayed 1,059 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The marking and grader briefs carried forward. Reconciliation across the two narratives kept Karna and Krishna distinct and distinguished the Pandavas’ sacrifice from the dice assembly at Hastinapura. All 3,363 Tamil lines match the local primary editions. A search of 11,976 complete lines or consecutive four-word sequences from the Kural and Naladiyar found no exact verbal match. [Cast and source references](../kg/themes/sangam_grading/wave33/cast-review.json) · [Printed Tamil](../kg/themes/sangam_grading/wave33/bharathi-source.json) · [Verbal comparison](../kg/themes/sangam_grading/wave33/ethics-echo-screen.json)

Two section titles in the primary Tamil edition also appear in the modern translator’s volume. Packet validation checked the bibliographic titles against the printed Tamil headings. In the initial packet layout two packets exceeded 150,000 characters. Splitting complete entries brought the largest to 82,890 characters. The same 66 proposals, eight controls and 159 re-tags went to both models. Opus omitted one link from its first return on packet 1. Its fresh session graded all 18, and the first session’s usage is recorded separately. [Packet sizes](../kg/themes/sangam_grading/wave33/packet-layout.json) · [Independent session receipts](../kg/themes/sangam_grading/wave33/models.json)

The graph now preserves an explicit action by the narrator as an actor edge, with the cited form and line number. This also restores seven previously marked actions across five early epics. Narrative release verification checks the speaker, addressee, actors, event, claims and echoes against the public Atlas.

Both readers initially matched seven of eight controls on the sound decision. They agreed that the earth measures forbearance in Bharathiyar’s national song 9 and Arutpa 3845, and both found the figure too conventional to sustain this particular same-image link. Kural 151 offers another explicit example. The control was retired under §4. On the seven active controls Opus matched all seven exactly, and Gemini matched six exactly and all seven on sound. The 16 original control votes remain in the audit. [Both readers’ reasons](../kg/themes/sangam_grading/wave33/gate.json) · [Editorial review](../kg/themes/sangam_grading/wave33/control-retirements.json)

Opus’s packet 9 contained all 20 requested unit records, followed by the count summary requested in the epic grader brief. The reader initially rejected the trailing Markdown. Collection recovered the original signed response. Its structured records contain 16 claims, although the prose summary counted 17. The published counts use the individual records. [Packet 9 ballot](../kg/themes/sangam_grading/wave33/graded/packet_9.g1.json)

### wave34-pilot · avvaiyar chapters 1, 8, 13, 16

67 units marked (13 uncertain), 31 links proposed.
Grades (strictest): 16 sound, 15 weak, 0 forced, 0 wrong (51.6% jointly sound).
Calibration: g1 3/3 exact and 3/3 on sound, g2 3/3 exact and 3/3 on sound. Agreement: kappa 0.459 on grade, 0.459 on sound.
Markers: gpt-6.2-astra high. Graders: g1 claude-opus-5-5 high, g2 gemini-4-neon-high high.
New concepts: none. Text problems: 5 (see chapter source_issues).

4 markers and 6 independent graders across 3 packets. Elapsed through publication checks 16 min 8 s.

The wave passed the pooled Section 4 gate.
Packets below the 0.5 sound κ threshold: packet_1 (0.459, 31 proposals).
Sound κ was undefined in packet_2 (0 proposals), packet_3 (0 proposals).
The mirror contains 1,382 text files. The file-by-file census is scheduled after the remaining §2.1 books.

#### Ten readings

- **avvaiyar:aathichudi:7** (chapter 1). The saying forbids treating either numbers or letters with contempt.
- **avvaiyar:aathichudi:9** (chapter 1). The saying puts giving alms before taking one's own meal.
- **avvaiyar:aathichudi:15** (chapter 1, uncertain). The hearer is told to bend like the letter ங.
- **avvaiyar:kondrai_vendhan:22** (chapter 8). Measured against the goods one has in hand, learning is one's true possession.
- **avvaiyar:kondrai_vendhan:26** (chapter 8, uncertain). The saying appears to make freedom from childlessness an honour to a family line.
- **avvaiyar:nalvazhi:17** (chapter 13, uncertain). The verse asks what riches blaming a god can bring while one's own harmful deed stands, and whether an empty pot will boil over today for someone who gave nothing then.
- **avvaiyar:nalvazhi:22** (chapter 13). Addressing those who have worked hard for money and buried it, the speaker asks who will enjoy that very money once their life has left its nest.
- **avvaiyar:moodurai:16** (chapter 16). The heron at the sluice lets fish pass until a large one comes, a warning to anyone who takes a self-restrained person for a fool and thinks to get the better of them.
- **avvaiyar:moodurai:23** (chapter 16). The angry base person is compared to a split in stone, others to a split in gold, while the anger of the worthy disappears like the mark an arrow makes in water.
- **avvaiyar:moodurai:30** (chapter 16). Even when someone keeps doing them harm to the point of death, the wise protect that person as far as they can, like a tree that continues to shelter the people cutting it with its cool shade.

Opus and Gemini agreed on sound for 23 of 31 proposals. Rolling sound κ is 0.5587 across 317 paired proposals. The Atlas gained 16 sound links, including 3 across group boundaries. The contested queue holds 52 entries, including 8 from this release. [Grading results](../kg/themes/sangam_grading/wave34-pilot/scores.json) · [Publication](../kg/themes/sangam_grading/wave34-pilot/publication.json) · [Release checks](../kg/themes/sangam_grading/wave34-pilot/verified-release.json)

The blind ethics re-tags gave κ 0.652 for domain. The Jaccard index for marked list items was 0.683.

The rebuilt Atlas contains 47 books and 27,801 marked units. Chrome loaded all 12 group shards in 0.55 s. Nilai’s first graph beat displayed 1,068 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for avvaiyar song frame.

The four chapters cover 19 Aathichudi units, 19 Kondrai Vendhan units, 14 Nalvazhi venbas and 15 Moodurai venbas. Both local copies of the Tamil base edition reproduce all 155 lines exactly. The edition prints 11 beside Nalvazhi 10, outside this pilot. [Primary witness](../kg/themes/sangam_grading/wave34-pilot/avvaiyar-source.json)

The pilot used the existing Avvaiyar addendum and ethics grader brief. Atlas release checks compare the audience for each saying, list items in their printed order, count words, and historical norms with the chapter marks.

### wave35 · Avvaiyar · gate failed

Six chapter markers marked 207 units, covering 337 lines. They recorded 35 uncertain readings and 5 source issues. The stricter grades were 46 sound, 32 weak, 0 forced, 0 wrong. Both graders accepted 46 of 78 proposals (59.0%). The failed gate admitted zero links. 12 sound/weak splits were logged for the owner, bringing the queue to 64.

On the sound line Opus matched 8/8 controls and Gemini 6/8. Four-way matches were 7/8 and 4/8. The wave’s sound κ was 0.6541 and grade κ 0.6541. Rolling sound κ was 0.5765 across 395 proposal pairs. There were 0 severe proposal splits and 0 control retirements.

16 independent high-effort provider sessions graded 8 packets in 21 minutes from the start of marking. For 207 independent ethics re-tags, domain κ was 0.6680, historical-norm κ 0.6800, and list-item Jaccard 0.3906. [Gate](../kg/themes/sangam_grading/wave35/gate.json) · [Votes and retags](../kg/themes/sangam_grading/wave35/scores.json) · [Contested pairs](../kg/themes/sangam_grading/wave35/contested.json)

- **bharathi:desiya:31 → kural:1033** (parallel_domain, keyed weak). Opus graded it forced. The teaches makes உழவுக்கும் தொழிலுக்கும் வந்தனை செய்வோம் a redirection of the couplet's தொழுதுண்டு. But the couplet's bow is the dependent's bow to a provider in return for food, and Bharathi's வந்தனை is homage to work. The figures do not correspond either. The couplet's foil is the subordinate who bows, while Bharathi's foil is the idle eater (வீணில் உண்டுகளித் திருப்போர்) whom others serve. Only the shared honour of farming connects the two verses. Gemini graded it sound. Kural 1033 contrasts உழுதுண்டு with dependent bowing (தொழுதுண்டு பின்செல் பவர்) in classical agrarian ethics, while Bharathi 31 moves the honour of farming and labour into a collective song of emancipation. Redirecting homage to labour itself (உழவுக்கும் தொழிலுக்கும் வந்தனை செய்வோம்) and refusing to toil for idlers (வீணருக்கு உழைத்துடலம் ஓய மாட்டோ ம்) makes the parallel-domain shift specific and illuminating.
- **bharathi:desiya:20 → silappathikaram:nool_katturai:1-18** (parallel_domain, keyed weak). Opus graded it weak. The real link is the boundary. The epic has குமரி வேங்கடம் … தண்டமிழ் வரைப்பில், and the song has குமரிஎல்லை … மாலவன் குன்றம். The song also names the epic itself (சிலப்பதி காரமென்றோர் மணியாரம்). The teaches passes over the boundary and sets the mirror simile (ஆடிநல் நிழலின் நீடிருங் குன்றம்) against the necklace. That contrast is true but loose, because the mirrored hill is not the Tamil land. The relation is better described as the song developing the epic's self-placement. Gemini graded it sound. Both frame the Tamil land by the same traditional bounds (குமரி வேங்கடங் ... றண்டமிழ் வரைப்பிற் vs குமரிஎல்லை -வட மாலவன் குன்றம்) and invoke the Silappathikaram. Pairing the epic's literary colophon (holding up its matter like a mirror showing a hill, ஆடிநல் நிழலின் நீடிருங் குன்றம்) with Bharathi's nationalist praise-song (treating சிலப்பதிகாரம் itself as a மணி யாரம் crafted by Tamil Nadu) shows a clear reversal across domains.

#### Ten readings

- **avvaiyar:aathichudi:20** (chapter 2). The saying calls on a child to care for father and mother alike.
- **avvaiyar:aathichudi:64** (chapter 4). The saying asks the listener to keep what comes from long ago in mind.
- **avvaiyar:aathichudi:92** (chapter 6). The saying warns its hearer against taking a stand at the battlefront.
- **avvaiyar:kondrai_vendhan:48** (chapter 9, uncertain). The printed wording makes good company a cause of distress.
- **avvaiyar:kondrai_vendhan:63** (chapter 10, uncertain). The saying groups eating flesh, killing and theft as three things to shun.
- **avvaiyar:kondrai_vendhan:73** (chapter 10). A wooden ship cannot sail without its navigator, the saying declares.
- **avvaiyar:nalvazhi:0** (chapter 12). The speaker promises the elephant-faced jewel a mixture of milk, clear honey, syrup and pulses, and asks in return for the threefold Tamil of the Sangam.
- **avvaiyar:nalvazhi:10** (chapter 12). Year after year of weeping and rolling on the ground cannot bring the dead back, and the speaker includes everyone in the same journey and urges giving and eating while life lasts.
- **avvaiyar:nalvazhi:38** (chapter 14, uncertain). The verse calls the abiding state beyond saying good or bad, I or self, no or yes the reality itself, and closes with an image of seeking where something has gone from the body.
- **avvaiyar:moodurai:7** (chapter 15). As the water lily reaches the measure of its water, the verse measures fine understanding by the books one has studied, present wealth by earlier austerity, and character by lineage.

For the retry, the Avvaiyar addendum asks markers to name the wording in a single saying that contributes to a pairing and to account for the close of each venba. The ethics grader brief now explains how to assess that wording in an unenumerated saying and how to check the proposed relation across domains. Both editions of the briefs and all original grades are preserved. The same eight control blocks and keys carry forward. The owner’s contested pairs are excluded from the retry.

### wave35-retry · avvaiyar chapters 2–7, 9–12, 14–15

207 units marked (42 uncertain), 83 links proposed.
Grades (strictest): 50 sound, 32 weak, 0 forced, 1 wrong (60.2% jointly sound).
Calibration: g1 7/7 exact and 7/7 on sound, g2 5/7 exact and 6/7 on sound. Agreement: kappa 0.314 on grade, 0.337 on sound.
Markers: gpt-6.2-astra high. Graders: g1 claude-opus-5-5 high, g2 gemini-4-neon-high high.
New concepts: aravaattal, manpariththal, meekaaman, munaimugam, thonmai. Text problems: 11 (see chapter source_issues).

6 markers and 14 independent graders across 7 packets. Elapsed through publication checks 19 min 28 s.

The wave passed the pooled Section 4 gate.
Packets below the 0.5 sound κ threshold: packet_1 (0.083, 28 proposals), packet_3 (0.351, 27 proposals).
Sound κ was undefined in packet_4 (0 proposals), packet_5 (0 proposals), packet_6 (0 proposals), packet_7 (0 proposals).
The November 29 scope decision defers the file census and makes Tholkappiyam the final book.

#### Ten readings

- **avvaiyar:aathichudi:20** (chapter 2). The saying calls on a child to care for father and mother alike.
- **avvaiyar:aathichudi:64** (chapter 4). The saying asks the listener to keep what comes from long ago in mind.
- **avvaiyar:aathichudi:92** (chapter 6). The saying warns its hearer against taking a stand at the battlefront.
- **avvaiyar:kondrai_vendhan:48** (chapter 9, uncertain). As printed, the saying says that good association brings distress.
- **avvaiyar:kondrai_vendhan:63** (chapter 10, uncertain). On a dietary reading of the first word, the saying groups flesh, killing and theft as things to shun.
- **avvaiyar:kondrai_vendhan:73** (chapter 10). A wooden ship cannot sail without its navigator, the saying declares.
- **avvaiyar:nalvazhi:0** (chapter 12). The speaker promises the elephant-faced jewel a mixture of milk, clear honey, syrup and pulses, and asks in return for the threefold Tamil of the Sangam.
- **avvaiyar:nalvazhi:10** (chapter 12). Asking mourners whether years of tears and rolling on the ground will bring the dead back, the speaker says that we too must go that way and urges giving and eating while we live.
- **avvaiyar:nalvazhi:38** (chapter 14, uncertain). The verse calls what abides when the distinctions of good and bad, I and self, no and yes fall away reality itself, then speaks of a body and a search whose object is hard to identify.
- **avvaiyar:moodurai:7** (chapter 15). As the water lily reaches the measure of its water, the verse measures fine understanding by the books one has studied, present wealth by earlier austerity, and character by lineage.

Opus and Gemini agreed on sound for 61 of 83 proposals. Rolling sound κ is 0.5405 across 478 paired proposals. The Atlas gained 50 sound links, including 5 across group boundaries. The contested queue holds 86 entries, including 22 from this release. [Grading results](../kg/themes/sangam_grading/wave35-retry/scores.json) · [Publication](../kg/themes/sangam_grading/wave35-retry/publication.json) · [Release checks](../kg/themes/sangam_grading/wave35-retry/verified-release.json)

The blind ethics re-tags gave κ 0.838 for domain. The Jaccard index for marked list items was 0.475.

The rebuilt Atlas contains 47 books and 28,008 marked units. Chrome loaded all 12 group shards in 0.63 s. Nilai’s first graph beat displayed 1,078 dots with zero label collisions. All edge files had zero unaudited links. The run’s `browser/` directory holds the checks and screenshot.

The published material provided no example for avvaiyar song frame.

The remaining 207 units contain 91 Aathichudi sayings, 73 Kondrai Vendhan units, 27 Nalvazhi units and 16 Moodurai units. The base edition and the extracted text agree on all 337 lines. The edition prints 11 beside two consecutive Nalvazhi venbas. The first retains number 10 in the graph. In Kondrai Vendhan 48, the pairing of நல்லிணக்கம் with அல்லல் படுத்தும் leaves the reading uncertain. [Primary witness](../kg/themes/sangam_grading/wave35-retry/avvaiyar-source.json)

The re-marked chapters record 72 enumerated items and 28 historical norms. Aathichudi 64 places தொன்மை under learning because the saying asks its hearer to remember what came before. முனைமுகம், the battlefront in Aathichudi 92, is under war. மீகாமன், the ship’s navigator in Kondrai Vendhan 73, is under work. Aathichudi 23 and 25 add two phrases for acts the speaker prohibits, taking land and making a snake dance. [Concept evidence](../kg/themes/sangam_grading/wave35-retry/terms-review.json)

The revised ethics briefs ask what a particular word adds in a one-line saying. The first round remains on record. The retry used all eight original control passages. Of the 64 pairs in the owner’s queue, seven were proposed again. Their removal before packet preparation kept them out of the new grading. [Screening record](../kg/themes/sangam_grading/wave35-retry/contested-screen.json)

Both graders marked Bharathi’s song for the Pallar dancers and Kural 1033 sound. The Kural describes people who bow for food. The singers direct their homage to farming and labour. Both readers found the change of subject and recipient in the Tamil. The pair had been a weak control and was retired. The first round’s votes and both sets of reasons remain available. [Reversal and scores](../kg/themes/sangam_grading/wave35-retry/gate.json)

### Wave 36 pilot · Tholkappiyam chapters 1, 2, 24 and 46 · original review

Four high-effort Astra markers covered the prefatory payiram in chapter 1, Eluttu 1.1–17 in chapter 2, Col 1.1–21 in chapter 24 and Porul 1.1–20 in chapter 46. These are **59 units and 136 primary Tamil lines**. The chapter checks passed. Markers flagged eight uncertain readings, three in Eluttu, two in Col and three in Porul. They recorded zero source issues and introduced zero concepts. The earlier 100-verse pilot applied the same frame to poems from five literary books. This pilot reads the grammar’s own text. [Primary locations](../kg/themes/sangam_grading/wave36-pilot/tholkappiyam-source.json) · [Source checks](../kg/themes/sangam_grading/wave36-pilot/source-check.txt)

Claude Opus 5.5 and Gemini 4 Neon each received three sealed packets in fresh high-effort sessions. Part B contained the numbered Tamil and the iyal title. Each grader supplied an independent English reading and a full set of tags for every unit, giving **59 paired units and 118 external unit judgments**. The six returned files match their original provider responses and the output digests in the corresponding receipts. The work began on 29 November 2026 at 21:40:26 UTC. Grading ran from 21:43:28 to 21:47:26 UTC, just under four minutes of wall time. Scoring finished at 21:47:52 UTC, 7 minutes 25 seconds after the recorded start. [Packet seals](../kg/themes/sangam_grading/wave36-pilot/blind-inputs.json) · [Six receipts and timings](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

| Packet | Frame units per reader | Literary controls | Opus exact | Gemini exact |
|---|---:|---:|---:|---:|
| 1 | 20 | 1 | 1/1 | 1/1 |
| 2 | 20 | 1 | 1/1 | 1/1 |
| 3 | 19 | 1 | 1/1 | 1/1 |

Both readers matched **3/3** historical grades exactly and **3/3** sound-boundary decisions. Each control reproduced a complete passage pair agreed on in both Wave 31 rounds. Literary proposals and paired literary proposals both numbered zero, so the joint literary sound percentage and both literary kappas are undefined. The pilot contributes zero additional proposal ratings to the rolling pool. The last accepted calculation remains 478 paired ratings and sound κ 0.5405. [Pilot scores](../kg/themes/sangam_grading/wave36-pilot/scores.json) · [Last accepted rolling calculation](../kg/themes/sangam_grading/wave35-retry/gate.json)

#### Frame agreement

All three readers classified the payiram as puram praise in paadaan and all 58 technical rules as neither. The marker called the preface a native fit. Both graders selected an extended fit and tagged pride grounded in கல்வி and புகழ்மை, learning and renown. The marker and Gemini read the bounds from Venkatam to Kumari as a setting. Opus left the setting empty. Gemini also tagged ஆராய்ச்சி, investigation, in the preface. [Paired scores and field counts](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

| Field | Marker / Opus κ | Marker / Gemini κ | Opus / Gemini κ | Exact Opus / Gemini |
|---|---:|---:|---:|---:|
| Akam or puram | 1.000 | 1.000 | 1.000 | 59/59 |
| Native, extended or absent frame fit | 0.496 | 0.496 | 1.000 | 59/59 |
| Thinai | 1.000 | 1.000 | 1.000 | 59/59 |
| First visible feeling | 0.000 | 0.000 | 1.000 | 59/59 |
| Presence of setting, mutal | 0.000 | 1.000 | 0.000 | 58/59 |
| Presence of a comparison | 0.792 | 0.487 | 0.659 | 58/59 |

Seven categorical fields had a single shared value across all 59 units. Uri was null, uyir_mey was absent, and every reader marked negated mutal, karu, iraicchi, kurippu and ullurai absent. The historical frame scorer assigns κ 1 to perfect single-category agreement. These seven fields had no positive cases for distinguishing readers’ classifications. [Scoring conventions and counts](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

Opus and Gemini agreed on the set of visible feelings and their causes in all 59 units, with the payiram providing the sole positive case. Both found an explicit comparison in Eluttu 1.2. For Eluttu 1.7 Opus read the blink and finger snap as a comparison of durations. Gemini read them as a definition of the unit of time. At Porul 1.18 both read அன்ன as a reference back to the preceding rule, where the marker recorded a comparison. For both comparison basis and comparison type, the graders’ mean Jaccard was 58/59 (0.983). Fifty-seven units had empty sets on both ballots. Across the two units where either grader supplied a comparison, the mean was 0.500. [Set metrics and denominators](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

#### Ten readings checked against the primary Tamil

These ten editorial summaries were recorded while the pilot was held. They are archival reading samples. The accepted release below records which English reading fields qualified for publication. The packet coordinates give the packet number and the item’s position in Part B. Edition lines refer to the body of Project Madurai pmuni0100. [Edition and unit coordinates](../kg/themes/sangam_grading/wave36-pilot/tholkappiyam-source.json)

| Unit | Chapter | Packet / item | Edition lines | Reading |
|---|---:|---:|---:|---|
| `tholkappiyam:payiram` | 1 | 2 / 20 | 43–57 | The preface places Tamil speech between Venkatam and Kumari. வழக்கும் செய்யுளும் names usage and verse as the author’s starting points. He examines letters, words and subject matter, consults earlier books, and presents his work before the teacher of Atankotu at the Pandyan assembly. |
| `tholkappiyam:eluttu:1:2` | 2 | 1 / 18 | 69–72 | The shortened i, shortened u and aytam are grouped as three dependent forms. எழுத்து ஓரன்ன likens them to letters. The marker flagged uncertainty about which property they share. |
| `tholkappiyam:eluttu:1:7` | 2 | 3 / 19 | 88–89 | கண் இமை and நொடி give a reader two ways to gauge a māttirai of sound, by a blink of the eye or a snap of the fingers. |
| `tholkappiyam:eluttu:1:10` | 2 | 1 / 10 | 97 | A vowel retains its nature when it joins a consonant. உயிர் and மெய் name the two classes of letters in this rule. |
| `tholkappiyam:eluttu:1:15` | 2 | 1 / 1 | 108 | புள்ளியொடு நிலையல் identifies the dot as a feature of a consonant standing in its own written form. |
| `tholkappiyam:col:1:14` | 24 | 2 / 6 | 1617 | A question can itself answer a question. எதிர் makes the second question’s place in the exchange decisive. |
| `tholkappiyam:col:1:18` | 24 | 2 / 9 | 1628–1629 | The rule assigns to verse the use of a qualifying word that singles out no contrasting kind. இனச் சுட்டு identifies the distinction the qualifier would ordinarily make. |
| `tholkappiyam:porul:1:4` | 46 | 1 / 15 | 2737–2738 | The rule defines mutal through two things, நிலம் and பொழுது, land and time. It describes the category itself. |
| `tholkappiyam:porul:1:14` | 46 | 2 / 5 | 2757–2759 | The learned allow features of different thinais to mingle. The second clause places a limit on that permission by saying the lands themselves do not merge. |
| `tholkappiyam:porul:1:16` | 46 | 2 / 7 | 2761–2763 | Union, separation, waiting, lament and lovers’ quarrelling count as uri. அவற்றின் நிமித்தம் includes the occasions that give rise to those five situations. |

The initial gate returned `incomplete` at the zero-proposal check. The literary queue held 86 contested links. The owner subsequently specified the three-reader field rule in `f48dbf6`. These measurements document the original hold and the six ballots used to resolve it. [Original gate](../kg/themes/sangam_grading/wave36-pilot/initial-gate.json) · [Original scores](../kg/themes/sangam_grading/wave36-pilot/initial-scores.json) · [Verified review](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

<!-- frame-release wave36-pilot -->
### wave36-pilot · Tholkappiyam chapters 1–2, 24, 46 · accepted

59 units in 4 chapters (1–2, 24, 46), 136 primary Tamil lines (payiram 1, eluttu 17, col 21, porul 20). Markers flagged 8 uncertain units and recorded 0 source-issue entries. [Primary Tamil and edition locations](../kg/themes/sangam_grading/wave36-pilot/tholkappiyam-source.json) · [Source checks](../kg/themes/sangam_grading/wave36-pilot/source-check.txt)

4 marker sessions used gpt-6.2-astra (high effort). claude-opus-5-5 (g1, high effort) and gemini-4-neon-high (g2, high effort) returned 6 sealed ballots over 3 packets. Each reader tagged every unit. Independent grading ran from 2026-11-29 21:43:28 UTC to 2026-11-29 21:47:26 UTC (3 min 58 s). From the recorded marking start at 2026-11-29 21:40:26 UTC to the last returned ballot took 6 min 59 s. Scoring completed 7 min 25 s after marking began. [Provider models and receipts](../kg/themes/sangam_grading/wave36-pilot/models.json)

g1 matched 3/3 controls exactly and 3/3 at the sound boundary. g2 matched 3/3 controls exactly and 3/3 at the sound boundary. The wave proposed zero literary links. Joint literary sound, grade κ and sound κ are undefined. [Sealed packet scores and controls](../kg/themes/sangam_grading/wave36-pilot/scores.json) · [Exact and Cohen κ for every field](../kg/themes/sangam_grading/wave36-pilot/gate.json) · [Published field masks](../kg/themes/sangam_grading/wave36-pilot/publication.json)

The three readers agreed on 1,395/1,534 individual field values. The release withholds 139 values. Each of the 59 units has 26 decisions. 0 units have all fields public, 59 have some, and 0 have none. Of the admitted values, 179 are nonempty and 1,216 are explicit nulls, empty sets or empty strings. The graph publishes 0/59 English reading fields and omits the remaining 59. Tholkappiyam now has 59/1,603 frame units in 4/76 chapters, with 1,395 published and 139 withheld fields across accepted waves. The Atlas has 28,008 literary units and 18,119 literary links. [Field-level release](../kg/themes/sangam_grading/wave36-pilot/publication.json)

The literary queue holds 86 pairs. The frame queue holds 139 unit/field entries, including 139 from this wave. [Literary contested queue](../kg/themes/sangam_grading/contested/queue.json) · [Withheld frame fields](../kg/themes/sangam_grading/contested/frame-queue.json)

Release verification passed. Browser checks passed 77/77 applicable checks in 7.88 seconds. 2 inapplicable checks were recorded (tholkappiyam song frame, avvaiyar song frame). [Release verification](../kg/themes/sangam_grading/wave36-pilot/verified-release.json) · [Browser checks](../kg/themes/sangam_grading/wave36-pilot/browser/checks.json)

The original marker and grader briefs accompanied the sealed pilot. The owner subsequently specified field-by-field unanimity and a separate grammar calibration gate in section 4. The original ballots were reused. [Marker brief](../kg/themes/sangam_grading/wave36-pilot/briefs/tholkappiyam-tagging-brief.md) · [Grader brief](../kg/themes/sangam_grading/wave36-pilot/briefs/tholkappiyam-grader-brief.md) · [Owner’s rule](astra-brief.md#4-models-and-the-quality-bar)

The ten primary-text readings and the original hold are preserved above. Their editorial summaries are archival samples. The release admitted 0/59 English reading fields. [Original pilot review](../kg/themes/sangam_grading/wave36-pilot/verified-frame-review.json)

Continue with the 72 remaining grammar chapters (3–23, 25–45, 47–76) under the owner’s field rule.
<!-- end frame-release wave36-pilot -->

<!-- frame-release wave37 -->
### wave37 · Tholkappiyam chapters 3–23, 25–43 · accepted

864 units in 40 chapters (3–23, 25–43), 1,875 primary Tamil lines (eluttu 466, col 398). Markers flagged 125 uncertain units and recorded 9 source-issue entries. [Primary Tamil and edition locations](../kg/themes/sangam_grading/wave37/tholkappiyam-source.json) · [Source checks](../kg/themes/sangam_grading/wave37/source-check.txt)

25 marker sessions used gpt-6.2-astra (high effort). claude-opus-5-5 (g1, high effort) and gemini-4-neon-high (g2, high effort) returned 88 sealed ballots over 44 packets. Each reader tagged every unit. Independent grading ran from 2026-11-29 23:14:48 UTC to 2026-11-29 23:44:37 UTC (29 min 49 s). From the recorded marking start at 2026-11-29 23:08:01 UTC to the last returned ballot took 36 min 36 s. [Provider models and receipts](../kg/themes/sangam_grading/wave37/models.json)

g1 matched 4/4 controls exactly and 4/4 at the sound boundary. g2 matched 4/4 controls exactly and 4/4 at the sound boundary. The wave proposed zero literary links. Joint literary sound, grade κ and sound κ are undefined. [Sealed packet scores and controls](../kg/themes/sangam_grading/wave37/scores.json) · [Exact and Cohen κ for every field](../kg/themes/sangam_grading/wave37/gate.json) · [Published field masks](../kg/themes/sangam_grading/wave37/publication.json)

The three readers agreed on 20,038/22,464 individual field values. The release withholds 2,426 values. Each of the 864 units has 26 decisions. 0 units have all fields public, 864 have some, and 0 have none. Of the admitted values, 2,589 are nonempty and 17,449 are explicit nulls, empty sets or empty strings. The graph publishes 0/864 English reading fields and omits the remaining 864. Tholkappiyam now has 923/1,603 frame units in 44/76 chapters, with 21,433 published and 2,565 withheld fields across accepted waves. The Atlas has 28,008 literary units and 18,119 literary links. [Field-level release](../kg/themes/sangam_grading/wave37/publication.json)

The literary queue holds 86 pairs. The frame queue holds 2,565 unit/field entries, including 2,426 from this wave. [Literary contested queue](../kg/themes/sangam_grading/contested/queue.json) · [Withheld frame fields](../kg/themes/sangam_grading/contested/frame-queue.json)

Release verification passed. Browser checks passed 77/77 applicable checks in 8.9 seconds. 2 inapplicable checks were recorded (tholkappiyam song frame, avvaiyar song frame). [Release verification](../kg/themes/sangam_grading/wave37/verified-release.json) · [Browser checks](../kg/themes/sangam_grading/wave37/browser/checks.json)

The archived marker and grader briefs match the files used in wave36-pilot. [Marker brief](../kg/themes/sangam_grading/wave37/briefs/tholkappiyam-tagging-brief.md) · [Grader brief](../kg/themes/sangam_grading/wave37/briefs/tholkappiyam-grader-brief.md) · [Owner’s rule](astra-brief.md#4-models-and-the-quality-bar)

#### Readings from the primary source

The 10 readings below are stratified by source position. A marker sample quotes the archived marker’s reading when the three readers supplied different wording. The Atlas publishes a reading only on exact three-reader agreement.

| Source unit | Chapter | Packet / item | Edition body lines | Status of reading | Reading |
|---|---:|---:|---:|---|---|
| `tholkappiyam:eluttu:1:18` | 3 | 43 / 14 | 117 | Marker sample · reading withheld | In a consonant–vowel combination the vowel sounds after the consonant. |
| `tholkappiyam:eluttu:4:11` | 7 | 35 / 9 | 419–420 | Marker sample · reading withheld | The six case suffixes named here are ஐ, ஒடு, கு, இன், அது and கண். |
| `tholkappiyam:eluttu:7:7` | 11 | 26 / 14 | 775–776 | Marker sample · reading withheld | சாவ, a participle of the செய pattern, may lose its final வகரம். |
| `tholkappiyam:eluttu:8:10` | 15 | 17 / 7 | 1049–1051 | Marker sample · reading withheld | In verse, the word விண் for the sky may take the linker அத்து when an expression of action follows. |
| `tholkappiyam:eluttu:8:106` | 19 | 6 / 17 | 1307 | Marker sample · reading withheld | All verbal nouns ending in ள் follow the verbal-noun joining pattern. |
| `tholkappiyam:col:1:35` | 25 | 32 / 12 | 1681–1682 | Marker sample · reading withheld | Whatever the item asked about, if the answer takes the form ‘there is nothing except …’, one names a different item from the one in question. |
| `tholkappiyam:col:4:12` | 30 | 1 / 18 | 1980 | Marker sample · reading withheld | The remaining consonant endings do not admit the vocative. |
| `tholkappiyam:col:6:28` | 35 | 41 / 14 | 2250–2251 | Marker sample · reading withheld | The remaining expressions can occur with all five gender-number classes as the grammatical person permits. |
| `tholkappiyam:col:8:25` | 39 | 31 / 18 | 2465 | Marker sample · reading withheld | நளி can also signify density or compactness. |
| `tholkappiyam:col:9:23` | 43 | 43 / 4 | 2624–2628 | Marker sample · reading withheld | Compound meaning conventionally rests on the first word, on the last, on both together, or on a word outside the expression. |

Wave 38’s 32 chapters (44–45, 47–76) have passed marking validation. Seal their packets with the current controls and collect Opus and Gemini’s blind returns. Then verify and commit Wave 38, write the Stage 4 report and check the final Atlas.
<!-- end frame-release wave37 -->

### Wave 38 · Gemini usage limit

At 00:09 UTC on 30 November 2026 (4:09 p.m. Pacific on 29 November), Antigravity reported its individual quota limit on packets 23 and 24. Packet 22 had already started. Gemini had returned packets 1–21 and Opus had returned all 34. The client placed the reset at approximately 01:52 UTC (5:52 p.m. Pacific). All 680 units were already marked. The remaining packets are queued under their original seals, with two Gemini sessions permitted after the reset. [Client messages and timings](../kg/themes/sangam_grading/wave38/quota-history.json) · [Packet seals](../kg/themes/sangam_grading/wave38/blind-inputs.json)

Packet 22 returned at 00:11 UTC. The twelve queued packets are 23–34. The completed ballots remain in the original run.

Gemini resumed at 01:52:04 UTC with two isolated sessions. The twelve remaining ballots arrived by 02:12:24 UTC. All 34 accepted Gemini ballots have distinct session IDs and match their signed output digests. [Pause, resume and completion](../kg/themes/sangam_grading/wave38/quota-history.json)

<!-- frame-release wave38 -->
### wave38 · Tholkappiyam chapters 44–45, 47–76 · accepted

680 units in 32 chapters (44–45, 47–76), 2,021 primary Tamil lines (col 44, porul 636). Markers flagged 161 uncertain units and recorded 12 source-issue entries. [Primary Tamil and edition locations](../kg/themes/sangam_grading/wave38/tholkappiyam-source.json) · [Source checks](../kg/themes/sangam_grading/wave38/source-check.txt)

25 marker sessions used gpt-6.2-astra (high effort). claude-opus-5-5 (g1, high effort) and gemini-4-neon-high (g2, high effort) returned 68 sealed ballots over 34 packets. Each reader tagged every unit. Independent grading ran from 2026-11-29 23:46:48 UTC to 2026-11-30 02:12:23 UTC (2 h 25 min 35 s). From the recorded marking start at 2026-11-29 23:24:28 UTC to the last returned ballot took 2 h 47 min 55 s. [Provider models and receipts](../kg/themes/sangam_grading/wave38/models.json)

g1 matched 4/4 controls exactly and 4/4 at the sound boundary. g2 matched 4/4 controls exactly and 4/4 at the sound boundary. The wave proposed zero literary links. Joint literary sound, grade κ and sound κ are undefined. [Sealed packet scores and controls](../kg/themes/sangam_grading/wave38/scores.json) · [Exact and Cohen κ for every field](../kg/themes/sangam_grading/wave38/gate.json) · [Published field masks](../kg/themes/sangam_grading/wave38/publication.json)

The three readers agreed on 16,006/17,680 individual field values. The release withholds 1,674 values. Each of the 680 units has 26 decisions. 0 units have all fields public, 680 have some, and 0 have none. Of the admitted values, 2,023 are nonempty and 13,983 are explicit nulls, empty sets or empty strings. The graph publishes 0/680 English reading fields and omits the remaining 680. Tholkappiyam now has 1,603/1,603 frame units in 76/76 chapters, with 37,439 published and 4,239 withheld fields across accepted waves. The Atlas has 28,008 literary units and 18,119 literary links. [Field-level release](../kg/themes/sangam_grading/wave38/publication.json)

The literary queue holds 86 pairs. The frame queue holds 4,239 unit/field entries, including 1,674 from this wave. [Literary contested queue](../kg/themes/sangam_grading/contested/queue.json) · [Withheld frame fields](../kg/themes/sangam_grading/contested/frame-queue.json)

Release verification passed. Browser checks passed 76/76 applicable checks in 8.73 seconds. 2 inapplicable checks were recorded (tholkappiyam song frame, avvaiyar song frame). [Release verification](../kg/themes/sangam_grading/wave38/verified-release.json) · [Browser checks](../kg/themes/sangam_grading/wave38/browser/checks.json)

The archived marker and grader briefs match the files used in wave37. [Marker brief](../kg/themes/sangam_grading/wave38/briefs/tholkappiyam-tagging-brief.md) · [Grader brief](../kg/themes/sangam_grading/wave38/briefs/tholkappiyam-grader-brief.md) · [Owner’s rule](astra-brief.md#4-models-and-the-quality-bar)

#### Readings from the primary source

The 10 readings below are stratified by source position. A marker sample quotes the archived marker’s reading when the three readers supplied different wording. The Atlas publishes a reading only on exact three-reader agreement.

| Source unit | Chapter | Packet / item | Edition body lines | Status of reading | Reading |
|---|---:|---:|---:|---|---|
| `tholkappiyam:col:9:24` | 44 | 16 / 14 | 2629 | Marker sample · reading withheld | Every compound has the grammatical behaviour of one word. |
| `tholkappiyam:porul:1:52` | 48 | 29 / 6 | 2868 | Marker sample · reading withheld | The other kind of comparison can be understood on its own. |
| `tholkappiyam:porul:3:40` | 52 | 23 / 19 | 3344–3345 | Marker sample · reading withheld | A kuṟi is a rendezvous made known clearly enough to be recognized, whether by night or by day. |
| `tholkappiyam:porul:5:11` | 56 | 1 / 2 | 3675–3676 | Marker sample · reading withheld | The friend has license for the speech of standing by what is right only when the occasion for such a disclosure arises. |
| `tholkappiyam:porul:7:8` | 60 | 28 / 18 | 3895 | Marker sample · reading withheld | The image used for comparison must resemble the subject it is applied to. |
| `tholkappiyam:porul:8:45` | 63 | 15 / 10 | 4053 | Marker sample · reading withheld | There are occasions when the வஞ்சி line also comes with three feet. |
| `tholkappiyam:porul:8:121` | 67 | 3 / 15 | 4195 | Marker sample · reading withheld | The kind of அங்கதம் that speaks its meaning plainly is called வசை, or open reproach. |
| `tholkappiyam:porul:8:196` | 70 | 30 / 10 | 4382–4383 | Marker sample · reading withheld | மெய்ப்பாடு brings the matter before the reader so manifestly that its sense can be grasped without inference. |
| `tholkappiyam:porul:9:37` | 73 | 11 / 10 | 4578–4579 | Marker sample · reading withheld | ஒருத்தல் applies to males of the புல்வாய், tiger, உழை, மரை and கவரி, as well as the கரா crocodile. |
| `tholkappiyam:porul:9:112` | 76 | 26 / 4 | 4811–4838 | Marker sample · reading withheld | The techniques of a treatise include ordering and dividing its subject, reasoning between what has been said and what remains unstated, weighing rival positions, and assigning further cases to their kind after careful examination. |

All 76 grammar chapters were accepted in `5d760c7`. The Stage 4 report and final Atlas check followed this commit. [Stage 4 report](song-wave-report.md) · [Final browser results](report/stage4-check/checks.json)
<!-- end frame-release wave38 -->
