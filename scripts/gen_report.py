"""Generate docs/report/index.html from repository data. Run from repo root with python3 -I."""
import json, os, html, math
from pathlib import Path

R = os.getcwd()
def J(p): return json.load(open(os.path.join(R, p)))
audit = J('kg/groups/all_link_audit.json')
bridges = J('kg/groups/bridges_summary.json')
thr = J('kg/science/threshold_summary.json')
S = lambda f: J(f'kg/themes/sangam_grading/{f}/scores.json')
e = html.escape
# The released Atlas registry includes verse counts for the five independently built books.
atlas_js = Path(R, 'viz/data_core.js').read_text(encoding='utf-8')
atlas, _ = json.JSONDecoder().raw_decode(atlas_js.removeprefix('window.KG = '))
active = {group: row for group, row in atlas['groups'].items() if row['books'] and group != 'grammar'}
literary_books = [book for book in atlas['books'].values() if book['group'] != 'grammar']
grammar = atlas['books'].get('tholkappiyam')


def pct(n, d): return 100.0 * n / d if d else 0.0

# ---------- chart helpers ----------
def svg_open(w, h, label):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{e(label)}" class="chart" style="max-width:100%;height:auto">'

# 1. sound% by group (horizontal bars)
GN = {'ettuthogai_akam': 'Ettuthogai akam', 'ettuthogai_puram': 'Ettuthogai puram', 'ettuthogai_devotional': 'Paripadal',
      'pattupattu': 'Pattupattu', 'ethics': 'Ethics', 'kilkanakku_akam': 'Kilkanakku akam',
      'epics_great': 'Great epics', 'epics_minor': 'Minor epics', 'devotional': 'Devotional (kept)',
      'thirumurai': 'Thirumurai', 'prabandham': 'Divya Prabandham', 'modern': 'Vallalar and Bharathiyar'}
bg = sorted(((group, row) for group, row in audit['by_group'].items() if group != 'grammar'),
            key=lambda kv: -kv[1]['sound_pct'])
def bar_groups():
    w, lab, top, rowh = 640, 150, 30, 30
    plotw = w - lab - 90
    h = top + rowh * len(bg) + 34
    high = max(60, 10 * math.ceil(max(v["sound_pct"] for _, v in bg) / 10))
    x = lambda v: lab + plotw * v / high
    s = [svg_open(w, h, 'Sound percent of graded links by group')]
    for t in range(0, high + 1, 10):
        s.append(f'<line x1="{x(t):.1f}" y1="{top-6}" x2="{x(t):.1f}" y2="{h-28}" class="grid"/>')
        s.append(f'<text x="{x(t):.1f}" y="{h-12}" class="tick" text-anchor="middle">{t}%</text>')
    overall = audit['summary']['sound_pct']
    for i, (k, v) in enumerate(bg):
        y = top + i * rowh
        cls = 'bar-low' if v['sound_pct'] < 20 else 'bar'
        s.append(f'<text x="{lab-8}" y="{y+15}" class="lbl" text-anchor="end">{GN[k]}</text>')
        s.append(f'<rect x="{lab}" y="{y+3}" width="{x(v["sound_pct"])-lab:.1f}" height="18" class="{cls}"/>')
        s.append(f'<text x="{x(v["sound_pct"])+6:.1f}" y="{y+16}" class="val">{v["sound_pct"]:.1f}%  <tspan class="muted">n={v["links"]:,}</tspan></text>')
    s.append(f'<line x1="{x(overall):.1f}" y1="{top-10}" x2="{x(overall):.1f}" y2="{h-28}" class="ref"/>')
    s.append(f'<text x="{x(overall)+4:.1f}" y="{top-14}" class="tick">all books {overall}%</text>')
    s.append('</svg>')
    return ''.join(s)

# 2. bridge heatmap
HG = [('ettuthogai_akam', 'Ett. akam'), ('kilkanakku_akam', 'Kil. akam'), ('ettuthogai_puram', 'Ett. puram'),
      ('pattupattu', 'Pattupattu'), ('ettuthogai_devotional', 'Paripadal'), ('ethics', 'Ethics'),
      ('devotional', 'Devotional'), ('epics_great', 'Great epics'), ('epics_minor', 'Minor epics')]
HG.extend((k, GN[k]) for k in active if k not in dict(HG))

def cell(a, b):
    p = bridges['pairs'].get(f'{a}|{b}') or bridges['pairs'].get(f'{b}|{a}')
    return p
def heat():
    c, lab, top = 74, 96, 92
    n = len(HG)
    w = lab + c * n + 50
    h = top + c * n + 70
    s = [svg_open(w, h, 'Bridge matrix: sound percent for each pair of groups')]
    for j, (_, name) in enumerate(HG):
        cx = lab + j * c + c / 2
        s.append(f'<text transform="translate({cx:.0f},{top-8}) rotate(-40)" class="lbl">{name}</text>')
    for i, (a, an) in enumerate(HG):
        y = top + i * c
        s.append(f'<text x="{lab-8}" y="{y+c/2+4:.0f}" class="lbl" text-anchor="end">{an}</text>')
        for j, (b, _) in enumerate(HG):
            x0 = lab + j * c
            p = cell(a, b)
            if not p or not p['graded']:
                s.append(f'<rect x="{x0+1}" y="{y+1}" width="{c-2}" height="{c-2}" class="h-none"/>')
                s.append(f'<text x="{x0+c/2}" y="{y+c/2+4}" class="hv muted" text-anchor="middle">·</text>')
                continue
            v = pct(p['sound'], p['graded'])
            b_ = 0 if v < 15 else 1 if v < 30 else 2 if v < 45 else 3 if v < 60 else 4
            s.append(f'<rect x="{x0+1}" y="{y+1}" width="{c-2}" height="{c-2}" class="h{b_}{" diag" if a==b else ""}"/>')
            small = p['graded'] < 20
            tc = 'hi' if b_ >= 3 else 'lo'
            s.append(f'<text x="{x0+c/2}" y="{y+c/2-2}" class="hv t{tc}{" it" if small else ""}" text-anchor="middle">{v:.0f}%</text>')
            s.append(f'<text x="{x0+c/2}" y="{y+c/2+14}" class="hn t{tc}" text-anchor="middle">{p["sound"]:,}/{p["graded"]:,}</text>')
    ly = top + c * n + 20
    for k, (lo, hi_) in enumerate([(0, 15), (15, 30), (30, 45), (45, 60), (60, 100)]):
        lx = lab + k * 110
        s.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" class="h{k}"/>')
        s.append(f'<text x="{lx+22}" y="{ly+13}" class="tick">{lo}{"+" if hi_==100 else "–"+str(hi_)}%</text>')
    s.append(f'<text x="{lab}" y="{ly+36}" class="tick">Italic: fewer than 20 graded links (noise). Diagonal outlined: within-group baseline.</text>')
    s.append('</svg>')
    return ''.join(s)

