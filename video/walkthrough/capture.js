// Records each scene of the walkthrough from the live site as JPEG frames (Chrome screencast).
//   node capture.js <out_dir> <timeline.json> [scene_id ...]
// timeline.json gives each scene's length in seconds (from the narration). Needs playwright-core and
// a Chromium build; set PW_CORE and PW_CHROME if they are not at the defaults below.
const fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PW_CORE || '/Users/harilakshmanan/Cursor/career_ops/node_modules/playwright-core');
const CHROME = process.env.PW_CHROME || (process.env.HOME + '/Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing');
const SITE = 'https://highwatermark.github.io/cosci_tamil_kg/';
const [OUT, TIMELINE, ...ONLY] = process.argv.slice(2);
const T = JSON.parse(fs.readFileSync(TIMELINE, 'utf8'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

// in-page helpers: eased scrolling, a highlight ring, and finding an element by its text
const HELPERS = () => {
  window.__ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
  window.__scroll = (sel, to, ms) => new Promise(res => {
    const el = sel === 'window' ? document.scrollingElement : document.querySelector(sel);
    const from = el.scrollTop, t0 = performance.now();
    const step = now => { const k = Math.min(1, (now - t0) / ms); el.scrollTop = from + (to - from) * window.__ease(k); k < 1 ? requestAnimationFrame(step) : res(); };
    requestAnimationFrame(step);
  });
  window.__ring = (el, on) => { if (!el) return; el.style.transition = 'box-shadow .4s, outline-color .4s';
    el.style.outline = on ? '3px solid #e0a020' : ''; el.style.outlineOffset = on ? '4px' : ''; el.style.borderRadius = '6px';
    el.style.boxShadow = on ? '0 0 0 9999px rgba(0,0,0,.28)' : ''; el.style.position = on ? 'relative' : ''; el.style.zIndex = on ? '50' : ''; };
  window.__find = (root, re) => { re = new RegExp(re); let best = null;
    for (const e of (root || document).querySelectorAll('*')) if (re.test(e.innerText || '') && e.offsetHeight > 0) best = e; return best; };
  window.__within = (root, re, maxH) => { re = new RegExp(re); const c = [...(root||document).querySelectorAll('*')].filter(e => re.test(e.innerText||'') && e.offsetHeight > 0 && e.offsetHeight < maxH);
    return c.sort((a,b) => b.offsetHeight - a.offsetHeight)[0] || null; };
};

const atlasReady = async p => {
  await p.goto(SITE + 'viz/index.html', { waitUntil: 'networkidle' });
  await p.waitForFunction(() => { const l = document.getElementById('loading'); return !l || l.hidden || getComputedStyle(l).display === 'none'; }, null, { timeout: 90000 }).catch(() => {});
  await p.evaluate(HELPERS); await sleep(1200);
};
const selectVerse = async (p, id) => { await p.evaluate(id => { location.hash = 'verse-' + id; }, id); await sleep(1500); await p.evaluate(() => { document.getElementById('detail').scrollTop = 0; }); };
const linkBox = (p, re) => p.evaluateHandle(re => window.__within(document.getElementById('detail'), re, 420), re);
const scrollDetailTo = (p, re, ms, pad = 90) => p.evaluate(([re, ms, pad]) => { const d = document.getElementById('detail'); const e = window.__within(d, re, 420);
  return window.__scroll('#detail', e.getBoundingClientRect().top - d.getBoundingClientRect().top + d.scrollTop - pad, ms); }, [re, ms, pad]);

const SCENES = {
  async s01_title(p, L, at) {
    await p.goto(SITE + 'site/nilai/v4/index.html', { waitUntil: 'networkidle' }); await p.evaluate(HELPERS); await sleep(2500);
    return [[L * .55, () => p.evaluate(ms => window.__scroll('window', innerHeight * .9, ms), L * 400)]];
  },
  async s02_verse(p, L) {
    await atlasReady(p); await selectVerse(p, 'pn:192');
    return [[L * .45, () => scrollDetailTo(p, '^READING', 4000, 40)]];
  },
  async s03_corpus(p, L) {
    await atlasReady(p); await p.evaluate(() => { document.getElementById('grid').scrollTop = 0; });
    return [[0.3, () => p.evaluate(ms => window.__scroll('#grid', 9000, ms), L * 1000 - 600)],
            [L * .70, () => p.click('#h-bridged')]];
  },
  async s04_receipt(p, L) {
    await atlasReady(p); await selectVerse(p, 'pn:192');
    await p.evaluate(() => { const d = document.getElementById('detail'); const e = window.__find(d, '^LINKS \\('); d.scrollTop = e.getBoundingClientRect().top - d.getBoundingClientRect().top + d.scrollTop - 40; });
    const k397 = '^Qualifies → Kural 397', k379 = '^Agrees → Kural 379';
    return [[L * .12, () => scrollDetailTo(p, k397, 1500)],
            [L * .14, async () => { const h = await linkBox(p, k397); await p.evaluate(e => window.__ring(e, true), h); }],
            [L * .55, async () => { const h = await linkBox(p, k397); await p.evaluate(e => window.__ring(e, false), h); await scrollDetailTo(p, k379, 1500); }],
            [L * .58, async () => { const h = await linkBox(p, k379); await p.evaluate(e => window.__ring(e, true), h); }]];
  },
  async s05_links(p, L) {
    await atlasReady(p);
    return [[0.3, () => p.click('#v-verses')], [L * .58, () => p.click('#v-bridges')]];
  },
  async s06_method(p, L) {
    await p.goto(SITE + 'docs/report/index.html', { waitUntil: 'networkidle' }); await p.evaluate(HELPERS);
    await p.evaluate(() => { document.scrollingElement.scrollTop = document.getElementById('agents').getBoundingClientRect().top + scrollY - 30; }); await sleep(800);
    return [[L * .15, () => p.evaluate(ms => window.__scroll('window', scrollY + 520, ms), L * 600)],
            [L * .72, () => p.evaluate(() => { const h = [...document.querySelectorAll('h2,h3')].find(h => /Evaluation design/.test(h.innerText)); return window.__scroll('window', h.getBoundingClientRect().top + scrollY - 30, 2500); })]];
  },
  async s07_nilai(p, L) {
    await p.goto(SITE + 'site/nilai/v4/index.html', { waitUntil: 'networkidle' }); await p.evaluate(HELPERS); await sleep(1500);
    await p.evaluate(() => { document.scrollingElement.scrollTop = innerHeight * 1.6; }); await sleep(1500);
    return [[0.2, () => p.evaluate(ms => window.__scroll('window', scrollY + innerHeight * 5, ms), L * 720)],
            [L * .80, () => p.evaluate(() => { const b = [...document.querySelectorAll('button.langB')].find(b => b.offsetParent); b && b.click(); })]];
  },
  async s08_research(p, L) {
    await p.goto(SITE + 'research-atlas/dist/index.html', { waitUntil: 'networkidle' }); await p.evaluate(HELPERS); await sleep(1500);
    return [[L * .08, () => p.getByRole('button', { name: 'Find passages' }).click()],
            [L * .14, () => p.evaluate(ms => window.__scroll('window', 650, ms), 2500)],
            [L * .45, () => p.getByText('Comparisons', { exact: true }).first().click()],
            [L * .55, () => p.evaluate(ms => window.__scroll('window', 500, ms), 3000)]];
  },
  async s09_limits(p, L) {
    await atlasReady(p);
    const badge = re => p.evaluateHandle(re => [...document.querySelectorAll('#stats *')].find(e => new RegExp(re).test(e.innerText) && e.children.length < 3), re);
    return [[L * .08, async () => { await p.evaluate(e => window.__ring(e, true), await badge("^Not yet reviewed")); }],
            [L * .30, async () => { await p.evaluate(e => window.__ring(e, false), await badge("^Not yet reviewed")); await p.evaluate(e => window.__ring(e, true), await badge("^784 verses")); }],
            [L * .55, async () => { await p.evaluate(e => window.__ring(e, false), await badge("^784 verses")); }]];
  },
};

(async () => {
  // the scale flag makes the screencast deliver true 1920x1080 frames from a 1440x810 layout
  const browser = await chromium.launch({ executablePath: CHROME, args: ['--force-device-scale-factor=1.3333333'] });
  for (const id of Object.keys(SCENES)) {
    if (ONLY.length && !ONLY.includes(id)) continue;
    const L = T[id]; const dir = path.join(OUT, id); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 4 / 3 });
    const p = await ctx.newPage();
    const steps = await SCENES[id](p, L);
    const cdp = await ctx.newCDPSession(p); const frames = []; let t0 = null;
    cdp.on('Page.screencastFrame', async f => {
      const now = Date.now() / 1000; if (t0 === null) t0 = now;
      const name = String(frames.length).padStart(5, '0') + '.jpg';
      fs.writeFileSync(path.join(dir, name), Buffer.from(f.data, 'base64')); frames.push([name, now]);
      cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
    });
    // a moving 1px marker keeps frames flowing while the page is still
    await p.evaluate(() => { const m = document.createElement('div'); m.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;z-index:99999;pointer-events:none';
      document.body.appendChild(m); let k = 0; setInterval(() => { m.style.background = (k++ % 2) ? 'rgba(0,0,0,.004)' : 'rgba(0,0,0,.005)'; }, 33); });
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: 1920, maxHeight: 1080, everyNthFrame: 1 });
    const start = Date.now();
    for (const [t, fn] of steps.sort((a, b) => a[0] - b[0])) {
      const wait = start + t * 1000 - Date.now(); if (wait > 0) await sleep(wait);
      fn().catch(e => console.error(id, 'step failed:', e.message));
    }
    const left = start + L * 1000 - Date.now(); if (left > 0) await sleep(left);
    await cdp.send('Page.stopScreencast');
    const base = start / 1000;
    fs.writeFileSync(path.join(dir, 'frames.json'), JSON.stringify({ length: L, frames: frames.map(([n, t]) => [n, Math.max(0, t - base)]) }));
    console.log(id, 'frames', frames.length, 'length', L.toFixed(1));
    await ctx.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
