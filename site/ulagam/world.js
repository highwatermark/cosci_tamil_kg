/* ULAGAM · Living Book-World, Time Machine & Live Knowledge Graph Simulator */
(function () {
  "use strict";
  const W = window.BOOK_WORLD;
  if (!W) {
    document.getElementById("drawer").innerHTML =
      '<div class="card"><h2>World bundle missing</h2><p>Run <code>python3 -I site/ulagam/build_book_world.py --book kural</code> first.</p></div>';
    return;
  }

  // ---- Indexes ----
  const CHAPTERS = W.chapters;
  const VERSES = W.verses;
  const CH_LIST = Object.values(CHAPTERS).sort((a, b) => a.num - b.num);
  const BEACON_BY_ID = Object.fromEntries(W.beacons.map(b => [b.id, b]));
  const BEACON_BY_VERSE = Object.fromEntries(W.beacons.map(b => [b.verse, b]));

  // Adjacency list over real deduplicated internal sound links
  const INT_ADJ = {};
  const INT_BY_VERSE = {};
  for (const l of W.internal_links) {
    (INT_ADJ[l.a] = INT_ADJ[l.a] || []).push({ to: l.b, type: l.type, note: l.note });
    (INT_ADJ[l.b] = INT_ADJ[l.b] || []).push({ to: l.a, type: l.type, note: l.note });
    (INT_BY_VERSE[l.a] = INT_BY_VERSE[l.a] || []).push(l);
    (INT_BY_VERSE[l.b] = INT_BY_VERSE[l.b] || []).push(l);
  }
  const PORTALS_BY_VERSE = {};
  const PORTALS_BY_BOOK = {};
  for (const p of W.portals) {
    (PORTALS_BY_VERSE[p.v] = PORTALS_BY_VERSE[p.v] || []).push(p);
    (PORTALS_BY_BOOK[p.book] = PORTALS_BY_BOOK[p.book] || []).push(p);
  }

  // 6 Time Stops: 300 BCE -> 2526 CE (+500-Year Forward Leap)
  const TIME_STOPS = [
    { id: "sangam", t: 0.0,  eraKey: "sangam", short: "Sangam",  years: "~300 BCE",   title: "~300 BCE–300 CE · Sangam Roots",
      desc: `${W.meta.portal_eras.sangam || 0} verified sound portals linking Tirukkural backward to Purananuru, Akananuru, Kuruntokai & Pattupattu.` },
    { id: "core",   t: 0.20, eraKey: "ethics", short: "Kural",   years: "~100–300 CE", title: "~100–300 CE · Inside the Tirukkural World",
      desc: `${W.meta.chapters} chapter settlements · ${W.meta.verses.toLocaleString()} couplets · ${W.meta.internal_sound.toLocaleString()} internal sound links + ${W.meta.portal_eras.ethics || 0} Ethics portals.` },
    { id: "epics",  t: 0.40, eraKey: "epics",  short: "Epics",   years: "~400–1000 CE",title: "~400–1000 CE · Epic Courts & Debates",
      desc: `${W.meta.portal_eras.epics || 0} sound portals into Silappathikaram, Manimekalai, Civaka Cintamani, Soolamani & Neelakesi.` },
    { id: "bhakti", t: 0.60, eraKey: "bhakti", short: "Mystics", years: "~600–1600 CE",title: "~600–1600 CE · Tirumular, Thiruppugazh & Siddhars",
      desc: `${W.meta.portal_eras.bhakti || 0} sound portals where Kural's civic ethics invert into inner breath, light, and mysticism.` },
    { id: "now",    t: 0.80, eraKey: "now",    short: "2026",    years: "Present",    title: "2026 CE · The Present Mirror",
      desc: "Five live tensions of our decade—ASI fluency, model collapse, embryo scoring, climate drift, always-on feeds—mapped onto their Kural anchors." },
    { id: "leap",   t: 1.0,  eraKey: "leap",   short: "2526 ✦",  years: "+500 yrs",   title: "2526 CE · The 500-Year Forward Leap (கற்பனை · imagined)",
      desc: `${W.beacons.length} glowing 2526 beacons—including the Mars 6th Thinai, Model-Collapse Tank, Tortoise Retraction & Wrong-Note Yāzh. Click any gold spire.` }
  ];

  // Orbital Portal Nodes placed cleanly around the perimeter of the Tirukkural World
  const ORBIT_BOOKS = W.meta.top_portal_books.slice(0, 12).map((b, i) => {
    const eraAngles = { sangam: [-2.75, -1.95], ethics: [-1.45, -0.75], epics: [-0.35, 0.35], bhakti: [0.65, 1.55], modern: [1.8, 2.2] };
    const sameEra = W.meta.top_portal_books.slice(0, 12).filter(x => x.era === b.era);
    const posInEra = sameEra.findIndex(x => x.book === b.book);
    const [a0, a1] = eraAngles[b.era] || [2.0, 2.7];
    const frac = sameEra.length === 1 ? 0.5 : posInEra / (sameEra.length - 1);
    const ang = a0 + (a1 - a0) * frac;
    const rx = 620, ry = 460;
    return { ...b, x: Math.cos(ang) * rx, y: Math.sin(ang) * ry, ang };
  });

  // ---- State ----
  const state = {
    mode: "explore",      // explore | ripple | dialectic | shock
    t: 0.20,              // continuous 0..1 timeline
    playing: false,
    cam: { x: -40, y: 15, k: 0.82, tx: -40, ty: 15, tk: 0.82 },
    selChapter: null,     // chapter id (e.g. "k:12")
    selVerse: null,       // verse id (e.g. "k:118")
    selPortalBook: null,  // external book id
    selBeacon: null,      // 2526 beacon id
    conceptFilter: null,  // concept id
    // Live Idea Ripple Simulation state
    ripple: {
      running: false,
      seed: null,
      maxHop: 3,
      step: 0,
      timer: 0,
      dist: {},           // verseId -> hop (0..3)
      chHit: {},          // chId -> min hop
      edges: [],          // { a, b, type, hop }
      tensions: 0,
      portalsHit: 0,
      beaconsHit: []
    },
    // Active 2526 Shock
    activeShock: null,
    // Hover
    hover: null,
    phase: 0,
    ledgerNote: localStorage.getItem("ulagam_line14") || ""
  };

  // Populate top header
  document.getElementById("book-title").textContent = `${W.meta.name} (${W.meta.tamil}) · Living World`;
  document.getElementById("book-sub").textContent =
    `${W.meta.chapters} chapters · ${W.meta.verses.toLocaleString()} couplets · ${W.meta.internal_sound.toLocaleString()} internal + ${W.meta.cross_sound.toLocaleString()} cross-century portals · ${W.meta.beacons} 2526 leaps`;

  // Populate time stops
  document.getElementById("time-stops").innerHTML = TIME_STOPS.map((s, i) => `
    <button class="t-stop${s.id === "leap" ? " leap-stop" : ""}" data-stop="${i}">
      <b>${s.short}</b><span>${s.years}</span>
    </button>
  `).join("");

  // ---- Helpers ----
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const stopIdx = t => Math.min(TIME_STOPS.length - 1, Math.round(t * (TIME_STOPS.length - 1)));
  const activeStop = () => TIME_STOPS[stopIdx(state.t)];

  function worldToScreen(wx, wy, Wc, Hc) {
    return [Wc / 2 + (wx - state.cam.x) * state.cam.k, Hc / 2 + (wy - state.cam.y) * state.cam.k];
  }
  function screenToWorld(sx, sy, Wc, Hc) {
    return [(sx - Wc / 2) / state.cam.k + state.cam.x, (sy - Hc / 2) / state.cam.k + state.cam.y];
  }
  function flyTo(x, y, k) {
    state.cam.tx = x;
    state.cam.ty = y;
    state.cam.tk = Math.max(0.45, Math.min(3.8, k));
  }
  function fitWorld() {
    const rect = canvas.getBoundingClientRect();
    const kx = rect.width / 1380, ky = (rect.height - 90) / 1040;
    flyTo(-45, 25, Math.max(0.5, Math.min(1.05, Math.min(kx, ky))));
  }

  // Compute coordinates of the 10 couplet dwellings blooming around a chapter settlement
  function chapterVerseCoords(cid) {
    const ch = CHAPTERS[cid];
    if (!ch) return [];
    const n = ch.vids.length;
    const rad = 28;
    return ch.vids.map((vid, i) => {
      const a = (i / n) * Math.PI * 2 - Math.PI / 2;
      return { vid, x: ch.x + Math.cos(a) * rad, y: ch.y + Math.sin(a) * rad };
    });
  }

  // ---- REAL GRAPH SIMULATION: IDEA RIPPLE CASCADE (BFS over verified sound links) ----
  function runRipple(seedVid, maxHop = 3) {
    if (!VERSES[seedVid]) return;
    const dist = { [seedVid]: 0 };
    const chHit = { [VERSES[seedVid].ch]: 0 };
    const edges = [];
    const seenE = new Set();
    let frontier = [seedVid];
    let tensions = 0;

    for (let h = 1; h <= maxHop; h++) {
      const next = [];
      for (const u of frontier) {
        for (const nb of (INT_ADJ[u] || [])) {
          const ek = u < nb.to ? u + "|" + nb.to : nb.to + "|" + u;
          if (!seenE.has(ek)) {
            seenE.add(ek);
            edges.push({ a: u, b: nb.to, type: nb.type, hop: h });
            if (nb.type === "tension") tensions++;
          }
          if (dist[nb.to] === undefined) {
            dist[nb.to] = h;
            const c = VERSES[nb.to].ch;
            if (chHit[c] === undefined) chHit[c] = h;
            next.push(nb.to);
          }
        }
      }
      frontier = next;
    }
    const touchedVerses = Object.keys(dist);
    let portalsHit = 0;
    const beaconsHit = [];
    for (const vid of touchedVerses) {
      portalsHit += (PORTALS_BY_VERSE[vid] || []).length;
      if (BEACON_BY_VERSE[vid]) beaconsHit.push(BEACON_BY_VERSE[vid]);
    }
    state.ripple = {
      running: true, seed: seedVid, maxHop, step: 0, timer: 0,
      dist, chHit, edges, tensions, portalsHit, beaconsHit
    };
    state.selVerse = seedVid;
    state.selChapter = VERSES[seedVid].ch;
    renderRibbon();
    renderDrawer();
  }

  function runMultiShock(shockId) {
    const sh = W.shocks.find(s => s.id === shockId);
    if (!sh) return;
    state.activeShock = shockId;
    state.t = 1.0;
    document.getElementById("time-slider").value = 100;
    // Multi-source BFS from all shock anchor couplets (2 hops)
    const dist = {}, chHit = {}, edges = [], seenE = new Set();
    let frontier = [];
    let tensions = 0;
    for (const a of sh.anchors) {
      if (!VERSES[a]) continue;
      dist[a] = 0;
      chHit[VERSES[a].ch] = 0;
      frontier.push(a);
    }
    for (let h = 1; h <= 2; h++) {
      const next = [];
      for (const u of frontier) {
        for (const nb of (INT_ADJ[u] || [])) {
          const ek = u < nb.to ? u + "|" + nb.to : nb.to + "|" + u;
          if (!seenE.has(ek)) {
            seenE.add(ek);
            edges.push({ a: u, b: nb.to, type: nb.type, hop: h });
            if (nb.type === "tension") tensions++;
          }
          if (dist[nb.to] === undefined) {
            dist[nb.to] = h;
            if (chHit[VERSES[nb.to].ch] === undefined) chHit[VERSES[nb.to].ch] = h;
            next.push(nb.to);
          }
        }
      }
      frontier = next;
    }
    let portalsHit = 0;
    const beaconsHit = W.beacons.filter(b => b.shock === shockId);
    for (const vid of Object.keys(dist)) portalsHit += (PORTALS_BY_VERSE[vid] || []).length;
    state.ripple = {
      running: true, seed: sh.anchors[0], maxHop: 2, step: 0, timer: 0,
      dist, chHit, edges, tensions, portalsHit, beaconsHit
    };
    fitWorld();
    syncTimeUI();
    renderRibbon();
    renderDrawer();
  }

  // ---- CANVAS ENGINE ----
  const canvas = document.getElementById("world-canvas");
  const ctx = canvas.getContext("2d");
  let hitTargets = [];

  function ensureSize() {
    const r = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(1, Math.floor(r.width * dpr));
    const h = Math.max(1, Math.floor(r.height * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    return { Wc: r.width, Hc: r.height, dpr };
  }

  function drawWorld() {
    const { Wc, Hc, dpr } = ensureSize();
    const isLight = document.documentElement.getAttribute("data-theme") === "light";
    const C = {
      bg: css("--bg"), panel: css("--panel"), card: css("--card"), border: css("--border"),
      ink: css("--ink"), muted: css("--muted"), accent: css("--accent"),
      aram: css("--aram"), porul: css("--porul"), inbam: css("--inbam"),
      sangam: css("--sangam"), ethics: css("--ethics"), epics: css("--epics"),
      bhakti: css("--bhakti"), leap: css("--leap"),
      tension: css("--tension"), agrees: css("--agrees"), develops: css("--develops"),
      qualifies: css("--qualifies"), same_image: css("--same_image"), parallel_domain: css("--parallel_domain")
    };
    const realmColor = k => C[k] || C.accent;
    const eraColor = e => C[e] || C.accent;
    const stop = activeStop();
    const t = state.t;

    ctx.save();
    ctx.scale(dpr, dpr);
    ctx.clearRect(0, 0, Wc, Hc);

    // 1. Era-reactive atmospheric backdrop
    const leapWeight = Math.max(0, (t - 0.72) / 0.28);
    const sangamWeight = Math.max(0, 1 - t * 4);
    const bhaktiWeight = Math.max(0, 1 - Math.abs(t - 0.6) * 4.2);
    const epicWeight = Math.max(0, 1 - Math.abs(t - 0.4) * 4.2);

    const bgGrad = ctx.createRadialGradient(Wc * 0.48, Hc * 0.46, 30, Wc * 0.5, Hc * 0.5, Math.max(Wc, Hc) * 0.75);
    if (leapWeight > 0.1) {
      bgGrad.addColorStop(0, isLight ? `rgba(180,115,18,${0.12 * leapWeight})` : `rgba(245,197,90,${0.14 * leapWeight})`);
      bgGrad.addColorStop(0.55, isLight ? `rgba(23,28,69,${0.06 * leapWeight})` : `rgba(38,54,110,${0.18 * leapWeight})`);
    } else if (sangamWeight > 0.1) {
      bgGrad.addColorStop(0, `rgba(77,196,156,${0.11 * sangamWeight})`);
    } else if (bhaktiWeight > 0.1) {
      bgGrad.addColorStop(0, `rgba(56,189,248,${0.11 * bhaktiWeight})`);
    } else if (epicWeight > 0.1) {
      bgGrad.addColorStop(0, `rgba(167,139,250,${0.11 * epicWeight})`);
    } else {
      bgGrad.addColorStop(0, isLight ? "rgba(158,101,20,0.06)" : "rgba(229,184,92,0.06)");
    }
    bgGrad.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, Wc, Hc);

    // Apply camera transform
    ctx.save();
    ctx.translate(Wc / 2, Hc / 2);
    ctx.scale(state.cam.k, state.cam.k);
    ctx.translate(-state.cam.x, -state.cam.y);

    // 2. Outer Cosmic Time-Horizon Rings
    ctx.save();
    ctx.strokeStyle = C.border;
    ctx.lineWidth = 1 / state.cam.k;
    ctx.setLineDash([6 / state.cam.k, 8 / state.cam.k]);
    ctx.beginPath();
    ctx.ellipse(0, 0, 620, 460, 0, 0, Math.PI * 2);
    ctx.stroke();
    if (leapWeight > 0.05) {
      ctx.strokeStyle = C.leap;
      ctx.globalAlpha = 0.25 + 0.45 * leapWeight;
      ctx.lineWidth = 1.6 / state.cam.k;
      ctx.setLineDash([]);
      ctx.beginPath();
      ctx.ellipse(0, 0, 680, 505, 0, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.restore();

    // 3. Three Geographical Realms of Tirukkural (soft topographic ellipses)
    for (const rm of W.realms) {
      const rc = realmColor(rm.key);
      ctx.save();
      const rg = ctx.createRadialGradient(rm.cx, rm.cy, 20, rm.cx, rm.cy, Math.max(rm.rx, rm.ry) * 1.15);
      rg.addColorStop(0, isLight ? "rgba(0,0,0,0)" : "rgba(255,255,255,0.025)");
      rg.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = rg;
      ctx.beginPath();
      ctx.ellipse(rm.cx, rm.cy, rm.rx, rm.ry, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = rc;
      ctx.globalAlpha = isLight ? 0.28 : 0.22;
      ctx.lineWidth = 1.5 / state.cam.k;
      ctx.beginPath();
      ctx.ellipse(rm.cx, rm.cy, rm.rx, rm.ry, 0, 0, Math.PI * 2);
      ctx.stroke();
      ctx.globalAlpha = isLight ? 0.14 : 0.10;
      ctx.beginPath();
      ctx.ellipse(rm.cx, rm.cy, rm.rx * 0.72, rm.ry * 0.72, 0, 0, Math.PI * 2);
      ctx.stroke();

      // Realm Title
      ctx.globalAlpha = state.cam.k > 1.7 ? 0.28 : 0.85;
      ctx.fillStyle = rc;
      ctx.font = `600 ${Math.max(13, 16 / Math.sqrt(state.cam.k))}px "Noto Serif Tamil", "Tamil Sangam MN", Georgia, serif`;
      ctx.textAlign = "center";
      ctx.fillText(rm.ta, rm.cx, rm.cy - rm.ry - 14);
      ctx.font = `500 ${Math.max(10.5, 12 / Math.sqrt(state.cam.k))}px system-ui, sans-serif`;
      ctx.fillStyle = C.muted;
      ctx.fillText(`${rm.en} · ${rm.chapters} chapters`, rm.cx, rm.cy - rm.ry - 1);
      ctx.restore();
    }

    // 4. Internal Chapter-to-Chapter Sound Roads (the skeleton of the Book-World)
    const isRipple = (state.mode === "ripple" || state.mode === "shock") && state.ripple.seed;
    const isDialectic = state.mode === "dialectic";
    ctx.save();
    for (const rd of W.ch_roads) {
      if (rd.w < 2 && state.cam.k < 1.1 && !state.selChapter) continue;
      const ca = CHAPTERS[rd.a], cb = CHAPTERS[rd.b];
      const touchesSel = state.selChapter && (rd.a === state.selChapter || rd.b === state.selChapter);
      ctx.beginPath();
      ctx.moveTo(ca.x, ca.y);
      ctx.lineTo(cb.x, cb.y);
      ctx.strokeStyle = touchesSel ? C.accent : C.border;
      ctx.lineWidth = (touchesSel ? 1.8 : Math.min(1.4, 0.45 + rd.w * 0.16)) / state.cam.k;
      ctx.globalAlpha = isRipple || isDialectic ? 0.08 : (touchesSel ? 0.78 : (isLight ? 0.35 : 0.22));
      ctx.stroke();
    }
    ctx.restore();

    // 5. Dialectics Overlay (All 126 internal TENSION fault-lines!)
    if (isDialectic) {
      ctx.save();
      for (const l of W.internal_links) {
        if (l.type !== "tension") continue;
        const ca = CHAPTERS[VERSES[l.a].ch], cb = CHAPTERS[VERSES[l.b].ch];
        if (ca.id === cb.id) continue;
        const mx = (ca.x + cb.x) / 2, my = (ca.y + cb.y) / 2 - 24;
        ctx.beginPath();
        ctx.moveTo(ca.x, ca.y);
        ctx.quadraticCurveTo(mx, my, cb.x, cb.y);
        ctx.strokeStyle = C.tension;
        ctx.lineWidth = 1.4 / state.cam.k;
        ctx.globalAlpha = 0.58;
        ctx.setLineDash([4 / state.cam.k, 3 / state.cam.k]);
        ctx.stroke();
      }
      ctx.restore();
    }

    // 6. Live Idea Ripple / Shock Simulation Waves (real BFS edges animated hop-by-hop!)
    if (isRipple) {
      const curStep = Math.floor(state.ripple.step);
      ctx.save();
      for (const e of state.ripple.edges) {
        if (e.hop > curStep) continue;
        const ca = CHAPTERS[VERSES[e.a].ch], cb = CHAPTERS[VERSES[e.b].ch];
        ctx.beginPath();
        ctx.moveTo(ca.x, ca.y);
        const mx = (ca.x + cb.x) / 2 + (e.type === "tension" ? 18 : -12);
        const my = (ca.y + cb.y) / 2 - 18;
        ctx.quadraticCurveTo(mx, my, cb.x, cb.y);
        ctx.strokeStyle = C[e.type] || C.accent;
        ctx.lineWidth = (e.hop === curStep ? 2.4 : 1.5) / state.cam.k;
        ctx.globalAlpha = e.hop === curStep ? 0.92 : 0.50;
        if (e.type === "tension") ctx.setLineDash([5 / state.cam.k, 3 / state.cam.k]);
        else ctx.setLineDash([]);
        ctx.stroke();
      }
      // Expanding pulse ring from seed chapter
      const seedCh = CHAPTERS[VERSES[state.ripple.seed].ch];
      if (seedCh) {
        const pulseR = ((state.phase * 140) % 260) + 20;
        ctx.beginPath();
        ctx.arc(seedCh.x, seedCh.y, pulseR, 0, Math.PI * 2);
        ctx.strokeStyle = C.accent;
        ctx.lineWidth = 2 / state.cam.k;
        ctx.globalAlpha = Math.max(0, 0.65 * (1 - pulseR / 280));
        ctx.setLineDash([]);
        ctx.stroke();
      }
      ctx.restore();
    }

    // 7. Cross-Century Orbital Portal Nodes & Era Arcs
    hitTargets = [];
    const activeEra = stop.eraKey;
    for (const ob of ORBIT_BOOKS) {
      const eraActive = (activeEra === ob.era) || (state.selPortalBook === ob.book);
      const col = eraColor(ob.era);
      // Draw portal arcs from this external book into Kural chapters when its era is active or book selected
      if (eraActive) {
        const chHits = {};
        for (const p of (PORTALS_BY_BOOK[ob.book] || [])) {
          const cid = VERSES[p.v].ch;
          chHits[cid] = (chHits[cid] || 0) + 1;
        }
        ctx.save();
        for (const [cid, cnt] of Object.entries(chHits)) {
          const ch = CHAPTERS[cid];
          ctx.beginPath();
          ctx.moveTo(ob.x, ob.y);
          ctx.quadraticCurveTo(ob.x * 0.45, ob.y * 0.45, ch.x, ch.y);
          ctx.strokeStyle = col;
          ctx.lineWidth = Math.min(2.6, 0.7 + cnt * 0.25) / state.cam.k;
          ctx.globalAlpha = state.selPortalBook === ob.book ? 0.72 : 0.28;
          ctx.stroke();
        }
        ctx.restore();
      }
      // Draw Orbital Book Portal Node
      const r = 10 + Math.sqrt(ob.n) * 0.9;
      ctx.save();
      ctx.globalAlpha = eraActive ? 1 : (leapWeight > 0.4 ? 0.25 : 0.48);
      if (eraActive) {
        const g = ctx.createRadialGradient(ob.x, ob.y, 2, ob.x, ob.y, r + 16);
        g.addColorStop(0, col);
        g.addColorStop(1, "rgba(0,0,0,0)");
        ctx.fillStyle = g;
        ctx.globalAlpha = 0.35;
        ctx.beginPath();
        ctx.arc(ob.x, ob.y, r + 16, 0, Math.PI * 2);
        ctx.fill();
        ctx.globalAlpha = 1;
      }
      ctx.beginPath();
      ctx.arc(ob.x, ob.y, r, 0, Math.PI * 2);
      ctx.fillStyle = C.card;
      ctx.fill();
      ctx.lineWidth = (eraActive ? 2.4 : 1.3) / state.cam.k;
      ctx.strokeStyle = col;
      ctx.stroke();

      ctx.textAlign = "center";
      ctx.fillStyle = eraActive ? C.ink : C.muted;
      ctx.font = `600 ${11 / Math.sqrt(state.cam.k)}px system-ui, sans-serif`;
      ctx.fillText(ob.name, ob.x, ob.y - r - 6);
      ctx.fillStyle = col;
      ctx.font = `600 ${10 / Math.sqrt(state.cam.k)}px system-ui, sans-serif`;
      ctx.fillText(`${ob.n}`, ob.x, ob.y + 3.5);
      ctx.restore();

      const [sx, sy] = worldToScreen(ob.x, ob.y, Wc, Hc);
      hitTargets.push({ kind: "portal", id: ob.book, data: ob, sx, sy, sr: Math.max(16, r * state.cam.k + 4) });
    }

    // 8. 133 Chapter Settlements (colored by realm, sized by internal link hubs, glowing by Era/Sim/Concept)
    const conceptMatchCh = {};
    if (state.conceptFilter) {
      for (const ch of CH_LIST) {
        const hits = ch.vids.filter(vid => VERSES[vid].c.includes(state.conceptFilter)).length;
        if (hits) conceptMatchCh[ch.id] = hits;
      }
    }

    for (const ch of CH_LIST) {
      const col = realmColor(ch.realm);
      const eraScore = activeEra === "sangam" ? (ch.eras.sangam || 0)
        : activeEra === "epics" ? (ch.eras.epics || 0)
        : activeEra === "bhakti" ? (ch.eras.bhakti || 0)
        : activeEra === "leap" || activeEra === "now" ? (ch.beacons.length * 10)
        : ch.int;

      const isSel = state.selChapter === ch.id;
      const isHov = state.hover && state.hover.kind === "chapter" && state.hover.id === ch.id;
      const ripHop = isRipple ? state.ripple.chHit[ch.id] : undefined;
      const ripLit = isRipple && ripHop !== undefined && ripHop <= Math.floor(state.ripple.step);
      const dialLit = isDialectic && (ch.tens > 0 || ch.x_cnt >= 3);
      const conLit = state.conceptFilter ? !!conceptMatchCh[ch.id] : false;

      let dim = false;
      if (isRipple && !ripLit) dim = true;
      else if (isDialectic && !dialLit) dim = true;
      else if (state.conceptFilter && !conLit) dim = true;
      else if (!isRipple && !isDialectic && !state.conceptFilter && activeEra !== "ethics" && eraScore === 0) dim = true;

      const baseR = 5.5 + Math.sqrt(ch.int + 1) * 1.15;
      const r = isSel ? baseR + 3 : baseR;

      ctx.save();
      ctx.globalAlpha = isSel || isHov ? 1 : (dim ? 0.18 : 0.92);

      // Glow if active in current lens
      if (isSel || ripLit || (leapWeight > 0.35 && ch.beacons.length) || conLit) {
        const gCol = (leapWeight > 0.35 && ch.beacons.length) ? C.leap : (ripLit && ripHop === 0 ? C.accent : col);
        const halo = ctx.createRadialGradient(ch.x, ch.y, 2, ch.x, ch.y, r + 14);
        halo.addColorStop(0, gCol);
        halo.addColorStop(1, "rgba(0,0,0,0)");
        ctx.fillStyle = halo;
        ctx.globalAlpha = 0.42;
        ctx.beginPath();
        ctx.arc(ch.x, ch.y, r + 14, 0, Math.PI * 2);
        ctx.fill();
        ctx.globalAlpha = 1;
      }

      ctx.beginPath();
      ctx.arc(ch.x, ch.y, r, 0, Math.PI * 2);
      ctx.fillStyle = (leapWeight > 0.35 && ch.beacons.length) ? C.leap : (dialLit && ch.tens > 0 ? C.tension : col);
      ctx.fill();
      ctx.lineWidth = (isSel ? 2.4 : 1) / state.cam.k;
      ctx.strokeStyle = isSel ? C.ink : C.bg;
      ctx.stroke();

      // Chapter label on zoom or selection or strong era highlight
      if (state.cam.k >= 1.25 || isSel || isHov || (conLit && conceptMatchCh[ch.id] >= 3)) {
        ctx.font = `500 ${10.5 / Math.sqrt(state.cam.k)}px "Noto Serif Tamil", "Tamil Sangam MN", Georgia, serif`;
        ctx.fillStyle = C.ink;
        ctx.textAlign = "center";
        ctx.fillText(`${ch.num}. ${ch.title}`, ch.x, ch.y - r - 4);
      }
      ctx.restore();

      const [sx, sy] = worldToScreen(ch.x, ch.y, Wc, Hc);
      hitTargets.push({ kind: "chapter", id: ch.id, data: ch, sx, sy, sr: Math.max(10, r * state.cam.k + 3) });
    }

    // 9. Altitude-2 Settlement Bloom: 10 Individual Couplet Dwellings around Selected Chapter!
    if (state.selChapter) {
      const vNodes = chapterVerseCoords(state.selChapter);
      const ch = CHAPTERS[state.selChapter];
      // Settlement halo ring
      ctx.save();
      ctx.beginPath();
      ctx.arc(ch.x, ch.y, 30, 0, Math.PI * 2);
      ctx.strokeStyle = C.accent;
      ctx.lineWidth = 1.2 / state.cam.k;
      ctx.globalAlpha = 0.45;
      ctx.stroke();
      ctx.restore();

      // If a specific verse is selected, draw its live internal beams across the whole world!
      if (state.selVerse && VERSES[state.selVerse]) {
        const svNode = vNodes.find(x => x.vid === state.selVerse) || { x: ch.x, y: ch.y };
        ctx.save();
        for (const l of (INT_BY_VERSE[state.selVerse] || [])) {
          const otherId = l.a === state.selVerse ? l.b : l.a;
          const och = CHAPTERS[VERSES[otherId].ch];
          const ovNode = otherId === state.selVerse ? svNode
            : (VERSES[otherId].ch === state.selChapter ? (vNodes.find(x => x.vid === otherId) || och) : och);
          ctx.beginPath();
          ctx.moveTo(svNode.x, svNode.y);
          ctx.quadraticCurveTo((svNode.x + ovNode.x) / 2, (svNode.y + ovNode.y) / 2 - 20, ovNode.x, ovNode.y);
          ctx.strokeStyle = C[l.type] || C.accent;
          ctx.lineWidth = 2 / state.cam.k;
          ctx.globalAlpha = 0.85;
          if (l.type === "tension") ctx.setLineDash([5 / state.cam.k, 3 / state.cam.k]);
          else ctx.setLineDash([]);
          ctx.stroke();
        }
        ctx.restore();
      }

      for (const vn of vNodes) {
        const v = VERSES[vn.vid];
        const isV = state.selVerse === vn.vid;
        const hasLeap = !!v.beacon;
        const vr = isV ? 6.2 : (hasLeap ? 5.2 : 4.2);
        ctx.save();
        ctx.beginPath();
        ctx.arc(vn.x, vn.y, vr, 0, Math.PI * 2);
        ctx.fillStyle = isV ? C.ink : (hasLeap ? C.leap : (v.x ? C.qualifies : C.card));
        ctx.fill();
        ctx.lineWidth = (isV ? 2 : 1.2) / state.cam.k;
        ctx.strokeStyle = hasLeap ? C.leap : C.accent;
        ctx.stroke();
        if (state.cam.k >= 1.35 || isV) {
          ctx.font = `600 ${8.5 / Math.sqrt(state.cam.k)}px system-ui, sans-serif`;
          ctx.fillStyle = C.ink;
          ctx.textAlign = "center";
          ctx.fillText(v.num, vn.x, vn.y - vr - 2.5);
        }
        ctx.restore();
        const [sx, sy] = worldToScreen(vn.x, vn.y, Wc, Hc);
        hitTargets.push({ kind: "verse", id: vn.vid, data: v, sx, sy, sr: Math.max(9, vr * state.cam.k + 4) });
      }
    }

    // 10. 2526 +500-YEAR FORWARD LEAP BEACON SPIRES (Rise straight off their Kural anchor chapters!)
    if (leapWeight > 0.08 || state.mode === "shock") {
      const alpha = state.mode === "shock" ? 1 : Math.min(1, leapWeight * 1.25);
      for (const b of W.beacons) {
        const v = VERSES[b.verse];
        if (!v) continue;
        const ch = CHAPTERS[v.ch];
        const shockDim = state.mode === "shock" && state.activeShock && b.shock !== state.activeShock;
        const isSelB = state.selBeacon === b.id || state.selVerse === b.verse;
        const spireH = (isSelB ? 58 : 42) * alpha;
        const bx = ch.x, by = ch.y - spireH;

        ctx.save();
        ctx.globalAlpha = shockDim ? 0.22 : alpha;

        // Vertical golden beam from classical chapter to 2526 horizon
        const beam = ctx.createLinearGradient(ch.x, ch.y, bx, by);
        beam.addColorStop(0, "rgba(245,197,90,0.12)");
        beam.addColorStop(1, C.leap);
        ctx.strokeStyle = beam;
        ctx.lineWidth = (isSelB ? 2.8 : 1.6) / state.cam.k;
        ctx.beginPath();
        ctx.moveTo(ch.x, ch.y);
        ctx.lineTo(bx, by);
        ctx.stroke();

        // Pulsing beacon diamond at top of spire
        const pulse = isSelB ? 2.5 + Math.sin(state.phase * 4) * 1.8 : 0;
        const dr = (isSelB ? 9.5 : 7) + pulse;
        ctx.beginPath();
        ctx.moveTo(bx, by - dr);
        ctx.lineTo(bx + dr * 0.85, by);
        ctx.lineTo(bx, by + dr);
        ctx.lineTo(bx - dr * 0.85, by);
        ctx.closePath();
        ctx.fillStyle = isSelB ? C.ink : C.leap;
        ctx.fill();
        ctx.lineWidth = 1.5 / state.cam.k;
        ctx.strokeStyle = C.bg;
        ctx.stroke();

        // Beacon label
        ctx.textAlign = "center";
        ctx.font = `600 ${10.5 / Math.sqrt(state.cam.k)}px system-ui, sans-serif`;
        ctx.fillStyle = isSelB ? C.ink : C.leap;
        ctx.fillText(b.title, bx, by - dr - 5);
        ctx.restore();

        const [sx, sy] = worldToScreen(bx, by, Wc, Hc);
        hitTargets.push({ kind: "beacon", id: b.id, data: b, sx, sy, sr: Math.max(14, dr * state.cam.k + 5) });
      }
    }

    ctx.restore(); // camera
    ctx.restore(); // dpr
  }

  // ---- INTERACTIVE 2526 MICRO-TOYS (Inside Inspector Drawer) ----
  let audioCtx = null;
  function playFreq(freq, detune = 0) {
    try {
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "triangle";
      osc.frequency.value = freq;
      osc.detune.value = detune;
      gain.gain.setValueAtTime(0.001, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.18, audioCtx.currentTime + 0.015);
      gain.gain.exponentialRampToValueAtTime(0.0008, audioCtx.currentTime + 0.9);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.95);
    } catch (_) {}
  }

  function renderToyHTML(b) {
    if (b.toy === "mars") {
      return `<div class="toy-box" id="toy-mars">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Mars 6th Thinai Light-Delay</div>
        <label>Earth–Mars Orbital Distance: <b id="mars-min">12.4 min</b> one-way light delay</label>
        <input type="range" id="mars-slider" min="3" max="22" step="0.2" value="12.4">
        <div class="muted" id="mars-out">Transfer window opens every <b>26 months</b> (mirroring Karikalan's monsoon winds). A love letter sent now arrives in 12.4 min—fitting Sangam <i>pālai</i> parting poetry verbatim.</div>
      </div>`;
    }
    if (b.toy === "blackbox") {
      return `<div class="toy-box" id="toy-bb">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Kannagi's Anklet Test</div>
        <div id="bb-out">Terminal prints endlessly: <code>VERDICT: FAIR · FAIR · FAIR</code> (no human signer).</div>
        <button class="btn-primary" id="bb-crack">Crack Open the Black Box</button>
      </div>`;
    }
    if (b.toy === "collapse") {
      return `<div class="toy-box" id="toy-col">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Recursive Model Collapse vs. Open Tank</div>
        <div id="col-vis" style="font-family:monospace;padding:6px 8px;border-radius:6px;background:var(--card)">Gen 0 (Real world): <b>அறம் · sharp coin</b></div>
        <div class="action-row">
          <button class="btn-sec" id="col-copy">Copy Synthetic Coin</button>
          <button class="btn-primary" id="col-open">Crack Hoard → Village Tank</button>
        </div>
      </div>`;
    }
    if (b.toy === "yazh") {
      return `<div class="toy-box" id="toy-yazh">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Playable 2526 Yāzh (Web Audio)</div>
        <div class="yazh-keys">
          <button class="yazh-k" data-hz="261.6">Sa</button>
          <button class="yazh-k" data-hz="293.7">Ri</button>
          <button class="yazh-k" data-hz="329.6">Ga</button>
          <button class="yazh-k" data-hz="392.0">Pa</button>
          <button class="yazh-k" data-hz="440.0">Da</button>
          <button class="yazh-k wrong" data-hz="392.0" data-detune="38">Wrong Note ✦</button>
        </div>
        <div class="muted" id="yazh-out">Strum the strings—the 2526 yāzh keeps one intentionally bent string so the room knows a human is playing.</div>
      </div>`;
    }
    if (b.toy === "lamp") {
      return `<div class="toy-box" id="toy-lamp">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · The 2190 Device Sold on Turning Off</div>
        <div class="lamp-grid">${["Feed", "Ping", "Score", "Alert", "Stream", "Auto", "Sync", "Clay Lamp"].map((lb, i) =>
          `<button class="lamp-cell" data-lamp="${i}">${lb}</button>`).join("")}</div>
        <div class="muted" id="lamp-out">Tap the glowing feeds to turn them off until only the quiet lamp remains.</div>
      </div>`;
    }
    if (b.toy === "retract") {
      return `<div class="toy-box" id="toy-ret">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Tortoise Retraction Switch</div>
        <div id="ret-out">Bio-edit trail advancing across river into an unasked valley: <b>██████░░░░ 60%</b></div>
        <button class="btn-primary" id="ret-btn">Enforce Call-Back Switch (Kural 126)</button>
      </div>`;
    }
    if (b.toy === "ageing") {
      return `<div class="toy-box" id="toy-age">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · The Unmovable Fourth Slider</div>
        <label>Tiredness: <input type="range" min="0" max="100" value="40"></label>
        <label>Ageing: <input type="range" id="age-sl" min="0" max="100" value="82"></label>
        <div class="muted" id="age-out">Try sliding Ageing to 0%—empirically, no hallmark of human ageing has been reversed (contradicting literal longevity claims).</div>
      </div>`;
    }
    if (b.toy === "forget") {
      return `<div class="toy-box" id="toy-fgt">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Record Half-Life Dial</div>
        <input type="range" id="fgt-sl" min="0" max="100" value="15">
        <div class="muted" id="fgt-out"><b>2040 Immortal Ledger:</b> Every error from age 14 follows forever. Nobody can change.</div>
      </div>`;
    }
    if (b.toy === "mask") {
      return `<div class="toy-box" id="toy-mask">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Blind Speaker Mask</div>
        <div id="mask-q"><i>"If the mind is straight, no mantra or breath-holding is needed."</i> — Speaker: <b id="mask-who">[MASKED]</b></div>
        <button class="btn-primary" id="mask-btn">Weigh First, Then Unmask</button>
      </div>`;
    }
    if (b.toy === "breath") {
      return `<div class="toy-box" id="toy-br">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Drop the 64% Dashboard</div>
        <div id="br-out">Smart ring readout: <b>Awakening 64%</b> (leaderboard rank #412)</div>
        <button class="btn-primary" id="br-btn">Leave Ring on Windowsill</button>
      </div>`;
    }
    if (b.toy === "row") {
      return `<div class="toy-box" id="toy-row">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · Roll Up the Score Screen</div>
        <div id="row-out">Row A (Score 98+) │ <b>[SCREEN]</b> │ Row B (Unscored)</div>
        <button class="btn-primary" id="row-btn">Roll Up Screen → One Feast Row</button>
      </div>`;
    }
    if (b.toy === "consent") {
      return `<div class="toy-box" id="toy-con">
        <div class="k" style="margin:0;color:var(--leap)">Interactive · 2150 Bedside Manners</div>
        <div id="con-out">Three fingers pause a hand's width above the wrist. Waiting.</div>
        <button class="btn-primary" id="con-btn">Turn Palm Up (Offer Wrist)</button>
      </div>`;
    }
    return "";
  }

  function wireToys() {
    const ms = document.getElementById("mars-slider");
    if (ms) ms.addEventListener("input", () => {
      const m = parseFloat(ms.value).toFixed(1);
      document.getElementById("mars-min").textContent = `${m} min`;
      document.getElementById("mars-out").innerHTML =
        `One-way light delay: <b>${m} min</b> (${(m * 2).toFixed(1)} min round-trip). Transfer window every <b>26 months</b>. Sangam's <i>pālai</i> poems of separation cross into planetary distance without changing a single human emotion.`;
    });
    const bb = document.getElementById("bb-crack");
    if (bb) bb.addEventListener("click", () => {
      document.getElementById("bb-out").innerHTML =
        `<b style="color:var(--leap)">Case cracked open!</b> Underneath the automated print: <code>Weighed by: K. Selvi · Audit ID #409 · Sign-off required</code>. (Silappathikaram 20 rule.)`;
      bb.disabled = true; bb.textContent = "Accountable Signer Revealed";
    });
    const cc = document.getElementById("col-copy");
    if (cc) {
      let gen = 0;
      const stages = ["அறம் · sharp coin", "அறம் · slightly soft edges", "அற… · faded stamp", "… · blurred disc", "◌ · blank synthetic coin (model collapse)"];
      cc.addEventListener("click", () => {
        gen = Math.min(stages.length - 1, gen + 1);
        document.getElementById("col-vis").innerHTML = `Gen ${gen} (Self-copied): <b>${stages[gen]}</b>`;
      });
      document.getElementById("col-open").addEventListener("click", () => {
        gen = 0;
        document.getElementById("col-vis").innerHTML = `<b style="color:var(--agrees)">Sluice open!</b> Fresh living water enters the shared village <i>ēri</i> tank—real-world feedback restored.`;
      });
    }
    document.querySelectorAll(".yazh-k").forEach(k => {
      k.addEventListener("click", () => {
        const det = +(k.dataset.detune || 0);
        playFreq(+k.dataset.hz, det);
        document.getElementById("yazh-out").textContent = det
          ? "Bent string sounded (+38 cents)—the ten people on stools lean in. Nobody can automate risking a real mistake."
          : `Strummed ${k.textContent} (${k.dataset.hz} Hz). Try the Wrong Note key.`;
      });
    });
    const lamps = document.querySelectorAll(".lamp-cell");
    if (lamps.length) lamps.forEach(btn => {
      btn.addEventListener("click", () => {
        btn.classList.toggle("off");
        const on = [...lamps].filter(x => !x.classList.contains("off"));
        document.getElementById("lamp-out").textContent = on.length === 0
          ? "Complete quiet. One thread of smoke rises in the dark, and nobody minds."
          : on.length === 1 && on[0].textContent === "Clay Lamp"
          ? "Every feed switched off. Only the clay lamp stays—ready to go out cleanly at dusk."
          : `${on.length} screens still glowing.`;
      });
    });
    const ret = document.getElementById("ret-btn");
    if (ret) ret.addEventListener("click", () => {
      document.getElementById("ret-out").innerHTML =
        `<b style="color:var(--agrees)">Retracted to 0%.</b> Rules logged: (1) downstream life says yes first, (2) call-back switch verified before release, (3) measure before boasting.`;
      ret.disabled = true; ret.textContent = "Safely Retracted";
    });
    const age = document.getElementById("age-sl");
    if (age) age.addEventListener("input", () => {
      if (+age.value < 75) {
        age.value = 78;
        document.getElementById("age-out").innerHTML =
          `<b style="color:var(--tension)">Slider resisted!</b> In our blinded science audit, zero hallmarks of human ageing have been reversed. The body's added decades are for craft and care, not undying flesh.`;
      }
    });
    const fgt = document.getElementById("fgt-sl");
    if (fgt) fgt.addEventListener("input", () => {
      const v = +fgt.value;
      document.getElementById("fgt-out").innerHTML = v < 35
        ? "<b>2040 Immortal Ledger:</b> Every error from age 14 follows forever. Nobody can change."
        : v < 75
        ? "<b>2260 Expiring Civic Records:</b> Errors age out on schedule; forgiveness becomes structurally possible again."
        : "<b>Dawn Rice-Flour Kolam:</b> Drawn with care at sunrise, carried off by ants—only what people choose to recopy survives.";
    });
    const mk = document.getElementById("mask-btn");
    if (mk) mk.addEventListener("click", () => {
      document.getElementById("mask-who").textContent = "Siddhar Agasthiyar (s:2414) ↔ Kural 34 (sound parallel_domain)";
      mk.disabled = true; mk.textContent = "Unmasked · Substance Weighed First";
    });
    const br = document.getElementById("br-btn");
    if (br) br.addEventListener("click", () => {
      document.getElementById("br-out").innerHTML =
        `<b style="color:var(--agrees)">Ring left on windowsill.</b> Notification: <i>"Windowsill achieved 64% Awakening!"</i> Meanwhile, slow 6-breaths/min cadence stays—backed by the blinded science benchmark (17/300 strong, 0/100 controls).`;
      br.disabled = true;
    });
    const rw = document.getElementById("row-btn");
    if (rw) rw.addEventListener("click", () => {
      document.getElementById("row-out").innerHTML =
        `<b style="color:var(--agrees)">One unbroken row:</b> 🍃 next · 🍃 next · 🍃 next · 🍃 next (Kural 972's 24 sound links upheld).`;
      rw.disabled = true;
    });
    const cn = document.getElementById("con-btn");
    if (cn) cn.addEventListener("click", () => {
      document.getElementById("con-out").innerHTML =
        `<b style="color:var(--agrees)">Consent given.</b> The fourth part of Kural 950 (<i>uzhaicchelvān</i>—the one who stays by the bed) takes a seat beside you.`;
      cn.disabled = true;
    });
  }

  // ---- FLOATING SIM RIBBON ----
  function renderRibbon() {
    const rb = document.getElementById("sim-ribbon");
    if (state.mode === "explore") {
      if (state.conceptFilter) {
        const ci = W.concepts[state.conceptFilter];
        rb.hidden = false;
        rb.innerHTML = `<span>Concept lens: <b class="ta">${esc(ci.ta)}</b> ${esc(state.conceptFilter)} (${ci.n} couplets)</span>
          <button class="ribbon-chip" id="clr-con">✕ Clear</button>`;
        document.getElementById("clr-con").onclick = () => { state.conceptFilter = null; renderRibbon(); renderDrawer(); };
      } else {
        rb.hidden = true;
      }
      return;
    }
    rb.hidden = false;
    if (state.mode === "ripple") {
      const seeds = [
        ["k:972", "972 Equal Birth"], ["k:34", "34 Spotless Mind"], ["k:222", "222 Giving"],
        ["k:423", "423 True Substance"], ["k:118", "118 Balance"], ["k:331", "331 Impermanence"]
      ];
      rb.innerHTML = `<span class="muted">Seed couplet:</span>` +
        seeds.map(([id, lb]) => `<button class="ribbon-chip${state.ripple.seed === id ? " on" : ""}" data-seed="${id}">${lb}</button>`).join("") +
        (state.ripple.seed ? `<span style="color:var(--accent)"><b>${Object.keys(state.ripple.dist).length}</b> verses · <b>${Object.keys(state.ripple.chHit).length}</b> ch · <b>${state.ripple.portalsHit}</b> portals</span>` : "");
      rb.querySelectorAll("[data-seed]").forEach(b => b.onclick = () => runRipple(b.dataset.seed));
    } else if (state.mode === "dialectic") {
      const intTens = W.internal_links.filter(l => l.type === "tension").length;
      const crossTens = W.portals.filter(p => p.type === "tension").length;
      rb.innerHTML = `<span><b style="color:var(--tension)">${intTens}</b> internal tensions · <b style="color:var(--tension)">${crossTens}</b> cross-book tensions · <b>${W.meta.contested}</b> commentator-disputed couplets</span>`;
    } else if (state.mode === "shock") {
      rb.innerHTML = `<span class="muted">2526 Shock:</span>` +
        W.shocks.map(s => `<button class="ribbon-chip${state.activeShock === s.id ? " on" : ""}" data-shock="${s.id}">${esc(s.title)}</button>`).join("");
      rb.querySelectorAll("[data-shock]").forEach(b => b.onclick = () => runMultiShock(b.dataset.shock));
    }
  }

  // ---- RIGHT INSPECTOR DRAWER ----
  function renderDrawer() {
    const el = document.getElementById("drawer");
    const stop = activeStop();

    // 1. Specific 2526 Beacon Selected
    if (state.selBeacon && BEACON_BY_ID[state.selBeacon]) {
      const b = BEACON_BY_ID[state.selBeacon];
      const v = VERSES[b.verse];
      const ch = CHAPTERS[v.ch];
      const ports = PORTALS_BY_VERSE[b.verse] || [];
      el.innerHTML = `
        <div class="action-row">
          <button class="btn-sec" data-act="back-overview">← All 2526 Leaps</button>
          <button class="btn-sec" data-verse="${v.id}">Inspect Kural ${v.num} in KG</button>
        </div>
        <div class="leap-box">
          <div class="pills"><span class="pill leap">${esc(b.year)}</span><span class="pill">${esc(b.category)}</span></div>
          <h2>${esc(b.title)}</h2>
          <p style="margin:0;font-size:14px;font-weight:500">${esc(b.headline)}</p>
          <p class="tamil-verse">${v.t.map(esc).join("<br>")}</p>
          <div class="muted" style="font-size:12px"><b>Kural ${v.num}</b> · <span class="ta">${esc(ch.title)}</span> — ${esc(v.r)}</div>
          <div class="leap-morph">
            <div class="leap-step"><b>Then (Classical Anchor)</b>${esc(b.then)}</div>
            <div class="leap-step"><b>2026 (Present Seed)</b>${esc(b.now)}</div>
            <div class="leap-step s-future"><b>2526 (+500-Year Leap · கற்பனை)</b>${esc(b.future)}</div>
          </div>
          ${renderToyHTML(b)}
          <div class="card" style="background:var(--bg)">
            <div class="k" style="color:var(--leap)">Question for 2526</div>
            <p><b>${esc(b.question)}</b></p>
            <p class="muted" style="font-size:12px">Ledger line: <span class="ta">${esc(b.ledger)}</span></p>
          </div>
        </div>
        <div class="action-row">
          <button class="btn-primary" data-ripple="${v.id}">▶ Ripple This Couplet Across World</button>
          <a class="btn-sec" href="../../viz/index.html#verse-${encodeURIComponent(v.id)}" target="_blank">Open in Corpus Atlas ↗</a>
        </div>
        ${ports.length ? `<div><div class="k">Connected Cross-Century Portals (${ports.length})</div><div class="list">${ports.slice(0, 6).map(portalCardHTML).join("")}</div></div>` : ""}
      `;
      wireDrawerActions();
      wireToys();
      return;
    }

    // 2. Specific Verse Selected
    if (state.selVerse && VERSES[state.selVerse]) {
      const v = VERSES[state.selVerse];
      const ch = CHAPTERS[v.ch];
      const intLinks = INT_BY_VERSE[v.id] || [];
      const ports = PORTALS_BY_VERSE[v.id] || [];
      const leap = BEACON_BY_VERSE[v.id];
      el.innerHTML = `
        <div class="action-row">
          <button class="btn-sec" data-chapter="${ch.id}">← Ch. ${ch.num} (${esc(ch.title)})</button>
          <button class="btn-primary" data-ripple="${v.id}">▶ Ripple Idea</button>
        </div>
        <div>
          <div class="k">${esc(ch.section)} · Chapter ${ch.num}</div>
          <h2>Kural ${v.num} <span class="ta muted" style="font-weight:400;font-size:15px">${esc(ch.title)}</span></h2>
        </div>
        <p class="tamil-verse">${v.t.map(esc).join("<br>")}</p>
        <div class="pills">
          <span class="pill hi">${intLinks.length} internal sound links</span>
          <span class="pill hi">${ports.length} cross-century portals</span>
          ${v.x ? '<span class="pill tension">Commentators differ</span>' : ""}
          ${leap ? `<button class="pill leap btn" data-beacon="${leap.id}">✦ 2526 Leap: ${esc(leap.title)}</button>` : ""}
        </div>
        <div class="card">
          <div class="k">Graph Reading</div>
          <p>${esc(v.r)}</p>
          ${v.n ? `<div class="k" style="margin-top:6px">Nuance</div><p class="muted">${esc(v.n)}</p>` : ""}
        </div>
        <div>
          <div class="k">Concepts (click to light up across all 133 chapters)</div>
          <div class="pills">${v.c.map(c => `<button class="pill btn" data-concept="${esc(c)}">${esc(c)} <span class="ta muted">${esc(W.concepts[c]?.ta || "")}</span></button>`).join("")}</div>
        </div>
        ${v.pos.length ? `<div class="card"><div class="k">Commentator Positions (Public-Domain Quotes Only)</div>${v.pos.map(([by, pos, q]) =>
          `<div style="border-left:2px solid var(--border);padding-left:8px;margin-top:4px"><b style="text-transform:capitalize;font-size:12px">${esc(by)}</b><p>${esc(pos)}</p>${q ? `<p class="ta muted" style="font-size:12.5px;margin-top:2px">${esc(q)}</p>` : ""}</div>`).join("")}</div>` : ""}
        <div>
          <div class="k">Cross-Century Wormhole Portals (${ports.length})</div>
          <div class="list">${ports.length ? ports.slice(0, 10).map(portalCardHTML).join("") : '<p class="muted" style="margin:0;font-size:12.5px">No cross-book sound portals from this couplet.</p>'}</div>
        </div>
        <div>
          <div class="k">Internal Tirukkural Connections (${intLinks.length})</div>
          <div class="list">${intLinks.length ? intLinks.slice(0, 12).map(l => {
            const other = l.a === v.id ? l.b : l.a;
            const ov = VERSES[other];
            return `<button class="card-btn" data-verse="${other}">
              <span class="row-top"><i class="sw" style="background:var(--${l.type})"></i>${esc(l.type.replace("_", " "))} → Kural ${ov.num} <span class="ta muted" style="font-weight:400">${esc(CHAPTERS[ov.ch].title)}</span></span>
              <span class="mini-ta">${esc(ov.t[0])}</span>
              <p>${esc(l.note)}</p>
            </button>`;
          }).join("") : '<p class="muted" style="margin:0;font-size:12.5px">No internal sound links from this couplet.</p>'}</div>
        </div>
        <div class="action-row">
          <a class="btn-sec" href="../../viz/index.html#verse-${encodeURIComponent(v.id)}" target="_blank">Open in Corpus Atlas ↗</a>
          <a class="btn-sec" href="../../research-atlas/dist/index.html" target="_blank">Research Atlas ↗</a>
        </div>
      `;
      wireDrawerActions();
      return;
    }

    // 3. Specific Chapter Selected
    if (state.selChapter && CHAPTERS[state.selChapter]) {
      const ch = CHAPTERS[state.selChapter];
      const chPortals = ch.vids.flatMap(vid => PORTALS_BY_VERSE[vid] || []);
      el.innerHTML = `
        <div class="action-row">
          <button class="btn-sec" data-act="back-overview">← Full Kural World</button>
          <button class="btn-primary" data-ripple="${ch.vids[0]}">▶ Ripple From Ch. ${ch.num}</button>
        </div>
        <div>
          <div class="k">Settlement · Chapter ${ch.num} of 133 · ${esc(ch.section)}</div>
          <h2 class="ta">${esc(ch.title)}</h2>
          <p class="muted" style="margin:4px 0 0;font-size:13px">${esc(ch.theme)}</p>
        </div>
        <div class="stat-bar">
          <div class="stat-cell"><b>${ch.int}</b><span>Internal Links</span></div>
          <div class="stat-cell"><b>${chPortals.length}</b><span>Time Portals</span></div>
          <div class="stat-cell"><b>${ch.x_cnt}</b><span>Contested</span></div>
        </div>
        <div>
          <div class="k">10 Couplet Dwellings (gold border = 2526 Leap Anchor)</div>
          <div class="verse-grid">${ch.vids.map(vid => {
            const v = VERSES[vid];
            return `<button class="v-tile${v.beacon ? " leap-v" : ""}" data-verse="${vid}">${v.num}${v.beacon ? " ✦" : ""}</button>`;
          }).join("")}</div>
        </div>
        <div>
          <div class="k">Couplets in This Chapter</div>
          <div class="list">${ch.vids.map(vid => {
            const v = VERSES[vid];
            return `<button class="card-btn" data-verse="${vid}">
              <span class="row-top">Kural ${v.num} ${v.beacon ? '<span class="pill leap">2526 Leap</span>' : ""} ${v.x ? '<span class="pill tension">Contested</span>' : ""} <span class="muted" style="margin-left:auto;font-weight:400">${v.deg} int · ${v.pdeg} portals</span></span>
              <span class="mini-ta">${esc(v.t.join(" / "))}</span>
              <p>${esc(v.r)}</p>
            </button>`;
          }).join("")}</div>
        </div>
      `;
      wireDrawerActions();
      return;
    }

    // 4. External Orbital Book Selected (Cross-Century Wormhole View!)
    if (state.selPortalBook && PORTALS_BY_BOOK[state.selPortalBook]) {
      const list = PORTALS_BY_BOOK[state.selPortalBook];
      const info = W.meta.top_portal_books.find(x => x.book === state.selPortalBook) || { name: state.selPortalBook, ta: "" };
      el.innerHTML = `
        <div class="action-row"><button class="btn-sec" data-act="back-overview">← Back to World</button></div>
        <div>
          <div class="k">Inter-World Wormhole · ${list.length} Sound Bridges</div>
          <h2>Tirukkural ↔ ${esc(info.name)} <span class="ta muted" style="font-weight:400;font-size:15px">${esc(info.ta)}</span></h2>
          <p class="muted" style="margin:4px 0 0;font-size:12.5px">Click any bridge to fly straight into the anchored Kural couplet inside the world.</p>
        </div>
        <div class="list">${list.slice(0, 24).map(portalCardHTML).join("")}</div>
      `;
      wireDrawerActions();
      return;
    }

    // 5. Default Overview (adapts to Active Time Era or Simulation Mode!)
    if (stop.id === "leap" || state.mode === "shock") {
      const shownBeacons = state.mode === "shock" && state.activeShock
        ? W.beacons.filter(b => b.shock === state.activeShock)
        : W.beacons;
      el.innerHTML = `
        <div class="leap-box">
          <div class="pills"><span class="pill leap">2526 CE · +500-Year Forward Leap · கற்பனை</span></div>
          <h2>From Tirukkural to 2526</h2>
          <p style="margin:0;font-size:13px;color:var(--muted)">Every golden spire rising out of the Kural world is anchored to a verified couplet and carries a playable micro-experiment (Mars 6th Thinai, Model-Collapse Tank, Kannagi's Black Box, Wrong-Note Yāzh, Tortoise Retraction).</p>
        </div>
        <div>
          <div class="k">${shownBeacons.length} Forward-Leap Beacons (click to enter)</div>
          <div class="list">${shownBeacons.map(b => `
            <button class="card-btn" data-beacon="${b.id}">
              <span class="row-top"><span style="color:var(--leap)">✦</span> ${esc(b.title)} <span class="pill" style="margin-left:auto">Kural ${VERSES[b.verse].num}</span></span>
              <p>${esc(b.headline)}</p>
            </button>
          `).join("")}</div>
        </div>
        <div class="card">
          <div class="k" style="color:var(--leap)">Line 14 · Your Own nilai.md Entry</div>
          <p class="muted" style="font-size:12px">Saved locally on your device. Add what you think humans must keep across the next 500 years:</p>
          <input id="ledger14" class="ledger-input" value="${esc(state.ledgerNote)}" placeholder="14. What stays human in 2526…">
          <div class="action-row" style="margin-top:4px">
            <button class="btn-primary" id="btn-export-md">Download My nilai.md</button>
          </div>
        </div>
      `;
      wireDrawerActions();
      const l14 = document.getElementById("ledger14");
      if (l14) l14.addEventListener("input", () => {
        state.ledgerNote = l14.value;
        localStorage.setItem("ulagam_line14", state.ledgerNote);
      });
      const expBtn = document.getElementById("btn-export-md");
      if (expBtn) expBtn.addEventListener("click", () => {
        const md = `# nilai.md · Line 14 from Tirukkural World (2526 Horizon)\n\n` +
          W.beacons.map((b, i) => `${i + 1}. ${b.ledger} (${b.verse})`).join("\n") +
          `\n14. ${state.ledgerNote || "(left open)"}\n`;
        const blob = new Blob([md], { type: "text/markdown" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "nilai-2526-ledger.md";
        a.click();
      });
      return;
    }

    // Standard World Overview + Ripple Telemetry / Top Portals
    const topBeacons = W.beacons.slice(0, 4);
    el.innerHTML = `
      <div>
        <div class="k">Book-World #1 · Vertical Slice Prototype</div>
        <h2>World of ${esc(W.meta.name)} <span class="ta" style="color:var(--accent)">${esc(W.meta.tamil)}</span></h2>
        <p class="muted" style="margin:4px 0 0;font-size:13px">One complete book's Knowledge Graph rendered as a navigable world—connected backward to Sangam, forward through Epics &amp; Siddhars, and leaping +500 years to 2526 CE.</p>
      </div>
      <div class="stat-bar">
        <div class="stat-cell"><b>${W.meta.verses.toLocaleString()}</b><span>Couplets</span></div>
        <div class="stat-cell"><b>${W.meta.internal_sound.toLocaleString()}</b><span>Internal Links</span></div>
        <div class="stat-cell"><b>${W.meta.cross_sound.toLocaleString()}</b><span>Time Portals</span></div>
      </div>
      <div class="card">
        <div class="k">How to Explore &amp; Simulate</div>
        <p><b>1. Zoom / Click any settlement</b> to bloom its 10 couplet dwellings and follow live sound links.</p>
        <p><b>2. Scrub the Time Dock below</b> from <b>300 BCE Sangam</b> → <b>1300 CE Siddhars</b> → <b>2526 ✦</b> to see portals and golden 500-year leap spires ignite.</p>
        <p><b>3. Run ▶ Idea Ripple Sim</b> or <b>✦ 2526 Shock Sim</b> in the top bar to watch real breadth-first waves propagate across verified sound edges.</p>
      </div>
      <div>
        <div class="k">Jump Straight to a 500-Year Leap Beacon</div>
        <div class="list">${topBeacons.map(b => `
          <button class="card-btn" data-beacon="${b.id}">
            <span class="row-top"><span style="color:var(--leap)">✦</span> ${esc(b.title)} <span class="pill" style="margin-left:auto">Kural ${VERSES[b.verse].num}</span></span>
            <p>${esc(b.headline)}</p>
          </button>
        `).join("")}</div>
      </div>
      <div>
        <div class="k">Strongest Connected Worlds (Click to Open Wormhole)</div>
        <div class="pills">${W.meta.top_portal_books.slice(0, 10).map(b =>
          `<button class="pill btn" data-portal-book="${b.book}">${esc(b.name)} <b>${b.n}</b></button>`).join("")}</div>
      </div>
      <div class="action-row">
        <a class="btn-sec" href="../../viz/index.html" target="_blank">Open Full 40-Book Corpus Atlas ↗</a>
        <a class="btn-sec" href="../../research-atlas/dist/index.html" target="_blank">Research Atlas ↗</a>
      </div>
    `;
    wireDrawerActions();
  }

  function portalCardHTML(p) {
    const ev = W.ext_verses[p.to];
    const kv = VERSES[p.v];
    return `<button class="card-btn" data-verse="${p.v}">
      <span class="row-top"><i class="sw" style="background:var(--${p.type})"></i>Kural ${kv.num} ↔ ${esc(ev ? ev.name : p.to)} <span class="pill" style="margin-left:auto">${esc(p.type.replace("_", " "))}</span></span>
      ${ev && ev.t.length ? `<span class="mini-ta">${esc(ev.t.slice(0, 2).join(" / "))}</span>` : ""}
      <p>${esc(p.note)}</p>
    </button>`;
  }

  function wireDrawerActions() {
    const el = document.getElementById("drawer");
    el.querySelectorAll("[data-act='back-overview']").forEach(b => b.onclick = () => {
      state.selVerse = null; state.selChapter = null; state.selPortalBook = null; state.selBeacon = null;
      fitWorld(); renderDrawer();
    });
    el.querySelectorAll("[data-chapter]").forEach(b => b.onclick = () => focusChapter(b.dataset.chapter));
    el.querySelectorAll("[data-verse]").forEach(b => b.onclick = () => focusVerse(b.dataset.verse));
    el.querySelectorAll("[data-beacon]").forEach(b => b.onclick = () => focusBeacon(b.dataset.beacon));
    el.querySelectorAll("[data-portal-book]").forEach(b => b.onclick = () => focusPortalBook(b.dataset.portalBook));
    el.querySelectorAll("[data-ripple]").forEach(b => b.onclick = () => { setMode("ripple"); runRipple(b.dataset.ripple); });
    el.querySelectorAll("[data-concept]").forEach(b => b.onclick = () => {
      state.conceptFilter = state.conceptFilter === b.dataset.concept ? null : b.dataset.concept;
      renderRibbon();
    });
  }

  // ---- NAVIGATION HELPERS ----
  function focusChapter(cid) {
    const ch = CHAPTERS[cid];
    if (!ch) return;
    state.selChapter = cid; state.selVerse = null; state.selPortalBook = null; state.selBeacon = null;
    flyTo(ch.x, ch.y, Math.max(state.cam.tk, 2.0));
    renderDrawer();
  }
  function focusVerse(vid) {
    const v = VERSES[vid];
    if (!v) return;
    const ch = CHAPTERS[v.ch];
    state.selChapter = v.ch; state.selVerse = vid; state.selPortalBook = null; state.selBeacon = null;
    flyTo(ch.x, ch.y, Math.max(state.cam.tk, 2.15));
    renderDrawer();
  }
  function focusBeacon(bid) {
    const b = BEACON_BY_ID[bid];
    if (!b) return;
    const ch = CHAPTERS[VERSES[b.verse].ch];
    state.selBeacon = bid; state.selVerse = b.verse; state.selChapter = ch.id; state.selPortalBook = null;
    if (state.t < 0.85) { state.t = 1.0; document.getElementById("time-slider").value = 100; syncTimeUI(); }
    flyTo(ch.x, ch.y - 24, 1.55);
    renderDrawer();
  }
  function focusPortalBook(bk) {
    state.selPortalBook = bk; state.selVerse = null; state.selChapter = null; state.selBeacon = null;
    const ob = ORBIT_BOOKS.find(x => x.book === bk);
    if (ob) {
      const stopI = TIME_STOPS.findIndex(s => s.eraKey === ob.era);
      if (stopI >= 0) { state.t = TIME_STOPS[stopI].t; document.getElementById("time-slider").value = state.t * 100; syncTimeUI(); }
    }
    fitWorld();
    renderDrawer();
  }

  // ---- MODE & TIME CONTROLS ----
  function setMode(m) {
    state.mode = m;
    ["explore", "ripple", "dialectic", "shock"].forEach(k => {
      document.getElementById("m-" + k).setAttribute("aria-selected", String(k === m));
    });
    if (m === "ripple" && !state.ripple.seed) runRipple(state.selVerse || "k:972");
    if (m === "shock" && !state.activeShock) runMultiShock(W.shocks[0].id);
    if (m === "explore") { state.activeShock = null; }
    renderRibbon();
    renderDrawer();
  }
  document.getElementById("m-explore").onclick = () => setMode("explore");
  document.getElementById("m-ripple").onclick = () => setMode("ripple");
  document.getElementById("m-dialectic").onclick = () => setMode("dialectic");
  document.getElementById("m-shock").onclick = () => setMode("shock");

  function syncTimeUI() {
    const idx = stopIdx(state.t);
    const st = TIME_STOPS[idx];
    document.getElementById("hud-era").textContent = st.title;
    document.getElementById("hud-desc").textContent = st.desc;
    document.querySelectorAll(".t-stop").forEach(b => b.classList.toggle("on", +b.dataset.stop === idx));
  }

  const slider = document.getElementById("time-slider");
  slider.addEventListener("input", () => {
    state.playing = false; syncPlayBtn();
    state.t = parseFloat(slider.value) / 100;
    syncTimeUI();
    if (!state.selVerse && !state.selChapter && !state.selBeacon) renderDrawer();
  });
  document.getElementById("time-stops").addEventListener("click", e => {
    const b = e.target.closest("[data-stop]");
    if (!b) return;
    state.playing = false; syncPlayBtn();
    state.t = TIME_STOPS[+b.dataset.stop].t;
    slider.value = state.t * 100;
    syncTimeUI();
    if (+b.dataset.stop === TIME_STOPS.length - 1) {
      state.selChapter = null; state.selVerse = null; state.selPortalBook = null; state.selBeacon = null;
      fitWorld();
    }
    renderDrawer();
  });
  function syncPlayBtn() {
    document.getElementById("play-ico").textContent = state.playing ? "⏸" : "▶";
    document.getElementById("play-lbl").textContent = state.playing ? "Pause" : "Travel Time";
  }
  document.getElementById("btn-play").onclick = () => {
    if (!state.playing && state.t >= 0.99) state.t = 0;
    state.playing = !state.playing;
    syncPlayBtn();
  };

  // Theme & Fit
  document.getElementById("btn-fit").onclick = fitWorld;
  document.getElementById("btn-theme").onclick = () => {
    const cur = document.documentElement.getAttribute("data-theme");
    document.documentElement.setAttribute("data-theme", cur === "dark" ? "light" : "dark");
  };

  // ---- SEARCH ----
  const qInput = document.getElementById("q");
  const qDrop = document.getElementById("q-drop");
  qInput.addEventListener("input", () => {
    const raw = qInput.value.trim().toLowerCase();
    if (!raw) { qDrop.hidden = true; return; }
    const hits = [];
    // Exact couplet number
    if (/^\d+$/.test(raw) && VERSES["k:" + raw]) {
      const v = VERSES["k:" + raw];
      hits.push({ kind: "verse", id: v.id, title: `Kural ${v.num} · ${CHAPTERS[v.ch].title}`, sub: v.r });
    }
    // Beacons
    for (const b of W.beacons) {
      if (b.title.toLowerCase().includes(raw) || b.headline.toLowerCase().includes(raw)) {
        hits.push({ kind: "beacon", id: b.id, title: `✦ 2526 Leap: ${b.title}`, sub: b.headline });
      }
    }
    // Concepts
    for (const [cid, ci] of Object.entries(W.concepts)) {
      if (cid.includes(raw) || ci.ta.includes(raw) || ci.gloss.toLowerCase().includes(raw)) {
        hits.push({ kind: "concept", id: cid, title: `Concept: ${cid} (${ci.ta}) · ${ci.n} couplets`, sub: ci.gloss });
        if (hits.length >= 10) break;
      }
    }
    // Verses (Tamil or English reading)
    if (hits.length < 12) {
      for (const v of Object.values(VERSES)) {
        if (v.t.join(" ").toLowerCase().includes(raw) || v.r.toLowerCase().includes(raw)) {
          hits.push({ kind: "verse", id: v.id, title: `Kural ${v.num} · ${CHAPTERS[v.ch].title}`, sub: v.r.slice(0, 110) });
          if (hits.length >= 12) break;
        }
      }
    }
    qDrop.hidden = false;
    qDrop.innerHTML = hits.length
      ? hits.map(h => `<button class="q-item" data-qk="${h.kind}" data-qid="${esc(h.id)}"><b>${esc(h.title)}</b><small>${esc(h.sub)}</small></button>`).join("")
      : '<div class="q-item muted">No matching couplet, concept, or 2526 beacon.</div>';
  });
  qDrop.addEventListener("click", e => {
    const b = e.target.closest("[data-qk]");
    if (!b) return;
    qDrop.hidden = true; qInput.value = "";
    if (b.dataset.qk === "verse") focusVerse(b.dataset.qid);
    else if (b.dataset.qk === "beacon") focusBeacon(b.dataset.qid);
    else if (b.dataset.qk === "concept") { state.conceptFilter = b.dataset.qid; fitWorld(); renderRibbon(); }
  });
  document.addEventListener("click", e => { if (!e.target.closest(".search-wrap")) qDrop.hidden = true; });

  // ---- CANVAS POINTER INTERACTIONS (Pan, Wheel-Zoom, Hover, Click) ----
  let dragging = false, dragMoved = false, lastX = 0, lastY = 0;
  const tip = document.getElementById("tip");

  function hitTest(mx, my) {
    // Check in reverse draw priority: beacon -> verse -> chapter -> portal
    for (let i = hitTargets.length - 1; i >= 0; i--) {
      const h = hitTargets[i];
      if (Math.hypot(mx - h.sx, my - h.sy) <= h.sr) return h;
    }
    return null;
  }

  canvas.addEventListener("mousedown", e => {
    dragging = true; dragMoved = false; lastX = e.clientX; lastY = e.clientY;
    canvas.classList.add("dragging");
  });
  window.addEventListener("mousemove", e => {
    const r = canvas.getBoundingClientRect();
    const mx = e.clientX - r.left, my = e.clientY - r.top;
    if (dragging) {
      const dx = e.clientX - lastX, dy = e.clientY - lastY;
      if (Math.hypot(dx, dy) > 3) dragMoved = true;
      lastX = e.clientX; lastY = e.clientY;
      state.cam.x -= dx / state.cam.k; state.cam.tx = state.cam.x;
      state.cam.y -= dy / state.cam.k; state.cam.ty = state.cam.y;
      tip.hidden = true;
      return;
    }
    if (mx < 0 || my < 0 || mx > r.width || my > r.height) { state.hover = null; tip.hidden = true; return; }
    const h = hitTest(mx, my);
    state.hover = h;
    canvas.classList.toggle("pointer", !!h);
    if (h) {
      if (h.kind === "beacon") {
        tip.innerHTML = `<div class="t-head" style="color:var(--leap)">✦ 2526 Leap · ${esc(h.data.title)}</div><div class="t-sub">${esc(h.data.headline)}</div>`;
      } else if (h.kind === "verse") {
        tip.innerHTML = `<div class="t-head">Kural ${h.data.num}</div><div class="t-ta">${esc(h.data.t.join(" / "))}</div><div class="t-sub">${esc(h.data.r.slice(0, 120))}</div>`;
      } else if (h.kind === "chapter") {
        tip.innerHTML = `<div class="t-head">Ch. ${h.data.num} · ${esc(h.data.section)}</div><div class="t-ta">${esc(h.data.title)}</div><div class="t-sub">${esc(h.data.theme)}<br>${h.data.int} internal links · click to bloom 10 couplets</div>`;
      } else if (h.kind === "portal") {
        tip.innerHTML = `<div class="t-head">Time Portal ↔ ${esc(h.data.name)}</div><div class="t-ta">${esc(h.data.ta)}</div><div class="t-sub">${h.data.n} verified sound bridges · click to inspect</div>`;
      }
      tip.style.left = Math.min(mx + 14, r.width - 320) + "px";
      tip.style.top = Math.max(10, my - 56) + "px";
      tip.hidden = false;
    } else {
      tip.hidden = true;
    }
  });
  window.addEventListener("mouseup", () => { dragging = false; canvas.classList.remove("dragging"); });

  canvas.addEventListener("click", e => {
    if (dragMoved) return;
    const r = canvas.getBoundingClientRect();
    const h = hitTest(e.clientX - r.left, e.clientY - r.top);
    if (!h) return;
    if (h.kind === "beacon") focusBeacon(h.id);
    else if (h.kind === "verse") {
      if (state.mode === "ripple") runRipple(h.id);
      else focusVerse(h.id);
    }
    else if (h.kind === "chapter") focusChapter(h.id);
    else if (h.kind === "portal") focusPortalBook(h.id);
  });

  canvas.addEventListener("wheel", e => {
    e.preventDefault();
    const r = canvas.getBoundingClientRect();
    const mx = e.clientX - r.left, my = e.clientY - r.top;
    const [wx, wy] = screenToWorld(mx, my, r.width, r.height);
    const factor = e.deltaY < 0 ? 1.15 : 0.87;
    const nk = Math.max(0.45, Math.min(3.8, state.cam.tk * factor));
    state.cam.tk = nk;
    state.cam.k = nk;
    state.cam.x = wx - (mx - r.width / 2) / nk; state.cam.tx = state.cam.x;
    state.cam.y = wy - (my - r.height / 2) / nk; state.cam.ty = state.cam.y;
  }, { passive: false });

  // ---- ANIMATION LOOP ----
  let lastTs = 0, lastStopIdx = -1;
  function tick(ts) {
    const dt = Math.min(0.05, (ts - lastTs) / 1000 || 0.016);
    lastTs = ts;
    state.phase += dt;

    // Smooth camera glide
    state.cam.x += (state.cam.tx - state.cam.x) * Math.min(1, dt * 8);
    state.cam.y += (state.cam.ty - state.cam.y) * Math.min(1, dt * 8);
    state.cam.k += (state.cam.tk - state.cam.k) * Math.min(1, dt * 8);

    // Timeline playback
    if (state.playing) {
      state.t += dt * 0.068; // ~14.7s full 2,800-year sweep
      if (state.t >= 1) { state.t = 1; state.playing = false; syncPlayBtn(); }
      slider.value = state.t * 100;
      const si = stopIdx(state.t);
      if (si !== lastStopIdx) {
        lastStopIdx = si;
        syncTimeUI();
        if (!state.selVerse && !state.selChapter && !state.selBeacon) renderDrawer();
      }
    }

    // Ripple wave hop advancement
    if (state.ripple.running && state.ripple.step < state.ripple.maxHop) {
      state.ripple.timer += dt;
      state.ripple.step = Math.min(state.ripple.maxHop, state.ripple.timer * 1.35);
    }

    drawWorld();
    requestAnimationFrame(tick);
  }

  // ---- BOOT ----
  fitWorld();
  state.cam.x = state.cam.tx; state.cam.y = state.cam.ty; state.cam.k = state.cam.tk;
  syncTimeUI();
  renderRibbon();
  renderDrawer();
  requestAnimationFrame(tick);
})();