# 3. lessons dumbbell / step chart
r1, r2, w4 = S('round1'), S('round2'), S('wave4')
pil, w3, w5, w6 = S('pilots'), S('wave3'), S('wave5'), S('wave6')
ak1 = r1['part_a']['pooled']['within/cross group']['cross ettuthogai_akam->ethics']
ak2 = r2['part_a']['pooled']['within/cross group']['cross ettuthogai_akam->ethics']
def la(d): t = d['part_a']['pooled']['total']; return pct(t['list_adds_false'], t['list_adds_n'])
def tf(d): t = d['part_a']['pooled']['total']; return pct(t['teaches_false'], t['n'])
def gf(d): t = d['part_a']['pooled']['total']; return pct(t['gains_false'], t['gains_n'])
lessons = [
    ('Akam to Kural/ethics sound', 'higher is better', [('round 1', pct(ak1['sound'], ak1['n'])), ('round 2', pct(ak2['sound'], ak2['n']))], 'up'),
    ('Ethics list_adds failed', 'lower is better', [('pilot', la(pil['ethics'])), ('wave 3', la(w3['ethics'])), ('wave 5', la(w5['ethics']))], 'down'),
    ('Sangam teaches failed', 'lower is better', [('round 1', tf(r1)), ('round 2', tf(r2)), ('wave 4', tf(w4))], 'down'),
    ('Epic gains failed', 'lower is better', [('pilot', gf(pil['epic'])), ('wave 3', gf(w3['epic'])), ('wave 5', gf(w5['epic'])), ('wave 6*', gf(w6))], 'down'),
]
def lessons_chart():
    w, lab, top, rowh = 660, 190, 20, 60
    plotw = w - lab - 24
    h = top + rowh * len(lessons) + 30
    x = lambda v: lab + plotw * v / 100.0
    s = [svg_open(w, h, 'How four measures moved as lessons were folded into the briefs')]
    for t in range(0, 101, 20):
        s.append(f'<line x1="{x(t):.1f}" y1="{top-10}" x2="{x(t):.1f}" y2="{h-26}" class="grid"/>')
        s.append(f'<text x="{x(t):.1f}" y="{h-10}" class="tick" text-anchor="middle">{t}%</text>')
    for i, (name, note, pts, _) in enumerate(lessons):
        y = top + i * rowh + 18
        s.append(f'<text x="{lab-10}" y="{y-2}" class="lbl" text-anchor="end">{name}</text>')
        s.append(f'<text x="{lab-10}" y="{y+13}" class="tick" text-anchor="end">{note}</text>')
        xs = [x(v) for _, v in pts]
        s.append(f'<line x1="{min(xs):.1f}" y1="{y}" x2="{max(xs):.1f}" y2="{y}" class="link"/>')
        for k, (rl, v) in enumerate(pts):
            last = k == len(pts) - 1
            s.append(f'<circle cx="{x(v):.1f}" cy="{y}" r="{6 if last else 4.5}" class="{"dot-end" if last else "dot"}"/>')
        seq = '  →  '.join(f'{rl} {v:.0f}%' for rl, v in pts)
        s.append(f'<text x="{lab}" y="{y+22}" class="tick">{seq}</text>')
    s.append('</svg>')
    return ''.join(s)

# 4. stance kappa line chart
def kp(d, pair, key='kappa_stance'): return d['part_b_narrative']['pairs'][pair][key]
stance = [('pilot', kp(pil['epic'], 'proposer|g1'), kp(pil['epic'], 'proposer|g2'), kp(pil['epic'], 'g1|g2')),
          ('wave 3', kp(w3['epic'], 'proposer|g1'), kp(w3['epic'], 'proposer|g2'), kp(w3['epic'], 'g1|g2')),
          ('wave 5', kp(w5['epic'], 'proposer|g1'), kp(w5['epic'], 'proposer|g2'), kp(w5['epic'], 'g1|g2')),
          ('wave 6', kp(w6, 'proposer|g1'), kp(w6, 'proposer|g2'), kp(w6, 'g1|g2'))]
def stance_chart():
    w, h, l, r, t, b = 600, 260, 46, 160, 20, 40
    pw, ph = w - l - r, h - t - b
    X = lambda i: l + pw * i / 3
    Y = lambda v: t + ph * (1 - v)
    s = [svg_open(w, h, 'Stance kappa across epic grading runs')]
    for v in [0, .2, .4, .6, .8, 1.0]:
        s.append(f'<line x1="{l}" y1="{Y(v):.1f}" x2="{l+pw}" y2="{Y(v):.1f}" class="grid"/>')
        s.append(f'<text x="{l-6}" y="{Y(v)+4:.1f}" class="tick" text-anchor="end">{v:.1f}</text>')
    for i, row in enumerate(stance):
        s.append(f'<text x="{X(i):.1f}" y="{h-14}" class="tick" text-anchor="middle">{row[0]}</text>')
    series = [(1, 'marker vs grader 1', 'ln1'), (3, 'grader 1 vs grader 2', 'ln2')]
    for col, name, cls in series:
        pts = ' '.join(f'{X(i):.1f},{Y(row[col]):.1f}' for i, row in enumerate(stance))
        s.append(f'<polyline points="{pts}" class="{cls}" fill="none"/>')
        for i, row in enumerate(stance):
            s.append(f'<circle cx="{X(i):.1f}" cy="{Y(row[col]):.1f}" r="4" class="{cls}-dot"/>')
            dy = -9 if col == 3 else 16
            s.append(f'<text x="{X(i):.1f}" y="{Y(row[col])+dy:.1f}" class="tick" text-anchor="middle">{row[col]:.2f}</text>')
        s.append(f'<text x="{l+pw+8}" y="{Y(stance[-1][col])+4:.1f}" class="lbl">{name}</text>')
    s.append('</svg>')
    return ''.join(s)

