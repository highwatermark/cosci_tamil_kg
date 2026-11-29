# Wave 32 blind calibration check

The two readers each saw one shuffled packet with 12 original Tamil link blocks and the Wave 31 song grader brief. The selection used the digest of the published Wave 31 decision. Eight links had four sound votes across two earlier rounds and four had four weak votes. The packet gave the readers neither the earlier grades nor the purpose of the selection. Both readers needed 11 of 12 matches on the sound decision. [Selection](selection.json) · [Sealed inputs](blind-inputs.json)

| Reader | Sound decision | Exact grade | Run time | Provider tokens |
|---|---:|---:|---:|---:|
| Claude Opus 5.5 High | 12/12 | 12/12 | 120.2 s | 55,251 |
| Gemini 4 Neon High | 12/12 | 11/12 | 239.2 s | 65,490 |

**The wave passed calibration.** All 83 original proposal pairs retain their recorded votes and reasons. Opus and Gemini both graded 49 sound and split sound/weak on 18. The original control results were Opus 5/9 and Gemini 7/9. Removing the two reversed controls left Opus 5/7 and Gemini 7/7. [Original proposal hashes](../original-votes.json) · [Original control review](../gate-review.md) · [Complete decision](../gate.json) · [Model receipts](models.json)

## Both readers’ reasons on every missed sound decision

Both readers matched every keyed sound decision.

For link 11, Bharathiyar’s national song 49 and Kural 613, the earlier grade was weak. Opus graded it weak again. It recognized the repeated words தாளாண்மை and வேளாண்மை and found that the note gave too little evidence for the proposed parallel. Gemini graded it forced. It read the wish for the companions’ welfare as tied to the friend’s austerities and blessing, and found the Kural’s relation between exertion and helping others missing from the song. Both readers rejected the proposed link. [Opus ballot](graded/packet_1.g1.json) · [Gemini ballot](graded/packet_1.g2.json)
