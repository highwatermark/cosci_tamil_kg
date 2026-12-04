// Payanam emblems: flat SVG drawings in the manner of Nilai v1 (viewBox 200x200, a few bold shapes,
// one small looping motion). ROLE_EMBLEM is keyed by role id, GROUP_EMBLEM by Atlas group id.
// Imagined illustrations, not historical objects.
(function () {
  const shadow = '<ellipse cx="100" cy="186" rx="66" ry="7" fill="#000" opacity=".25"/>';
  window.ROLE_EMBLEM = {
    // the king: a crown over a straight sceptre, with the parasol of rule behind
    king: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <circle class="e-glow" cx="100" cy="78" r="62" fill="#f3c76a" opacity=".22"/>
      <path d="M38 70 Q100 18 162 70 Z" fill="#7c4a1e"/><path d="M38 70 Q100 40 162 70" stroke="#f3c76a" stroke-width="3" fill="none"/>
      <rect x="97" y="62" width="6" height="118" rx="3" fill="#e8c27a"/>
      <circle cx="100" cy="60" r="8" fill="#ffdf9a"/>
      <path d="M66 118 L74 92 L88 108 L100 86 L112 108 L126 92 L134 118 Z" fill="#f3c76a"/>
      <rect x="64" y="116" width="72" height="12" rx="3" fill="#d9a650"/>
      <circle class="e-gem" cx="100" cy="122" r="4" fill="#e8705f"/></svg>`,
    // the citizen: a house with its lamp lit for a guest, a furrowed field before it
    citizen: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M48 98 L100 56 L152 98 Z" fill="#a0522d"/><rect x="58" y="96" width="84" height="62" fill="#e7cfa3"/>
      <rect x="90" y="120" width="22" height="38" rx="2" fill="#5b3a1e"/>
      <path class="e-flame" d="M70 116 C74 108 78 108 76 118 C75 123 70 123 70 116 Z" fill="#ffd25e"/><rect x="69" y="120" width="8" height="5" rx="2" fill="#8a4b20"/>
      <path d="M30 170 Q100 158 170 170" stroke="#5fd3a2" stroke-width="5" fill="none" stroke-linecap="round"/>
      <path d="M36 180 Q100 168 164 180" stroke="#4aa37f" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/></svg>`,
    // the woman in love: a profile with a jasmine string, bangles, a crescent moon of waiting
    woman: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path class="e-moon" d="M150 34 a22 22 0 1 0 14 38 a17 17 0 1 1 -14 -38 Z" fill="#ffdf9a"/>
      <path d="M86 46 C112 44 124 66 120 90 C118 104 110 112 104 118 L106 136 L82 140 C72 120 64 104 64 84 C64 62 72 48 86 46 Z" fill="#f2a3b5"/>
      <path d="M86 46 C66 48 56 70 60 96 C62 120 70 150 64 176 L104 176 C102 150 96 128 96 112" fill="#3b2238"/>
      <g class="e-jasmine"><circle cx="70" cy="60" r="4" fill="#fff"/><circle cx="64" cy="72" r="4" fill="#fff"/><circle cx="61" cy="85" r="4" fill="#fff"/><circle cx="62" cy="98" r="4" fill="#fff"/></g>
      <circle cx="114" cy="78" r="2.5" fill="#3b2238"/>
      <ellipse cx="126" cy="150" rx="12" ry="5" fill="none" stroke="#f3c76a" stroke-width="3"/><ellipse cx="126" cy="158" rx="12" ry="5" fill="none" stroke="#f3c76a" stroke-width="3"/></svg>`,
    // the man in love: a spear planted by the road, a garland, and the path that leads away
    man: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M20 180 Q100 120 180 150" stroke="#76809a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".55"/>
      <rect x="96" y="40" width="7" height="140" rx="3" fill="#8a5a2b"/>
      <path class="e-glint" d="M99.5 14 L112 46 L99.5 40 L87 46 Z" fill="#dfe6f2"/>
      <g class="e-garland" fill="#e8705f"><circle cx="78" cy="92" r="6"/><circle cx="84" cy="104" r="6" fill="#f3c76a"/><circle cx="92" cy="113" r="6"/><circle cx="107" cy="113" r="6" fill="#f3c76a"/><circle cx="115" cy="104" r="6"/><circle cx="121" cy="92" r="6" fill="#f3c76a"/></g></svg>`,
    // the friend: two hands meeting, a message leaf between them
    friend: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <circle class="e-glow" cx="100" cy="100" r="54" fill="#5fd3a2" opacity=".18"/>
      <path d="M24 120 C48 108 70 104 92 108 L104 118 L84 124" fill="#e7b48f" stroke="#b07d58" stroke-width="2"/>
      <path d="M176 120 C152 108 130 104 108 108 L96 118 L116 124" fill="#c98f6b" stroke="#8f5e3e" stroke-width="2"/>
      <path class="e-leaf" d="M100 60 C120 70 120 92 100 104 C80 92 80 70 100 60 Z" fill="#5fd3a2"/><path d="M100 64 L100 100" stroke="#2f7d5c" stroke-width="2"/></svg>`,
    // the mother: an arc of arms around a small sleeping figure, a lamp kept burning
    mother: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M40 150 C40 86 160 86 160 150" stroke="#d68ce6" stroke-width="14" fill="none" stroke-linecap="round"/>
      <circle cx="100" cy="72" r="16" fill="#d68ce6"/>
      <ellipse cx="100" cy="140" rx="34" ry="16" fill="#f2d7e8"/><circle cx="76" cy="134" r="10" fill="#f2d7e8"/>
      <path class="e-flame" d="M156 54 C162 44 168 46 164 58 C162 64 154 62 156 54 Z" fill="#ffd25e"/><rect x="152" y="60" width="14" height="6" rx="3" fill="#a0522d"/></svg>`,
    // the poet: the yal, the bow-harp of the bards, with notes rising
    poet: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M58 168 C40 120 52 60 110 30" stroke="#c98b4a" stroke-width="12" fill="none" stroke-linecap="round"/>
      <path d="M58 168 L150 150 C158 120 140 104 120 110 Z" fill="#8a5a2b"/>
      <g stroke="#ffdf9a" stroke-width="2"><line x1="70" y1="150" x2="104" y2="40"/><line x1="86" y1="148" x2="110" y2="58"/><line x1="102" y1="146" x2="116" y2="78"/><line x1="118" y1="142" x2="122" y2="98"/></g>
      <g class="e-notes" fill="#f3c76a"><circle cx="150" cy="70" r="6"/><rect x="155" y="44" width="3" height="27"/><circle cx="172" cy="96" r="5"/><rect x="176" y="74" width="3" height="23"/></g></svg>`,
    // the devotee: joined palms before a lamp
    devotee: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <circle class="e-glow" cx="100" cy="64" r="44" fill="#ffd25e" opacity=".25"/>
      <path class="e-flame" d="M100 30 C110 48 114 60 108 72 C104 80 96 80 92 72 C86 60 90 48 100 30 Z" fill="#ffd25e"/>
      <path d="M72 84 L128 84 L120 96 L80 96 Z" fill="#c98b4a"/>
      <path d="M100 176 L100 112 C100 104 92 100 88 108 L78 150 C74 164 80 176 100 176 Z" fill="#e7b48f"/>
      <path d="M100 176 L100 112 C100 104 108 100 112 108 L122 150 C126 164 120 176 100 176 Z" fill="#d49b74"/></svg>`,
  };

  window.GROUP_EMBLEM = {
    // Akam: the kurinji flower on the mountain slope
    ettuthogai_akam: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M10 170 L70 80 L110 130 L140 96 L190 170 Z" fill="#2f5f63"/>
      <path class="e-fall" d="M70 82 L74 170" stroke="#bfe9f0" stroke-width="5" stroke-dasharray="8 6"/>
      <g class="e-bloom" fill="#7d8be8"><circle cx="128" cy="140" r="9"/><circle cx="142" cy="132" r="9"/><circle cx="142" cy="150" r="9"/><circle cx="156" cy="140" r="9"/></g><circle cx="142" cy="141" r="5" fill="#ffdf9a"/></svg>`,
    // Puram: the hero stone, with spear and shield
    ettuthogai_puram: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M60 180 L60 70 Q100 30 140 70 L140 180 Z" fill="#8d8a84"/>
      <path d="M78 150 L78 100 M78 96 L72 110 L84 110 Z" stroke="#3b3a37" stroke-width="5" fill="#3b3a37"/>
      <circle cx="116" cy="124" r="18" fill="none" stroke="#3b3a37" stroke-width="5"/>
      <path class="e-glow" d="M70 66 Q100 40 130 66" stroke="#f27d52" stroke-width="5" fill="none"/></svg>`,
    // the Paripadal: the Vaigai's waves
    ettuthogai_devotional: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <g class="e-wave" fill="none" stroke-linecap="round" stroke-width="8"><path d="M20 90 Q50 70 80 90 T140 90 T200 90" stroke="#d68ce6"/><path d="M0 120 Q30 100 60 120 T120 120 T180 120" stroke="#b46fc8"/><path d="M20 150 Q50 130 80 150 T140 150 T200 150" stroke="#8d55a3"/></g>
      <circle cx="150" cy="44" r="14" fill="#ffdf9a"/></svg>`,
    // the Pattuppattu: the bard's road to the patron's hall
    pattupattu: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M30 180 C70 150 60 110 100 92 C130 78 140 60 150 40" stroke="#e9a84c" stroke-width="12" fill="none" stroke-linecap="round"/>
      <path d="M134 40 L150 18 L166 40 Z" fill="#c9774a"/><rect x="138" y="40" width="24" height="18" fill="#a0522d"/>
      <circle class="e-walker" cx="70" cy="140" r="7" fill="#ffdf9a"/></svg>`,
    // the ethics books: the two lines of a couplet balanced on a scale
    ethics: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <rect x="97" y="50" width="6" height="120" fill="#f6c957"/><rect x="70" y="166" width="60" height="10" rx="3" fill="#d9a650"/>
      <g class="e-beam"><rect x="40" y="56" width="120" height="6" rx="3" fill="#f6c957"/>
      <path d="M44 62 L32 104 L68 104 L56 62" stroke="#f6c957" stroke-width="2" fill="none"/><path d="M28 104 Q50 118 72 104 Z" fill="#f6c957"/>
      <path d="M156 62 L144 104 L180 104 L168 62" stroke="#f6c957" stroke-width="2" fill="none"/><path d="M140 104 Q162 118 184 104 Z" fill="#f6c957"/></g>
      <circle cx="100" cy="50" r="7" fill="#ffdf9a"/></svg>`,
    // the eighteen minor love books: the five landscapes as five petals
    kilkanakku_akam: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <g class="e-spin"><circle cx="100" cy="56" r="20" fill="#59c3c3"/><circle cx="142" cy="86" r="20" fill="#e9a84c"/><circle cx="126" cy="136" r="20" fill="#5fd3a2"/><circle cx="74" cy="136" r="20" fill="#4f8fd1"/><circle cx="58" cy="86" r="20" fill="#d9a650"/></g>
      <circle cx="100" cy="100" r="16" fill="#fff4cc"/></svg>`,
    // the great epics: the anklet that breaks open
    epics_great: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <path d="M50 110 A50 34 0 1 1 150 110" stroke="#a78bfa" stroke-width="14" fill="none" stroke-linecap="round"/>
      <path d="M50 110 A50 34 0 0 0 92 143" stroke="#a78bfa" stroke-width="14" fill="none" stroke-linecap="round"/>
      <g class="e-gems" fill="#ff6b6b"><circle cx="118" cy="150" r="6"/><circle cx="134" cy="160" r="5"/><circle cx="146" cy="146" r="5"/><circle cx="128" cy="172" r="4"/></g></svg>`,
    // the minor epics: a palm-leaf book bound by its cord
    epics_minor: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <g class="e-leaves"><rect x="26" y="92" width="148" height="18" rx="9" fill="#c9a86a"/><rect x="26" y="112" width="148" height="18" rx="9" fill="#b8955a"/><rect x="26" y="132" width="148" height="18" rx="9" fill="#a8844c"/></g>
      <circle cx="64" cy="121" r="5" fill="#3b2a1a"/><circle cx="136" cy="121" r="5" fill="#3b2a1a"/>
      <path d="M64 121 C64 70 100 60 112 52" stroke="#818cf8" stroke-width="4" fill="none"/></svg>`,
    // the Siddhars, Tirumanthiram and Thiruppugazh: the lamp inside the body
    devotional: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <ellipse cx="100" cy="112" rx="46" ry="62" fill="none" stroke="#60a5fa" stroke-width="5"/>
      <circle class="e-glow" cx="100" cy="112" r="30" fill="#60a5fa" opacity=".3"/>
      <path class="e-flame" d="M100 90 C108 104 110 112 106 120 C104 126 96 126 94 120 C90 112 92 104 100 90 Z" fill="#ffd25e"/>
      <circle cx="100" cy="40" r="10" fill="#60a5fa"/></svg>`,
    // the Thirumurai: the ring of fire of the dancer
    thirumurai: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <circle cx="100" cy="100" r="64" fill="none" stroke="#fb7185" stroke-width="6"/>
      <g class="e-spin" fill="#ffd25e">${Array.from({length: 12}, (_, i) => { const a = i * Math.PI / 6, x = 100 + Math.cos(a) * 64, y = 100 + Math.sin(a) * 64; return `<path d="M${x.toFixed(1)} ${(y - 9).toFixed(1)} C${(x + 6).toFixed(1)} ${(y - 2).toFixed(1)} ${(x + 4).toFixed(1)} ${(y + 6).toFixed(1)} ${x.toFixed(1)} ${(y + 6).toFixed(1)} C${(x - 4).toFixed(1)} ${(y + 6).toFixed(1)} ${(x - 6).toFixed(1)} ${(y - 2).toFixed(1)} ${x.toFixed(1)} ${(y - 9).toFixed(1)} Z"/>`; }).join("")}</g>
      <circle cx="100" cy="100" r="22" fill="#fb7185" opacity=".85"/></svg>`,
    // the Divya Prabandham: a garland of words
    prabandham: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <g class="e-garland">${Array.from({length: 11}, (_, i) => { const a = Math.PI * (0.1 + i * 0.08), x = 100 + Math.cos(a) * 70, y = 40 + Math.sin(a) * 110; return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="9" fill="${i % 2 ? "#f472b6" : "#ffdf9a"}"/>`; }).join("")}</g>
      <circle cx="100" cy="164" r="12" fill="#f472b6"/></svg>`,
    // the modern poets: rain over a field at dawn
    modern: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <circle cx="140" cy="70" r="26" fill="#fbbf24"/>
      <path d="M36 74 C36 56 62 50 70 62 C78 44 112 48 112 70 C126 70 128 90 112 90 L44 90 C30 90 28 76 36 74 Z" fill="#cbd5e1"/>
      <g class="e-rain" stroke="#7fb7ff" stroke-width="3" stroke-linecap="round"><line x1="52" y1="100" x2="46" y2="114"/><line x1="72" y1="100" x2="66" y2="114"/><line x1="92" y1="100" x2="86" y2="114"/></g>
      <path d="M10 170 Q60 140 100 160 T190 150 L190 180 L10 180 Z" fill="#5fae6a"/></svg>`,
    // the Tholkappiyam: the rings of a grammar around a letter
    grammar: `<svg viewBox="0 0 200 200" aria-hidden="true">${shadow}
      <g class="e-spin" fill="none" stroke="#cbd5e1" stroke-width="3"><ellipse cx="100" cy="100" rx="72" ry="26"/><ellipse cx="100" cy="100" rx="72" ry="26" transform="rotate(60 100 100)"/><ellipse cx="100" cy="100" rx="72" ry="26" transform="rotate(120 100 100)"/></g>
      <text x="100" y="118" text-anchor="middle" font-size="52" fill="#ffdf9a" font-family="Tamil Sangam MN, Noto Sans Tamil, sans-serif">அ</text></svg>`,
  };
})();
