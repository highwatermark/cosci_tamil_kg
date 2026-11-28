# Astra progress

## Resume

The song pilot passed on its single retry. The rebuilt Atlas includes 40 of 661 Tiruvasagam stanzas from chapters 5, 25 and 30. The next run is `wave8`. Freeze a new 20,646-unit index and mark Tiruvasagam chapters 1–4, 6–24, 26–29 and 31–43 (40 chapters). Use the revised song briefs. The following wave covers chapters 44–64.

## Book ledger

“Units” counts the literary units a marker receives. A pathigam or decade can contain multiple printed verses. The grammar has its own frame-tagging pilot and contributes no literary verse nodes. Marked and grades in this table count accepted Astra waves. The dash means there are no graded proposals yet.

| Book | Units | Marked | Chapters done / total | Proposals | Sound | Last wave |
|---|---:|---:|---:|---:|---:|---|
| Tiruvasagam | 661 | 40 | 3 / 64 | 22 | 90.9% | wave8-pilot-retry |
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
