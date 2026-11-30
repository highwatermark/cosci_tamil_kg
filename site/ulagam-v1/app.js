/* ULAGAM v1 — Real-World Guides · 13 Literature Worlds · Shared Threads · Tier-1 Procedural GenUI */
(function () {
  "use strict";
  const U = window.ULAGAM_V1;
  if (!U) {
    document.body.innerHTML = "<p style='padding:24px'>Missing data/ulagam_core.js — run build_ulagam_v1.py first.</p>";
    return;
  }

  const ERAS = Object.fromEntries(U.eras.map(e => [e.id, e]));
  const WORLDS = Object.fromEntries(U.worlds.map(w => [w.id, w]));
  const ESSENCES = Object.fromEntries(U.essences.map(e => [e.id, e]));
  const CONCEPTS = Object.fromEntries(U.concepts.map(c => [c.id, c]));
  const VOICES = Object.fromEntries(U.voices.map(v => [v.id, v]));
  const VERSES = U.verses; // Hydrated core verses (3,215); grows when shards lazy-load

  const loadedShards = {};
  const shardPromises = {};

  // ---- PERSISTED USER LEDGER (Line 14 + Saved Artifacts) ----
  let bookmarks = [];
  let line14 = "";
  try {
    bookmarks = JSON.parse(localStorage.getItem("ulagam-v1-bookmarks") || "[]");
    line14 = localStorage.getItem("ulagam-v1-line14") || "";
  } catch (e) {}

  function saveBookmarks() {
    try { localStorage.setItem("ulagam-v1-bookmarks", JSON.stringify(bookmarks)); } catch (e) {}
    document.getElementById("bm-count").textContent = String(bookmarks.length);
  }
  function toggleBookmark(vid) {
    const i = bookmarks.indexOf(vid);
    if (i >= 0) bookmarks.splice(i, 1);
    else bookmarks.push(vid);
    saveBookmarks();
  }
  function isBookmarked(vid) { return bookmarks.includes(vid); }

  // ---- APP STATE ----
  const state = {
    tab: "hooks",
    activeHook: U.hooks[0].id,
    eraFilter: "all",
    activeWorld: "ethics",
    hoverWorld: null,
    threadMode: "concepts",
    activeEssence: "aram",
    activeConcept: null,
    conceptQuery: "",
    activeStep: 0,
    voiceA: "avvaiyar",
    voiceB: "bharathiyar",
    askQuery: "",
    // Interactive micro-lab local state
    genzRevealed: {},
    lampsOff: {},
    draftMode: "drafts",
    boxCracked: false,
    coinCopies: 0,
    coinCracked: false,
    dilemmaLens: "fairness",
    breathing: false,
    breathTimer: null,
    breathPhase: 0,
    marsDist: 225, // million km (55..401)
    shardQuery: "",
    shardBook: "all"
  };

  // ---- HELPERS ----
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function relLabel(t) {
    const map = {
      tension: "Tension", agrees: "Agrees", develops: "Develops",
      qualifies: "Qualifies", same_image: "Same image", parallel_domain: "Parallel domain"
    };
    return map[t] || t;
  }
  function cssVar(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  }

  // Lazy-load any full group shard from ../../viz/data_<group>.js on demand
  function loadWorldShard(worldId) {
    if (loadedShards[worldId]) return Promise.resolve(loadedShards[worldId]);
    if (shardPromises[worldId]) return shardPromises[worldId];
    const w = WORLDS[worldId];
    if (!w) return Promise.reject(new Error("Unknown world"));
    window.KG_PARTS = window.KG_PARTS || [];
    const before = window.KG_PARTS.length;
    shardPromises[worldId] = new Promise((resolve, reject) => {
      const sc = document.createElement("script");
      sc.src = "../../viz/" + w.shard;
      sc.onload = () => {
        const part = window.KG_PARTS[window.KG_PARTS.length - 1];
        if (!part || window.KG_PARTS.length === before) {
          reject(new Error("Shard loaded empty"));
          return;
        }
        const list = [];
        for (const [vid, v] of Object.entries(part.verses || {})) {
          const ch = (part.chapters || {})[v.ch] || {};
          if (!VERSES[vid]) {
            VERSES[vid] = {
              id: vid, book: v.book, book_name: (w.books.find(b => b.id === v.book) || {}).name || v.book,
              group: worldId, era: w.era, num: v.num,
              nm: v.nm || `${v.book} ${v.num}`, ch_title: ch.title || v.iyal || "",
              poet: v.poet || "", t: (v.t || []).slice(0, 6), r: v.r || "",
              c: (v.c || []).slice(0, 6), sdeg: 0, frame: v.frame || null, links: []
            };
          }
          list.push(VERSES[vid]);
        }
        loadedShards[worldId] = { verses: list, links: part.links || [] };
        resolve(loadedShards[worldId]);
      };
      sc.onerror = () => reject(new Error("Failed to load ../../viz/" + w.shard));
      document.head.appendChild(sc);
    });
    return shardPromises[worldId];
  }

  // Shared Artifact Proof Card HTML
  function renderArtifactCard(vid, opts = {}) {
    const v = VERSES[vid];
    if (!v) return "";
    const era = ERAS[v.era] || {};
    const world = WORLDS[v.group];
    const firstConcept = (v.c || []).find(cid => CONCEPTS[cid]);
    const tamilLines = (v.t || []).slice(0, opts.maxLines || 3).join("\n");
    const hasReading = !!(v.r && v.r.trim());
    const readingText = hasReading
      ? v.r
      : (v.book === "tholkappiyam"
          ? "Tholkappiyam grammar sutra — Tamil & agreed structural tags published (all 1,603 free-text English readings withheld under the 3-reader exact-match rule)."
          : "Tamil text preserved in corpus.");
    return `
      <article class="artifact-card">
        <div class="artifact-meta">
          <span class="artifact-ref">${esc(v.nm)}</span>
          <span class="artifact-era">${esc(era.name || v.era)}${v.poet ? " · " + esc(v.poet) : ""}</span>
        </div>
        ${tamilLines ? `<p class="artifact-ta">${esc(tamilLines)}</p>` : ""}
        <p class="artifact-read">${esc(readingText.length > 260 ? readingText.slice(0, 257) + "…" : readingText)}</p>
        <div class="artifact-actions">
          <button class="btn-subtle" data-inspect-verse="${esc(vid)}">Inspect Artifact</button>
          ${world ? `<button class="btn-subtle" data-jump-world="${esc(world.id)}">Enter ${esc(world.name)} →</button>` : ""}
          ${firstConcept ? `<button class="btn-subtle" data-jump-concept="${esc(firstConcept)}">Thread: ${esc(CONCEPTS[firstConcept].ta)} →</button>` : ""}
        </div>
      </article>
    `;
  }

  // ---- TAB SWITCHING ----
  function switchTab(tab) {
    state.tab = tab;
    if (tab !== "hooks") stopBreathing();
    document.querySelectorAll(".nav-tab").forEach(b => {
      b.setAttribute("aria-selected", String(b.dataset.tab === tab));
    });
    ["hooks", "worlds", "threads", "ask"].forEach(k => {
      document.getElementById("panel-" + k).hidden = (k !== tab);
    });
    if (tab === "hooks") renderHooks();
    if (tab === "worlds") { renderWorldsControls(); drawWorldMap(); renderWorldSheet(); }
    if (tab === "threads") renderThreads();
    if (tab === "ask") renderAsk();
  }

  // =========================================================================
  // ACT 1: REAL-WORLD GUIDES + SPACIOUS MICRO-LABS
  // =========================================================================
  function renderHooks() {
    document.getElementById("hook-cards").innerHTML = U.hooks.map(hk => `
      <button class="hook-card" data-hook="${esc(hk.id)}" aria-pressed="${hk.id === state.activeHook}" style="--hook-accent:${hk.accent}">
        <span class="hook-aud">${esc(hk.audience)}</span>
        <span class="hook-title">${esc(hk.title)}</span>
        <span class="hook-q">${esc(hk.question)}</span>
      </button>
    `).join("");

    const hk = U.hooks.find(x => x.id === state.activeHook) || U.hooks[0];
    const movesHtml = hk.moves.map(mv => {
      const br = mv.bridge;
      const brHtml = br ? `
        <div class="bridge-strip">
          <span class="rel-badge rel-${esc(br.type)}">${esc(relLabel(br.type))}</span>
          <strong>${esc((VERSES[br.a] || {}).nm || br.a)} ↔ ${esc((VERSES[br.b] || {}).nm || br.b)}</strong>
          <div style="margin-top:4px">${esc(br.note)}</div>
        </div>` : "";
      return `
        <div class="move-card">
          <div class="move-head">
            <span class="move-step">Move ${esc(mv.step)}</span>
            <h4>${esc(mv.headline)}</h4>
          </div>
          <p class="move-guidance">${esc(mv.guidance)}</p>
          <div class="practice-box"><strong>Real-world practice:</strong> ${esc(mv.practice)}</div>
          <div class="artifacts-row">
            ${mv.verses.map(vid => renderArtifactCard(vid)).join("")}
          </div>
          ${brHtml}
          <div class="lens-2526"><b>2526 Horizon Lens:</b> ${esc(mv.lens2526)}</div>
        </div>
      `;
    }).join("");

    document.getElementById("hook-workspace").innerHTML = `
      <div class="guide-col">
        <div class="guide-intro" style="border-left:4px solid ${hk.accent}">
          <div class="eyebrow">${esc(hk.audience)}</div>
          <h3>${esc(hk.question)}</h3>
          <p>${esc(hk.tagline)} Every guidance step below is backed by verbatim public-domain Tamil artifacts you can open straight into their literary world or concept thread.</p>
        </div>
        ${movesHtml}
      </div>
      <aside class="lab-panel" id="active-lab">${renderMicroLab(hk.lab)}</aside>
    `;
  }

  function renderMicroLab(labId) {
    if (labId === "genz_lab") {
      const items = [
        { id: "q1", quote: "Whatever is heard, from whoever's mouth, understanding is seeing the true substance of that very thing.", reveal: "Tirukkural 423 (k:423 · 12 sound links) — classic rule against prestige and hype." },
        { id: "q2", quote: "People who talk loudly about home-made goods without knowing how to actually build them.", reveal: "Bharathiyar (bh:desiya:40 / bh:gnana:6 ↔ k:664) — calling out performative talk over real craft." },
        { id: "q3", quote: "You don't need dramatic ascetic hair or outward costumes if your conduct is clean.", reveal: "Bharathiyar ↔ Kural 280 (bh:gnana:11 ↔ k:280, sound parallel_domain) — anti-performative authenticity." }
      ];
      const lamps = ["Endless Feed", "Streak Score", "Compare Tab", "2AM Scroll", "Auto-Polish", "Viral Metric", "Old Regret", "Quiet Lamp"];
      return `
        <div>
          <div class="eyebrow">Interactive Practice · Gen-Z</div>
          <h3>Test Signal vs. Noise &amp; Switch Off</h3>
        </div>
        <div class="lab-box">
          <h4>1. Blind-Voice Substance Test (Kural 423)</h4>
          <p class="small muted">Read each claim without knowing who said it, then reveal the verified artifact:</p>
          ${items.map(it => `
            <div style="padding:10px;border:1px solid var(--border);border-radius:8px;background:var(--surface)">
              <div style="font-size:13.5px;margin-bottom:6px">“${esc(it.quote)}”</div>
              ${state.genzRevealed[it.id]
                ? `<div class="small" style="color:var(--teal);font-weight:600">${esc(it.reveal)}</div>`
                : `<button class="btn-subtle" data-reveal-genz="${it.id}">Reveal Source Artifact</button>`}
            </div>
          `).join("")}
        </div>
        <div class="lab-box">
          <h4>2. The Lamp That Can Go Out (Kural 341)</h4>
          <p class="small muted">Click to switch off every always-on screen until only the quiet lamp stays lit:</p>
          <div class="lamp-grid">
            ${lamps.map((nm, i) => `
              <button class="lamp-tile ${state.lampsOff[i] ? "off" : ""}" data-lamp="${i}">${esc(nm)}</button>
            `).join("")}
          </div>
          <div class="small muted">${Object.values(state.lampsOff).filter(Boolean).length >= 7
            ? "Quiet restored — “Whatever you have let go of stops having power to hurt you.” (Kural 341)"
            : "Tap glowing boxes to put them down."}</div>
        </div>
        <div class="lab-box">
          <h4>3. Keep Your Cracks (Kuruntokai 18 · 2060)</h4>
          <div class="pill-row">
            <button class="chip ${state.draftMode === "polished" ? "on" : ""}" data-draft="polished">Flawless AI Auto-Polish</button>
            <button class="chip ${state.draftMode === "drafts" ? "on" : ""}" data-draft="drafts">Human Letter + Crossings-Out</button>
          </div>
          <div style="padding:10px;border-radius:8px;background:var(--surface);border:1px solid var(--border);font-size:13px">
            ${state.draftMode === "polished"
              ? "“I sincerely appreciate your presence during this transitional period and wish you optimal fulfillment.” <span class='muted'>(Identical copy sent to 10,000 people — nobody really came.)</span>"
              : "“I started writing this <s>three times</s> and crossed it out. I miss talking with you when neither of us is pretending to be fine.” <span style='color:var(--teal)'>(Costly, imperfect, unmistakably yours.)</span>"}
          </div>
        </div>
      `;
    }

    if (labId === "ai_work_lab") {
      const blur = Math.min(8, state.coinCopies * 1.8);
      const op = Math.max(0.18, 1 - state.coinCopies * 0.17);
      return `
        <div>
          <div class="eyebrow">Interactive Practice · AI Ethics at Work</div>
          <h3>Audit the Black Box &amp; Model Collapse</h3>
        </div>
        <div class="lab-box">
          <h4>1. Crack Open the Black-Box Verdict (Silappathikaram 20)</h4>
          <p class="small muted">An automated terminal keeps printing <code>FAIR</code> without anyone checking inside. Crack open the anklet:</p>
          <div style="padding:12px;border-radius:9px;background:var(--surface);border:1px solid var(--border);font-size:13px">
            ${state.boxCracked
              ? `<strong style="color:var(--crimson)">Anklet cracked open: rubies, not pearls!</strong><br>
                 Every automated verdict now carries: <code>Weighed by: [Named Reviewer] · Audit trail attached</code>.<br>
                 <span class="muted">Echoes Kural 118 (“level the beam first”) &amp; Silappathikaram 20 (“Am I a king? I am the thief”).</span>`
              : `<div style="font-family:monospace;color:var(--muted)">SYSTEM_SCORE: 0.992 · STATUS: FAIR · REVIEWER: NONE</div>`}
          </div>
          <button class="btn-primary" id="btn-crack-box">${state.boxCracked ? "Reset Terminal" : "Crack Open the Black Box"}</button>
        </div>
        <div class="lab-box">
          <h4>2. Closed Hoard Collapse vs. Open Commons Tank (Kural 555)</h4>
          <p class="small muted">Train a closed vault on its own synthetic outputs repeatedly—or crack the pot open into a shared village <i>ēri</i> tank:</p>
          <div class="coin-stage">
            <div class="coin-disc" style="${state.coinCracked ? "border-color:var(--teal);background:var(--teal-soft);color:var(--teal)" : `filter:blur(${blur}px);opacity:${op}`}">
              ${state.coinCracked ? "ஏரி" : "GOLD"}
            </div>
            <div class="small">
              ${state.coinCracked
                ? "<strong>Open Village Tank restored.</strong> Shared maintenance keeps intelligence grounded in the real world (Kural 555 · Purananuru 182)."
                : state.coinCopies === 0
                  ? "Generation 0: Sharp imprint from the real world."
                  : `Synthetic copy #${state.coinCopies}: detail eroding as the closed vault feeds on its own answers.`}
            </div>
          </div>
          <div class="pill-row">
            <button class="btn-subtle" id="btn-copy-coin">Train on Own Output (+1)</button>
            <button class="btn-subtle" id="btn-crack-coin">${state.coinCracked ? "Reset Pot" : "Crack Into Open Tank"}</button>
          </div>
        </div>
        <div class="lab-box">
          <h4>3. Equal-Birth Audit (Kural 972 · ${U.meta.k972_sound} Sound Links)</h4>
          <p class="small muted">Sivavakkiyar 39 + Kural 972 + Vallalar Agaval form one of the strongest cross-century equality clusters in the entire 48-book graph.</p>
          <button class="btn-subtle" data-jump-concept="pirappu">Open Equal-Birth Thread Across 48 Books →</button>
        </div>
      `;
    }

    if (labId === "ethics_lab") {
      const lenses = {
        fairness: {
          title: "Integrity Without Scoreboard",
          vids: ["pn:134", "k:222"],
          takeaway: "Both Sangam Puram and Kural agree: do what is right because it is worthy—even if there were no reward or higher world at all."
        },
        evidence: {
          title: "Open Eight-School Cross-Examination",
          vids: ["mm:29:43-54", "nk:518"],
          takeaway: "Manimekalai demands perception and inference; Neelakesi stress-tests how a momentary mind can even bind a word. Put your view in open court."
        },
        compassion: {
          title: "Shared Table & Universal Kinship",
          vids: ["pn:182", "ar:4615:193-216"],
          takeaway: "From Sangam ('the world stands on those who will not eat alone') to Vallalar's universal compassion: widen the circle instead of protecting faction."
        },
        dissent: {
          title: "Courage to Revise an Inherited Rule",
          vids: ["av:aathichudi:63", "bh:palvagai:4"],
          takeaway: "Real verified tension in the 48-book Atlas: Bharathiyar directly overturns the historical rule silencing women's speech."
        }
      };
      const cur = lenses[state.dilemmaLens] || lenses.fairness;
      return `
        <div>
          <div class="eyebrow">Interactive Practice · Ethical Crossroads</div>
          <h3>Weigh a Choice Through 4 Classical Lenses</h3>
        </div>
        <div class="lab-box">
          <div class="pill-row">
            <button class="chip ${state.dilemmaLens === "fairness" ? "on" : ""}" data-dlens="fairness">Intrinsic Integrity</button>
            <button class="chip ${state.dilemmaLens === "evidence" ? "on" : ""}" data-dlens="evidence">Rival Evidence</button>
            <button class="chip ${state.dilemmaLens === "compassion" ? "on" : ""}" data-dlens="compassion">Universal Kin</button>
            <button class="chip ${state.dilemmaLens === "dissent" ? "on" : ""}" data-dlens="dissent">Revise Old Rules</button>
          </div>
          <h4>${esc(cur.title)}</h4>
          <p class="small muted">${esc(cur.takeaway)}</p>
          ${cur.vids.map(vid => renderArtifactCard(vid, { maxLines: 2 })).join("")}
        </div>
        <div class="lab-box">
          <h4>Compare Two Historical Voices Directly</h4>
          <p class="small muted">Step into the Voice Encounter generator to see all verified bridges &amp; tensions between Avvaiyar and Bharathiyar.</p>
          <button class="btn-subtle" data-jump-voices="avvaiyar|bharathiyar">Open Avvaiyar ↔ Bharathiyar Debate →</button>
        </div>
      `;
    }

    if (labId === "inspiration_lab") {
      const s = U.science.summary;
      const featuredSci = U.science.strong.filter(x => ["s:1036", "s:2468", "s:1288", "s:2638"].includes(x.verse));
      return `
        <div>
          <div class="eyebrow">Interactive Practice · Wonder &amp; Science-Checked Stillness</div>
          <h3>Slow Breath, Playable Yāzh &amp; Blinded Science</h3>
        </div>
        <div class="lab-box">
          <h4>1. Calm 6-Breaths/Min Pacer (No Fake Awakening Score)</h4>
          <p class="small muted" style="margin:0"><strong>These are historical texts, not medical advice. For any health condition, see a qualified doctor.</strong></p>
          <div class="breath-stage">
            <div id="breath-orb" class="breath-orb">Paused</div>
            <button class="btn-primary" id="btn-breath">${state.breathing ? "Pause Breath Pacer" : "Start 5s In / 5s Out Pacer"}</button>
            <span class="small muted">Blinded benchmark note: Sivavakkiyar 72 aligns with replicated 6/min HRV physiology.</span>
          </div>
        </div>
        <div class="lab-box">
          <h4>2. Playable Yāzh (With the Wrong-Note Key · Kural 619)</h4>
          <p class="small muted">Strum five warm pentatonic strings — then try the bent <b>Wrong</b> key (“singing where I can be heard getting it wrong”):</p>
          <div class="yazh-keys">
            <button class="yazh-key" data-note="261.63">Sa</button>
            <button class="yazh-key" data-note="293.66">Ri</button>
            <button class="yazh-key" data-note="329.63">Ga</button>
            <button class="yazh-key" data-note="392.00">Pa</button>
            <button class="yazh-key" data-note="440.00">Da</button>
            <button class="yazh-key wrong" data-note="362.00">Wrong</button>
          </div>
        </div>
        <div class="lab-box">
          <h4>3. Blinded Science Controls (${s.strong_total}/${s.candidates_graded} Strong · ${s.controls_fp}/${s.controls_graded} Control FP)</h4>
          <p class="small muted">Honesty builds trust: we log both what aligns and what modern evidence contradicts.</p>
          ${featuredSci.map(item => `
            <div class="science-card">
              <div style="display:flex;justify-content:space-between;gap:6px;align-items:center">
                <strong>${esc((VERSES[item.verse] || {}).nm || item.verse)} · ${esc(item.domain)}</strong>
                <span class="sci-pill sci-${esc(item.direction)}">${esc(item.direction)}</span>
              </div>
              <div class="muted">${esc(item.claim.slice(0, 145))}…</div>
            </div>
          `).join("")}
        </div>
      `;
    }

    // horizon_2526_lab
    const delayMin = ((state.marsDist * 1e6) / 299792.458 / 60).toFixed(1);
    return `
      <div>
        <div class="eyebrow">Interactive Practice · 2526 Horizon (கற்பனை · Imagined)</div>
        <h3>Mars Light-Delay Dial &amp; Your Line 14</h3>
      </div>
      <div class="lab-box">
        <h4>1. The Sixth Thinai of Mars — Light-Delay Parting</h4>
        <p class="small muted">Drag Earth–Mars distance to feel real one-way light delay alongside Sangam <i>pālai</i> parting poetry (Silappathikaram 11 · Purananuru 66):</p>
        <input id="mars-slider" type="range" min="55" max="401" value="${state.marsDist}" style="width:100%;accent-color:var(--accent)">
        <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:650">
          <span>${state.marsDist} million km</span>
          <span style="color:var(--accent)">${delayMin} min one-way · ${(delayMin * 2).toFixed(1)} min reply</span>
        </div>
        <div class="small muted">
          ${state.marsDist < 120
            ? "Opposition window (~every 26 months): cargo solar sails depart—just as Karikalan's ships waited on the turning monsoon."
            : "Far side of the sun: a message crosses twenty light-minutes of silence. The old Sangam poems of waiting fit without alteration."}
        </div>
      </div>
      <div class="lab-box">
        <h4>2. Sign Line 14 of the 2526 Living Ledger</h4>
        <p class="small muted">Thirteen lines carry classical Tamil essences forward. Line 14 stays blank for you (saved locally on your device):</p>
        <textarea id="inline-line14" class="ledger-input" placeholder="14. What do you want humanity to keep intact five centuries from now?">${esc(line14)}</textarea>
        <div class="pill-row">
          <button class="btn-primary" id="btn-save-l14">Save Line 14</button>
          <button class="btn-subtle" id="btn-export-l14">Download My nilai.md</button>
        </div>
      </div>
      <div class="lab-box">
        <h4>3. Explore Tholkappiyam's 6-Sense Ladder</h4>
        <p class="small muted">Inspect the foundational grammar world (1,603 sutras) that puts touch on Rung 1 and leaves Rung 7 open.</p>
        <button class="btn-subtle" data-jump-world="grammar">Open Tholkappiyam Grammar Compass →</button>
      </div>
    `;
  }

  // ---- WEB AUDIO YAZH & BREATH PACER ----
  let audioCtx = null;
  function pluckYazh(freq) {
    try {
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
      gain.gain.setValueAtTime(0.22, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 1.15);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 1.2);
    } catch (e) {}
  }

  function stopBreathing() {
    state.breathing = false;
    if (state.breathTimer) { clearInterval(state.breathTimer); state.breathTimer = null; }
  }
  function toggleBreathing() {
    if (state.breathing) {
      stopBreathing();
      renderHooks();
      return;
    }
    state.breathing = true;
    state.breathPhase = 0;
    const btn = document.getElementById("btn-breath");
    if (btn) btn.textContent = "Pause Breath Pacer";
    state.breathTimer = setInterval(() => {
      state.breathPhase = (state.breathPhase + 0.25) % 10;
      const orb = document.getElementById("breath-orb");
      if (!orb) { stopBreathing(); return; }
      const inhaling = state.breathPhase < 5;
      const frac = inhaling ? (state.breathPhase / 5) : (1 - (state.breathPhase - 5) / 5);
      orb.style.transform = `scale(${(0.84 + frac * 0.42).toFixed(2)})`;
      orb.textContent = inhaling ? `Inhale · ${Math.ceil(5 - state.breathPhase)}s` : `Exhale · ${Math.ceil(10 - state.breathPhase)}s`;
    }, 250);
  }

  // =========================================================================
  // ACT 2: LITERATURE WORLDS (CLEAN 13-WORLD ATLAS + WORLD SHEET + LAZY SHARDS)
  // =========================================================================
  let worldHitboxes = [];

  function renderWorldsControls() {
    const el = document.getElementById("era-filter-pills");
    el.innerHTML = `<button class="chip ${state.eraFilter === "all" ? "on" : ""}" data-eraf="all">All 13 Worlds (48 Books)</button>` +
      U.eras.map(e => `<button class="chip ${state.eraFilter === e.id ? "on" : ""}" data-eraf="${esc(e.id)}">${esc(e.name)}</button>`).join("");
  }

  function drawWorldMap() {
    const canvas = document.getElementById("worlds-canvas");
    if (!canvas || document.getElementById("panel-worlds").hidden) return;
    const rect = canvas.parentElement.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(1, Math.floor(rect.width * dpr));
    const h = Math.max(1, Math.floor(rect.height * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const W = rect.width, H = rect.height;
    const ctx = canvas.getContext("2d");
    ctx.save();
    ctx.scale(dpr, dpr);
    ctx.clearRect(0, 0, W, H);

    const ink = cssVar("--ink"), muted = cssVar("--muted"), border = cssVar("--border"), surface = cssVar("--surface");

    // Clean vertical Era column bands (subtle, spacious, legible)
    const eraCols = [
      { id: "sangam", x0: 0.03, x1: 0.31, label: "Sangam · ~300 BCE–300 CE" },
      { id: "ethics", x0: 0.31, x1: 0.46, label: "Ethics · ~200–1200 CE" },
      { id: "epics",  x0: 0.46, x1: 0.62, label: "Epics · ~400–1000 CE" },
      { id: "bhakti", x0: 0.62, x1: 0.80, label: "Bhakti & Siddhars" },
      { id: "modern", x0: 0.80, x1: 0.97, label: "Modern · 1823–1921" }
    ];
    ctx.font = "600 11px system-ui, sans-serif";
    ctx.textAlign = "center";
    eraCols.forEach((ec, idx) => {
      const x0 = ec.x0 * W, x1 = ec.x1 * W;
      ctx.fillStyle = idx % 2 === 0 ? "rgba(128,128,128,0.035)" : "rgba(128,128,128,0.01)";
      ctx.fillRect(x0, 26, x1 - x0, H - 64);
      ctx.fillStyle = muted;
      ctx.fillText(ec.label, (x0 + x1) / 2, 18);
    });

    // Compute clean world positions
    const pos = {};
    U.worlds.forEach(wd => {
      pos[wd.id] = { x: wd.x * W, y: 38 + wd.y * (H - 86), r: Math.max(20, Math.min(34, 15 + Math.sqrt(wd.verses_count) * 0.24)) };
    });

    // Draw ONLY the top bridges of the hovered or selected world (ZERO hairball!)
    const focusId = state.hoverWorld || state.activeWorld;
    const focusW = WORLDS[focusId];
    if (focusW) {
      focusW.top_bridges.forEach(br => {
        const a = pos[focusW.id], b = pos[br.to];
        if (!a || !b) return;
        const col = (ERAS[focusW.era] || {}).color || "#9c6216";
        ctx.save();
        ctx.beginPath();
        const mx = (a.x + b.x) / 2;
        const my = (a.y + b.y) / 2 - 26;
        ctx.moveTo(a.x, a.y);
        ctx.quadraticCurveTo(mx, my, b.x, b.y);
        ctx.strokeStyle = col;
        ctx.lineWidth = Math.min(4, 1.5 + Math.log10(br.count + 1) * 1.1);
        ctx.globalAlpha = 0.72;
        ctx.stroke();
        // Clean count pill at arc midpoint
        const lx = 0.25 * a.x + 0.5 * mx + 0.25 * b.x;
        const ly = 0.25 * a.y + 0.5 * my + 0.25 * b.y;
        ctx.globalAlpha = 1;
        ctx.fillStyle = surface;
        ctx.strokeStyle = col;
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect ? ctx.roundRect(lx - 18, ly - 10, 36, 20, 9) : ctx.rect(lx - 18, ly - 10, 36, 20);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = ink;
        ctx.font = "650 10.5px system-ui, sans-serif";
        ctx.fillText(String(br.count), lx, ly + 3.5);
        ctx.restore();
      });
    }

    // Draw the 13 spacious World Medallions
    worldHitboxes = [];
    U.worlds.forEach(wd => {
      const p = pos[wd.id];
      const col = (ERAS[wd.era] || {}).color || "#9c6216";
      const isSel = state.activeWorld === wd.id;
      const isHov = state.hoverWorld === wd.id;
      const dim = state.eraFilter !== "all" && wd.era !== state.eraFilter;

      ctx.save();
      ctx.globalAlpha = dim ? 0.22 : 1;

      if (isSel || isHov) {
        const g = ctx.createRadialGradient(p.x, p.y, p.r * 0.5, p.x, p.y, p.r + 16);
        g.addColorStop(0, col);
        g.addColorStop(1, "rgba(0,0,0,0)");
        ctx.save();
        ctx.globalAlpha = 0.28;
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r + 16, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = isSel ? col : surface;
      ctx.fill();
      ctx.lineWidth = isSel || isHov ? 2.8 : 1.8;
      ctx.strokeStyle = col;
      ctx.stroke();

      // Count inside medallion
      ctx.fillStyle = isSel ? "#fff" : ink;
      ctx.font = "700 11px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(wd.verses_count.toLocaleString(), p.x, p.y + 4);

      // Clear world name below (always visible, never buried!)
      ctx.fillStyle = isSel ? col : ink;
      ctx.font = `${isSel ? 700 : 600} 11.5px system-ui, sans-serif`;
      ctx.fillText(wd.name, p.x, p.y + p.r + 14);
      ctx.restore();

      worldHitboxes.push({ id: wd.id, x: p.x, y: p.y, r: p.r + 6 });
    });

    ctx.restore();
  }

  function renderWorldSheet() {
    const wd = WORLDS[state.activeWorld] || U.worlds[0];
    const era = ERAS[wd.era] || {};
    const shardLoaded = !!loadedShards[wd.id];

    let browserHtml = "";
    if (!shardLoaded) {
      browserHtml = `
        <div class="lazy-browser">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px">
            <div>
              <strong>Explore All ${wd.verses_count.toLocaleString()} Units in ${esc(wd.name)}</strong>
              <div class="small muted">On-demand shard loading keeps initial startup instant. Click once to browse or search every verse in this world.</div>
            </div>
            <button class="btn-primary" id="btn-load-shard" data-world="${esc(wd.id)}">Load Full World (${wd.verses_count.toLocaleString()} units)</button>
          </div>
        </div>
      `;
    } else {
      const allV = loadedShards[wd.id].verses;
      const q = state.shardQuery.trim().toLowerCase();
      const filtered = allV.filter(v => {
        if (state.shardBook !== "all" && v.book !== state.shardBook) return false;
        if (!q) return true;
        return (v.nm || "").toLowerCase().includes(q)
          || (v.r || "").toLowerCase().includes(q)
          || (v.t || []).join(" ").toLowerCase().includes(q)
          || (v.poet || "").toLowerCase().includes(q);
      });
      browserHtml = `
        <div class="lazy-browser">
          <div class="lazy-controls">
            <strong>Full World Loaded (${allV.length.toLocaleString()} units)</strong>
            <select id="shard-book-sel">
              <option value="all">All books in ${esc(wd.name)}</option>
              ${wd.books.map(b => `<option value="${esc(b.id)}" ${state.shardBook === b.id ? "selected" : ""}>${esc(b.name)} (${b.verses})</option>`).join("")}
            </select>
            <input id="shard-search" type="search" placeholder="Filter Tamil, reading, poet, number…" value="${esc(state.shardQuery)}" style="flex:1 1 220px">
            <span class="small muted">Showing ${Math.min(12, filtered.length)} of ${filtered.length.toLocaleString()} matches</span>
          </div>
          <div class="artifacts-row">
            ${filtered.slice(0, 12).map(v => renderArtifactCard(v.id, { maxLines: 2 })).join("") || "<p class='small muted'>No units matched that filter.</p>"}
          </div>
        </div>
      `;
    }

    document.getElementById("world-sheet").innerHTML = `
      <div class="world-sheet-head">
        <div>
          <div class="eyebrow">${esc(era.name)} · ${esc(wd.years)} · ${wd.books.length} ${wd.books.length === 1 ? "book" : "books"} · ${wd.verses_count.toLocaleString()} units</div>
          <h3><span class="ta" style="color:var(--accent)">${esc(wd.ta)}</span> · ${esc(wd.name)}</h3>
          <p class="muted" style="margin:0;max-width:780px">${esc(wd.portrait)}</p>
        </div>
        <div class="pill-row">
          <a class="btn-subtle" href="../../viz/index.html" target="_blank" rel="noopener">Open in 48-Book Atlas ↗</a>
        </div>
      </div>

      <div class="world-grid-2">
        <div class="subbox">
          <h4>Books Inside This World</h4>
          <div class="book-list">
            ${wd.books.map(b => `<span class="book-tag"><strong>${esc(b.name)}</strong> <span class="muted">${b.verses.toLocaleString()}</span></span>`).join("")}
          </div>
          <div class="small muted" style="margin-top:10px"><strong>Audit Regime:</strong> ${esc(wd.regime)}</div>
        </div>

        <div class="subbox">
          <h4>Shared Concepts &amp; Top Cross-World Bridges</h4>
          <div class="pill-row" style="margin-bottom:10px">
            ${wd.top_concepts.map(c => `<button class="chip" data-jump-concept="${esc(c.id)}"><span class="ta">${esc(c.ta)}</span> ${esc(c.id)} (${c.n})</button>`).join("") || "<span class='small muted'>Structural grammar frame (uses agreed Tholkappiyam tags rather than literary concept links).</span>"}
          </div>
          ${wd.top_bridges.length ? `
            <div class="small">
              <strong>Strongest connections:</strong>
              ${wd.top_bridges.map(b => `<button class="btn-subtle" style="margin:3px 4px 0 0" data-jump-world="${esc(b.to)}">${esc(b.name)} (${b.count} sound)</button>`).join("")}
            </div>` : ""}
        </div>
      </div>

      <div>
        <div class="eyebrow">Signature Artifacts From ${esc(wd.name)}</div>
        <div class="artifacts-row">
          ${wd.signature_verses.slice(0, 6).map(vid => renderArtifactCard(vid)).join("")}
        </div>
      </div>

      ${browserHtml}
    `;
  }

  // =========================================================================
  // ACT 3: SHARED THREADS (532 CONCEPTS STEP-BY-STEP + 16 MAPPED VOICES)
  // =========================================================================
  function renderThreads() {
    document.getElementById("mode-concepts").setAttribute("aria-pressed", String(state.threadMode === "concepts"));
    document.getElementById("mode-voices").setAttribute("aria-pressed", String(state.threadMode === "voices"));
    document.getElementById("threads-concepts-view").hidden = (state.threadMode !== "concepts");
    document.getElementById("threads-voices-view").hidden = (state.threadMode !== "voices");

    if (state.threadMode === "concepts") renderConceptThreads();
    else renderVoiceDebates();
  }

  function renderConceptThreads() {
    const ess = ESSENCES[state.activeEssence] || U.essences[0];
    const q = state.conceptQuery.trim().toLowerCase();
    const matchedConcepts = q
      ? U.concepts.filter(c => c.id.includes(q) || c.ta.includes(q) || c.gloss.toLowerCase().includes(q)).slice(0, 18)
      : U.concepts.filter(c => c.cat === ess.id).slice(0, 16);

    const activeCon = state.activeConcept ? CONCEPTS[state.activeConcept] : null;
    const eraData = activeCon ? activeCon.eras : ess.era_counts;
    const maxVal = Math.max(1, ...U.eras.slice(0, 5).map(e => eraData[e.id] || 0));

    // Decide which clean step-by-step chain to render
    const chain = activeCon && activeCon.bridges.length
      ? activeCon.bridges.map(b => ({
          from: b.a, to: b.b, type: b.type, note: b.note,
          from_era: (VERSES[b.a] || {}).era, to_era: (VERSES[b.b] || {}).era
        }))
      : ess.chain;

    const safeStep = Math.min(Math.max(0, state.activeStep), Math.max(0, chain.length - 1));

    document.getElementById("threads-concepts-view").innerHTML = `
      <div class="essence-bar">
        ${U.essences.map(e => `
          <button class="chip ${!state.activeConcept && e.id === ess.id ? "on" : ""}" data-ess="${esc(e.id)}">
            <span class="ta">${esc(e.ta)}</span> ${esc(e.name)}
          </button>
        `).join("")}
      </div>

      <div class="thread-stage">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:flex-end">
          <div style="max-width:760px">
            <div class="eyebrow">${activeCon ? `Focused Concept inside ${ess.name}` : `Classical Essence · ${ess.n_concepts} shared concepts`}</div>
            <h3 style="margin:2px 0 6px;font-size:22px">
              <span class="ta" style="color:var(--accent)">${esc(activeCon ? activeCon.ta : ess.ta)}</span>
              · ${esc(activeCon ? `${activeCon.id} — ${activeCon.gloss}` : ess.name)}
            </h3>
            <p class="muted" style="margin:0">${esc(activeCon ? `Appears in ${activeCon.n.toLocaleString()} units across the 48-book Atlas (${activeCon.sound} sound links).` : ess.essence)}</p>
          </div>
          <div style="display:flex;gap:8px;align-items:center">
            <input id="concept-search" type="search" placeholder="Search all 532 concepts (EN/Tamil)…" value="${esc(state.conceptQuery)}"
                   style="padding:8px 12px;border-radius:9px;border:1px solid var(--border-strong);background:var(--bg);min-width:240px">
            ${activeCon ? `<button class="btn-subtle" id="btn-clear-con">Back to ${esc(ess.name)}</button>` : ""}
          </div>
        </div>

        <!-- 5-Era Clean Bar Strip (Zero Overlapping Curves) -->
        <div>
          <div class="eyebrow" style="margin-bottom:8px">How This Thread Moves Through 2,300 Years</div>
          <div class="era-bars">
            ${U.eras.slice(0, 5).map(e => {
              const cnt = eraData[e.id] || 0;
              const pct = Math.round((cnt / maxVal) * 100);
              const share = ((cnt / Math.max(1, U.meta.era_totals[e.id])) * 100).toFixed(1);
              return `
                <div class="era-bar-col">
                  <div style="display:flex;justify-content:space-between;font-size:12.5px;font-weight:650">
                    <span>${esc(e.name)}</span>
                    <span style="color:${e.color}">${cnt.toLocaleString()}</span>
                  </div>
                  <div class="era-track"><div class="era-fill" style="width:${Math.max(4, pct)}%;background:${e.color}"></div></div>
                  <div class="small muted">${share}% of era · ${esc(e.years)}</div>
                </div>
              `;
            }).join("")}
          </div>
        </div>

        <!-- Sub-concepts selector -->
        <div>
          <div class="eyebrow" style="margin-bottom:6px">${q ? "Matching Concepts Across All 532" : `Concepts in ${esc(ess.name)}`}</div>
          <div class="pill-row">
            ${matchedConcepts.map(c => `
              <button class="chip ${state.activeConcept === c.id ? "on" : ""}" data-pick-con="${esc(c.id)}">
                <span class="ta">${esc(c.ta)}</span> ${esc(c.id)} <span class="muted">(${c.n})</span>
              </button>
            `).join("") || "<span class='small muted'>No concepts match that search.</span>"}
          </div>
        </div>

        <!-- Clean Step-by-Step Cross-World Story Chain (Zero Hairball!) -->
        <div class="chain-controls">
          <div>
            <div class="eyebrow">Legible Cross-Era Story Chain (${chain.length} Verified Sound Hops)</div>
            <span class="small muted">Step cleanly through real blind-graded links across centuries — no tangled graph overlap.</span>
          </div>
          ${chain.length > 1 ? `
            <div class="pill-row">
              <button class="btn-subtle" id="btn-prev-step" ${safeStep <= 0 ? "disabled" : ""}>← Prev Hop</button>
              <span class="small" style="padding:6px 4px;font-weight:650">Hop ${safeStep + 1} / ${chain.length}</span>
              <button class="btn-subtle" id="btn-next-step" ${safeStep >= chain.length - 1 ? "disabled" : ""}>Next Hop →</button>
            </div>` : ""}
        </div>

        <div class="chain-steps">
          ${chain.map((hop, idx) => `
            <div class="chain-hop ${idx === safeStep ? "active" : ""}" data-select-step="${idx}">
              <div class="chain-pair">
                ${renderArtifactCard(hop.from, { maxLines: 3 })}
                <div class="chain-arrow">
                  <span class="small muted" style="font-weight:700">HOP ${idx + 1}</span>
                  <span class="rel-badge rel-${esc(hop.type)}">${esc(relLabel(hop.type))}</span>
                  <span style="font-size:18px;color:var(--accent)">→</span>
                  <span class="small muted">${esc((ERAS[hop.from_era] || {}).name || "")} → ${esc((ERAS[hop.to_era] || {}).name || "")}</span>
                </div>
                ${renderArtifactCard(hop.to, { maxLines: 3 })}
              </div>
              <p class="chain-note"><strong>Blind-audited connection (sound):</strong> ${esc(hop.note)}</p>
            </div>
          `).join("") || `<div class="artifacts-row">${(activeCon ? activeCon.top_verses : []).map(vid => renderArtifactCard(vid)).join("")}</div>`}
        </div>
      </div>
    `;
  }

  function renderVoiceDebates() {
    const va = VOICES[state.voiceA] || U.voices[0];
    const vb = VOICES[state.voiceB] || U.voices[1];
    const pk = va.id < vb.id ? `${va.id}|${vb.id}` : `${vb.id}|${va.id}`;
    const directBridges = U.voice_bridges[pk] || [];

    // Also find featured curated encounters that definitely have rich bridges
    const featuredPairs = [
      ["avvaiyar", "bharathiyar", "Avvaiyar ↔ Bharathiyar (War & Women's Speech)"],
      ["vallalar", "sivavakkiyar", "Vallalar ↔ Sivavakkiyar (Caste & Death Tension)"],
      ["valluvar", "bharathiyar", "Valluvar ↔ Bharathiyar (42 Sound Links)"],
      ["manickavasagar", "vallalar", "Manickavasagar ↔ Vallalar (174 Sound Links)"],
      ["nammalvar", "valluvar", "Nammalvar ↔ Valluvar (Detachment & Devotion)"],
      ["sattanar", "neelakesi", "Manimekalai ↔ Neelakesi (Mind & Epistemology)"]
    ];

    const sharedConcepts = va.top_concepts.filter(c => vb.top_concepts.includes(c));

    document.getElementById("threads-voices-view").innerHTML = `
      <div class="thread-stage" style="margin-bottom:16px">
        <div>
          <div class="eyebrow">Featured Cross-Century Encounters (Procedural Voice Stage)</div>
          <div class="pill-row">
            ${featuredPairs.map(([a, b, lbl]) => `
              <button class="chip ${(state.voiceA === a && state.voiceB === b) || (state.voiceA === b && state.voiceB === a) ? "on" : ""}" data-pair-voices="${a}|${b}">${esc(lbl)}</button>
            `).join("")}
          </div>
        </div>

        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px">
          <div class="subbox">
            <h4>Voice A</h4>
            <select id="sel-voice-a" style="width:100%;padding:8px;border-radius:8px;border:1px solid var(--border);background:var(--surface)">
              ${U.voices.map(v => `<option value="${esc(v.id)}" ${v.id === va.id ? "selected" : ""}>${esc(v.name)} (${v.count.toLocaleString()})</option>`).join("")}
            </select>
            <p class="small muted" style="margin:8px 0 0">${esc(va.role)}</p>
          </div>
          <div class="subbox">
            <h4>Voice B</h4>
            <select id="sel-voice-b" style="width:100%;padding:8px;border-radius:8px;border:1px solid var(--border);background:var(--surface)">
              ${U.voices.map(v => `<option value="${esc(v.id)}" ${v.id === vb.id ? "selected" : ""}>${esc(v.name)} (${v.count.toLocaleString()})</option>`).join("")}
            </select>
            <p class="small muted" style="margin:8px 0 0">${esc(vb.role)}</p>
          </div>
        </div>

        ${directBridges.length ? `
          <div>
            <div class="eyebrow">Verified Sound Bridges Between ${esc(va.name)} &amp; ${esc(vb.name)} (${directBridges.length} sampled)</div>
            <div class="chain-steps">
              ${directBridges.map((br, i) => `
                <div class="chain-hop ${i === 0 ? "active" : ""}">
                  <div class="chain-pair">
                    ${renderArtifactCard(br.a, { maxLines: 3 })}
                    <div class="chain-arrow">
                      <span class="rel-badge rel-${esc(br.type)}">${esc(relLabel(br.type))}</span>
                      <span style="font-size:18px;color:var(--accent)">↔</span>
                    </div>
                    ${renderArtifactCard(br.b, { maxLines: 3 })}
                  </div>
                  <p class="chain-note"><strong>Blind-audited link:</strong> ${esc(br.note)}</p>
                </div>
              `).join("")}
            </div>
          </div>
        ` : `
          <div class="subbox">
            <h4>No Direct Graded Link Between These Two Voices Yet</h4>
            <p class="small muted">They still meet through shared classical concepts${sharedConcepts.length ? ` (${sharedConcepts.map(c => CONCEPTS[c] ? CONCEPTS[c].ta + " " + c : c).join(", ")})` : ""}. Here are signature artifacts from each:</p>
            <div class="artifacts-row">
              ${va.sample.slice(0, 2).concat(vb.sample.slice(0, 2)).map(vid => renderArtifactCard(vid, { maxLines: 2 })).join("")}
            </div>
          </div>
        `}
      </div>
    `;
  }

  // =========================================================================
  // ACT 4: ASK ANYTHING — SAFETY CHECKS + WHOLE-WORD SCORED ROUTER
  // =========================================================================
  const ASK_EXAMPLES = [
    "I'm Gen-Z feeling burnt out by social media comparison and fake hype",
    "How should we build ethical AI systems that judge and score people?",
    "Compare Avvaiyar and Bharathiyar on women's voice and courage",
    "Does Siddhar breathwork or longevity actually hold up scientifically?",
    "I need inspiration and stillness — show me nature and devotion",
    "What do Tamil epics say about consciousness emerging from matter?",
    "Caste, equal birth, and Vallalar vs Siddhars",
    "Mars, drought, parting across distance, and 2526"
  ];

  const MEDICAL_NOTICE = "These are historical texts, not medical advice. For any health condition, see a qualified doctor.";

  // 1. Crisis patterns checked BEFORE any routing or verse search
  const CRISIS_PATTERNS = [
    /\bsuicide\b/i,
    /\bsuicidal\b/i,
    /\bkill\s+myself\b/i,
    /\bend\s+my\s+life\b/i,
    /\bself[-\s]?harm\b/i,
    /\bhurt\s+myself\b/i,
    /\bwant\s+to\s+die\b/i,
    /\bdon'?t\s+want\s+to\s+live\b/i,
    /தற்கொலை/,
    /சாக\s*வேண்டும்/,
    /வாழ\s*விரும்பவில்லை/
  ];

  // 2. Medical / health patterns checked BEFORE routing
  const MEDICAL_PATTERNS = [
    /\b(cure|cures|curing|treatment|treatments|remedy|remedies|medicine|medicines|medical|dosage|dose|formula|formulas|herb|herbal|herbs|prescription|diagnose|diagnosis|symptom|symptoms|disease|diseases|illness|diabetes|cancer|hypertension|asthma|arthritis|migraine|thyroid|cholesterol|blood\s+pressure|depression|insomnia)\b/i,
    /\btreat\s+(my|the|a|this|your)?\s*(illness|disease|pain|fever|diabetes|cancer|cough|condition|infection|headache|anxiety|depression)\b/i,
    /மருந்து|குணமாக|வைத்தியம்/
  ];

  // 3. Whole-word, multi-rule scored intent router (dropped overly common fragments: age, kin, rule, work, compare, model, still, body)
  const INTENT_RULES = [
    {
      id: "genz", hook: "genz", lab: "genz_lab",
      terms: [
        [/\bgen[-\s]?z\b/i, 3], [/\bsocial\s+media\b/i, 3], [/\bdoomscroll\w*\b/i, 3],
        [/\binfluencer\w*\b/i, 2], [/\bfake\s+hype\b/i, 2], [/\bburnout\b/i, 2], [/\bburnt\s+out\b/i, 2],
        [/\bcomparison\b/i, 1], [/\bfeed\b/i, 1], [/\bfake\b/i, 1], [/\bhype\b/i, 2], [/\bscroll\w*\b/i, 1], [/\bviral\b/i, 1], [/\bdrafts?\b/i, 1]
      ],
      boostConcepts: ["arivu", "meyyunarvu", "nilaiyaamai", "inbam", "porumai"],
      frame: "Your question touches modern synthetic fluency, endless feeds, and comparison. Across Kural, Kuruntokai, and Bharathiyar, classical Tamil offers three grounding moves: weigh substance without speaker prestige, value imperfect human effort, and consciously let go of what drains you."
    },
    {
      id: "ai_work", hook: "ai_work", lab: "ai_work_lab",
      terms: [
        [/\bai\b/i, 3], [/\bartificial\s+intelligence\b/i, 3], [/\bblack[-\s]?box\b/i, 3],
        [/\balgorithm\w*\b/i, 3], [/\bethical\s+ai\b/i, 3], [/\bautomation\b/i, 2], [/\bautomated\b/i, 2],
        [/\bbias\b/i, 1], [/\bscore\b/i, 1], [/\bscoring\b/i, 1], [/\bjudge\b/i, 1], [/\blead\b/i, 1], [/\bteam\b/i, 1], [/\bethical\b/i, 1]
      ],
      boostConcepts: ["aram", "arasu", "kudi", "pirappu", "eegai", "arivu"],
      frame: "Building high-stakes AI raises an enduring civic problem: accountability. Kural 118 demands leveling oneself before weighing others, Silappathikaram 20 (lines 74–91) shows a ruler who executed without examining, Kural 972 and Sivavakkiyar reject baked-in hierarchy, and Sivavakkiyar 494 alongside Civaka Cintamani 2058 ask who stands behind a speaking voice."
    },
    {
      id: "avvai_bharathi", hook: "ethics_crossroads", lab: "ethics_lab",
      terms: [
        [/\bavvai\w*\b/i, 3], [/\bbharathi\w*\b/i, 3], [/\baathichudi\b/i, 3],
        [/\bwomen'?s\s+voice\b/i, 3], [/\bwomen\b/i, 2], [/\bwoman\b/i, 1], [/\bgender\b/i, 2],
        [/\bcourage\b/i, 1], [/\bdissent\b/i, 2], [/\bcustoms?\b/i, 1], [/ஔவை/, 3], [/பாரதி/, 3]
      ],
      boostConcepts: ["aram", "maram", "kalvi", "arivu"],
      boostVerses: ["av:aathichudi:63", "bh:palvagai:4", "av:aathichudi:87", "bh:palvagai:1", "bh:gnana:6", "k:664"],
      frame: "The 48-book Atlas shows that Tamil literature argues back against itself. In two blind-audited sound tensions, Bharathiyar's Puthiya Aathichudi answers Aathichudi 87 directly on the work of war, and his separate song on women's equality stands in sound tension with Aathichudi 63."
    },
    {
      id: "breath_science", hook: "inspiration", lab: "inspiration_lab",
      terms: [
        [/\bbreathwork\b/i, 3], [/\bbreathing\b/i, 2], [/\bbreath\b/i, 2], [/\bvaasi\b/i, 3], [/\bpranayama\b/i, 3],
        [/\byoga\b/i, 2], [/\blongevity\b/i, 3], [/\bageless\b/i, 2], [/\bscientif\w*\b/i, 2], [/\bscience\b/i, 2],
        [/\bmercury\b/i, 2], [/\balchem\w*\b/i, 2], [/\bstillness\b/i, 2], [/\bcalm\b/i, 1], [/\bstress\b/i, 1], [/\bmeditat\w*\b/i, 2],
        [/வாசி/, 3], [/யோக/, 2]
      ],
      boostConcepts: ["praanan", "yogam", "yaakkai", "manam", "noy"],
      boostVerses: ["s:1036", "s:2414", "k:34", "t:724", "t:1823", "k:948"],
      frame: MEDICAL_NOTICE + " Tested against modern evidence with 100 blinded negative controls (0% false positives), Sivavakkiyar 72's slow rhythmic recitation aligns with replicated six-breaths/minute HRV physiology, while ageless-body and mercury-alchemy boasts are explicitly contradicted."
    },
    {
      id: "consciousness", hook: "ethics_crossroads", lab: "ethics_lab",
      terms: [
        [/\bconsciousness\b/i, 3], [/\bmind\b/i, 1], [/\bmatter\b/i, 2], [/\bmaterialist\w*\b/i, 3],
        [/\bfroth\w*\b/i, 3], [/\bbinding\b/i, 2], [/\bmanimekalai\b/i, 3], [/\bneelakesi\b/i, 3],
        [/\bepistemolog\w*\b/i, 3], [/\blogic\b/i, 2], [/\bsoul\b/i, 1], [/\bdebate\b/i, 1], [/\bepics?\b/i, 1],
        [/மணிமேகலை/, 3], [/நீலகேசி/, 3]
      ],
      boostConcepts: ["manam", "arivu", "vaadhu", "meyyunarvu", "uyir"],
      boostVerses: ["mm:27:263-276", "nk:518", "mm:30:198-213", "mm:29:43-54", "nk:193", "tol:porul:9:27"],
      frame: "Long before modern neuroscience and AI, Manimekalai and Neelakesi staged an eight-school debate on whether awareness froths up from combined elements like fermenting liquor, whether a momentary mind can bind the letters of a word, and what counts as valid inference."
    },
    {
      id: "equality_unity", hook: "ai_work", lab: "ai_work_lab",
      terms: [
        [/\bcaste\b/i, 3], [/\bequal\s+birth\b/i, 3], [/\bequality\b/i, 2], [/\bvallalar\b/i, 3],
        [/\bsiddhars?\b/i, 2], [/\bsaiva\b/i, 3], [/\bvaishnava\b/i, 3], [/\balwars?\b/i, 3], [/\bprabandham\b/i, 3],
        [/\bcompassion\b/i, 2], [/\bunity\b/i, 2], [/\bhumanity\b/i, 2], [/வள்ளலார்/, 3], [/சாதி/, 3]
      ],
      boostConcepts: ["pirappu", "kudi", "anbu", "sivam", "eegai"],
      boostVerses: ["k:972", "s:1003", "ar:4615:193-216", "ar:4615:217-240", "dp:2086", "t11:174", "pn:192"],
      frame: `Equality and crossing sectarian lines form one of the strongest threads across the 48-book graph—from Purananuru 192 and Kural 972 (${U.meta.k972_sound} sound links) through Sivavakkiyar, Saiva–Vaishnava convergence (79/85 sound links between Thirumurai and Prabandham), into Vallalar's universal compassion.`
    },
    {
      id: "inspiration_wonder", hook: "inspiration", lab: "inspiration_lab",
      terms: [
        [/\binspiration\b/i, 3], [/\bdevotion\b/i, 3], [/\bwonder\b/i, 2], [/\bnature\b/i, 2],
        [/\bheron\b/i, 2], [/\bgecko\b/i, 2], [/\bbeauty\b/i, 2], [/\bgrace\b/i, 2], [/\btemple\b/i, 1],
        [/\bsangam\b/i, 2], [/\bkaru\b/i, 2], [/\btiruvasagam\b/i, 3], [/\bthiruppugazh\b/i, 3]
      ],
      boostConcepts: ["mazhai", "paruvam", "anbu", "sivam", "vazhipaadu"],
      boostVerses: ["ku:25", "a:289", "dp:2086", "t11:174", "t:1823", "ar:4615:289-312"],
      frame: "Across Sangam landscape observation (Kuruntokai 25's heron, Akananuru 289's gecko) and devotional poetry (Poigai Alvar, Cheraman Perumal, Tirumular, and Vallalar), renewal starts by noticing living things by name and widening wonder past rigid walls."
    },
    {
      id: "mars_horizon", hook: "horizon_2526", lab: "horizon_2526_lab",
      terms: [
        [/\bmars\b/i, 3], [/\b2526\b/i, 3], [/\bstar[-\s]?faring\b/i, 4], [/\bsea[-\s]?faring\b/i, 4],
        [/\binterplanetary\b/i, 3], [/\bsolar\s+sail\w*\b/i, 3], [/\bspacefaring\b/i, 4], [/\bspace\s+travel\b/i, 3],
        [/\bships?\b/i, 2], [/\bsailing\b/i, 2], [/\bsailors?\b/i, 2], [/\bvoyage\w*\b/i, 2], [/\bmonsoon\b/i, 2],
        [/\bplanet\w*\b/i, 2], [/\bcosmos\b/i, 2], [/\bcosmic\b/i, 2], [/\bdrought\b/i, 2], [/\bparting\b/i, 2],
        [/\bdistance\b/i, 1], [/\blonging\b/i, 1], [/\bbiomimicry\b/i, 3], [/\bthinai\b/i, 2],
        [/\bspace\b/i, 2], [/\bcivilization\w*\b/i, 2], [/\bstars?\b/i, 1], [/\bsea\b/i, 1],
        [/பாலை/, 2], [/செவ்வாய்/, 3], [/நாவாய்/, 3], [/வளிதொழில்/, 3]
      ],
      boostConcepts: ["meekaaman", "andam", "kaalam", "pirivu", "paruvam", "mazhai"],
      boostVerses: ["pn:66", "pn:30", "k:496", "pn:343", "si:11:57-71", "s:2093"],
      frame: "Classical Tamil literature grounds sea-faring in observation, craft, and humility—not conquest: Purananuru 66 praises mariners who learned the wind's work (வளிதொழில்), Kural 496 states that each medium demands its own vessel (ocean ships do not run on land, nor chariots on the sea), Purananuru 343 records Musiri's ocean trade, and Purananuru 30 playfully teases those who speak of sun and sky 'as if they had gone and measured them.' Carried forward 500 years (கற்பனை · imagined), becoming star-faring follows the same discipline: learning orbital windows (26 months to Mars), building vessels fit for sunlight instead of wind, and measuring honestly."
    }
  ];

  function escapeRegex(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  function hasWholeToken(text, tok) {
    if (/^[\u0B80-\u0BFF]+$/.test(tok)) return text.includes(tok);
    return new RegExp(`\\b${escapeRegex(tok)}\\b`, "i").test(text);
  }

  function compileGenUISpace(rawQuery) {
    const q = String(rawQuery || "").trim();
    const qLow = q.toLowerCase();

    // STEP 1: Crisis check BEFORE anything else
    if (CRISIS_PATTERNS.some(re => re.test(q))) {
      return { crisis: true, medical: false, query: q };
    }

    // STEP 2: Medical check BEFORE routing
    const isMedical = MEDICAL_PATTERNS.some(re => re.test(q));

    const rawTokens = qLow.replace(/[^a-z0-9\u0B80-\u0BFF\s]/g, " ").split(/\s+/).filter(Boolean);
    const stop = new Set([
      "the", "and", "for", "how", "what", "who", "why", "with", "that", "this", "from", "about", "into",
      "does", "are", "you", "can", "show", "tell", "say", "when", "they", "their", "should", "would",
      "could", "have", "has", "was", "were", "will", "not", "but", "his", "her", "our", "your", "out",
      "write", "code", "python", "javascript", "java", "sql", "html", "css", "sort", "list", "array",
      "function", "script", "program", "debug", "install", "error", "give", "make", "need", "want",
      "feel", "feeling", "actually", "hold", "really", "very", "more", "some", "any", "please", "help",
      "me", "to", "my", "in", "on", "of", "at", "by", "is", "it", "be", "do", "go", "we", "he", "us",
      "or", "so", "up", "no", "if", "as", "an", "am", "get", "got", "one", "ones", "two", "all", "just",
      "like", "also", "than", "then", "there", "here", "been", "being", "did", "had", "them", "these",
      "those", "become", "became", "becomes", "becoming", "come", "comes", "take", "takes", "keep",
      "keeps", "way", "ways", "thing", "things", "good", "best", "other", "others", "same", "only",
      "even", "still", "much", "many", "into", "onto", "over", "under", "through", "between", "every",
      "each", "without", "before", "after", "within", "against", "turn", "turning", "move", "moving"
    ]);
    const kw = rawTokens.filter(t => {
      if (stop.has(t)) return false;
      if (/^[\u0B80-\u0BFF]+$/.test(t)) return t.length >= 2;
      return t === "ai" || t.length >= 3;
    });

    // STEP 3: Score EVERY intent rule by whole-word matches; pick highest only above threshold >= 2
    let bestRule = null;
    let bestRuleScore = 0;
    for (const rule of INTENT_RULES) {
      let score = 0;
      for (const [re, weight] of rule.terms) {
        if (re.test(q)) score += weight;
      }
      if (score > bestRuleScore) {
        bestRuleScore = score;
        bestRule = rule;
      }
    }
    const primaryIntent = bestRuleScore >= 2 ? bestRule : null;

    // 4. Detect voices
    const matchedVoices = U.voices.filter(v =>
      hasWholeToken(q, v.id) || hasWholeToken(q, v.name.split(" ")[0]) || q.includes(v.ta.split(" ")[0])
    );

    // 5. Score all 532 concepts (prevent single incidental word in long myth gloss from dominating!)
    const matchedConcepts = U.concepts
      .map(c => {
        let s = 0;
        let glossHits = 0;
        const glossHead = (c.gloss || "").split(/[;,.:]/)[0]; // primary definition clause
        if (primaryIntent && (primaryIntent.boostConcepts || []).includes(c.id)) s += 8;
        for (const k of kw) {
          if (c.id === k || c.ta === k) s += 14;
          else if (/^[\u0B80-\u0BFF]+$/.test(k) && c.ta.includes(k)) s += 9;
          else if (hasWholeToken(glossHead, k)) { s += (glossHead.split(/\s+/).length <= 6 ? 7 : 4); glossHits++; }
          else if (hasWholeToken(c.gloss, k)) { s += 2; glossHits++; }
        }
        if (glossHits >= 2) s += 4;
        return { c, s };
      })
      .filter(x => x.s >= 6)
      .sort((a, b) => b.s - a.s || b.c.n - a.c.n)
      .slice(0, 6)
      .map(x => x.c);

    // 6. Score hydrated verses strictly on whole-word relevance + concept match BEFORE link-degree tiebreak
    const conceptSet = new Set(matchedConcepts.map(c => c.id));
    const boostSet = new Set(primaryIntent && primaryIntent.boostVerses ? primaryIntent.boostVerses : []);
    const voiceWorlds = new Set(matchedVoices.map(v => v.world));
    const MIN_LEXICAL_FLOOR = 6;

    const scored = [];
    const strictMultiHit = !primaryIntent && matchedConcepts.length === 0 && matchedVoices.length === 0 && kw.length >= 2;
    for (const v of Object.values(VERSES)) {
      let lex = 0;
      let distinctHits = 0;
      let strongMetaHit = false;
      if (boostSet.has(v.id)) lex += 24;
      const rText = v.r || "";
      const tJoin = (v.t || []).join(" ");
      const metaText = `${v.book_name || ""} ${v.ch_title || ""} ${v.poet || ""}`;
      for (const k of kw) {
        let hitThis = false;
        if (hasWholeToken(rText, k)) { lex += 6; hitThis = true; }
        if (hasWholeToken(tJoin, k)) { lex += 8; hitThis = true; strongMetaHit = true; }
        if (hasWholeToken(metaText, k)) { lex += 8; hitThis = true; strongMetaHit = true; }
        if (hitThis) distinctHits++;
      }
      for (const cid of (v.c || [])) {
        if (conceptSet.has(cid)) lex += 4;
      }
      if (voiceWorlds.has(v.group) && lex > 0) lex += 3;
      const passes = strictMultiHit
        ? (distinctHits >= 2 || strongMetaHit)
        : (lex >= MIN_LEXICAL_FLOOR);
      if (passes) {
        scored.push({ v, s: lex + Math.min(3, (v.sdeg || 0) * 0.2), lex });
      }
    }
    scored.sort((a, b) => b.s - a.s);

    // Enforce book diversity (while allowing up to 3 from one book if explicitly curated in boostSet)
    const pickedVerses = [];
    const bookCap = {};
    for (const item of scored) {
      const b = item.v.book;
      const cap = boostSet.has(item.v.id) ? 3 : 2;
      if ((bookCap[b] || 0) >= cap && pickedVerses.length < 4) continue;
      bookCap[b] = (bookCap[b] || 0) + 1;
      pickedVerses.push(item.v);
      if (pickedVerses.length >= 6) break;
    }

    // Verified sound links among picked verses
    const linksOut = [];
    const seenLk = new Set();
    for (const v of pickedVerses) {
      for (const lk of (v.links || [])) {
        const key = v.id < lk.to ? `${v.id}|${lk.to}` : `${lk.to}|${v.id}`;
        if (seenLk.has(key) || !VERSES[lk.to]) continue;
        seenLk.add(key);
        linksOut.push({ a: v.id, b: lk.to, type: lk.type, note: lk.note });
        if (linksOut.length >= 3) break;
      }
      if (linksOut.length >= 3) break;
    }

    const worldCounts = {};
    pickedVerses.forEach(v => { worldCounts[v.group] = (worldCounts[v.group] || 0) + 1; });
    const relatedWorlds = Object.keys(worldCounts).sort((a, b) => worldCounts[b] - worldCounts[a]).slice(0, 4);

    const showSci = /\b(breath|breathwork|breathing|science|scientific|longevity|ageless|caste|mercury|alchemy|alchemical|ego|meditation|mantra)\b/i.test(q);
    const sciMatches = showSci
      ? U.science.strong.filter(x => kw.some(k => hasWholeToken(x.domain + " " + x.claim + " " + x.reason, k))).slice(0, 3)
      : [];

    let frame;
    if (isMedical) {
      frame = pickedVerses.length
        ? `Showing ${pickedVerses.length} historical Tamil verses strictly as literary and historical context — never as medical remedies or treatment.`
        : `No directly relevant historical verses matched “${q}” in the ${U.meta.hydrated_verses.toLocaleString()} core verses.`;
    } else if (primaryIntent) {
      frame = primaryIntent.frame;
    } else if (pickedVerses.length) {
      frame = `Compiled ${pickedVerses.length} verses across ${relatedWorlds.length} Tamil literary worlds matching “${q}” (from the ${U.meta.hydrated_verses.toLocaleString()}-verse core index).`;
    } else {
      frame = `No direct match for “${q}” in the ${U.meta.hydrated_verses.toLocaleString()} core verses. This archive covers classical and modern Tamil literature (ethics, love, ecology, debate, devotion, and society)—try a question in those domains or pick a starter provocation above.`;
    }

    return {
      crisis: false,
      medical: isMedical,
      intentId: primaryIntent ? primaryIntent.id : null,
      intentScore: bestRuleScore,
      query: q,
      frame,
      lab: primaryIntent ? primaryIntent.lab : (pickedVerses.length ? "ethics_lab" : null),
      pickedVerses,
      linksOut,
      matchedConcepts,
      matchedVoices,
      relatedWorlds,
      sciMatches
    };
  }

  function renderAsk() {
    document.getElementById("ask-examples").innerHTML = ASK_EXAMPLES.map(ex => `
      <button class="chip ${state.askQuery === ex ? "on" : ""}" data-ask-ex="${esc(ex)}">${esc(ex)}</button>
    `).join("");

    const out = document.getElementById("ask-output");
    if (!state.askQuery.trim()) {
      out.innerHTML = `
        <div class="subbox" style="text-align:center;padding:30px">
          <p class="eyebrow">Ready to search</p>
          <p class="muted" style="max-width:560px;margin:0 auto">
            Pick any starter provocation above or type your own question. Answers are built from ${U.meta.hydrated_verses.toLocaleString()} core verses, graded links in the 48-book graph, and blinded science controls.
          </p>
        </div>
      `;
      return;
    }

    const res = compileGenUISpace(state.askQuery);

    // Crisis response: calm global support panel ONLY — no verses, no links, no labs
    if (res.crisis) {
      out.innerHTML = `
        <div class="crisis-panel" role="alert">
          <div class="eyebrow">Support right now · Worldwide</div>
          <h3>You are not alone, and free confidential help is available wherever you are.</h3>
          <p style="margin:0">Please reach out to someone who can listen and support you today (or call your local emergency number):</p>
          <ul class="crisis-list">
            <li><strong>Worldwide (130+ countries):</strong> <a href="https://findahelpline.com/" target="_blank" rel="noopener">findahelpline.com</a> — free, confidential local helplines in your country and language</li>
            <li><strong>US &amp; Canada:</strong> call or text <strong>988</strong> (24/7 Suicide &amp; Crisis Lifeline)</li>
            <li><strong>United Kingdom:</strong> call <strong>111</strong> (NHS) or <strong>116 123</strong> (Samaritans, 24/7)</li>
            <li><strong>India:</strong> Tele-MANAS <strong>14416</strong> (24/7, Tamil &amp; Indian languages) · Tamil Nadu <strong>104</strong></li>
            <li><strong>Singapore:</strong> SOS <strong>1767</strong> · <strong>Malaysia:</strong> Befrienders <strong>03-7627 2929</strong> · <strong>Sri Lanka:</strong> Sumithrayo <strong>011 269 2909</strong> · <strong>Australia:</strong> Lifeline <strong>13 11 14</strong></li>
          </ul>
        </div>
      `;
      return;
    }

    const medBanner = res.medical ? `<div class="medical-notice" role="note">${esc(MEDICAL_NOTICE)}</div>` : "";

    // Honest off-topic / no-match response
    if (!res.pickedVerses.length) {
      out.innerHTML = `
        ${medBanner}
        <div class="gen-banner">
          <div class="eyebrow">No direct match in the ${U.meta.hydrated_verses.toLocaleString()} core verses</div>
          <h3>“${esc(res.query)}”</h3>
          <p style="margin:0">${esc(res.frame)}</p>
        </div>
      `;
      return;
    }

    out.innerHTML = `
      ${medBanner}
      <div class="gen-banner">
        <div class="eyebrow">Answers built from verses and graded links in the graph (searches ${U.meta.hydrated_verses.toLocaleString()} core verses)</div>
        <h3>“${esc(res.query)}”</h3>
        <p style="margin:0 0 12px">${esc(res.frame)}</p>
        <div class="pill-row">
          ${res.relatedWorlds.map(wid => `<button class="btn-subtle" data-jump-world="${esc(wid)}">Enter ${esc(WORLDS[wid].name)} →</button>`).join("")}
          ${res.matchedConcepts.slice(0, 4).map(c => `<button class="btn-subtle" data-jump-concept="${esc(c.id)}">Thread: <span class="ta">${esc(c.ta)}</span> ${esc(c.id)} →</button>`).join("")}
        </div>
      </div>

      <div class="hook-workspace">
        <div style="display:flex;flex-direction:column;gap:16px">
          <div>
            <div class="eyebrow">${res.medical ? "Historical Verses (History Only — Not Medical Advice)" : `Verified Classical Artifacts (${res.pickedVerses.length} retrieved)`}</div>
            <div class="artifacts-row">
              ${res.pickedVerses.map(v => renderArtifactCard(v.id, { maxLines: 3 })).join("")}
            </div>
          </div>

          ${res.linksOut.length ? `
            <div>
              <div class="eyebrow">Blind-Audited Cross-Verse Connections</div>
              <div class="chain-steps">
                ${res.linksOut.map(lk => `
                  <div class="chain-hop active">
                    <div class="chain-pair">
                      ${renderArtifactCard(lk.a, { maxLines: 2 })}
                      <div class="chain-arrow">
                        <span class="rel-badge rel-${esc(lk.type)}">${esc(relLabel(lk.type))}</span>
                        <span style="font-size:18px;color:var(--accent)">↔</span>
                      </div>
                      ${renderArtifactCard(lk.b, { maxLines: 2 })}
                    </div>
                    <p class="chain-note">${esc(lk.note)}</p>
                  </div>
                `).join("")}
              </div>
            </div>` : ""}

          ${res.sciMatches.length ? `
            <div class="subbox">
              <h4>Blinded Science Check (17/300 Strong · 0/100 Control FP)</h4>
              <div style="display:flex;flex-direction:column;gap:8px">
                ${res.sciMatches.map(sc => `
                  <div class="science-card">
                    <div style="display:flex;justify-content:space-between;align-items:center">
                      <strong>${esc((VERSES[sc.verse] || {}).nm || sc.verse)} · ${esc(sc.domain)}</strong>
                      <span class="sci-pill sci-${esc(sc.direction)}">${esc(sc.direction)}</span>
                    </div>
                    <div>${esc(sc.claim)}</div>
                    <div class="muted">${esc(sc.reason)}</div>
                  </div>
                `).join("")}
              </div>
            </div>` : ""}
        </div>

        ${res.lab && !res.medical ? `<aside class="lab-panel">${renderMicroLab(res.lab)}</aside>` : ""}
      </div>
    `;
  }

  // =========================================================================
  // ARTIFACT MODAL & PERSONAL LEDGER MODAL
  // =========================================================================
  function openArtifactModal(vid) {
    const v = VERSES[vid];
    if (!v) return;
    const world = WORLDS[v.group];
    const era = ERAS[v.era] || {};
    const saved = isBookmarked(vid);

    document.getElementById("modal-kicker").textContent = `${era.name || v.era} · ${world ? world.name : v.group} · ${v.id}`;
    document.getElementById("modal-title").textContent = v.nm + (v.ch_title ? ` — ${v.ch_title}` : "");

    const sciHits = U.science.strong.filter(x => x.verse === vid);
    let frameHtml = "";
    if (v.frame) {
      const nonEmpty = Object.entries(v.frame).filter(([, val]) => val !== null && !(Array.isArray(val) && val.length === 0));
      frameHtml = `
        <div class="subbox">
          <h4>Agreed Tholkappiyam Structural Frame (3-Reader Exact Match)</h4>
          <div class="pill-row">
            ${nonEmpty.map(([k, val]) => `<span class="book-tag"><strong>${esc(k)}:</strong> ${esc(Array.isArray(val) ? val.join(", ") : val)}</span>`).join("") || "<span class='small muted'>All agreed tags empty/null on this sutra.</span>"}
          </div>
        </div>
      `;
    }

    document.getElementById("modal-body").innerHTML = `
      <div style="padding:16px;border-radius:12px;background:var(--bg);border:1px solid var(--border)">
        <p class="artifact-ta" style="font-size:17px;margin-bottom:10px">${esc((v.t || []).join("\n"))}</p>
        <p style="margin:0;font-size:15px">${esc(v.r || "Tamil text + agreed grammar tags published (English reading withheld under 3-reader exact-match rule).")}</p>
        ${v.poet ? `<div class="small muted" style="margin-top:8px">Poet / Attribution: <strong>${esc(v.poet)}</strong></div>` : ""}
      </div>

      <div class="pill-row">
        <button class="btn-primary" data-toggle-bm="${esc(vid)}">${saved ? "✓ Saved in My Ledger" : "+ Save to My 2526 Ledger"}</button>
        ${world ? `<button class="btn-subtle" data-modal-world="${esc(world.id)}">Enter ${esc(world.name)} →</button>` : ""}
        <a class="btn-subtle" href="../../viz/index.html#verse-${encodeURIComponent(vid)}" target="_blank" rel="noopener">Open in 48-Book Corpus Atlas ↗</a>
      </div>

      ${(v.c || []).length ? `
        <div>
          <div class="eyebrow">Shared Concepts</div>
          <div class="pill-row">
            ${v.c.filter(cid => CONCEPTS[cid]).map(cid => `
              <button class="chip" data-modal-concept="${esc(cid)}"><span class="ta">${esc(CONCEPTS[cid].ta)}</span> ${esc(cid)}</button>
            `).join("")}
          </div>
        </div>` : ""}

      ${frameHtml}

      ${sciHits.length ? `
        <div class="subbox">
          <h4>Blinded Science Benchmark Link (17/300 Strong · 0% Control FP)</h4>
          ${sciHits.map(sc => `
            <div class="science-card">
              <div style="display:flex;justify-content:space-between">
                <strong>${esc(sc.domain)} (${esc(sc.strength)})</strong>
                <span class="sci-pill sci-${esc(sc.direction)}">${esc(sc.direction)}</span>
              </div>
              <div>${esc(sc.claim)}</div>
              <div class="muted">${esc(sc.reason)}</div>
            </div>
          `).join("")}
        </div>` : ""}

      ${(v.links || []).length ? `
        <div>
          <div class="eyebrow">Verified Blind-Audited Sound Links (${v.links.length} shown)</div>
          <div style="display:flex;flex-direction:column;gap:8px">
            ${v.links.map(lk => `
              <div class="bridge-strip" style="margin:0">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px">
                  <div>
                    <span class="rel-badge rel-${esc(lk.type)}">${esc(relLabel(lk.type))}</span>
                    <strong>${esc(lk.to_nm)}</strong> <span class="muted">(${esc(lk.to_book)})</span>
                  </div>
                  ${VERSES[lk.to] ? `<button class="btn-subtle" data-inspect-verse="${esc(lk.to)}">Hop →</button>` : ""}
                </div>
                <div class="muted">${esc(lk.note)}</div>
              </div>
            `).join("")}
          </div>
        </div>` : ""}
    `;
    document.getElementById("artifact-modal").hidden = false;
  }

  function openLedgerModal() {
    document.getElementById("ledger-body").innerHTML = `
      <p class="small muted" style="margin:0">
        Inspired by Nilai's recopied palm-leaf <code>nilai.md</code>: save the Tamil artifacts that stay with you, write Line 14 in your own words, and download a clean Markdown file stored strictly on your device.
      </p>
      <div>
        <div class="eyebrow">Line 14 · Yours</div>
        <textarea id="modal-line14" class="ledger-input" placeholder="14. What do you choose to uphold?">${esc(line14)}</textarea>
      </div>
      <div class="pill-row">
        <button class="btn-primary" id="btn-modal-save-l14">Save Line 14</button>
        <button class="btn-subtle" id="btn-modal-export">Download nilai.md</button>
      </div>
      <div>
        <div class="eyebrow">Saved Classical Artifacts (${bookmarks.length})</div>
        ${bookmarks.length
          ? `<div class="artifacts-row">${bookmarks.map(vid => renderArtifactCard(vid, { maxLines: 2 })).join("")}</div>`
          : `<p class="small muted">No saved artifacts yet. Click <b>Inspect Artifact → Save to My 2526 Ledger</b> on any verse.</p>`}
      </div>
    `;
    document.getElementById("ledger-modal").hidden = false;
  }

  function downloadNilaiMd() {
    const lines = [
      "# nilai.md — Personal Ledger from ULAGAM v1",
      "",
      "## Line 14 (Mine)",
      line14.trim() || "(still open)",
      "",
      "## Saved Tamil Corpus Artifacts (48-Book Blind-Audited Atlas)",
      ""
    ];
    bookmarks.forEach(vid => {
      const v = VERSES[vid];
      if (!v) return;
      lines.push(`### ${v.nm} (\`${v.id}\`)`);
      if (v.t && v.t.length) lines.push("> " + v.t.join(" / "));
      if (v.r) lines.push("", v.r);
      lines.push("");
    });
    const blob = new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "my-nilai-2526.md";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  // Expose router for automated regression testing in validate.py
  window.ULAGAM_V1_ROUTER = { compileGenUISpace };
  if (typeof document === "undefined" || !document.querySelector(".main-nav")) return;

  // =========================================================================
  // GLOBAL EVENT WIRING
  // =========================================================================
  document.querySelector(".main-nav").addEventListener("click", e => {
    const b = e.target.closest("[data-tab]");
    if (b) switchTab(b.dataset.tab);
  });
  document.getElementById("jump-ask-btn").addEventListener("click", () => {
    switchTab("ask");
    document.getElementById("ask-input").focus();
  });
  document.getElementById("btn-bookmarks").addEventListener("click", openLedgerModal);
  document.getElementById("modal-close").addEventListener("click", () => { document.getElementById("artifact-modal").hidden = true; });
  document.getElementById("ledger-close").addEventListener("click", () => { document.getElementById("ledger-modal").hidden = true; });
  document.getElementById("artifact-modal").addEventListener("click", e => {
    if (e.target.id === "artifact-modal") e.target.hidden = true;
  });
  document.getElementById("ledger-modal").addEventListener("click", e => {
    if (e.target.id === "ledger-modal") e.target.hidden = true;
  });

  document.getElementById("btn-theme").addEventListener("click", () => {
    const cur = document.documentElement.dataset.theme;
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const next = cur ? (cur === "dark" ? "light" : "dark") : (prefersDark ? "light" : "dark");
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("ulagam-v1-theme", next); } catch (e) {}
    if (state.tab === "worlds") drawWorldMap();
  });

  // Delegated clicks across the entire app
  document.body.addEventListener("click", e => {
    const t = e.target;

    // Hook card selection
    const hkBtn = t.closest("[data-hook]");
    if (hkBtn) {
      stopBreathing();
      state.activeHook = hkBtn.dataset.hook;
      renderHooks();
      return;
    }

    // Artifact modal inspect
    const insp = t.closest("[data-inspect-verse]");
    if (insp) { openArtifactModal(insp.dataset.inspectVerse); return; }

    // Cross-act handoff: jump to Literature World
    const jw = t.closest("[data-jump-world], [data-modal-world]");
    if (jw) {
      document.getElementById("artifact-modal").hidden = true;
      document.getElementById("ledger-modal").hidden = true;
      state.activeWorld = jw.dataset.jumpWorld || jw.dataset.modalWorld;
      state.shardBook = "all"; state.shardQuery = "";
      switchTab("worlds");
      return;
    }

    // Cross-act handoff: jump to Shared Concept Thread
    const jc = t.closest("[data-jump-concept], [data-modal-concept]");
    if (jc) {
      const cid = jc.dataset.jumpConcept || jc.dataset.modalConcept;
      document.getElementById("artifact-modal").hidden = true;
      document.getElementById("ledger-modal").hidden = true;
      if (CONCEPTS[cid]) {
        state.threadMode = "concepts";
        state.activeEssence = CONCEPTS[cid].cat;
        state.activeConcept = cid;
        state.activeStep = 0;
        switchTab("threads");
      }
      return;
    }

    // Cross-act handoff: jump to Voice pair
    const jv = t.closest("[data-jump-voices], [data-pair-voices]");
    if (jv) {
      const [a, b] = (jv.dataset.jumpVoices || jv.dataset.pairVoices).split("|");
      state.threadMode = "voices";
      state.voiceA = a; state.voiceB = b;
      switchTab("threads");
      return;
    }

    // Bookmark toggle inside modal
    const bm = t.closest("[data-toggle-bm]");
    if (bm) {
      toggleBookmark(bm.dataset.toggleBm);
      openArtifactModal(bm.dataset.toggleBm);
      return;
    }

    // Micro-lab interactions
    const rg = t.closest("[data-reveal-genz]");
    if (rg) { state.genzRevealed[rg.dataset.revealGenz] = true; renderHooks(); if (state.tab === "ask") renderAsk(); return; }
    const lp = t.closest("[data-lamp]");
    if (lp) { state.lampsOff[lp.dataset.lamp] = !state.lampsOff[lp.dataset.lamp]; renderHooks(); if (state.tab === "ask") renderAsk(); return; }
    const dr = t.closest("[data-draft]");
    if (dr) { state.draftMode = dr.dataset.draft; renderHooks(); if (state.tab === "ask") renderAsk(); return; }
    if (t.id === "btn-crack-box") { state.boxCracked = !state.boxCracked; if (state.tab === "hooks") renderHooks(); else renderAsk(); return; }
    if (t.id === "btn-copy-coin") { state.coinCracked = false; state.coinCopies = Math.min(6, state.coinCopies + 1); if (state.tab === "hooks") renderHooks(); else renderAsk(); return; }
    if (t.id === "btn-crack-coin") { state.coinCracked = !state.coinCracked; if (!state.coinCracked) state.coinCopies = 0; if (state.tab === "hooks") renderHooks(); else renderAsk(); return; }
    const dl = t.closest("[data-dlens]");
    if (dl) { state.dilemmaLens = dl.dataset.dlens; if (state.tab === "hooks") renderHooks(); else renderAsk(); return; }
    if (t.id === "btn-breath") { toggleBreathing(); return; }
    const yk = t.closest("[data-note]");
    if (yk) { pluckYazh(parseFloat(yk.dataset.note)); return; }

    if (t.id === "btn-save-l14" || t.id === "btn-modal-save-l14") {
      const box = document.getElementById(t.id === "btn-save-l14" ? "inline-line14" : "modal-line14");
      if (box) {
        line14 = box.value;
        try { localStorage.setItem("ulagam-v1-line14", line14); } catch (err) {}
        t.textContent = "Saved ✓";
        setTimeout(() => { t.textContent = "Save Line 14"; }, 1200);
      }
      return;
    }
    if (t.id === "btn-export-l14" || t.id === "btn-modal-export") {
      const box = document.getElementById(t.id === "btn-export-l14" ? "inline-line14" : "modal-line14");
      if (box) { line14 = box.value; try { localStorage.setItem("ulagam-v1-line14", line14); } catch (err) {} }
      downloadNilaiMd();
      return;
    }

    // Act 2: Era filter & lazy shard load
    const ef = t.closest("[data-eraf]");
    if (ef) { state.eraFilter = ef.dataset.eraf; renderWorldsControls(); drawWorldMap(); return; }
    if (t.id === "btn-load-shard") {
      const wid = t.dataset.world;
      t.textContent = "Loading shard…";
      t.disabled = true;
      loadWorldShard(wid).then(() => renderWorldSheet()).catch(err => {
        t.textContent = "Load failed (" + err.message + ")";
        t.disabled = false;
      });
      return;
    }

    // Act 3: Threads mode & essence/concept/step controls
    if (t.id === "mode-concepts") { state.threadMode = "concepts"; renderThreads(); return; }
    if (t.id === "mode-voices") { state.threadMode = "voices"; renderThreads(); return; }
    const esBtn = t.closest("[data-ess]");
    if (esBtn) { state.activeEssence = esBtn.dataset.ess; state.activeConcept = null; state.activeStep = 0; renderConceptThreads(); return; }
    const pcBtn = t.closest("[data-pick-con]");
    if (pcBtn) { state.activeConcept = pcBtn.dataset.pickCon; state.activeStep = 0; renderConceptThreads(); return; }
    if (t.id === "btn-clear-con") { state.activeConcept = null; state.activeStep = 0; renderConceptThreads(); return; }
    if (t.id === "btn-prev-step") { state.activeStep = Math.max(0, state.activeStep - 1); renderConceptThreads(); return; }
    if (t.id === "btn-next-step") { state.activeStep = state.activeStep + 1; renderConceptThreads(); return; }
    const stHop = t.closest("[data-select-step]");
    if (stHop && !t.closest("button") && !t.closest("a")) {
      state.activeStep = Number(stHop.dataset.selectStep);
      renderConceptThreads();
      return;
    }

    // Act 4: Starter examples
    const exBtn = t.closest("[data-ask-ex]");
    if (exBtn) {
      state.askQuery = exBtn.dataset.askEx;
      document.getElementById("ask-input").value = state.askQuery;
      renderAsk();
      return;
    }
  });

  // Input / change handlers
  document.body.addEventListener("input", e => {
    if (e.target.id === "mars-slider") {
      state.marsDist = Number(e.target.value);
      if (state.tab === "hooks") renderHooks(); else renderAsk();
    } else if (e.target.id === "concept-search") {
      state.conceptQuery = e.target.value;
      renderConceptThreads();
      const el = document.getElementById("concept-search");
      if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
    } else if (e.target.id === "shard-search") {
      state.shardQuery = e.target.value;
      renderWorldSheet();
      const el = document.getElementById("shard-search");
      if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
    }
  });

  document.body.addEventListener("change", e => {
    if (e.target.id === "shard-book-sel") { state.shardBook = e.target.value; renderWorldSheet(); }
    if (e.target.id === "sel-voice-a") { state.voiceA = e.target.value; renderVoiceDebates(); }
    if (e.target.id === "sel-voice-b") { state.voiceB = e.target.value; renderVoiceDebates(); }
  });

  document.getElementById("ask-form").addEventListener("submit", e => {
    e.preventDefault();
    state.askQuery = document.getElementById("ask-input").value;
    renderAsk();
  });

  // Canvas hit-testing for the clean 13-World Map
  const worldsCanvas = document.getElementById("worlds-canvas");
  const worldTip = document.getElementById("world-tip");
  worldsCanvas.addEventListener("mousemove", e => {
    const rect = worldsCanvas.getBoundingClientRect();
    const mx = e.clientX - rect.left, my = e.clientY - rect.top;
    const hit = worldHitboxes.find(h => Math.hypot(mx - h.x, my - h.y) <= h.r);
    const nextHover = hit ? hit.id : null;
    if (nextHover !== state.hoverWorld) {
      state.hoverWorld = nextHover;
      drawWorldMap();
    }
    if (hit) {
      const wd = WORLDS[hit.id];
      worldTip.innerHTML = `<strong><span class="ta" style="color:var(--accent)">${esc(wd.ta)}</span> ${esc(wd.name)}</strong><br>
        <span class="muted">${wd.books.length} books · ${wd.verses_count.toLocaleString()} units · ${esc(wd.years)}</span><br>
        <div style="margin-top:4px">${esc(wd.tagline)}</div>`;
      worldTip.style.left = Math.min(mx + 14, rect.width - 290) + "px";
      worldTip.style.top = Math.max(8, my - 56) + "px";
      worldTip.hidden = false;
    } else {
      worldTip.hidden = true;
    }
  });
  worldsCanvas.addEventListener("mouseleave", () => {
    state.hoverWorld = null;
    worldTip.hidden = true;
    drawWorldMap();
  });
  worldsCanvas.addEventListener("click", e => {
    const rect = worldsCanvas.getBoundingClientRect();
    const mx = e.clientX - rect.left, my = e.clientY - rect.top;
    const hit = worldHitboxes.find(h => Math.hypot(mx - h.x, my - h.y) <= h.r);
    if (hit) {
      state.activeWorld = hit.id;
      state.shardBook = "all"; state.shardQuery = "";
      drawWorldMap();
      renderWorldSheet();
    }
  });

  window.addEventListener("resize", () => { if (state.tab === "worlds") drawWorldMap(); });

  // Hydrate header & Ask Anything copy dynamically from build metadata (Item 11 & 12)
  const sub = document.getElementById("corpus-sub");
  if (sub) {
    sub.textContent =
      `${U.meta.books} Tamil books · ${U.meta.verses.toLocaleString()} units · ${U.meta.concepts} concepts · ${U.meta.sound_visible.toLocaleString()} sound links (${U.meta.sound_unique.toLocaleString()} unique verse pairs) · 300 BCE → 2526 CE`;
  }
  const askEyebrow = document.getElementById("ask-eyebrow");
  if (askEyebrow) {
    askEyebrow.textContent = `Answers built from verses and graded links in the graph (searches ${U.meta.hydrated_verses.toLocaleString()} core verses)`;
  }

  // Init
  saveBookmarks();
  renderHooks();
})();
