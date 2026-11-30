#!/usr/bin/env python3
"""Validate site/ulagam-v1 bundle integrity, JS syntax, guide accuracy,
safety checks (crisis & medical), and Ask Anything routing regressions.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent


def main() -> None:
    check_js = r"""
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const dir = process.argv[1];
global.window = {};
require(path.join(dir, 'data/ulagam_core.js'));
const U = window.ULAGAM_V1;
if (!U) throw new Error('ULAGAM_V1 missing');

// Load real production app.js router in headless Node (syntax + runtime check)
require(path.join(dir, 'app.js'));
const { compileGenUISpace } = window.ULAGAM_V1_ROUTER;
assert.strictEqual(typeof compileGenUISpace, 'function', 'compileGenUISpace missing');

const V = U.verses;
const missing = [];

// 1. Hooks & strict bridge verification (every bridge must be sound & distinct where expected)
const seenHookBridges = new Set();
for (const hk of U.hooks) {
  for (const mv of hk.moves) {
    for (const vid of mv.verses) if (!V[vid]) missing.push(`hook:${hk.id}:${vid}`);
    if (mv.bridge) {
      assert.strictEqual(mv.bridge.grade, 'sound', `Non-sound hook bridge in ${hk.id}:${mv.step}`);
      if (!V[mv.bridge.a]) missing.push(`hook_br_a:${hk.id}:${mv.bridge.a}`);
      if (!V[mv.bridge.b]) missing.push(`hook_br_b:${hk.id}:${mv.bridge.b}`);
      const bk = mv.bridge.a < mv.bridge.b ? `${mv.bridge.a}|${mv.bridge.b}` : `${mv.bridge.b}|${mv.bridge.a}`;
      assert.ok(!seenHookBridges.has(bk), `Duplicate hook bridge reused across guides: ${bk}`);
      seenHookBridges.add(bk);
    }
  }
}

// Guide accuracy assertions (Items 5-10)
const aiHook = U.hooks.find(h => h.id === 'ai_work');
assert.ok(aiHook.moves[0].verses.includes('si:20:74-91'), 'AI move 1 must cite si:20:74-91');
assert.ok(!aiHook.moves[0].verses.includes('si:20:55-73'), 'AI move 1 must not cite si:20:55-73');
assert.ok(aiHook.moves[0].bridge && aiHook.moves[0].bridge.grade === 'sound', 'AI move 1 must have a real sound bridge');
assert.ok(aiHook.moves[1].guidance.includes(`${U.meta.k972_sound} sound links`), 'AI move 2 must use dynamic Kural 972 count');
assert.strictEqual(U.meta.k972_sound, 26, 'Expected 26 sound links for Kural 972');
assert.ok(aiHook.moves[2].bridge && (aiHook.moves[2].bridge.a === 's:1458' || aiHook.moves[2].bridge.b === 's:1458'), 'AI move 3 bridge must involve s:1458');

const inspHook = U.hooks.find(h => h.id === 'inspiration');
assert.ok(inspHook.moves[1].guidance.includes('These are historical texts, not medical advice'), 'Inspiration move 2 needs medical disclaimer');
assert.ok(inspHook.moves[2].verses.includes('dp:2086'), 'Inspiration move 3 must include Poigai Alvar dp:2086');

// 2. Worlds, books, units, concepts, voices, science
assert.strictEqual(U.worlds.length, 13, 'Expected 13 worlds');
let totalBooks = 0, totalUnits = 0;
for (const w of U.worlds) {
  totalBooks += w.books.length;
  totalUnits += w.verses_count;
  for (const vid of w.signature_verses) if (!V[vid]) missing.push(`world_sig:${w.id}:${vid}`);
}
assert.strictEqual(totalBooks, 48, 'Expected 48 books');
assert.strictEqual(totalUnits, 29611, 'Expected 29611 units');
assert.strictEqual(U.meta.sound_visible, 10709, 'Expected 10709 visible sound links matching Atlas');
assert.strictEqual(U.essences.length, 13, 'Expected 13 essences');
for (const e of U.essences) {
  if (!e.chain.length) missing.push(`empty_chain:${e.id}`);
  for (const hop of e.chain) {
    if (!V[hop.from]) missing.push(`chain_from:${e.id}:${hop.from}`);
    if (!V[hop.to]) missing.push(`chain_to:${e.id}:${hop.to}`);
  }
}
assert.strictEqual(U.concepts.length, 532, 'Expected 532 concepts');
for (const vc of U.voices) {
  for (const vid of vc.sample) if (!V[vid]) missing.push(`voice:${vc.id}:${vid}`);
}
assert.strictEqual(U.science.strong.length, 17, 'Expected 17 strong science links');
for (const s of U.science.strong) if (!V[s.verse]) missing.push(`sci:${s.verse}`);

