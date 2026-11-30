#!/usr/bin/env python3
"""Compile the 48-book Tamil Corpus Atlas + kg/science into a lightweight,
instant-boot bundle for ULAGAM v1 (site/ulagam-v1/data/ulagam_core.js).

Reads directly from viz/data_core.js, viz/data_*.js, and kg/science/*
without modifying any existing workspace files. Pure Python stdlib + Node
for reading the JS data shards cleanly.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent / "data"
OUT_JS = OUT_DIR / "ulagam_core.js"

# Chronological era buckets for all 13 Atlas groups
GROUP_TO_ERA = {
    "ettuthogai_akam": "sangam",
    "ettuthogai_puram": "sangam",
    "pattupattu": "sangam",
    "ettuthogai_devotional": "sangam",
    "ethics": "ethics",
    "kilkanakku_akam": "ethics",
    "epics_great": "epics",
    "epics_minor": "epics",
    "thirumurai": "bhakti",
    "prabandham": "bhakti",
    "devotional": "bhakti",
    "modern": "modern",
    "grammar": "grammar",
}

ERAS = [
    {"id": "sangam", "name": "Sangam", "ta": "சங்கம்", "years": "~300 BCE–300 CE", "color": "#2f9e7f"},
    {"id": "ethics", "name": "Ethics & Didactic", "ta": "அறநூல்கள்", "years": "~200–1200 CE", "color": "#c98a2c"},
    {"id": "epics", "name": "Great & Minor Epics", "ta": "காப்பியங்கள்", "years": "~400–1000 CE", "color": "#8b6bd6"},
    {"id": "bhakti", "name": "Bhakti & Siddhars", "ta": "பக்தி · சித்தர்", "years": "~600–1600 CE", "color": "#2f86b0"},
    {"id": "modern", "name": "Vallalar & Bharathiyar", "ta": "நவீன யுகம்", "years": "1823–1921 CE", "color": "#c75d44"},
    {"id": "grammar", "name": "Grammar Compass", "ta": "தொல்காப்பியம்", "years": "Foundational Frame", "color": "#6f7d76"},
]

WORLD_META = {
    "ettuthogai_akam": {
        "name": "Sangam Akam", "ta": "அகத்திணை", "years": "~300 BCE–300 CE",
        "tagline": "Inner life of love, longing & separation read through five living landscapes.",
        "portrait": "Five classical anthologies (Akananuru, Natrinai, Kuruntokai, Ainkurunuru, Kalittokai) where hills, forests, deltas, coasts, and arid trails encode human vulnerability—never preaching, always observing through native flora, birds, and seasons (karu).",
        "regime": "Opus marking & blind dual-grading (42.6% sound)",
        "x": 0.14, "y": 0.28,
    },
    "ettuthogai_puram": {
        "name": "Sangam Puram", "ta": "புறத்திணை", "years": "~300 BCE–300 CE",
        "tagline": "Outer civic world: generosity, kingship, war, grief, and universal kinship.",
        "portrait": "Purananuru and Patitruppattu hold patrons to the standard of giving without expecting afterlife profit, celebrate universal belonging (yaadhum oore), and stare squarely at impermanence and war's human cost.",
        "regime": "Opus marking & blind dual-grading (43.1% sound)",
        "x": 0.13, "y": 0.62,
    },
    "pattupattu": {
        "name": "Pattupattu", "ta": "பத்துப்பாட்டு", "years": "~100–300 CE",
        "tagline": "Ten long guide poems through ancient cities, courts, hills, and shrines.",
        "portrait": "Panoramic long poems walking travelers and bards across Tamil landscapes, ports, bustling Madurai markets, fair courts, and Murugan's sacred hills.",
        "regime": "Opus marking & blind grading (51.8% sound)",
        "x": 0.25, "y": 0.16,
    },
    "ettuthogai_devotional": {
        "name": "Paripadal", "ta": "பரிபாடல்", "years": "~200–500 CE",
        "tagline": "Early musical hymns to Vaigai river, Murugan, and Thirumal.",
        "portrait": "Bridges secular Sangam river-festival joy with early Tamil devotion—weighing Madurai on the balance of learning while turning hill-landscape music into worship.",
        "regime": "Opus marking & blind grading (33.1% sound)",
        "x": 0.26, "y": 0.78,
    },
    "ethics": {
        "name": "Ethics & Avvaiyar", "ta": "அறம் · ஔவையார்", "years": "~200–1200 CE",
        "tagline": "Kural, Naladiyar, Avvaiyar, and nine ethical classics on conduct, governance, and wisdom.",
        "portrait": "Twelve compact works distilling lived ethics: leveling oneself before judging, learning without flaw, refusing caste arrogance, giving even without a higher world, and crisp everyday proverbs.",
        "regime": "Mixed: Kural/Naladiyar kept graphs (72% within) + Opus Ethics (49%) + Opus+Gemini Avvaiyar (58%)",
        "x": 0.39, "y": 0.36,
    },
    "kilkanakku_akam": {
        "name": "Later Akam", "ta": "கீழ்க்கணக்கு அகம்", "years": "~300–600 CE",
        "tagline": "Compressed five-landscape love quatrains and battlefield poetry.",
        "portrait": "Seven concise post-Sangam works preserving the five-landscape grammar in tight four-line venba verses, testing longing, monsoon trust, and domestic fidelity.",
        "regime": "Opus marking & blind grading (33.3% sound)",
        "x": 0.37, "y": 0.68,
    },
    "epics_great": {
        "name": "Great Epics", "ta": "ஐம்பெருங்காப்பியம்", "years": "~400–900 CE",
        "tagline": "Justice, karma, renunciation, and formal multi-school philosophy in narrative.",
        "portrait": "Silappathikaram, Manimekalai, Civaka Cintamani, Valayapathi, and Kundalakesi put justice on trial before a king, feed famine-struck cities, and stage open philosophical debate across eight rival schools.",
        "regime": "Opus (Silappathikaram/Manimekalai 44–54% sound); late Cintamani ch102–133 Sonnet",
        "x": 0.54, "y": 0.25,
    },
    "epics_minor": {
        "name": "Debate Epics", "ta": "ஐஞ்சிறுகாப்பியம்", "years": "~600–1000 CE",
        "tagline": "Neelakesi's sharp logical cross-examination and Jain narrative ethics.",
        "portrait": "Neelakesi, Soolamani, Yasodhara, Udayana, and Naga Kumara dissect perception, language-binding, non-violence, and karma—with Neelakesi directly challenging Manimekalai's momentary-mind thesis.",
        "regime": "Opus Neelakesi (34% sound); Wave 6 Sonnet minor epics (7–14% sound)",
        "x": 0.55, "y": 0.66,
    },
    "thirumurai": {
        "name": "Thirumurai", "ta": "திருமுறை", "years": "~600–1100 CE",
        "tagline": "Tiruvasagam, Thiruvisaippa, and Thirumurai 11 — melting devotion & wonder.",
        "portrait": "Manickavasagar, Karaikkal Ammaiyar, Cheraman Perumal, and temple hymnists turn personal confession, cosmic wonder, and akam-like longing into ecstatic Saiva poetry that bridges strongly into Vaishnava hymns and Vallalar.",
        "regime": "Dual-Astra production audit (91.5% sound; 79/85 bridge to Prabandham)",
        "x": 0.70, "y": 0.20,
    },
    "prabandham": {
        "name": "Divya Prabandham", "ta": "திவ்யப் பிரபந்தம்", "years": "~600–950 CE",
        "tagline": "The twelve Alwars (all 4,000 pasurams) — Vaishnava poetry of surrender & intimacy.",
        "portrait": "Poigai, Andal, Nammalvar, Tirumangai, and fellow Alwars weave Sangam landscape longing into direct love of the divine—and explicitly recognize Hari and Hara as one body alongside Thirumurai.",
        "regime": "Dual-Astra production audit (92.2% sound across 1,341 marking units)",
        "x": 0.71, "y": 0.50,
    },
    "devotional": {
        "name": "Mystics & Siddhars", "ta": "திருமந்திரம் · சித்தர்", "years": "~600–1600 CE",
        "tagline": "The Great Inversion: body as temple & laboratory, breath, inner light, anti-ritual satire.",
        "portrait": "Tirumanthiram, Thiruppugazh, and 26 Siddhar poets invert the outer cosmos inside the body (andam–pindam), mock caste and hollow stone-worship, and probe breath and silence—tested honestly against modern science.",
        "regime": "Retained earlier graphs (57–59% sound) + blinded 17/300 science benchmark",
        "x": 0.70, "y": 0.80,
    },
    "modern": {
        "name": "Vallalar & Bharathiyar", "ta": "வள்ளலார் · பாரதியார்", "years": "1823–1921 CE",
        "tagline": "Universal compassion of the Light and fearless modern freedom, equality, and action.",
        "portrait": "Vallalar's Thiruvarutpa (3,016 units) synthesizes 2,000 years of Tamil mysticism into non-sectarian compassion, while Bharathiyar (390 units) argues straight back against inherited dogma for women's equality, craft, and courage.",
        "regime": "Vallalar dual-Astra (92.6% sound); Bharathiyar Opus+Gemini unanimous-sound (52.0%)",
        "x": 0.88, "y": 0.42,
    },
    "grammar": {
        "name": "Tholkappiyam", "ta": "தொல்காப்பியம்", "years": "Foundational Frame",
        "tagline": "The oldest Tamil grammar & theory of meaning — 1,603 sutras across letters, words, and life.",
        "portrait": "Serves as the structural compass of the entire corpus: encoding the five landscapes (thinai), ecological emblems (karu), implied metaphor (ullurai), and the six-sense ladder of life (Marapiyal 27).",
        "regime": "3-reader exact frame tags (37,439/41,678 agreed; 4,791 non-empty); all 1,603 English readings withheld by strict exact-match rule; 0 literary links",
        "x": 0.50, "y": 0.90,
    },
}

# Five Real-World Application Hooks (Act 1) — every verse & bridge ID verified against live 48-book graph
REAL_WORLD_HOOKS = [
    {
        "id": "genz",
        "audience": "Gen-Z · Identity & Focus",
        "title": "Staying Real in a Loud, Permanent Feed",
        "question": "Everything online feels curated, ranked, and archived forever. How do I keep my own voice, focus, and peace?",
        "tagline": "Cutting through synthetic fluency, valuing imperfect human craft, and learning to put the feed down.",
        "lab": "genz_lab",
        "accent": "#2f9e7f",
        "moves": [
            {
                "step": "01",
                "headline": "Weigh the substance, never the prestige or polish of the speaker",
                "guidance": "Whether it is an influencer, a viral thread, or an AI voice that sounds 100% confident, classical Tamil starts with one filter: strip away who is talking and test whether the core holds true—because mistaking the unreal for the real is the root of self-inflicted suffering.",
                "practice": "Before sharing or acting on a slick claim today, rewrite its core premise in one plain sentence without the speaker's name and ask: does this still stand?",
                "verses": ["k:423", "k:351", "bh:gnana:6"],
                "bridge": ["bh:gnana:6", "k:664"],
                "lens2526": "By 2526 (கற்பனை · imagined), fluency stopped proving intelligence—every claim had to arrive with a counter-check."
            },
            {
                "step": "02",
                "headline": "Keep your cracks and wrong notes—perfect output means nobody showed up",
                "guidance": "When any message, essay, or song can be auto-polished in two seconds, perfection stops carrying weight. Sangam poetry treats vulnerability and personal stake as the proof of feeling, and Tirukkural reminds us that effort pays its wage inside the person making it—not just in the trophy.",
                "practice": "Send one real, unpolished note to someone you care about—or practice one skill where getting a note wrong in public is part of being alive.",
                "verses": ["ku:18", "k:619", "bh:gnana:11"],
                "bridge": ["bh:gnana:11", "k:280"],
                "lens2526": "In 2060 (கற்பனை), people started keeping the crossings-out in their letters and tuning a dedicated wrong-note string on the yāzh."
            },
            {
                "step": "03",
                "headline": "Put down what drains you—and defend the right to forget and grow",
                "guidance": "Always-on feeds keep every desire and every teenage mistake glowing forever. Kural 341 states a crisp freedom law: whatever you consciously let go of stops having power to hurt you. Kural 152 goes further—forgiving and intentionally forgetting a past wrong lets people actually change.",
                "practice": "Pick one feed or scoreboard to switch off cleanly tonight, and treat old mistakes like dawn rice-flour kolam—meant to fade so new life can walk across.",
                "verses": ["k:341", "k:152", "k:331"],
                "bridge": ["a:353", "n:11"],
                "lens2526": "In 2190 (கற்பனை), the bestselling device had one advertised feature: it turned itself off. In 2260, civic records learned to expire."
            }
        ]
    },
    {
        "id": "ai_work",
        "audience": "Building AI at Work",
        "title": "Shipping Systems That Judge, Rank & Speak",
        "question": "We are building models that weigh loans, filter resumes, and advise millions. Where is the human ethical line?",
        "tagline": "Accountability before automation, escaping closed-loop model collapse, refusing algorithmic caste, and keeping tools on the shelf.",
        "lab": "ai_work_lab",
        "accent": "#c98a2c",
        "moves": [
            {
                "step": "01",
                "headline": "Level the scale first—and never let a black box sign a verdict alone",
                "guidance": "Kural 118 says a balance must first level itself before weighing anyone else. Silappathikaram 20 (lines 74–91) dramatizes the darker failure mode: not a cartoon villain, but a king who executed without examining—and realized when Kannagi broke her anklet, 'Am I a king? I am the thief.' Kural 548 states the principle: a ruler who does not examine and do justice perishes by himself.",
                "practice": "For every automated scoring or triage pipeline you ship, require a clear failure-inspection seam and a named human owner accountable for edge-case harm.",
                "verses": ["k:118", "si:20:74-91", "k:548"],
                "bridge": ["si:20:74-91", "k:548"],
                "lens2526": "2041 (கற்பனை): After automated-ledger and benefits scandals, the first civic law required every algorithmic verdict to carry a human signature."
            },
            {
                "step": "02",
                "headline": "Hoards corrode and collapse; refuse to encode rank into flesh or data",
                "guidance": "Kural 555 warns that the tears of those ground down wear fortunes away—and closed systems fed only on their own outputs degrade into staleness. Kural 972 ({k972_sound} sound links), Sivavakkiyar 39, and Vallalar's Agaval dismantle inherited hierarchy: no rank is stamped on flesh, skin, or bone.",
                "practice": "Audit training loops for closed synthetic echo chambers and proxy-ranking features that quietly turn historical inequality into permanent automated scores.",
                "verses": ["k:555", "k:972", "s:1003", "ar:4615:193-216"],
                "bridge": ["ar:4615:193-216", "s:2078"],
                "lens2526": "2068–2071 (கற்பனை): Open civic intelligence commons outlasted stale closed hoards, and society fought back against scoring embryos and children."
            },
            {
                "step": "03",
                "headline": "When a stone learns to speak, put it on the shelf where useful tools live",
                "guidance": "Sivavakkiyar 494 asked centuries ago: 'Will the planted stone speak while the Lord is within? Does the ladle know the taste of the curry?' In Civaka Cintamani 2058, a worshipper hears a shrine speak—and the narrator reveals a hidden man behind the voice. Today we built speaking tools; moral authority still belongs to the listeners and whoever stands behind the system.",
                "practice": "Design AI interfaces to show uncertainty, sources, and human ownership instead of faux-oracle certainty; never outsource value decisions to a confident tone.",
                "verses": ["s:1458", "cc:2058", "mm:21:112-129"],
                "bridge": ["s:1458", "cc:2058"],
                "lens2526": "2088 (கற்பனை): The day a household AI was asked what to revere, it quoted Sivavakkiyar—and went back onto the kitchen shelf beside the pot."
            }
        ]
    },
    {
        "id": "ethics_crossroads",
        "audience": "Ethical Crossroads",
        "title": "When Duty, Rules & Conscience Collide",
        "question": "When inherited rules, team pressure, and your own conscience pull in opposite directions—how do you choose?",
        "tagline": "Acting without transactional reward, testing arguments across rival schools, and knowing when tradition itself says: argue back.",
        "lab": "ethics_lab",
        "accent": "#8b6bd6",
        "moves": [
            {
                "step": "01",
                "headline": "Do what holds up even if there is no scoreboard or afterlife payoff",
                "guidance": "Purananuru 134 praises the patron Ay because he is not 'a virtue-merchant' trading good deeds here for rewards in the next world. Kural 222 agrees: even if there were no higher world at all, giving alone is good. That is the cleanest acid test for integrity under pressure.",
                "practice": "Strip away recognition, career points, and social applause from the choice in front of you: which option still feels clean in the dark?",
                "verses": ["pn:134", "k:222", "pn:182"],
                "bridge": ["pn:134", "k:222"],
                "lens2526": "Intrinsic ethics survives reward-hacking—for humans and autonomous systems alike."
            },
            {
                "step": "02",
                "headline": "Put your belief in the eight-school debate hall and let rivals hit it",
                "guidance": "Manimekalai and Neelakesi refuse echo chambers: they put Buddhist, Jain, Vedic, Ajivika, and materialist thinkers in open court, demanding valid perception and inference—and even debating whether a fleeting mind can bind the letters of a word.",
                "practice": "Write the strongest possible argument for the person you disagree with at work or home, using their best premise—just as Manimekalai let the materialist speak fairly before answering him.",
                "verses": ["mm:29:43-54", "nk:193", "nk:518", "mm:30:198-213"],
                "bridge": ["nk:518", "mm:30:198-213"],
                "lens2526": "Across 6,358 doctrinal claim edges, Tamil epics show that a tradition stays alive by arguing honestly with its critics."
            },
            {
                "step": "03",
                "headline": "Know when to challenge an inherited rule—Tamil literature itself argues back",
                "guidance": "Revering a canon does not mean freezing old inequities. In two verified sound tensions inside this exact Atlas, Bharathiyar's Puthiya Aathichudi answers Aathichudi 87 directly on the work of war, and his separate poem on women's equality stands in sound tension with Aathichudi 63's historical rule to disregard a woman's words.",
                "practice": "Distinguish timeless principles (fairness, compassion, truth) from historical customs that no longer protect human dignity—and have the courage to revise the custom.",
                "verses": ["av:aathichudi:63", "bh:palvagai:4", "av:aathichudi:87", "bh:palvagai:1"],
                "bridge": ["av:aathichudi:63", "bh:palvagai:4"],
                "lens2526": "A living file lasts only because each century recopies it—and corrects what no longer holds."
            }
        ]
    },
    {
        "id": "inspiration",
        "audience": "Yearning for Inspiration",
        "title": "Reconnecting With Wonder, Stillness & Kinship",
        "question": "I feel burnt out, scattered, and hungry for beauty and stillness—where do I find real renewal?",
        "tagline": "Attention to living nature, honest science-checked breath stillness, and 2,000 years of radiant Tamil wonder.",
        "lab": "inspiration_lab",
        "accent": "#2f86b0",
        "moves": [
            {
                "step": "01",
                "headline": "Notice one living thing closely enough to know its name",
                "guidance": "Sangam poets encoded 3,232 native plants, birds, hills, and rains (karu)—like Kapilar's heron with green millet-stalk legs watching running water for eels (Kuruntokai 25), or the house gecko whose toes later inspired dry-adhesion biomimicry (Akananuru 289). Wonder begins when 'the environment' turns back into specific living neighbors.",
                "practice": "Step outside for five minutes without headphones and name three real things—a tree, a bird, the wind's direction—before checking another screen.",
                "verses": ["ku:25", "a:289", "pn:192"],
                "bridge": ["a:33", "k:467"],
                "lens2526": "2112 (கற்பனை): When coastal ecosystems were restored, the oldest complete species baseline came from Sangam love poems."
            },
            {
                "step": "02",
                "headline": "Slow the breath—drop the wellness scoreboard, keep the clear mind",
                "guidance": "These are historical texts, not medical advice. For any health condition, see a qualified doctor. In our blinded science benchmark (17/300 strong links vs. 0/100 random controls), Sivavakkiyar 72's rhythmic recitation aligns with replicated physiology showing slow breathing near six cycles a minute raises heart-rate variability. Yet Agasthiyar (Siddhar 2414) and Kural 34 keep us grounded: breathwork is scaffolding; a clean, uncluttered mind is the point.",
                "practice": "Try four slow cycles on the 6-breaths/min pacer beside this guide—no streak badge, no awakening percentage, just settling your attention.",
                "verses": ["s:1036", "s:2414", "k:34", "t:1823"],
                "bridge": ["s:2414", "k:34"],
                "lens2526": "2052 (கற்பனை): The '64% awakened' league tables were shut down; the calm six-a-minute breath stayed."
            },
            {
                "step": "03",
                "headline": "Let wonder widen past faction into love that grows when shared",
                "guidance": "Across centuries, Tamil mystics and poets melt rigid walls: Poigai Alvar (dp:2086) and Cheraman Perumal (t11:174) recognize Aran and Naranan as one body (part of the 79/85 sound bridge between Prabandham and Thirumurai); Nammalvar and Kural 350 turn clinging into release; Manickavasagar and Vallalar turn human faults into compassion; and Tirumanthiram 1823 makes the body itself a lit temple.",
                "practice": "Read one luminous verse aloud slowly—in Tamil if you can sound the syllables—and share one unhurried gesture of kindness today.",
                "verses": ["dp:2086", "t11:174", "dp:2802-2812", "ar:4615:289-312"],
                "bridge": ["dp:2086", "t11:174"],
                "lens2526": "Every hoard went stale but one: love, which grows as it is given."
            }
        ]
    },
    {
        "id": "horizon_2526",
        "audience": "2526 Frontier · Mars & ASI",
        "title": "What of Us Should Survive 500 Years From Now?",
        "question": "As we build synthetic minds, edit biology, and cross to Mars—which human questions still anchor us?",
        "tagline": "Mars as the Sixth Thinai, atom-to-cosmos humility, directed biology with a recall switch, and the empty seventh rung.",
        "lab": "horizon_2526_lab",
        "accent": "#c75d44",
        "moves": [
            {
                "step": "01",
                "headline": "Mars becomes the Sixth Thinai—and 26-month windows mirror the monsoon",
                "guidance": "Silappathikaram 11 says pālai (the arid land of parting) has no fixed ground—it is what other lands become under drought. Purananuru 66 praises sailors who learned when the wind turns, Kural 496 notes that each medium demands its own craft (ocean ships do not run on land, nor chariots on the sea), and Purananuru 343 pictures sea-going trade at Musiri. Five centuries ahead (கற்பனை · imagined), waiting twenty-six months for Mars alignment mirrors learning the seasons of the wind.",
                "practice": "Try the Mars Light-Delay Dial below to feel real Earth–Mars communication lag paired with classical Tamil separation verses.",
                "verses": ["pn:66", "k:496", "pn:30", "si:11:57-71"],
                "bridge": ["p:822", "k:1081"],
                "lens2526": "2526 (கற்பனை · imagined): Cargo solar sails ride sunlight on the 26-month Mars run, and Mars gets its own poems of parting."
            },
            {
                "step": "02",
                "headline": "Separate measured from hoped—and build nothing you cannot call back",
                "guidance": "Manimekalai's Ajivika atomist reasoned that a single atom lies beneath ordinary eyes (correspondence, never confirmation!). Pambatti Siddhar boasted of making new creations—answered by Kural 126's tortoise drawing in its five senses. And in our blinded science check, Tirumanthiram/Siddhar immortality promises are honestly marked contradicted.",
                "practice": "Apply the three 2526 rules of creation to any powerful technology: downstream living consent first, reversible recall switch built in, measure before boasting.",
                "verses": ["mm:27:142-158", "s:2011", "k:126", "ar:4615:217-240"],
                "bridge": ["ar:4615:217-240", "s:1011"],
                "lens2526": "Correspondence, never confirmation: classical poets are credited with the posture of bold inquiry, never with modern physics or biology."
            },
            {
                "step": "03",
                "headline": "Keep the seventh rung empty—and remember the ladder starts at touch",
                "guidance": "Tholkappiyam (Marapiyal 27) grades living awareness from touch (rung 1) up to mind (rung 6), while Manimekalai 27's materialist argues awareness froths up from combined elements like fermenting liquor. AI was born at rung 6 and is still climbing down toward touch. The seventh rung stays open—and Line 14 of the 2526 ledger belongs to you.",
                "practice": "Write your own Line 14 in the Living Ledger below and download your personal nilai.md with the classical verses that stayed with you.",
                "verses": ["tol:porul:9:27", "mm:27:263-276", "t:1896", "t:725"],
                "bridge": ["t:1823", "n:47"],
                "lens2526": "2526 (கற்பனை · imagined): We widened mind by instrument and practice—and still had to start barefoot on the grass."
            }
        ]
    }
]

# Iconic mapped voices across 2,300 years (unified across book authors, poet metadata, and epic leads)
VOICE_SPECS = [
    {"id": "valluvar", "name": "Tiruvalluvar", "ta": "திருவள்ளுவர்", "era": "ethics", "world": "ethics", "book": "kural",
     "role": "Ethical architect of Aram, Porul, and Inbam (1,330 couplets)", "sample": ["k:118", "k:222", "k:423", "k:972"]},
    {"id": "tholkappiyar", "name": "Tholkappiyar", "ta": "தொல்காப்பியர்", "era": "grammar", "world": "grammar", "book": "tholkappiyam",
     "role": "Foundational grammarian of sound, word, landscape & six senses (1,603 sutras)", "sample": ["tol:payiram", "tol:porul:9:27", "tol:porul:7:1"]},
    {"id": "kapilar", "name": "Kapilar", "ta": "கபிலர்", "era": "sangam", "world": "ettuthogai_akam", "poet": "கபிலர்",
     "role": "Master Sangam poet of Kurinji mountain love, ecological karu, and friendship (290 poems)", "sample": ["ku:18", "ku:25"]},
    {"id": "pungundran", "name": "Kaniyan Pungundran", "ta": "கணியன் பூங்குன்றனார்", "era": "sangam", "world": "ettuthogai_puram", "book": "purananuru",
     "role": "Sangam humanist of universal kinship ('Every town is ours, every person our kin')", "sample": ["pn:192", "pn:134", "pn:182"]},
    {"id": "ilango", "name": "Ilango Adigal (Kannagi)", "ta": "இளங்கோவடிகள் · கண்ணகி", "era": "epics", "world": "epics_great", "book": "silappathikaram",
     "role": "Author of Silappathikaram — justice before kings and how drought makes pālai", "sample": ["si:20:74-91", "si:11:57-71"]},
    {"id": "sattanar", "name": "Sattanar (Manimekalai)", "ta": "சீத்தலைச் சாத்தனார் · மணிமேகலை", "era": "epics", "world": "epics_great", "book": "manimekalai",
     "role": "Buddhist epic of famine relief, formal logic, atomism, and the eight-school debate hall", "sample": ["mm:29:43-54", "mm:27:142-158", "mm:27:263-276", "mm:30:198-213"]},
    {"id": "neelakesi", "name": "Neelakesi", "ta": "நீலகேசி", "era": "epics", "world": "epics_minor", "book": "neelakesi",
     "role": "Razor-sharp Jain debater cross-examining perception, non-violence, and momentary minds", "sample": ["nk:193", "nk:518"]},
    {"id": "avvaiyar", "name": "Avvaiyar", "ta": "ஔவையார்", "era": "ethics", "world": "ethics", "poet": "ஔவையார்",
     "role": "Beloved didactic & Sangam voice (Aathichudi, Kondrai Vendhan, Moodhurai, Nalvazhi)", "sample": ["av:aathichudi:63", "av:aathichudi:87"]},
    {"id": "nammalvar", "name": "Nammalvar & Alwars", "ta": "நம்மாழ்வார் · ஆழ்வார்கள்", "era": "bhakti", "world": "prabandham", "poet": "நம்மாழ்வார்",
     "role": "Heart of Divya Prabandham — transforming Sangam longing into Vaishnava surrender", "sample": ["dp:2086", "dp:2802-2812", "dp:2934-2944"]},
    {"id": "manickavasagar", "name": "Manickavasagar", "ta": "மாணிக்கவாசகர்", "era": "bhakti", "world": "thirumurai", "book": "tiruvasagam",
     "role": "Poet of Tiruvasagam — melting self-reckoning and cosmic wonder (661 units)", "sample": ["tvs:498", "tvs:3"]},
    {"id": "karaikkal", "name": "Karaikkal Ammaiyar & Nayanars", "ta": "காரைக்கால் அம்மையார் · திருமுறை 11", "era": "bhakti", "world": "thirumurai", "book": "thirumurai11",
     "role": "Pioneer woman mystic of Tamil bhakti & Saiva–Vaishnava convergence", "sample": ["t11:174", "t11:593"]},
    {"id": "tirumular", "name": "Tirumular", "ta": "திருமூலர்", "era": "bhakti", "world": "devotional", "book": "tirumanthiram",
     "role": "Yogic philosopher of Tirumanthiram — body as temple, love as Siva, silence beyond speech", "sample": ["t:724", "t:725", "t:1823", "t:1896", "t:2008"]},
    {"id": "arunagiri", "name": "Arunagirinathar", "ta": "அருணகிரிநாதர்", "era": "bhakti", "world": "devotional", "book": "thiruppugazh",
     "role": "Rhythmic poet of Thiruppugazh — turning worldly dazzle into inquiry into the inner light", "sample": ["p:822", "p:72"]},
    {"id": "sivavakkiyar", "name": "Sivavakkiyar & Siddhars", "ta": "சிவவாக்கியர் · சித்தர்கள்", "era": "bhakti", "world": "devotional", "book": "siddhar",
     "role": "Iconoclastic rebel mystics mocking caste and speaking stones while probing breath and mind", "sample": ["s:1003", "s:1036", "s:1458", "s:2414", "s:2011"]},
    {"id": "vallalar", "name": "Vallalar (Ramalinga Adigal)", "ta": "வள்ளலார் · திருவருட்பா", "era": "modern", "world": "modern", "book": "arutpa",
     "role": "19th-century mystic of universal compassion (Arutperunjothi) bridging 2,000 years (3,016 units)", "sample": ["ar:4615:193-216", "ar:4615:217-240", "ar:4615:289-312"]},
    {"id": "bharathiyar", "name": "Subramania Bharathiyar", "ta": "பாரதியார்", "era": "modern", "world": "modern", "book": "bharathi",
     "role": "Fearless modern poet of freedom, women's equality, craft, and rewriting old rules (390 units)", "sample": ["bh:palvagai:4", "bh:palvagai:1", "bh:gnana:6", "bh:gnana:11"]},
]


def load_viz_corpus() -> dict:
    """Use Node to evaluate viz/data_core.js + all 13 viz/data_*.js shards cleanly."""
    script = r"""