# 5. Tholkappiyam kappa
thol = [('akam / puram', .97), ('uri (situation)', .93), ('life and body', .87), ('comparison present', .84),
        ('frame fit', .83), ('thinai', .72), ('iraicchi', .49), ('ullurai', .48), ('kurippu', .45), ('karu', .37)]
def kbar(rows, label, lines=(0.6, 0.8)):
    w, lab, top, rowh = 600, 150, 16, 26
    plotw = w - lab - 60
    h = top + rowh * len(rows) + 30
    x = lambda v: lab + plotw * v
    s = [svg_open(w, h, label)]
    for t in [0, .2, .4, .6, .8, 1.0]:
        s.append(f'<line x1="{x(t):.1f}" y1="{top-4}" x2="{x(t):.1f}" y2="{h-24}" class="{"ref" if t in lines else "grid"}"/>')
        s.append(f'<text x="{x(t):.1f}" y="{h-8}" class="tick" text-anchor="middle">{t:.1f}</text>')
    for i, (n, v) in enumerate(rows):
        y = top + i * rowh
        cls = 'bar' if v >= .6 else 'bar-low'
        s.append(f'<text x="{lab-8}" y="{y+14}" class="lbl" text-anchor="end">{n}</text>')
        s.append(f'<rect x="{lab}" y="{y+3}" width="{x(v)-lab:.1f}" height="16" class="{cls}"/>')
        s.append(f'<text x="{x(v)+6:.1f}" y="{y+15}" class="val">{v:.2f}</text>')
    s.append('</svg>')
    return ''.join(s)

# 6. science grade distribution
def sci_chart():
    cd, kd = thr['control_grade_distribution'], thr['candidate_grade_distribution']
    keys = ['0.0', '0.5', '1.0', '1.5', '2.0', '3.0']
    w, h, l, t, b = 600, 250, 46, 34, 46
    pw, ph = w - l - 20, h - t - b
    gw = pw / len(keys)
    Y = lambda v: t + ph * (1 - v / 100)
    s = [svg_open(w, h, 'Mean grade distribution, candidates against controls')]
    for v in range(0, 101, 25):
        s.append(f'<line x1="{l}" y1="{Y(v):.1f}" x2="{l+pw}" y2="{Y(v):.1f}" class="grid"/>')
        s.append(f'<text x="{l-6}" y="{Y(v)+4:.1f}" class="tick" text-anchor="end">{v}%</text>')
    for i, k in enumerate(keys):
        x0 = l + i * gw
        for j, (dist, tot, cls) in enumerate([(kd, thr['candidates_graded'], 'bar'), (cd, thr['controls_graded'], 'bar-ctl')]):
            n = dist.get(k, 0); v = pct(n, tot)
            bx = x0 + 10 + j * (gw - 20) / 2
            bw = (gw - 24) / 2
            s.append(f'<rect x="{bx:.1f}" y="{Y(v):.1f}" width="{bw:.1f}" height="{Y(0)-Y(v):.1f}" class="{cls}"/>')
            s.append(f'<text x="{bx+bw/2:.1f}" y="{Y(v)-4:.1f}" class="tick" text-anchor="middle">{n}</text>')
        s.append(f'<text x="{x0+gw/2:.1f}" y="{h-26}" class="tick" text-anchor="middle">{k}</text>')
    s.append(f'<text x="{l+pw/2:.0f}" y="{h-8}" class="tick" text-anchor="middle">mean grade over two graders (0 none … 3 specific, testable)</text>')
    s.append(f'<rect x="{l+pw-210}" y="6" width="12" height="12" class="bar"/><text x="{l+pw-193}" y="16" class="tick">candidates (300)</text>')
    s.append(f'<rect x="{l+pw-90}" y="6" width="12" height="12" class="bar-ctl"/><text x="{l+pw-73}" y="16" class="tick">controls (100)</text>')
    s.append('</svg>')
    return ''.join(s)

# 7. siddhar layers
layers = [('breath', 9, 61), ('literal', 17, 44), ('social', 5, 40), ('alchemy', 4, 25), ('consciousness', 6, 17)]
def layer_chart():
    w, lab, top, rowh = 600, 120, 16, 28
    plotw = w - lab - 120
    h = top + rowh * (len(layers) + 1) + 30
    x = lambda v: lab + plotw * v / 100
    s = [svg_open(w, h, 'Siddhar layer links: share graded sound')]
    for t in range(0, 101, 20):
        s.append(f'<line x1="{x(t):.1f}" y1="{top-4}" x2="{x(t):.1f}" y2="{h-24}" class="grid"/>')
        s.append(f'<text x="{x(t):.1f}" y="{h-8}" class="tick" text-anchor="middle">{t}%</text>')
    for i, (n, k, v) in enumerate(layers):
        y = top + i * rowh
        s.append(f'<text x="{lab-8}" y="{y+15}" class="lbl" text-anchor="end">{n}</text>')
        s.append(f'<rect x="{lab}" y="{y+3}" width="{x(v)-lab:.1f}" height="18" class="{"bar" if v>=40 else "bar-low"}"/>')
        s.append(f'<text x="{x(v)+6:.1f}" y="{y+16}" class="val">{v}%  <tspan class="muted">{k} links</tspan></text>')
    y = top + len(layers) * rowh
    s.append(f'<line x1="{x(53):.1f}" y1="{top-4}" x2="{x(53):.1f}" y2="{y+4}" class="ref"/>')
    s.append(f'<text x="{x(53)+4:.1f}" y="{y+18}" class="tick">flat marking, Siddhar to Siddhar: 53%</text>')
    s.append('</svg>')
    return ''.join(s)