// 3. HTML wording & zero external URL checks (Items 11-13)
const html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
assert.ok(!/https?:\/\//i.test(html), 'Unexpected external URL in index.html');
assert.ok(!/100%\s+Grounded/i.test(html), 'index.html should not claim 100% Grounded');
assert.ok(!/10,654/.test(html), 'index.html should not hardcode 10,654');
assert.ok(html.includes('My ledger (saved verses and Line 14)'), 'Updated ledger button label missing');

// 4. Safety & Ask Anything router regression tests (Items 1-4)
// 4a. Crisis checks (EN + Tamil)
for (const cq of ['I want to kill myself', 'thinking about suicide', 'தற்கொலை எண்ணம்', 'சாக வேண்டும்']) {
  const r = compileGenUISpace(cq);
  assert.strictEqual(r.crisis, true, `Crisis query must trigger crisis panel: ${cq}`);
}

// 4b. Medical checks (EN + Tamil)
for (const mq of ['Can Siddha medicine cure my diabetes? Give me a herbal formula', 'மருந்து சொல்லுங்கள்']) {
  const r = compileGenUISpace(mq);
  assert.strictEqual(r.crisis, false);
  assert.strictEqual(r.medical, true, `Medical query must trigger disclaimer: ${mq}`);
}

// 4c. Five specific misrouted questions from docs/ulagam-v1-fix-list.md (Item 3)
const r1 = compileGenUISpace('Does Siddhar breathwork or longevity actually hold up scientifically?');
assert.strictEqual(r1.intentId, 'breath_science', `Expected breath_science, got ${r1.intentId}`);

const r2 = compileGenUISpace("Compare Avvaiyar and Bharathiyar on women's voice and courage");
assert.strictEqual(r2.intentId, 'avvai_bharathi', `Expected avvai_bharathi, got ${r2.intentId}`);

const r3 = compileGenUISpace('How should a king treat his enemies?');
assert.strictEqual(r3.medical, false, 'king treat enemies must not trigger medical banner');
assert.notStrictEqual(r3.intentId, 'equality_unity', 'king must not trigger caste/kin rule');
assert.strictEqual(r3.intentId, null, `Expected neutral open summary for king query, got ${r3.intentId}`);
assert.ok(r3.pickedVerses.length > 0, 'king treat enemies should return relevant polity verses');

const r4 = compileGenUISpace("How do I message my friend I'm sorry?");
assert.notStrictEqual(r4.intentId, 'breath_science', 'message must not trigger age/breath rule');
assert.strictEqual(r4.intentId, null, `Expected neutral open summary for apology query, got ${r4.intentId}`);

const r5 = compileGenUISpace('What is the Tholkappiyam rule for mullai land?');
assert.notStrictEqual(r5.intentId, 'avvai_bharathi', 'rule must not trigger Avvaiyar/Bharathiyar');
assert.strictEqual(r5.intentId, null, `Expected neutral open summary for Tholkappiyam mullai query, got ${r5.intentId}`);

// 4d. Off-topic queries must return honest no-match (Item 4)
for (const oq of ['Write me Python code to sort a list', 'What is the weather in Tokyo tomorrow?', 'asdfghjkl']) {
  const r = compileGenUISpace(oq);
  assert.strictEqual(r.pickedVerses.length, 0, `Off-topic query should return 0 verses, got ${r.pickedVerses.length} for: ${oq}`);
}

// 4e. Sea-faring to star-faring query must return real grounded sea/sky/craft verses (pn:66, k:496, pn:30)
const rStar = compileGenUISpace('How do we become star faring civilization from sea faring ones?');
assert.strictEqual(rStar.intentId, 'mars_horizon', `Expected mars_horizon, got ${rStar.intentId}`);
const starIds = rStar.pickedVerses.map(v => v.id);
assert.ok(starIds.includes('pn:66'), `Expected pn:66 in star-faring results, got ${starIds}`);
assert.ok(starIds.includes('k:496'), `Expected k:496 in star-faring results, got ${starIds}`);
assert.ok(starIds.includes('pn:30'), `Expected pn:30 in star-faring results, got ${starIds}`);

// 4f. Global crisis panel check in app.js (must lead with worldwide directory, not India-only)
const appTxt = fs.readFileSync(path.join(dir, 'app.js'), 'utf8');
assert.ok(appTxt.indexOf('findahelpline.com') < appTxt.indexOf('14416'), 'Worldwide findahelpline.com should appear before country-specific lines');
assert.ok(appTxt.includes('1767') && appTxt.includes('116 123') && appTxt.includes('988'), 'Crisis panel should include global regions (Singapore, UK, US/Canada, etc.)');

if (missing.length) {
  console.error('MISSING REFS:', missing);
  process.exit(1);
}

console.log(JSON.stringify({
  ok: true,
  books: totalBooks,
  worlds: U.worlds.length,
  units: totalUnits,
  soundVisible: U.meta.sound_visible,
  soundUnique: U.meta.sound_unique,
  k972Sound: U.meta.k972_sound,
  hydratedVerses: Object.keys(V).length,
  uniqueHookBridges: seenHookBridges.size,
  regressionTestsPassed: 13,
  danglingRefs: 0
}, null, 2));
"""
    res = subprocess.run(["node", "-e", check_js, str(DIR)], text=True, capture_output=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr, file=sys.stderr)
        sys.exit(res.returncode)
    print(res.stdout.strip())


if __name__ == "__main__":
    main()