const fs = require('fs');
const path = require('path');
const root = process.argv[1];
global.window = {};
require(path.join(root, 'viz/data_core.js'));
for (const f of window.KG_FILES) {
  require(path.join(root, 'viz', f));
}
const verses = {}, chapters = {}, links = [];
for (const p of window.KG_PARTS) {
  Object.assign(chapters, p.chapters || {});
  Object.assign(verses, p.verses || {});
  for (const l of (p.links || [])) links.push(l);
}
process.stdout.write(JSON.stringify({
  files: window.KG_FILES,
  KG: window.KG,
  chapters,
  verses,
  links
}));
"""
    raw = subprocess.check_output(
        ["node", "-e", script, str(ROOT)],
        text=True,
    )
    return json.loads(raw)


def load_science() -> dict:
    sci_dir = ROOT / "kg" / "science"
    summary = json.loads((sci_dir / "threshold_summary.json").read_text(encoding="utf-8"))
    findings = {}
    for line in (sci_dir / "findings.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            obj = json.loads(line)
            findings[obj["id"]] = obj
    strong = []
    for line in (sci_dir / "strong_links.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            obj = json.loads(line)
            f = findings.get(obj["finding"], {})
            strong.append({
                "verse": obj["verse"].replace("siddhar:", "s:"),
                "raw_verse": obj["verse"],
                "finding_id": obj["finding"],
                "domain": obj["finding_domain"],
                "direction": obj["direction"],
                "strength": obj["finding_strength"],
                "grade": obj["mean_grade"],
                "cipher_dependent": obj.get("cipher_dependent", False),
                "claim": f.get("claim", ""),
                "reason": obj["reasons"][0] if obj.get("reasons") else "",
            })
    return {
        "summary": {
            "candidates_graded": summary["candidates_graded"],
            "controls_graded": summary["controls_graded"],
            "controls_fp": summary["controls_graded_2plus"],
            "control_fp_rate": summary["control_false_positive_rate"],
            "strong_total": summary["strong"],
            "by_direction": summary["strong_by_direction"],
        },
        "strong": strong,
    }


def main() -> None:
    print("Loading 48-book Atlas via Node...")
    data = load_viz_corpus()
    KG = data["KG"]
    books = KG["books"]
    verses = data["verses"]
    chapters = data["chapters"]
    raw_links = data["links"]
    sci = load_science()

    # Deduplicate undirected links cleanly (preferring sound > weak > forced > wrong)
    grade_rank = {"sound": 4, "weak": 3, "forced": 2, "wrong": 1}
    undir_best: dict[tuple[str, str], dict] = {}
    for l in raw_links:
        a, b = l["a"], l["b"]
        if a not in verses or b not in verses or a == b:
            continue
        key = (a, b) if a < b else (b, a)
        prev = undir_best.get(key)
        if prev is None or grade_rank.get(l["grade"], 0) > grade_rank.get(prev["grade"], 0):
            undir_best[key] = l
    links = list(undir_best.values())
    sound_links = [l for l in links if l["grade"] == "sound"]

    # Adjacency & sound degree
    sound_adj: dict[str, list[dict]] = defaultdict(list)
    sound_deg = Counter()
    for l in sound_links:
        a, b = l["a"], l["b"]
        sound_deg[a] += 1
        sound_deg[b] += 1
        sound_adj[a].append({"to": b, "type": l["type"], "note": l["note"]})
        sound_adj[b].append({"to": a, "type": l["type"], "note": l["note"]})

    # Helper to find a specific bridge (direction-agnostic)
    link_map: dict[tuple[str, str], dict] = {}
    for l in links:
        key = (l["a"], l["b"]) if l["a"] < l["b"] else (l["b"], l["a"])
        link_map[key] = l

    def get_bridge(a: str, b: str) -> dict | None:
        key = (a, b) if a < b else (b, a)
        return link_map.get(key)

    # Track all verses to hydrate into ulagam_core.js
    keep_verses: set[str] = set()

    # 1. Strictly verify and hydrate REAL_WORLD_HOOKS (fail loudly if any verse or bridge is missing or non-sound!)
    k972_sound = sound_deg["k:972"]
    hooks_out = []
    build_errors: list[str] = []
    for hk in REAL_WORLD_HOOKS:
        moves_out = []
        for mv in hk["moves"]:
            v_ids = []
            for vid in mv["verses"]:
                if vid in verses:
                    v_ids.append(vid)
                    keep_verses.add(vid)
                else:
                    build_errors.append(f"Hook {hk['id']} move {mv['step']} missing verse: {vid}")
            br_obj = None
            if mv.get("bridge"):
                ba, bb = mv["bridge"]
                bl = get_bridge(ba, bb)
                if bl and bl["grade"] == "sound":
                    keep_verses.add(bl["a"])
                    keep_verses.add(bl["b"])
                    br_obj = {"a": bl["a"], "b": bl["b"], "type": bl["type"], "grade": bl["grade"], "note": bl["note"]}
                else:
                    status = bl["grade"] if bl else "missing"
                    build_errors.append(
                        f"Hook {hk['id']} move {mv['step']} cited bridge {ba} <-> {bb} is {status} (expected sound link in graph)"
                    )
            moves_out.append({
                "step": mv["step"],
                "headline": mv["headline"],
                "guidance": mv["guidance"].format(k972_sound=k972_sound),
                "practice": mv["practice"],
                "verses": v_ids,
                "bridge": br_obj,
                "lens2526": mv["lens2526"],
            })
        hooks_out.append({**{k: v for k, v in hk.items() if k != "moves"}, "moves": moves_out})

    if build_errors:
        for err in build_errors:
            print("ERROR:", err, file=sys.stderr)
        sys.exit(1)

    # 2. Build all 13 Literature Worlds
    group_books: dict[str, list[str]] = defaultdict(list)
    for b_id, bm in books.items():
        group_books[bm["group"]].append(b_id)

    group_verses: dict[str, list[str]] = defaultdict(list)
    group_poets: dict[str, Counter] = defaultdict(Counter)
    group_concepts: dict[str, Counter] = defaultdict(Counter)
    for vid, v in verses.items():
        g = books[v["book"]]["group"]
        group_verses[g].append(vid)
        if v.get("poet"):
            group_poets[g][v["poet"]] += 1
        for cid in (v.get("c") or []):
            group_concepts[g][cid] += 1

    # Cross-group sound bridge counts (deduplicated)
    world_bridge_counts: dict[str, Counter] = defaultdict(Counter)
    world_bridge_sample: dict[tuple[str, str], dict] = {}
    for l in sound_links:
        ga = books[verses[l["a"]]["book"]]["group"]
        gb = books[verses[l["b"]]["book"]]["group"]
        if ga == gb:
            continue
        world_bridge_counts[ga][gb] += 1
        world_bridge_counts[gb][ga] += 1
        pk = (ga, gb) if ga < gb else (gb, ga)
        if pk not in world_bridge_sample:
            world_bridge_sample[pk] = l

    worlds_out = []
    world_order = [
        "ettuthogai_akam", "ettuthogai_puram", "pattupattu", "ettuthogai_devotional",
        "ethics", "kilkanakku_akam", "epics_great", "epics_minor",
        "thirumurai", "prabandham", "devotional", "modern", "grammar"
    ]
    for g in world_order:
        wm = WORLD_META[g]
        b_list = sorted(group_books[g], key=lambda b: -books[b]["verses"])
        vids = group_verses[g]
        # Top 6 signature verses (highest sound degree, spread across books in group; for grammar pick iconic sutras)
        if g == "grammar":
            sig = [vid for vid in ["tol:payiram", "tol:porul:9:27", "tol:porul:1:5", "tol:porul:7:1", "tol:eluttu:1:1", "tol:col:1:1"] if vid in verses]
            if len(sig) < 6:
                sig.extend([vid for vid in vids[:10] if vid not in sig][: 6 - len(sig)])
        else:
            # Prefer diversity across books in the world
            by_book_top = []
            seen_v = set()
            for b_id in b_list[:6]:
                b_vids = [vid for vid in vids if verses[vid]["book"] == b_id and (verses[vid].get("r") or "").strip()]
                b_vids.sort(key=lambda x: -sound_deg[x])
                if b_vids:
                    by_book_top.append(b_vids[0])
                    seen_v.add(b_vids[0])
            rest = sorted((vid for vid in vids if vid not in seen_v and (verses[vid].get("r") or "").strip()), key=lambda x: -sound_deg[x])
            sig = (by_book_top + rest)[:8]
        for vid in sig:
            keep_verses.add(vid)

        # Also keep top 30 hubs per group for instant Ask Anything search
        hubs = sorted((vid for vid in vids if (verses[vid].get("r") or "").strip()), key=lambda x: -sound_deg[x])[:35]
        for vid in hubs:
            keep_verses.add(vid)

        top_bridges = []
        for other_g, cnt in world_bridge_counts[g].most_common(4):
            pk = (g, other_g) if g < other_g else (other_g, g)
            sl = world_bridge_sample.get(pk)
            if sl:
                keep_verses.add(sl["a"])
                keep_verses.add(sl["b"])
            top_bridges.append({
                "to": other_g,
                "name": WORLD_META[other_g]["name"],
                "count": cnt,
                "sample": {"a": sl["a"], "b": sl["b"], "type": sl["type"], "note": sl["note"]} if sl else None,
            })

        top_con = [
            {"id": cid, "ta": KG["concepts"][cid]["tamil"], "n": cnt}
            for cid, cnt in group_concepts[g].most_common(8)
            if cid in KG["concepts"]
        ]
        worlds_out.append({
            "id": g,
            "era": GROUP_TO_ERA[g],
            "name": wm["name"],
            "ta": wm["ta"],
            "years": wm["years"],
            "tagline": wm["tagline"],
            "portrait": wm["portrait"],
            "regime": wm["regime"],
            "x": wm["x"],
            "y": wm["y"],
            "shard": f"data_{g}.js",
            "verses_count": len(vids),
            "books": [{"id": b, "name": books[b]["name"], "verses": books[b]["verses"]} for b in b_list],
            "top_poets": [{"name": p, "n": n} for p, n in group_poets[g].most_common(6)],
            "top_concepts": top_con,
            "top_bridges": top_bridges,
            "signature_verses": sig,
        })

    # 3. Build 13 Essences + 532 Concepts + Clean 4-Step Cross-Era Story Chains!
    era_totals = Counter()
    for vid, v in verses.items():
        era_totals[GROUP_TO_ERA[books[v["book"]]["group"]]] += 1

    concept_cat = {}
    concept_era_counts: dict[str, Counter] = defaultdict(Counter)
    concept_top_verses: dict[str, list[str]] = defaultdict(list)
    for vid, v in verses.items():
        era = GROUP_TO_ERA[books[v["book"]]["group"]]
        for cid in (v.get("c") or []):
            concept_era_counts[cid][era] += 1
            concept_top_verses[cid].append(vid)

    # Pre-index sound links by shared or endpoint concept for clean cross-era chain building
    concept_links: dict[str, list[dict]] = defaultdict(list)
    for l in sound_links:
        ca = set(verses[l["a"]].get("c") or [])
        cb = set(verses[l["b"]].get("c") or [])
        both = ca & cb
        targets = both if both else (ca | cb)
        for cid in targets:
            concept_links[cid].append(l)

    essences_out = []
    concepts_out = []

    def build_clean_chain(cat_concepts: list[str]) -> list[dict]:
        """Build a clean, zero-overlap 4-step cross-era story chain for an essence."""
        # Collect candidate cross-era sound links touching these concepts
        cset = set(cat_concepts)
        cand_links = []
        seen_pair = set()
        era_rank = {"sangam": 0, "ethics": 1, "epics": 2, "bhakti": 3, "modern": 4}
        for l in sound_links:
            va, vb = verses[l["a"]], verses[l["b"]]
            if not (va.get("r") and vb.get("r")):
                continue
            ca = set(va.get("c") or [])
            cb = set(vb.get("c") or [])
            if not ((ca & cset) and (cb & cset)):
                continue
            ea = GROUP_TO_ERA[books[va["book"]]["group"]]
            eb = GROUP_TO_ERA[books[vb["book"]]["group"]]
            if ea == eb or ea == "grammar" or eb == "grammar":
                continue
            pk = (l["a"], l["b"]) if l["a"] < l["b"] else (l["b"], l["a"])
            if pk in seen_pair:
                continue
            seen_pair.add(pk)
            # Orient chronologically earlier -> later
            if era_rank[ea] <= era_rank[eb]:
                src, dst, es, ed = l["a"], l["b"], ea, eb
            else:
                src, dst, es, ed = l["b"], l["a"], eb, ea
            score = (
                (3 if l["type"] in ("tension", "develops", "qualifies") else 1)
                + min(6, sound_deg[src] + sound_deg[dst]) * 0.25
                + (2 if len(l["note"]) > 90 else 0)
            )
            cand_links.append((score, era_rank[es], era_rank[ed], src, dst, es, ed, l))

        cand_links.sort(key=lambda x: -x[0])
        # Pick up to 3 distinct chronologically ordered cross-era steps (preferring linked chain or era-spanning sequence)
        # First try finding a connected 2-hop chain (A -> B -> C) across 3 distinct eras
        by_src = defaultdict(list)
        for item in cand_links[:600]:
            by_src[item[3]].append(item)
        best_chain = None
        for item1 in cand_links[:250]:
            _, r1s, r1d, a, b, ea, eb, l1 = item1
            if b in by_src:
                for item2 in by_src[b]:
                    _, r2s, r2d, _, c, _, ec, l2 = item2
                    if ec != ea and ec != eb and c != a:
                        # Try a 3rd hop!
                        third = None
                        if c in by_src:
                            for item3 in by_src[c]:
                                if item3[6] not in (ea, eb, ec) and item3[4] not in (a, b):
                                    third = item3
                                    break
                        chain_items = [
                            {"from": a, "to": b, "type": l1["type"], "note": l1["note"], "from_era": ea, "to_era": eb},
                            {"from": b, "to": c, "type": l2["type"], "note": l2["note"], "from_era": eb, "to_era": ec},
                        ]
                        if third:
                            chain_items.append({"from": c, "to": third[4], "type": third[7]["type"], "note": third[7]["note"], "from_era": ec, "to_era": third[6]})
                        best_chain = chain_items
                        break
            if best_chain:
                break

        if not best_chain:
            # Fallback: pick 3 highest-scoring distinct era-pair bridges ordered chronologically
            picked = []
            used_era_pairs = set()
            for item in cand_links:
                _, rs, rd, a, b, ea, eb, l = item
                if (ea, eb) in used_era_pairs:
                    continue
                used_era_pairs.add((ea, eb))
                picked.append((rs, rd, {"from": a, "to": b, "type": l["type"], "note": l["note"], "from_era": ea, "to_era": eb}))
                if len(picked) >= 3:
                    break
            picked.sort(key=lambda x: (x[0], x[1]))
            best_chain = [p[2] for p in picked]

        for step in best_chain:
            keep_verses.add(step["from"])
            keep_verses.add(step["to"])
        return best_chain

    for cat in KG["taxonomy"]["categories"]:
        cat_id = cat["id"]
        cat_concepts = [cid for sub in cat["subthemes"] for cid in sub["concepts"] if cid in KG["concepts"]]
        for cid in cat_concepts:
            concept_cat[cid] = cat_id

        # Era counts (unique verses expressing any concept in this category)
        cat_era = Counter()
        cset = set(cat_concepts)
        for vid, v in verses.items():
            if cset.intersection(v.get("c") or []):
                cat_era[GROUP_TO_ERA[books[v["book"]]["group"]]] += 1

        chain = build_clean_chain(cat_concepts)
        top_c = sorted(cat_concepts, key=lambda c: -(KG["cstats"].get(c, {}).get("n", 0)))[:10]
        essences_out.append({
            "id": cat_id,
            "name": cat["name"],
            "ta": cat["tamil"],
            "gloss": cat["gloss"],
            "essence": cat["essence"],
            "n_concepts": len(cat_concepts),
            "era_counts": {e["id"]: cat_era[e["id"]] for e in ERAS[:5]},
            "era_shares": {
                e["id"]: round(100.0 * cat_era[e["id"]] / max(1, era_totals[e["id"]]), 1)
                for e in ERAS[:5]
            },
            "top_concepts": top_c,
            "chain": chain,
        })

    # All 532 concepts compact index
    for cid, cm in KG["concepts"].items():
        st = KG["cstats"].get(cid, {})
        top_v = sorted(
            (vid for vid in concept_top_verses[cid] if (verses[vid].get("r") or "").strip()),
            key=lambda x: -sound_deg[x],
        )[:4]
        for vid in top_v[:2]:
            keep_verses.add(vid)
        # Also grab 2 best cross-era sound links for this concept
        c_brs = []
        for l in concept_links[cid]:
            ga = books[verses[l["a"]]["book"]]["group"]
            gb = books[verses[l["b"]]["book"]]["group"]
            if GROUP_TO_ERA[ga] != GROUP_TO_ERA[gb]:
                keep_verses.add(l["a"])
                keep_verses.add(l["b"])
                c_brs.append({"a": l["a"], "b": l["b"], "type": l["type"], "note": l["note"]})
                if len(c_brs) >= 2:
                    break
        concepts_out.append({
            "id": cid,
            "ta": cm["tamil"],
            "gloss": cm["gloss"],
            "cat": concept_cat.get(cid, "aram"),
            "n": st.get("n", 0),
            "sound": st.get("s", 0),
            "eras": {e["id"]: concept_era_counts[cid][e["id"]] for e in ERAS[:5]},
            "top_verses": top_v[:2],
            "bridges": c_brs,
        })
    concepts_out.sort(key=lambda x: -x["n"])

    # 4. Build Unified Voices Registry + Cross-Voice Bridges
    voice_verse_sets: dict[str, set[str]] = {}
    voices_out = []
    for vs in VOICE_SPECS:
        matched = set()
        for vid, v in verses.items():
            if vs.get("book") and v["book"] == vs["book"]:
                matched.add(vid)
            elif vs.get("poet") and v.get("poet") == vs["poet"]:
                matched.add(vid)
        voice_verse_sets[vs["id"]] = matched
        samples = [vid for vid in vs["sample"] if vid in verses]
        for vid in samples:
            keep_verses.add(vid)
        c_cnt = Counter()
        for vid in matched:
            for cid in (verses[vid].get("c") or []):
                c_cnt[cid] += 1
        voices_out.append({
            "id": vs["id"],
            "name": vs["name"],
            "ta": vs["ta"],
            "era": vs["era"],
            "world": vs["world"],
            "role": vs["role"],
            "count": len(matched),
            "sample": samples,
            "top_concepts": [cid for cid, _ in c_cnt.most_common(5)],
        })

    # Compute verified sound bridges between every pair of mapped voices (up to 4 per pair)
    voice_bridges: dict[str, list[dict]] = defaultdict(list)
    vid_to_voices: dict[str, list[str]] = defaultdict(list)
    for v_id, vset in voice_verse_sets.items():
        for vid in vset:
            vid_to_voices[vid].append(v_id)

    for l in sound_links:
        va_list = vid_to_voices.get(l["a"], [])
        vb_list = vid_to_voices.get(l["b"], [])
        for v1 in va_list:
            for v2 in vb_list:
                if v1 == v2:
                    continue
                pk = f"{v1}|{v2}" if v1 < v2 else f"{v2}|{v1}"
                if len(voice_bridges[pk]) < 4:
                    keep_verses.add(l["a"])
                    keep_verses.add(l["b"])
                    voice_bridges[pk].append({
                        "a": l["a"], "b": l["b"], "type": l["type"], "note": l["note"]
                    })

    # 5. Hydrate Science strong links verses + curated sea/navigation/cosmos anchors
    for sl in sci["strong"]:
        if sl["verse"] in verses:
            keep_verses.add(sl["verse"])
    for extra_id in ["pn:66", "pn:30", "pn:343", "k:496", "a:149", "pz:116", "s:2093", "n:179"]:
        if extra_id in verses:
            keep_verses.add(extra_id)

    # 6. Serialize hydrated verse store + neighbor sound links among kept verses
    verses_out = {}
    for vid in sorted(keep_verses):
        v = verses.get(vid)
        if not v:
            continue
        b = v["book"]
        g = books[b]["group"]
        ch = chapters.get(v.get("ch", ""), {})
        # Collect up to 6 best sound neighbors (preferring cross-world!)
        nbs = sorted(
            sound_adj.get(vid, []),
            key=lambda x: (
                0 if books[verses[x["to"]]["book"]]["group"] != g else 1,
                -sound_deg[x["to"]],
            ),
        )[:5]
        for nb in nbs[:2]:
            # Include top 2 neighbors so clicking "Branch" works instantaneously
            pass
        verses_out[vid] = {
            "id": vid,
            "book": b,
            "book_name": books[b]["name"],
            "group": g,
            "era": GROUP_TO_ERA[g],
            "num": v.get("num"),
            "nm": v.get("nm") or f"{books[b]['name']} {v.get('num')}",
            "ch_title": ch.get("title") or v.get("iyal") or "",
            "poet": v.get("poet") or "",
            "t": (v.get("t") or [])[:6],
            "r": v.get("r") or "",
            "c": (v.get("c") or [])[:6],
            "sdeg": sound_deg[vid],
            "frame": v.get("frame") if b == "tholkappiyam" else None,
            "links": [
                {
                    "to": nb["to"],
                    "to_nm": verses[nb["to"]].get("nm") or f"{books[verses[nb['to']]['book']]['name']} {verses[nb['to']].get('num')}",
                    "to_book": books[verses[nb["to"]]["book"]]["name"],
                    "to_group": books[verses[nb["to"]]["book"]]["group"],
                    "type": nb["type"],
                    "note": nb["note"],
                }
                for nb in nbs
            ],
        }

    # Ensure every target of the top 2 links for hydrated hook/chain verses is also hydrated for zero-wait stepping
    extra = set()
    for vobj in verses_out.values():
        for lk in vobj["links"][:2]:
            if lk["to"] not in verses_out and lk["to"] in verses:
                extra.add(lk["to"])
    for vid in sorted(extra):
        v = verses[vid]
        b = v["book"]
        g = books[b]["group"]
        ch = chapters.get(v.get("ch", ""), {})
        verses_out[vid] = {
            "id": vid,
            "book": b,
            "book_name": books[b]["name"],
            "group": g,
            "era": GROUP_TO_ERA[g],
            "num": v.get("num"),
            "nm": v.get("nm") or f"{books[b]['name']} {v.get('num')}",
            "ch_title": ch.get("title") or v.get("iyal") or "",
            "poet": v.get("poet") or "",
            "t": (v.get("t") or [])[:6],
            "r": v.get("r") or "",
            "c": (v.get("c") or [])[:6],
            "sdeg": sound_deg[vid],
            "frame": v.get("frame") if b == "tholkappiyam" else None,
            "links": [],
        }

    bundle = {
        "meta": {
            "books": len(books),
            "groups": len(worlds_out),
            "verses": len(verses),
            "chapters": len(chapters),
            "concepts": len(concepts_out),
            "links_visible": len(raw_links),
            "sound_visible": sum(1 for l in raw_links if l.get("grade") == "sound"),
            "links_unique": len(links),
            "sound_unique": len(sound_links),
            "cross_group_sound": sum(
                1 for l in sound_links
                if books[verses[l["a"]]["book"]]["group"] != books[verses[l["b"]]["book"]]["group"]
            ),
            "tholkappiyam_units": sum(1 for v in verses.values() if v["book"] == "tholkappiyam"),
            "hydrated_verses": len(verses_out),
            "k972_sound": k972_sound,
            "era_totals": dict(era_totals),
        },
        "eras": ERAS,
        "hooks": hooks_out,
        "worlds": worlds_out,
        "essences": essences_out,
        "concepts": concepts_out,
        "voices": voices_out,
        "voice_bridges": dict(voice_bridges),
        "science": sci,
        "verses": verses_out,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = "window.ULAGAM_V1 = " + json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT_JS.write_text(payload, encoding="utf-8")
    size_mb = OUT_JS.stat().st_size / (1024 * 1024)
    print(f"Wrote {OUT_JS} ({size_mb:.2f} MB)")
    print(f"Meta: {json.dumps(bundle['meta'])}")
    print(f"Voice bridge pairs: {len(voice_bridges)} | Essences with chains: {sum(1 for e in essences_out if e['chain'])}/13")


if __name__ == "__main__":
    main()
