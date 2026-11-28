# Astra progress

## Resume

The first song pilot failed the sound-agreement gate. Its original marks, briefs, packets, grades and scores are preserved in `kg/themes/sangam_grading/wave8-pilot/`. The published graph has 20,606 marked units. Resume with the single authorized retry, `wave8-pilot-retry`, using the revised briefs and the same three Tiruvasagam chapters (5, 25 and 30). Start each marker fresh. Apply all four gate checks again. On passage, finish Tiruvasagam before moving to section 2.3’s next books. A second failure ends the run.

## Book ledger

“Units” counts the literary units a marker receives. A pathigam or decade can contain multiple printed verses. The grammar has its own frame-tagging pilot and contributes no literary verse nodes. Marked and grades in this table count accepted Astra waves. The dash means there are no graded proposals yet.

| Book | Units | Marked | Chapters done / total | Proposals | Sound | Last wave |
|---|---:|---:|---:|---:|---:|---|
| Tiruvasagam | 661 | 0 | 0 / 64 | 0 | — | — |
| Thirumurai 11 | 1,419 | 0 | 0 / 92 | 0 | — | — |
| Thiruvisaippa and Thiruppallandu | 301 | 0 | 0 / 29 | 0 | — | — |
| Prabandham | 1,341 | 0 | 0 / 90 | 0 | — | — |
| Arutpa | 3,016 | 0 | 0 / 248 | 0 | — | — |
| Bharathiyar | 390 | 0 | 0 / 69 | 0 | — | — |
| Avvaiyar | 274 | 0 | 0 / 16 | 0 | — | — |
| Thirukkovaiyar | 400 | 0 | 0 / 34 | 0 | — | — |
| Thevaram | 790 | 0 | 0 / 103 | 0 | — | — |
| Periya Puranam | 4,286 | 0 | 0 / 217 | 0 | — | — |
| Tholkappiyam | 1,603 | 0 | 0 / 76 | 0 | — | — |

## Engineering baseline

The published Atlas contains 40 books, 20,606 marked units and 14,947 links with zero dropped. Across the 6,936 audited proposals, 2,459 are sound, 3,849 weak, 593 forced and 35 wrong. There are 1,914 sound bridges among 4,955 cross-group links (38.6%). The other 8,011 links come from the five earlier graphs. Correctly separating calibration regrades changed 138 historical strictest grades, including 119 restored to sound. The full regrade histories are preserved. The other seven engineering rebuilds reproduced all graph and data-shard bytes from the previous step.

Arutpa has 5,813 of 5,818 numbered verses. The mirrors omit 698 and 997–1,000. Supplementary material brings the source-record count to 5,976. The Agaval’s 1,596 lines are accounted for in 67 units. Bharathiyar has 242 source records yielding 231 song units and 159 narrative units. Edition gaps, repeated witnesses and source boundaries are documented in `docs/ingest/arutpa.md` and `docs/ingest/bharathi.md`. The Thevaram input contains 787 canonical pathigams and three separately retained appendix units. The full printed canon counts differ from the available witnesses.

## Pilots and waves

Each entry records the exact chapters, strictest grades, calibration, both kappas, uncertainties, workers and elapsed time, followed by ten readings and any brief changes.

### wave8-pilot · tiruvasagam chapters 5, 25, 30

40 units, 8 uncertain, 5 source issues. 15 proposals received both grades. 13 sound, 2 weak, 0 forced, 0 wrong (86.7% sound). Calibration g1 3/3 and g2 3/3. Agreement on proposals was 13/15 exact, κ -0.071 on grade and -0.071 on sound.

3 chapter markers, 4 independent graders for 2 packets. Wall time to scoring 8 min 0 s. All concepts were already registered.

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

Both graders called 14 of the 15 proposals sound. The two weak decisions fell on different proposals, leaving no shared weak decision. In one case the graders differed on how much the proposed comparison required knowing the identity of a speaker. In the other they differed on what a change in the use of a river image established. Neither calibration data nor Part B items enter the gate’s kappa calculation.

Across 40 blind re-tags, between-grader κ was 1.000 for voice and 0.925 for the presence of a claim. The intersection of school tags was 32 of 34 (Jaccard 0.941). Both graders left every thinai indeterminate, so a chance-corrected thinai κ is undefined. Both grader roles used separate ephemeral GPT-6.2 Astra sessions with file tools and web search disabled. The local Claude CLI was signed out.

**Brief revision for the retry.** Both briefs now distinguish the part of a comparison that the Tamil must support from an incidental uncertainty. They ask readers to identify the speaking and reporting roles, trace the action of an image at both ends, and state which text takes the additional step in a development. The revised grader brief gives a shared rule for assessing a comparison under two plausible readings. The numeric gate is unchanged.