# ---------- pipeline diagram ----------
def pipeline():
    W, H = 900, 400
    s = [f'<svg viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="Pipeline from ingest to explorer" class="diagram">']
    s.append('<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="arrowhead"/></marker></defs>')
    def box(x, y, w, h, title, sub, cls='node'):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="{cls}"/>')
        s.append(f'<text x="{x+w/2}" y="{y+22}" class="nt" text-anchor="middle">{title}</text>')
        for k, line in enumerate(sub):
            s.append(f'<text x="{x+w/2}" y="{y+40+k*15}" class="ns" text-anchor="middle">{line}</text>')
    def arrow(x1, y1, x2, y2, cls='edge'):
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}" marker-end="url(#arr)"/>')
    # row 1
    r1y, bh, bw = 30, 78, 150
    xs = [20, 196, 372, 548, 724]
    box(xs[0], r1y, bw, bh, 'Ingest', ['Project Madurai e-texts', 'stable verse ids'])
    box(xs[1], r1y, bw, bh, 'Repair', ['sangamtamil.com diff', 'tamilvu arbitrates'])
    box(xs[2], r1y, bw, bh, 'Chapter marking', ['one brief per field set', 'Opus or Sonnet agent'], 'node accent')
    box(xs[3], r1y, bw, bh, 'Automatic check', ['book_marks.py check', 'schema, ids, copyright'])
    box(xs[4], r1y, bw + 6, bh, 'Blind packets', ['shuffled links', '+ hidden calibration'])
    for i in range(4):
        arrow(xs[i] + bw, r1y + bh / 2, xs[i + 1] - 4, r1y + bh / 2)
    # row 2 (right to left)
    r2y = 190
    box(724, r2y, 156, bh, 'Grading', ['g1 all packets', 'g2 second grader'])
    box(548, r2y, bw, bh, 'Scoring', ['kappa, calibration', 'strictest grade kept'])
    box(372, r2y, bw, bh, 'Lessons', ['weak link kinds named', 'rule added to brief'], 'node accent')
    arrow(802, r1y + bh, 802, r2y - 4)
    arrow(724, r2y + bh / 2, 548 + bw + 4, r2y + bh / 2)
    arrow(548, r2y + bh / 2, 372 + bw + 4, r2y + bh / 2)
    # feedback loop up to marking
    s.append(f'<path d="M447,{r2y} L447,{r1y+bh+4}" class="edge loop" marker-end="url(#arr)"/>')
    s.append(f'<text x="455" y="{(r2y + r1y + bh)/2 + 4}" class="ns" text-anchor="start">next wave</text>')
    # row 3
    r3y = 300
    box(548, r3y, bw, bh, 'Group graphs', ['9 groups, nodes + edges', 'bridges matrix'])
    box(372, r3y, bw, bh, 'Explorer', ['viz/index.html', 'sound links by default'])
    s.append(f'<path d="M623,{r2y+bh} L623,{r3y-4}" class="edge" marker-end="url(#arr)"/>')
    arrow(548, r3y + bh / 2, 372 + bw + 4, r3y + bh / 2)
    s.append(f'<text x="20" y="{r2y+20}" class="ns" text-anchor="start">Side tracks:</text>')
    s.append(f'<text x="20" y="{r2y+38}" class="ns" text-anchor="start">Tholkappiyam pilot (field reliability)</text>')
    s.append(f'<text x="20" y="{r2y+56}" class="ns" text-anchor="start">Siddhar layers and cipher lexicon</text>')
    s.append(f'<text x="20" y="{r2y+74}" class="ns" text-anchor="start">Science pairs with negative controls</text>')
    s.append(f'<text x="20" y="{r2y+92}" class="ns" text-anchor="start">Consciousness census (exploratory)</text>')
    s.append('</svg>')
    return ''.join(s)

# ---------- page values ----------
sm = audit['summary']
ag, cal = sm['agreement'], sm['calibration']
wm = sm['by_marker_model_wave6']

def src(*paths):
    return '<p class="src">Source: ' + ', '.join(f'<code>{e(p)}</code>' for p in paths) + '</p>'

def metric(value, digits):
    return '—' if value is None else f'{value:.{digits}f}'

def corpus_row(group, row):
    books = [atlas['books'][b] for b in row['books']]
    titles = ', '.join(e(b['name']) for b in books)
    count = sum(b['verses'] for b in books)
    links = audit['by_group'].get(group, {}).get('links', 0)
    return f'<tr><td>{e(row["name"])}</td><td>{titles}</td><td class="n">{count:,}</td><td class="n">{links:,}</td></tr>'

def frame_tables(stats):
    pairs = [('proposer|g1', 'Marker / G1'), ('proposer|g2', 'Marker / G2'), ('g1|g2', 'G1 / G2')]
    headings = ''.join(f'<th class="n">{label}<br>(n={stats["pairs"][key]["n"]:,})</th>'
                       for key, label in pairs)
    tables = []
    for group, heading in [('categorical', 'Categorical fields · exact agreement and Cohen’s κ'),
                           ('sets', 'Set-valued fields · mean Jaccard similarity and overlap')]:
        rows = []
        fields = dict.fromkeys(field for key, _ in pairs for field in stats['pairs'][key][group])
        for field in fields:
            cells = []
            for key, _ in pairs:
                scores = stats['pairs'][key][group].get(field)
                value = '—'
                if scores and group == 'categorical':
                    value = f'{scores["agreement"]:.1%} · {metric(scores["kappa"], 3)}'
                elif scores:
                    value = f'{scores["mean_jaccard"]:.3f} · {scores["overlap"]:.1%}'
                cells.append(f'<td class="n">{value}</td>')
            rows.append(f'<tr><th scope="row"><code>{e(field)}</code></th>{"".join(cells)}</tr>')
        tables.append(f'<h4>{heading}</h4><div class="tw"><table><thead><tr><th>Field</th>{headings}</tr>'
                      f'</thead><tbody>{"".join(rows)}</tbody></table></div>')
    rows = []
    for role, label in [('proposer', 'Marker'), ('g1', 'G1'), ('g2', 'G2')]:
        counts = stats['comparison_markers'][role]
        cells = ''.join(f'<td class="n">{counts[key]:,}</td>' for key in ('match', 'mismatch', 'none', 'unlisted'))
        rows.append(f'<tr><th scope="row">{label}</th>{cells}</tr>')
    tables.append('<h4>Comparison markers and their stated bases</h4><div class="tw"><table><thead>'
                  '<tr><th>Reader</th><th>Match</th><th>Mismatch</th><th>Absent</th><th>Unlisted</th></tr>'
                  f'</thead><tbody>{"".join(rows)}</tbody></table></div>')
    return ''.join(tables)

def frame_results():
    if not grammar:
        return ''
    stats = sm['retags']['frame_agreement']
    runs = [row for row in sm['runs'] if 'frame_agreement' in row]
    releases = [p for path in Path(R, 'kg/themes/sangam_grading').glob('wave*/publication.json')
                if (p := J(path))['status'] == 'accepted' and 'frame_release' in p]
    coverage = grammar['frame_fields']
    sections = ['<h3 id="frame-agreement">Tholkappiyam grammar · agreement on frame tags</h3>',
                f'<p>Three readers tagged each of the {grammar["verses"]:,} published grammar units independently. '
                f'Across those units they agreed on {coverage["published"]:,} field values and differed on '
                f'{coverage["withheld"]:,}. The Atlas publishes each unanimous value, including an agreed empty value. '
                'Word sets must match in full. A stated reading requires identical wording. The original Tamil remains '
                'visible for every unit. A rule can describe a poetic situation, and the fields record what the rule itself does.</p>',
                '<p>The table gives all-three exact agreement and, for each pair, exact agreement and Cohen’s κ. '
                'A dash means κ is undefined because its denominator is zero. Each whole set counts as one category. '
                'A grammar round with zero literary proposals retains its calibration controls and has an undefined joint literary sound rate.</p>']
    for release in sorted(releases, key=lambda p: (p['wave'], p['run'])):
        result = release['frame_release']['agreement']
        rows = []
        for field, scores in result['fields'].items():
            cells = ''.join(f'<td class="n">{pair["exact_rate"]:.1%} · {metric(pair["kappa"], 3)}</td>'
                            for role in ('marker_g1', 'marker_g2', 'g1_g2') for pair in [scores['pairs'][role]])
            rows.append(f'<tr><th scope="row"><code>{e(field)}</code></th><td class="n">{scores["all_three_exact"]:,}'
                        f'/{scores["n"]:,} ({scores["exact_rate"]:.1%})</td>{cells}</tr>')
        sections.append(f'<details data-frame-run="{e(release["run"])}"{" open" if len(releases) == 1 else ""}>'
                        f'<summary>{e(release["run"])} · {result["units"]:,} units · {result["published"]:,} fields published · '
                        f'{result["withheld"]:,} withheld</summary><div class="tw"><table><thead><tr><th>Field</th>'
                        '<th>All three</th><th>Marker / G1</th><th>Marker / G2</th><th>G1 / G2</th></tr>'
                        f'</thead><tbody>{"".join(rows)}</tbody></table></div></details>')
    sections.append('<details><summary>Earlier pilot measures applied to these same ballots</summary>'
                    f'<p>These comparisons cover {stats["n"]:,} unit presentations, counting a repeated unit once per round. '
                    'The pilot measures overlap and presence on selected traits. Its convention assigns κ of 1 to perfect '
                    'agreement on a single category and counts two empty sets as agreement.</p>' + frame_tables(stats))
    if len(runs) > 1:
        for row in runs:
            sections.append(f'<details><summary>{e(row["run"])} · {row["frame_agreement"]["n"]:,} unit presentations'
                            f'</summary>{frame_tables(row["frame_agreement"])}</details>')
    sections.append('</details>' + src('kg/themes/sangam_grading/wave*/publication.json (frame_release.agreement)',
                        'kg/groups/all_link_audit.json (summary.retags.frame_agreement and summary.runs)',
                        'viz/data_core.js (published grammar inventory)'))
    return ''.join(sections)

def wave_agreement_rows():
    root = Path(R, 'kg/themes/sangam_grading')
    names = {'gpt-6.2-astra': 'Astra 6.2', 'claude-opus-5-5': 'Opus 5.5',
             'gemini-4-neon-high': 'Gemini 4 Neon'}
    publications = {p.parent.name: J(p) for p in root.glob('wave*/publication.json')}
    released = {p['wave'] for p in publications.values() if p['status'] == 'accepted'}
    rows = []
    for run in root.glob('wave*'):
        num, _, suffix = run.name[4:].partition('-')
        if not num.isdigit() or not (run.name == 'wave30' or int(num) >= 31):
            continue
        path = run / 'section4-gate.json'
        if not path.is_file():
            path = run / 'gate.json'
        if not path.is_file():
            continue
        gate = J(path)
        if gate.get('status') not in ('pass', 'fail'):
            continue
        failed_path = run / 'contested.json'
        failed = int(num) >= 32 and gate['status'] == 'fail' and failed_path.is_file()
        if run.name != 'wave30' and int(num) not in released and not failed:
            continue
        publication = publications.get(run.name, {})
        manifests = [run / 'models.json'] if (run / 'models.json').is_file() else sorted(run.glob('*/models.json'))
        books = sorted({book for m in manifests for book in J(m)['marker']})
        if books == ['tholkappiyam'] and not grammar:
            continue
        pair = J(manifests[0])['graders']
        graders = ' / '.join(names.get(pair[role], pair[role]) for role in ('g1', 'g2'))
        label = num + ((' · ' + suffix.replace('-', ' ')) if suffix else '')
        if failed:
            label += ' · gate failed'
        controls = [gate['calibration'][role] for role in ('g1', 'g2')]
        counts = lambda key: ' · '.join(f'{c[key]}/{c["n"]}' for c in controls)
        grades = gate['pooled']
        joint = (f'{grades["stricter"]["sound"]}/{grades["n"]} ({grades["joint_sound_pct"]:.1f}%)'
                 if grades['n'] else 'Undefined (0 proposals)')
        roll = gate.get('rolling', {})
        cumulative = f'{metric(roll.get("kappa_sound"), 4)} ({roll["n"]})' if roll else '—'
        published = len(publication['published']) if publication else grades['n'] if run.name == 'wave30' else '—'
        queued = len(publication['contested']) if publication else '—'
        if failed:
            published, queued = 0, len(J(failed_path))
        values = [label, ', '.join(atlas['books'].get(b, {}).get('name', b) for b in books), graders,
                  joint,
                  metric(grades['kappa_sound'], 3), cumulative, counts('sound_agree'), counts('exact'),
                  published, queued]
        cells = ''.join('<td' + (' class="n"' if i >= 3 else '') + '>' + e(str(v)) + '</td>'
                        for i, v in enumerate(values))
        rows.append((int(num), roll.get('n', 0), run.name,
                     f'<tr data-run="{e(run.name)}">{cells}</tr>'))
    return ''.join(row for *_, row in sorted(rows))

def wave32_control_history():
    path = Path(R, 'kg/themes/sangam_grading/wave32/gate.json')
    if not path.is_file():
        return ''
    gate = J(path)
    check = gate.get('supplementary_calibration', {})
    if 'calibration' not in check:
        return ''
    def matches(pair):
        return ' and '.join(f"{name} {pair[role]['sound_agree']}/{pair[role]['n']}"
                            for role, name in (('g1', 'Opus'), ('g2', 'Gemini')))
    controls = gate['controls']
    return (f'<p id="wave32-calibration">On Wave 32’s original controls the readers scored '
            f'{matches(controls["original_calibration"])}. Both readers reversed two earlier sound '
            f'decisions. One teaching sentence supplied a hermitage and another supplied the timing of a pupil’s '
            f'first lessons. Retiring those controls left {matches(controls["active_calibration"])}. '
            f'The Wave 32 row reports a separate blind packet drawn from links both readers had graded alike '
            f'in two Wave 31 rounds. Each needed {check["minimum_sound_matches"]} of 12. The '
            f'{gate["pooled"]["n"]} original proposal pairs supply the wave’s sound rate and κ.</p>')

corpus_rows = ''.join(corpus_row(group, row) for group, row in active.items())
group_rows = ''.join(
    f'<tr><td>{GN[k]}</td><td class="n">{v["links"]:,}</td><td class="n">{v["sound_pct"]:.1f}</td>'
    f'<td class="n">{metric(v["agreement"]["kappa_sound"], 2)}</td><td class="n">{metric(v["calibration"]["exact_pct"], 1)}</td></tr>'
    for k, v in bg)

strong = [json.loads(l) for l in open(os.path.join(R, 'kg/science/strong_links.jsonl'))]
from collections import Counter
fc = Counter(x['finding'].split(':', 1)[1] for x in strong)
strong_rows = ''.join(f'<tr><td><code>{e(f)}</code></td><td class="n">{n}</td></tr>' for f, n in fc.most_common())

repairs = {}
for f in ['ettuthogai', 'purananuru', 'pattupattu']:
    c = Counter()
    for l in open(os.path.join(R, f'kg/core/{f}_repairs.jsonl')):
        d = json.loads(l); c[(d.get('book') or f, d['action'])] += 1
    for (b, a), n in c.items():
        repairs.setdefault(b, {})[a] = n
rep_rows = ''.join(f'<tr><td>{b.capitalize()}</td><td class="n">{v.get("changed",0)}</td><td class="n">{v.get("kept",0)}</td></tr>'
                   for b, v in repairs.items())
rep_total = sum(v.get('changed', 0) for v in repairs.values())
flags = sum(1 for _ in open(os.path.join(R, 'kg/core/sangam_text_flags.jsonl')))

published_marking = sum(row.get('links', 0) for group, row in J('kg/groups/index.json').items() if group != 'grammar')

vals = dict(
    books=len(literary_books), groups=len(active), verses=sum(b['verses'] for b in literary_books),
    literary='literary ' if grammar else '',
    frame_header=(f' The Tholkappiyam adds {grammar["verses"]:,} of {grammar["total"]:,} grammar units. '
                  f'The three readers agreed on {grammar["frame_fields"]["published"]:,} field values and withheld '
                  f'{grammar["frame_fields"]["withheld"]:,}.' if grammar else ''),
    grammar_edition=(f'{grammar["total"] - 1:,} numbered rules and one preface' if grammar else '1,603 nurpas'),
    grammar_marked=(f'<a href="#frame-agreement">{grammar["verses"]:,} of {grammar["total"]:,} grammar units</a><br>'
                    f'{grammar["frame_fields"]["published"]:,} fields published · {grammar["frame_fields"]["withheld"]:,} withheld'
                    if grammar else 'frame'),
    concepts=len(atlas['concepts']), all_links=bridges['bridges']['links'] + bridges['within_all']['links'],
    published_marking=published_marking, kept=bridges['bridges']['links'] + bridges['within_all']['links'] - published_marking,
    links=sm['links'], sound=sm['by_grade']['sound'], weak=sm['by_grade']['weak'], forced=sm['by_grade']['forced'],
    wrong=sm['by_grade']['wrong'], spct=sm['sound_pct'], kap=ag['kappa_sound'], exact=ag['exact_pct'],
    twice=ag['links_graded_more_than_once'], pairs=ag['grade_pairs'], cal=cal['links'], calx=cal['exact_pct'],
    stricter=cal['stricter'], lenient=cal['more_lenient'], teaches=sm['teaches_failed'],
    br_s=bridges['bridges']['sound'], br_p=bridges['bridges']['sound_pct'], within=bridges['within_all']['sound_pct'],
    op=wm['opus']['g1_sound_pct'], so=wm['sonnet']['g1_sound_pct'], ops=wm['opus']['strictest_sound_pct'], sos=wm['sonnet']['strictest_sound_pct'],
    ak1=pct(ak1['sound'], ak1['n']), ak2=pct(ak2['sound'], ak2['n']),
    st0=kp(pil['epic'], 'proposer|g2'), st1=kp(w5['epic'], 'proposer|g1'),
    rep_total=rep_total, flags=flags,
)

tpl = open(os.path.join(os.path.dirname(__file__), '..', 'docs', 'report', 'template.html')).read()
out = tpl.replace('{{CORPUS_ROWS}}', corpus_rows)
out = out.replace('{{WAVE_AGREEMENT_ROWS}}', wave_agreement_rows())

# ---------- agents, models and tokens (section 3) ----------
def agents_section():
    """Sessions by runtime, model and role, counted from ballot files, session receipts and the audit."""
    import glob, re, collections
    G = os.path.join(R, 'kg/themes/sangam_grading')
    def wnum(run):
        m = re.match(r'(?:wave(\d+))', run); return int(m.group(1)) if m else 0  # rounds and pilots before Wave 1 count as 0
    votes = collections.defaultdict(collections.Counter)
    for l in audit['links']:
        for g in l.get('grades', []):
            votes[(g['run'], g['grader'])][g['model']] += 1
    rows = collections.OrderedDict()
    def add(key, n=1, tokens=0, receipts=0, chapters=0):
        r = rows.setdefault(key, collections.Counter()); r['n'] += n; r['tok'] += tokens; r['rc'] += receipts; r['ch'] += chapters
    # graders up to Wave 29: one ballot file per blind session
    for f in glob.glob(os.path.join(G, '**', '*.g[12].json'), recursive=True):
        run = os.path.relpath(os.path.dirname(f), G).replace('/graded', '')
        if wnum(run) >= 30:
            continue
        g = re.search(r'\.(g\d)\.json$', f).group(1)
        if run.endswith('sol-comparison'):
            model = 'gpt-6.2-sol'
        elif 'opus-' in run:
            model = 'claude-opus-5-5'
        elif 'neon-' in run:
            model = 'gemini-4-neon-high'
        else:
            c = votes.get((run, g)) or votes.get((run.split('/')[0], g))
            model = c.most_common(1)[0][0] if c else 'gpt-6.2-astra'  # the unpublished first pilot used Astra graders
        add(('grade', model, 'early' if model in ('opus', 'sonnet') else 'astra'))
    # graders and markers from Wave 30: signed session receipts, each session once
    seen = set()
    for f in sorted(glob.glob(os.path.join(G, '*', 'models.json'))):
        d = json.load(open(f))
        for k in ('marker_sessions', 'new_marker_sessions', 'grader_sessions', 'retained_g1_sessions', 'unscored_grader_attempts'):
            v = d.get(k); v = list(v.values()) if isinstance(v, dict) else (v or [])
            for x in v:
                if not isinstance(x, dict):
                    continue
                role = 'mark' if 'marker' in k else 'grade'
                sid = x.get('session_id') or x.get('agent') or json.dumps([x.get('book'), x.get('chapters'), x.get('packet'), x.get('role')])  # a regrade re-lists the markers it reused
                if (role, sid) in seen:
                    continue
                seen.add((role, sid))
                model = x.get('reported_model') or x.get('model') or x.get('requested_model') or 'gpt-6.2-astra'
                u = x.get('usage') or {}
                t = (u['total_tokens'] if 'total_tokens' in u else
                     u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('output_tokens', 0)) if u else 0
                add((role, model, 'late'), tokens=t, receipts=1 if u else 0, chapters=len(x.get('chapters') or []))
    # chapters each marker model wrote, from every wave's chapter-to-model map
    chap = collections.Counter(); late_ch = collections.Counter(); seen_ch = set()
    for f in sorted(glob.glob(os.path.join(G, '*', 'models.json'))):
        run = os.path.basename(os.path.dirname(f))
        for book, chs in (json.load(open(f)).get('marker') or {}).items():
            for c, m in (chs.items() if isinstance(chs, dict) else []):
                if (book, c) in seen_ch:
                    continue
                seen_ch.add((book, c)); chap[m] += 1
                if wnum(run) >= 31: late_ch[m] += 1
    NAME = {'opus': 'Claude Opus (earlier release)', 'sonnet': 'Claude Sonnet (earlier release)',
            'gpt-6.2-astra': 'GPT-6.2 Astra', 'gpt-6.2-sol': 'GPT-6.2 Sol',
            'claude-opus-5-5': 'Claude Opus 5.5', 'gemini-4-neon-high': 'Gemini 4 Neon High'}
    RUNTIME = {'opus': 'Claude Code subagents', 'sonnet': 'Claude Code subagents', 'gpt-6.2-astra': 'Astra (Codex CLI)',
               'gpt-6.2-sol': 'Astra (Codex CLI)', 'claude-opus-5-5': 'Claude Code (<code>claude -p</code>)',
               'gemini-4-neon-high': 'Antigravity (<code>agy</code>)'}
    def g(role, model, era):
        return rows.get((role, model, era), collections.Counter())
    early_m = sum(chap[m] for m in ('opus', 'sonnet'))
    astra_mid_ch = chap['gpt-6.2-astra'] - late_ch['gpt-6.2-astra']
    lm = g('mark', 'gpt-6.2-astra', 'late')
    out = []
    def row(runtime, model, role, waves, sessions, tokens):
        out.append(f'<tr><td>{runtime}</td><td>{model}</td><td>{role}</td><td>{waves}</td><td class="n">{sessions}</td><td class="n">{tokens}</td></tr>')
    f_ = lambda n: f'{n:,}'
    tok = lambda r: (f'{r["tok"]/1e6:,.2f} M' if r['tok'] < 1e6 else f'{r["tok"]/1e6:,.1f} M')
    tok = lambda r, _t=tok: (_t(r) + ('' if r['rc'] == r['n'] else f' <span class="exp">({r["rc"]} of {r["n"]} sessions)</span>')) if r['rc'] else 'not recorded'
    row(RUNTIME['opus'], 'Claude Opus and Sonnet (earlier releases)', 'marking', 'Rounds 1–2, pilots, Waves 3–7',
        f'{f_(early_m)} chapters', 'not recorded')
    for m in ('opus', 'sonnet'):
        row(RUNTIME[m], NAME[m], 'blind grading', 'Rounds 1–2, pilots, Waves 3–7', f_(g('grade', m, 'early')['n']), 'not recorded')
    row(RUNTIME['gpt-6.2-astra'], NAME['gpt-6.2-astra'], 'marking', 'Waves 8–30', f'{f_(astra_mid_ch)} chapters', 'not recorded')
    row(RUNTIME['gpt-6.2-astra'], NAME['gpt-6.2-astra'], 'marking', 'Waves 31–38', f'{f_(lm["n"])} sessions, {f_(late_ch["gpt-6.2-astra"])} chapters', tok(lm))
    a_mid = g('grade', 'gpt-6.2-astra', 'astra'); a_late = g('grade', 'gpt-6.2-astra', 'late')
    a_all = a_mid + a_late
    row(RUNTIME['gpt-6.2-astra'], NAME['gpt-6.2-astra'], 'blind grading', 'Waves 8–30', f_(a_all['n']), tok(a_all))
    row(RUNTIME['gpt-6.2-sol'], NAME['gpt-6.2-sol'], 'comparison grading', 'Wave 29', f_(g('grade', 'gpt-6.2-sol', 'astra')['n']), 'not recorded')
    for m in ('claude-opus-5-5', 'gemini-4-neon-high'):
        e29, late = g('grade', m, 'astra'), g('grade', m, 'late')
        row(RUNTIME[m], NAME[m], 'blind grading', 'Wave 29 comparison, Waves 30–38', f_(e29['n'] + late['n']), tok(late))
    graders = sum(r['n'] for k, r in rows.items() if k[0] == 'grade')
    total_tok = sum(r['tok'] for r in rows.values())
    models = len({k[1] for k in rows} | {m for m in chap})
    return (
        '<h3 id="agents">Agents, models and tokens</h3>'
        f'<p>Every proposal and grade came from a separate, short-lived AI session. Across the project <b>{graders:,}</b> blind grading sessions ran, '
        f'each on one sealed packet, and markers wrote <b>{len(seen_ch):,}</b> graded chapters. {models} models took part, through three runtimes: '
        'Claude Code subagents for the first waves, Astra (GPT-6.2 through the Codex CLI) as orchestrator and marker from Wave 8, '
        'and from Wave 30 Claude Opus 5.5 and Gemini 4 Neon High as the two independent graders. '
        f'Sessions with token receipts, from Wave 30 on, used <b>{total_tok/1e6:,.1f} million</b> tokens in all; earlier runs kept no per-session receipts.</p>'
        '<div class="tw"><table><thead><tr><th>Runtime</th><th>Model</th><th>Role</th><th>Waves</th><th class="n">Sessions</th><th class="n">Tokens recorded</th></tr></thead>'
        f'<tbody>{"".join(out)}</tbody></table></div>'
        '<p>Grading sessions up to Wave 29 are counted from their ballot files, one per session; from Wave 30 from the signed session receipts, each session once. '
        'Marker sessions before Wave 31 were not logged one by one, so those rows give the chapters marked. Each runtime counts tokens its own way: '
        'Codex and Claude totals include cached input, and Gemini’s total includes its thinking. '
        'The five earlier graphs (Kural, Naladiyar, Tirumanthiram, Thiruppugazh, Siddhar songs) were built by Claude agents before these records began and are not counted here.</p>'
        + src('kg/themes/sangam_grading/*/models.json (marker, marker_sessions, grader_sessions)', 'kg/themes/sangam_grading/**/*.g1.json, *.g2.json', 'kg/groups/all_link_audit.json (grades)')
    )

out = out.replace('{{FRAME_AGREEMENT}}', frame_results())
out = out.replace('{{AGENTS}}', agents_section())
out = out.replace('{{WAVE32_CONTROL_HISTORY}}', wave32_control_history())
for k, v in vals.items():
    if isinstance(v, float):
        v = f'{v:.2f}' if v < 1 else f'{v:.1f}'
    elif isinstance(v, int):
        v = f'{v:,}'
    out = out.replace('{{' + k + '}}', str(v))
for k, fn in [('BAR_GROUPS', bar_groups), ('HEAT', heat), ('LESSONS', lessons_chart), ('STANCE', stance_chart),
              ('THOL', lambda: kbar(thol, 'Tholkappiyam pilot: kappa between two blind taggers')),
              ('SCI', sci_chart), ('LAYERS', layer_chart), ('PIPE', pipeline)]:
    out = out.replace('{{' + k + '}}', fn())
SRCS = {
 'SRC_SUMMARY': ['kg/groups/all_link_audit.json', 'kg/groups/bridges_summary.json', 'docs/corpus-summary.md', 'kg/themes/sangam_grading/round1/scores.json', 'kg/themes/sangam_grading/round2/scores.json', 'kg/themes/sangam_grading/pilots/scores.json', 'kg/themes/sangam_grading/wave5/scores.json'],
 'SRC_CORPUS': ['docs/corpus-summary.md', 'docs/corpus-groups.md'],
 'SRC_REPAIRS': ['kg/core/ettuthogai_repairs.jsonl', 'kg/core/purananuru_repairs.jsonl', 'kg/core/pattupattu_repairs.jsonl', 'kg/core/sangam_text_flags.jsonl', 'docs/ingest/ettuthogai.md', 'docs/ingest/purananuru.md'],
 'SRC_COPY': ['docs/sangam-marking-brief.md (Copyright)', 'docs/sangamtamil-review.md (Licences and terms)', '.gitignore'],
 'SRC_THOL': ['kg/themes/tholkappiyam_pilot/findings.md (Agreement with a second, blind tagger)'],
 'SRC_SCHEMA': ['docs/sangam-marking-brief.md', 'docs/ethics-marking-brief.md', 'docs/epic-marking-brief.md', 'kg/themes/sangam_grading/*/scores.json (part_b)'],
 'SRC_EVAL': ['docs/sangam-grader-brief.md', 'kg/groups/all_link_audit.json (summary)'],
 'SRC_GROUPS': ['kg/groups/all_link_audit.json (by_group, by_book)', 'docs/corpus-summary.md'],
 'SRC_BRIDGES': ['kg/groups/bridges_summary.json (pairs)', 'docs/corpus-summary.md'],
 'SRC_LESSONS': ['kg/themes/sangam_grading/{round1,round2,wave4,pilots,wave3,wave5,wave6}/scores.json (part_a pooled)', 'docs/sangam-marking-brief.md, docs/ethics-marking-brief.md, docs/epic-marking-brief.md (Lessons)'],
 'SRC_STANCE': ['kg/themes/sangam_grading/{pilots,wave3,wave5,wave6}/scores.json (part_b_narrative pairs)', 'docs/epic-marking-brief.md (Lessons)'],
 'SRC_MODELS': ['kg/groups/all_link_audit.json (by_marker_model_wave6)', 'docs/corpus-summary.md (Models and cost)', 'kg/themes/sangam_grading/wave6/scores.json'],
 'SRC_SCI': ['kg/science/README.md', 'kg/science/threshold_summary.json', 'kg/science/strong_links.jsonl'],
 'SRC_SIDDHAR': ['kg/themes/siddhar_layers/findings.md'],
 'SRC_CENSUS': ['kg/science/consciousness/census.md', 'kg/science/consciousness/combinations.md'],
 'SRC_RELATED': ['docs/methods-review-thinaikg-siddhas.md', 'docs/sangamtamil-review.md', 'output/pdf/Tamil_Research_Atlas_Project_Report.pdf'],
 'SRC_TIMELINE': ['git log'],
 'SRC_LIMITS': ['docs/corpus-summary.md (Known weak spots, Models and cost)', 'docs/link-pass-plan.md', '.gitignore'],
}
for k, v in SRCS.items():
    out = out.replace('{{' + k + '}}', src(*v))
out = out.replace('{{GROUP_ROWS}}', group_rows).replace('{{STRONG_ROWS}}', strong_rows).replace('{{REP_ROWS}}', rep_rows)
assert '{{' not in out, out[out.index('{{'):out.index('{{') + 40]
os.makedirs(os.path.join(R, 'docs/report'), exist_ok=True)
open(os.path.join(R, 'docs/report/index.html'), 'w').write(out)
print('written', len(out.encode()), 'bytes')
print({k: vals[k] for k in ['ak1', 'ak2', 'st0', 'st1', 'rep_total', 'flags']})
print('lessons', [(n, [(a, round(b, 1)) for a, b in p]) for n, _, p, _ in lessons])
print('stance', stance)
