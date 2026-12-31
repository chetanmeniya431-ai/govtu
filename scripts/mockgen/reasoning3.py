from core import *
from itertools import permutations, product, combinations
from math import comb
import math
T = 'ta-reasoning/'
FOUR = lambda k: (f'આકૃતિ {k+1}', [f'આકૃતિ {i+1}' for i in range(4) if i != k])

def options_fig(shapes, top='', toph=0, size=80):
    """Four numbered drawings in a row, with an optional question drawing above."""
    b = top + ''.join(f'<g transform="translate({i*100+10},{toph})">{s}{txt(size//2, size+18, i+1)}</g>' for i, s in enumerate(shapes))
    return svg(400, toph + size + 24, b)

def pick(r, right, wrongs):
    """Shuffle the correct drawing among three different wrong ones."""
    w = []
    for x in wrongs:
        if x != right and x not in w: w.append(x)
    need(len(w) >= 3); o = [right] + w[:3]; r.shuffle(o); return o, o.index(right)

# ---------- figure series
G = T + 'figure-series'
arrow = lambda a: f'<g transform="rotate({a%360} 40 40)"><path d="M40 68V14M28 28L40 12L52 28"/></g>'

@q(G, 'rotation')
def _(r):
    s, d = r.choice(range(0, 360, 45)), r.choice([45, 90, 135, -45, -90, -135]); f = lambda i: f'<rect width="80" height="80"/>' + arrow(s + d * i)
    o, k = pick(r, f(4), [f(4 + 2), f(3), '<rect width="80" height="80"/>' + arrow(s + 4 * d + 45), '<rect width="80" height="80"/>' + arrow(s + 4 * d - 45), '<rect width="80" height="80"/>' + arrow(s + 4 * d + 90)])
    top = ''.join(f'<g transform="translate({i*80},0) scale(.85)">{f(i)}</g>' for i in range(4)) + txt(355, 40, '?', 28)
    return ('ઉપરની શ્રેણીમાં ? ની જગ્યાએ કઈ આકૃતિ આવે?', *FOUR(k), f'તીર દરેક વખતે {abs(d)}° {"ઘડિયાળની દિશામાં" if d>0 else "ઘડિયાળની ઊલટી દિશામાં"} ફરે છે', options_fig(o, top, 95))

def poly(m, fill=0, c=40, R=30):
    p = ' '.join(f'{c+R*math.sin(2*math.pi*i/m):.0f},{c-R*math.cos(2*math.pi*i/m):.0f}' for i in range(m)); return f'<polygon points="{p}"/>' + ''.join(f'<circle cx="{c-12+12*(j%3)}" cy="{c-6+12*(j//3)}" r="3" fill="currentColor"/>' for j in range(fill))

@q(G, 'sides-dots')
def _(r):
    s, ds = r.choice([(3, 1), (3, 2), (4, 1), (8, -1), (7, -1)]); d0, dd = r.choice([(1, 1), (5, -1), (2, 1), (6, -1)]); f = lambda i, a=0, b=0: poly(max(3, s + ds * i + a), max(0, d0 + dd * i + b)); need(s + ds * 3 >= 3 and d0 + dd * 3 >= 0 and d0 + dd * 3 <= 6)
    o, k = pick(r, f(3), [f(3, 0, -dd), f(3, 1 if ds > 0 else -1), f(3, -ds), f(3, 0, 1)])
    top = ''.join(f'<g transform="translate({i*95},0)">{f(i)}</g>' for i in range(3)) + txt(325, 48, '?', 28)
    return ('શ્રેણીની ચોથી આકૃતિ કઈ?', *FOUR(k), f'બાજુ {"+" if ds>0 else "−"}{abs(ds)}, ટપકાં {"+" if dd>0 else "−"}{abs(dd)}', options_fig(o, top, 95))

@q(G, 'moving-dot')
def _(r):
    P = [(12, 12), (40, 12), (68, 12), (68, 40), (68, 68), (40, 68), (12, 68), (12, 40)]; s, d, e, t = r.randrange(8), r.choice([1, 2, 3, -1, -2, -3]), r.choice([1, 2, -1, -2, 3]), r.randrange(8); need(d != e and s != t)
    f = lambda a, b: '<rect width="80" height="80"/>' + '<circle cx="{}" cy="{}" r="7" fill="currentColor"/>'.format(*P[a % 8]) + '<path d="M{0} {1}h14v14h-14z"/>'.format(P[b % 8][0] - 7, P[b % 8][1] - 7); need(all((s + d * i - t - e * i) % 8 for i in range(5)))
    o, k = pick(r, f(s + 4 * d, t + 4 * e), [f(a, b) for a, b in ((s + 5 * d, t + 4 * e), (s + 4 * d, t + 5 * e), (s + 3 * d, t + 4 * e), (s + 4 * d, t + 3 * e), (s + 3 * d, t + 3 * e)) if (a - b) % 8])
    top = ''.join(f'<g transform="translate({i*88+2},2)">{f(s+d*i,t+e*i)}</g>' for i in range(4)) + txt(376, 50, '?', 26)
    g = lambda x: f'{abs(x)} સ્થાન {"ઘડિયાળની દિશામાં" if x > 0 else "ઊલટી દિશામાં"}'
    return ('શ્રેણીની પાંચમી આકૃતિ કઈ?', *FOUR(k), f'કાળું ટપકું {g(d)}, ચોરસ {g(e)}', options_fig(o, top, 95))

# ---------- mirror and water images
Mi = T + 'mirror-water-image'

@q(Mi, 'word-image')
def _(r):
    w = r.choice(['FROG', 'JUDGE', 'PLANE', 'GRADE', 'SERVE', 'LARGE', 'PRICE', 'FRESH', 'NURSE', 'ZEBRA', 'R2K7', 'J4P9', 'E5F3', 'L7G2']); m = r.random() < .5
    f = lambda sx, sy, s=w: f'<g transform="translate(42,40) scale({sx},{sy})">' + f'<text x="0" y="6" font-size="19" font-family="monospace" font-weight="bold" text-anchor="middle" fill="currentColor" stroke="none">{s}</text></g>'
    o, k = pick(r, f(-1, 1) if m else f(1, -1), [f(1, -1) if m else f(-1, 1), f(-1, -1), f(1, 1, w[::-1])])
    return (f"'{w}' નું {'અરીસામાં (બાજુમાં ઊભો અરીસો)' if m else 'પાણીમાં'} પ્રતિબિંબ કયું?", *FOUR(k), 'અરીસો: ડાબું-જમણું ઊલટાય' if m else 'પાણી: ઉપર-નીચે ઊલટાય', options_fig(o))

@q(Mi, 'same-letters')
def _(r):
    m = r.random() < .5; same = 'AHIMOTUVWXY' if m else 'BCDEHIKOX'; w = ''.join(r.sample('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 7)); c = sum(x in same for x in w); need(1 <= c <= 6)
    return f"{', '.join(w)} — આમાંથી કેટલા અક્ષર {'અરીસામાં' if m else 'પાણીના પ્રતિબિંબમાં'} જેવા છે તેવા જ દેખાય?", c, near(r, c, step=1), 'સરખા: ' + ', '.join(x for x in w if x in same)

@q(Mi, 'word-same')
def _(r):
    m = r.random() < .5; g = ['MAAM', 'TOOT', 'WOW', 'OTTO', 'AVA', 'HAH', 'TAT', 'MUM'] if m else ['CODE', 'BOOK', 'DECIDE', 'HIDE', 'KICK', 'BOX', 'CHOICE', 'ICEBOX', 'COOKIE', 'EXCEED']; b = ['LEVEL', 'NOON', 'RADAR', 'PEEP', 'MOM' if not m else 'SAGAS', 'SWIMS', 'CLOCK', 'BLOCK', 'HOUSE', 'CHAIR', 'DEAR']; a = r.choice(g)
    return f'કયો શબ્દ {"અરીસામાં" if m else "પાણીના પ્રતિબિંબમાં"} બિલકુલ સરખો દેખાય?', a, r.sample(b, 3), ('દરેક અક્ષર ઊભી રેખાથી સરખો અને શબ્દ ઊલટો પણ સરખો' if m else 'B, C, D, E, H, I, K, O, X પાણીમાં સરખા દેખાય')

SEG = lambda p: '<path d="' + ''.join(f'M{a[0]*20+10} {a[1]*20+10}L{b[0]*20+10} {b[1]*20+10}' for a, b in sorted(p)) + '"/>'
norm = lambda s: frozenset(tuple(sorted(x)) for x in s)
ALLSEG = [((x, y), (x + dx, y + dy)) for x in range(4) for y in range(4) for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)) if 0 <= x + dx < 4 and 0 <= y + dy < 4]

def walk(r, k):
    """A connected figure of k small lines on a 4 x 4 grid of points."""
    s = {r.choice(ALLSEG)}
    while len(s) < k:
        pts = {p for a in s for p in a}; c = [x for x in ALLSEG if x not in s and (x[0] in pts or x[1] in pts)]; s.add(r.choice(c))
    return norm(s)
tr = lambda s, f: norm({(f(a), f(b)) for a, b in s})
MV = lambda p: (3 - p[0], p[1]); MH = lambda p: (p[0], 3 - p[1]); RT = lambda p: (3 - p[1], p[0])

@q(Mi, 'figure-image')
def _(r):
    s = walk(r, 6); m = r.random() < .5; a = tr(s, MV if m else MH); o, k = pick(r, a, [tr(s, MH if m else MV), tr(tr(s, RT), RT), s, tr(s, RT)])
    top = f'<g transform="translate(160,0)">{SEG(s)}</g>' + ('<path d="M250 5V75" stroke-dasharray="5"/>' if m else '<path d="M160 84H240" stroke-dasharray="5"/>')
    return (f'ઉપરની આકૃતિનું {"અરીસામાં (તૂટક રેખા = ઊભો અરીસો)" if m else "પાણીમાં (તૂટક રેખા = પાણી)"} પ્રતિબિંબ કયું?', *FOUR(k), 'ડાબું-જમણું બદલાય, ઉપર-નીચે એ જ' if m else 'ઉપર-નીચે બદલાય, ડાબું-જમણું એ જ', options_fig([SEG(x) for x in o], top, 95))

# ---------- paper folding
Pf = T + 'paper-folding'
HOLES = lambda h: '<rect width="80" height="80"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="currentColor"/>' for x, y in sorted(h))

@q(Pf, 'open-holes')
def _(r):
    two = r.random() < .6; hs = {(r.choice([10, 20, 30]), r.choice([10, 20, 30] if two else [10, 20, 30, 50, 60, 70])) for _ in range(r.choice([1, 2]))}
    need(all(h == g or abs(h[0] - g[0]) + abs(h[1] - g[1]) >= 20 for h in hs for g in hs))
    full = {(x2, y2) for x, y in hs for x2 in (x, 80 - x) for y2 in ((y, 80 - y) if two else (y,))}
    w = [{(80 - y if y > 40 else y, x) for x, y in full}, {(x, y) for x, y in full if x < 40}, {(x + (10 if x < 40 else -10) if 10 <= x <= 20 or 60 <= x <= 70 else x + (-10 if x < 40 else 10), y) for x, y in full}, {(x, y + (10 if y < 40 else -10)) if y not in (30, 50) else (x, y + (-10 if y < 40 else 10)) for x, y in full}, {(x, y) for x, y in full if not (x > 40 and y > 40)}, {(x, 80 - y) for x, y in full} | {(40, 40)}]
    o, k = pick(r, HOLES(full), [HOLES(x) for x in w])
    top = '<rect x="30" y="4" width="80" height="80"/><path d="M70 4V84" stroke-dasharray="4"/><path d="M104 14C92 6 84 6 74 14M80 7L74 14L83 17"/>' + ('<rect x="160" y="4" width="40" height="80"/><path d="M160 44H200" stroke-dasharray="4"/><path d="M194 74C202 64 202 58 194 49"/>' if two else '') + f'<g transform="translate(270,4)"><rect width="40" height="{40 if two else 80}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="currentColor"/>' for x, y in sorted(hs)) + '</g>'
    return ('ચોરસ કાગળ ' + ('જમણેથી ડાબે, પછી નીચેથી ઉપર' if two else 'જમણેથી ડાબે') + ' વાળી કાણાં પાડ્યાં (ઉપર છેલ્લી આકૃતિ). ખોલતાં કેવો દેખાય?', *FOUR(k), 'દરેક વાળ આગળ કાણાનું પ્રતિબિંબ મૂકો', options_fig(o, top, 100))

@q(Pf, 'count-holes')
def _(r):
    f, h = r.randint(2, 5), r.randint(1, 5); c = h * 2 ** f
    return f'એક કાગળ {f} વાર અડધો વાળી (દરેક વખતે બધા પડ સાથે) તેમાં {h} કાણાં પાડ્યાં. ખોલતાં કુલ કેટલાં કાણાં? (કાણું વાળની ધાર પર નથી)', c, near(r, c, [h * f, 2 * h * f, h * 2 ** (f - 1), 2 ** f + h]), f'{f} વાર વાળતાં 2^{f} = {2**f} પડ; {2**f} × {h}'

@q(Pf, 'count-cut')
def _(r):
    if r.random() < .5:
        f = r.randint(1, 4); c = 2 ** f + 1
        return f'લાંબી પટ્ટી {f} વાર અડધી વાળી વાળની સમાંતર વચ્ચેથી એક કાપ મૂક્યો. કુલ કેટલા ટુકડા?', c, near(r, c, [2 ** f, 2 ** f * 2, f + 2], step=1), f'2^{f} પડમાં કાપ → {2**f} કાપ → {2**f} + 1 ટુકડા'
    a, b = r.choice([(24, 8), (30, 10), (36, 9), (40, 8), (45, 9), (60, 12), (100, 10), (120, 15), (75, 5), (64, 8), (90, 6)]); c = a // b - 1
    return f'{a} m લાંબું દોરડું {b} m ના સરખા ટુકડામાં કાપવા કેટલા કાપ મૂકવા પડે?', c, near(r, c, [c + 1, c + 2], step=1), f'{a//b} ટુકડા → {a//b} − 1 કાપ'

# ---------- counting figures
Cf = T + 'counting-figures'

@q(Cf, 'triangle-fan')
def _(r):
    k = r.randint(2, 6); h = r.choice([0, 0, 1, 2]); xs = [20 + 160 * i / (k + 1) for i in range(k + 2)]; b = f'<path d="M100 10L20 140H180Z"/>' + ''.join(f'<path d="M100 10L{x:.0f} 140"/>' for x in xs[1:-1])
    for j in range(h):
        t = (.5 if h == 1 else (.4, .7)[j]); y = 10 + 130 * t; b += f'<path d="M{100-80*t:.0f} {y:.0f}H{100+80*t:.0f}"/>'
    c = comb(k + 2, 2) * (h + 1)
    return 'આકૃતિમાં કુલ કેટલા ત્રિકોણ છે?', c, near(r, c, [c - h - 1, (k + 1) * (h + 1), c + k], step=1), f'શિરોબિંદુથી {k+2} રેખા → {k+1} × {k+2} ÷ 2 = {comb(k+2,2)}' + (f'; આડી રેખા {h+1} → × {h+1}' if h else ''), svg(200, 150, b)

def grid(a, b, s=26): return svg(a * s + 8, b * s + 8, '<path d="' + ''.join(f'M{4+i*s} 4V{4+b*s}' for i in range(a + 1)) + ''.join(f'M4 {4+j*s}H{4+a*s}' for j in range(b + 1)) + '"/>')

@q(Cf, 'grid')
def _(r):
    a, b = r.randint(2, 6), r.randint(2, 5); sq = r.random() < .5; c = sum((a - i) * (b - i) for i in range(min(a, b))) if sq else comb(a + 1, 2) * comb(b + 1, 2)
    return f'આકૃતિમાં નાના-મોટા કુલ કેટલા {"ચોરસ" if sq else "લંબચોરસ (ચોરસ સાથે)"} છે?', c, near(r, c, [a * b, a * b + 1, comb(a + 1, 2) * comb(b + 1, 2) if sq else c - a * b]), (' + '.join(f'{a-i}×{b-i}' for i in range(min(a, b))) if sq else f'({a}×{a+1}÷2) × ({b}×{b+1}÷2)'), grid(a, b)

@q(Cf, 'square-diagonals', cap=4)
def _(r):
    k = r.choice([1, 2, 3, 4]); X = '<rect x="10" y="10" width="120" height="120"/>'
    if k == 1: return 'આકૃતિમાં કુલ કેટલા ત્રિકોણ છે?', 8, [4, 6, 10], '4 નાના + 4 (બે-બે મળીને)', svg(140, 140, X + '<path d="M10 10L130 130M130 10L10 130"/>')
    if k == 2: return 'આકૃતિમાં કુલ કેટલા ત્રિકોણ છે?', 16, [8, 12, 14], '8 નાના + 4 (બે-બે) + 4 (ચાર-ચાર)', svg(140, 140, X + '<path d="M10 10L130 130M130 10L10 130M70 10V130M10 70H130"/>')
    if k == 3: return 'આકૃતિમાં કુલ કેટલા ત્રિકોણ છે?', 13, [9, 12, 10], '9 નાના + 3 (ચાર-ચાર) + 1 મોટો', svg(140, 130, '<path d="M70 8L10 116H130Z M50 44H90 M30 80H110 M90 44L50 116 M110 80L90 116 M50 44L90 116 M30 80L50 116"/>')
    return 'આકૃતિમાં કુલ કેટલા ત્રિકોણ છે?', 5, [4, 6, 3], '4 નાના + 1 મોટો', svg(140, 130, '<path d="M70 8L10 116H130Z M40 62H100L70 116Z"/>')

@q(Cf, 'handshakes-diagonals')
def _(r):
    k = r.choice(['h', 'd', 'l', 'm']); m = r.randint(6, 20)
    if k == 'h': return f'એક મીટિંગમાં {m} લોકોએ દરેક સાથે એક-એક વાર હાથ મિલાવ્યો. કુલ કેટલા હસ્તધૂનન?', comb(m, 2), near(r, comb(m, 2), [m * (m - 1), comb(m + 1, 2), m * m // 2]), f'{m} × {m-1} ÷ 2'
    if k == 'd': m = r.randint(5, 12); c = m * (m - 3) // 2; return f'{m} બાજુવાળા બહુકોણમાં કુલ વિકર્ણ?', c, near(r, c, [comb(m, 2), c + m, m * (m - 2) // 2]), f'{m} × ({m} − 3) ÷ 2'
    if k == 'l': return f'કોઈ ત્રણ એક રેખામાં ન હોય તેવાં {m} બિંદુથી કેટલી જુદી સીધી રેખા દોરાય?', comb(m, 2), near(r, comb(m, 2), [m * (m - 1), comb(m, 2) - m]), f'{m} × {m-1} ÷ 2'
    m = r.randint(5, 16); return f'{m} ટીમની લીગમાં દરેક ટીમ બીજી દરેક સામે 2 મેચ રમે છે. કુલ મેચ?', m * (m - 1), near(r, m * (m - 1), [comb(m, 2), m * m, 2 * m]), f'{m} × {m-1}'

# ---------- embedded figures
E_ = T + 'embedded-figures'

def contains(big, small):
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            if tr(small, lambda p: (p[0] + dx, p[1] + dy)) <= big: return True
    return False

@q(E_, 'which-contains')
def _(r):
    s = walk(r, 4); good = norm(set(s) | set(walk(r, 9))); bad = []
    for _i in range(60):
        b = walk(r, len(good));
        if not contains(b, s) and b not in bad: bad.append(b)
        if len(bad) == 3: break
    need(len(bad) == 3); o, k = pick(r, good, bad)
    return ('ઉપરની આકૃતિ (એ જ માપ અને દિશામાં) કઈ આકૃતિમાં છુપાયેલી છે?', *FOUR(k), 'દરેક વિકલ્પમાં આપેલી રેખાઓ એક-એક કરીને શોધો', options_fig([SEG(x) for x in o], f'<g transform="translate(160,0)">{SEG(s)}</g>', 95))

@q(E_, 'which-not-inside')
def _(r):
    big = walk(r, 12); L = sorted(big); ins = []
    for _i in range(80):
        s = {r.choice(L)}
        while len(s) < 4:
            pts = {p for a in s for p in a}; c = [x for x in L if x not in s and (x[0] in pts or x[1] in pts)]; need(c); s.add(r.choice(c))
        s = norm(s)
        if s not in ins: ins.append(s)
        if len(ins) == 3: break
    need(len(ins) == 3); w = walk(r, 4); need(not contains(big, w)); o = ins + [w]; r.shuffle(o); k = o.index(w)
    return ('ઉપરની મોટી આકૃતિમાં કયો ભાગ (એ જ દિશામાં) નથી?', *FOUR(k), 'બાકીના ત્રણ ભાગ મોટી આકૃતિમાં મળે છે', options_fig([SEG(x) for x in o], f'<g transform="translate(160,0)">{SEG(big)}</g>', 95))

# ---------- symmetry
Sy = T + 'symmetry'

@q(Sy, 'complete-pattern')
def _(r):
    q1 = walk(r, 3); f = lambda fn, s: tr(s, fn); A = SEG(q1); half = lambda s: f'<g transform="scale(.62)">{SEG(s)}</g>'
    ql, tl = tr(q1, MV), q1; bl, br = tr(q1, MH), tr(tr(q1, MH), MV); need(len({q1, ql, bl, br}) == 4)
    o, k = pick(r, br, [tl, ql, bl, tr(br, RT)])
    top = '<rect x="145" y="2" width="110" height="110"/>' + f'<path d="M200 2V112M145 57H255" stroke-dasharray="3" opacity=".5"/><g transform="translate(149,5)">{half(tl)}</g><g transform="translate(203,5)">{half(ql)}</g><g transform="translate(149,60)">{half(bl)}</g>' + txt(228, 92, '?', 24)
    return ('ભાત બંને તૂટક રેખાથી સંમિત (Symmetric) છે. ? ની જગ્યાએ કયો ભાગ આવે?', *FOUR(k), 'નીચે-ડાબાનું ડાબું-જમણું ઊલટાવો', options_fig([SEG(x) for x in o], top, 125))

SYM = [('ચોરસ', 4, 4), ('લંબચોરસ', 2, 2), ('સમબાજુ ત્રિકોણ', 3, 3), ('સમદ્વિબાજુ ત્રિકોણ', 1, 1), ('સમાંતરબાજુ ચતુષ્કોણ', 0, 2), ('સમચતુર્ભુજ (Rhombus)', 2, 2), ('નિયમિત પંચકોણ', 5, 5), ('નિયમિત ષટ્કોણ', 6, 6), ('નિયમિત અષ્ટકોણ', 8, 8), ('અર્ધવર્તુળ', 1, 1), ('પતંગાકાર (Kite)', 1, 1)]

@q(Sy, 'lines-count', cap=16)
def _(r):
    nm, l, o = r.choice(SYM)
    if r.random() < .6: return f'{nm}ને કેટલી સંમિતિ રેખા (Lines of symmetry) હોય?', l, near(r, l, step=1, positive=False) if l > 2 else [x for x in (0, 1, 2, 4, 3) if x != l][:3], f'{nm}: {l}'
    need(o > 1); return f'{nm}ને ભ્રમણ સંમિતિનો ક્રમ (Order of rotational symmetry) કેટલો?', o, [x for x in (1, 2, 4, 3, 6) if x != o][:3], f'{n(F(360, o))}° ફેરવતાં સરખું'

@q(Sy, 'letters')
def _(r):
    vert, hor, rot = 'AHIMOTUVWXY', 'BCDEHIKOX', 'HINOSXZ'
    k = r.choice(['v', 'h', 'r', 'n']); nm, S_ = {'v': ('ઊભી સંમિતિ રેખા', vert), 'h': ('આડી સંમિતિ રેખા', hor), 'r': ('180° ભ્રમણ સંમિતિ', rot), 'n': ('એક પણ સંમિતિ રેખા ન', 'FGJLNPQRSZ')}[k]
    a = r.choice(S_); w = r.sample([c for c in AZ if c not in S_], 3); return f'કયા અંગ્રેજી અક્ષરને {nm} હોય?', a, w, f'સંમિતિ રેખા પર વાળીને જુઓ: {a}' if k != 'r' else f'{a} અડધો આંટો ફેરવતાં સરખો'

# ---------- probability
Pr = T + 'probability'

@q(Pr, 'dice-sum')
def _(r):
    k = r.choice(['eq', 'ge', 'le', 'double', 'prime', 'div']); s = r.randint(3, 11)
    f, t = {'eq': (lambda a, b: a + b == s, f'સરવાળો {s}'), 'ge': (lambda a, b: a + b >= max(s, 8), f'સરવાળો {max(s,8)} કે તેથી વધુ'), 'le': (lambda a, b: a + b <= min(s, 5), f'સરવાળો {min(s,5)} કે તેથી ઓછો'), 'double': (lambda a, b: a == b, 'બંને પર સરખો અંક'), 'prime': (lambda a, b: a + b in (2, 3, 5, 7, 11), 'સરવાળો અવિભાજ્ય સંખ્યા'), 'div': (lambda a, b: (a + b) % 4 == 0, 'સરવાળો 4 નો ગુણક')}[k]
    c = sum(f(a, b) for a in range(1, 7) for b in range(1, 7)); return f'બે પાસા સાથે ફેંકતાં {t} આવવાની સંભાવના?', fr(F(c, 36)), [fr(F(x, 36)) for x in (c + 1, c - 1, c + 2, c + 3) if x > 0], f'{c} ÷ 36'

@q(Pr, 'coins')
def _(r):
    m = r.choice([2, 3, 4]); k = r.randint(0, m); md = r.choice(['બરાબર', 'ઓછામાં ઓછી', 'વધુમાં વધુ']); need(not (md != 'બરાબર' and k == 0) and not (md == 'વધુમાં વધુ' and k == m)); c = sum(comb(m, i) for i in range(m + 1) if (i == k if md == 'બરાબર' else i >= k if md == 'ઓછામાં ઓછી' else i <= k))
    return f'{m} સિક્કા ઉછાળતાં {md} {k} છાપ (Head) આવવાની સંભાવના?', fr(F(c, 2 ** m)), [fr(F(x, 2 ** m)) for x in (comb(m, k), c - 1, c + 1, 2 ** m - c, c + 2) if 0 < x < 2 ** m] + [fr(F(1, 2 ** (m + 1)))], f'{c} ÷ {2**m}'

@q(Pr, 'balls-two')
def _(r):
    a, b = r.randint(3, 8), r.randint(2, 7); N = a + b; k = r.choice(['both', 'diff', 'one']); 
    if k == 'both': p = F(comb(a, 2), comb(N, 2)); t, w = 'બંને લાલ', f'{a}/{N} × {a-1}/{N-1}'
    elif k == 'diff': p = F(a * b, comb(N, 2)); t, w = 'બંને જુદા રંગના', f'{a} × {b} ÷ {comb(N,2)}'
    else: p = 1 - F(comb(b, 2), comb(N, 2)); t, w = 'ઓછામાં ઓછો એક લાલ', f'1 − {b}/{N} × {b-1}/{N-1}'
    return f'થેલીમાં {a} લાલ અને {b} વાદળી દડા છે. પાછા મૂક્યા વગર 2 દડા કાઢતાં {t} આવવાની સંભાવના?', fr(p), [fr(x) for x in (F(a * a, N * N), F(a, N), 1 - p, F(comb(b, 2), comb(N, 2)), F(a * b, N * N)) if 0 < x < 1], w

@q(Pr, 'cards')
def _(r):
    L = [('રાજા (King)', 4), ('લાલ રંગનું પત્તું', 26), ('ચિત્રવાળું પત્તું (K, Q, J)', 12), ('કાળી રાણી', 2), ('લાલનું (Hearts) પત્તું', 13), ('રાજા અથવા રાણી', 8), ('રાજા અથવા લાલનું (Hearts) પત્તું', 16), ('એક્કો નહીં', 48), ('લાલ રંગનું ચિત્રવાળું પત્તું', 6), ('2 થી 10 સુધીનું સંખ્યાવાળું પત્તું', 36)]; t, c = r.choice(L)
    return f'52 પત્તાંમાંથી એક કાઢતાં {t} આવવાની સંભાવના?', fr(F(c, 52)), [fr(F(x, 52)) for x in (c + 1, max(c - 1, 1), c + 4, c + 13) if x < 52] + ['1/4'], f'{c} ÷ 52'

@q(Pr, 'number-card')
def _(r):
    N = r.choice([20, 25, 30, 40, 50]); a, b = r.choice([(3, 5), (2, 3), (4, 6), (3, 7), (5, 7), (2, 5)]); md = r.choice(['અથવા', 'અને']); c = sum((x % a == 0 or x % b == 0) if md == 'અથવા' else (x % a == 0 and x % b == 0) for x in range(1, N + 1)); s = N // a + N // b; need(c)
    return f'1 થી {N} સુધીનાં કાર્ડમાંથી એક કાઢતાં તે {a} {"નો અથવા" if md=="અથવા" else "અને"} {b} {"નો ગુણક" if md=="અથવા" else "બંનેનો ગુણક"} હોય તેની સંભાવના?', fr(F(c, N)), [fr(F(x, N)) for x in (s, c + 1, c - 1, c + 2, N // a) if 0 < x < N], f'{c} ÷ {N}' + (f' ({N//a} + {N//b} − {s-c})' if md == 'અથવા' else '')

@q(Pr, 'independent')
def _(r):
    a, b = F(*sorted(r.sample(range(1, 6), 2))), F(*sorted(r.sample(range(1, 7), 2))); need(a != b); k = r.choice(['any', 'both', 'none']); p = {'any': 1 - (1 - a) * (1 - b), 'both': a * b, 'none': (1 - a) * (1 - b)}[k]
    return f'A પ્રશ્ન ઉકેલે તેની સંભાવના {fr(a)} અને B ઉકેલે તેની {fr(b)}. {dict(any="પ્રશ્ન ઉકેલાય (ઓછામાં ઓછું એક ઉકેલે)", both="બંને ઉકેલે", none="બંનેમાંથી કોઈ ન ઉકેલે")[k]} તેની સંભાવના?', fr(p), [fr(x) for x in (a * b, (1 - a) * (1 - b), 1 - a * b, a + b, a) if 0 < x < 1 and x != p] + [fr(p / 2)], dict(any='1 − બંને ન ઉકેલે', both='બંનેનો ગુણાકાર', none='(1 − a)(1 − b)')[k]

bank(Pr, 'facts', [('લીપ વર્ષમાં 53 રવિવાર આવવાની સંભાવના?', '2/7', ['1/7', '3/7', '53/366'], '52 અઠવાડિયાં + 2 દિવસ'), ('સામાન્ય (લીપ નહીં) વર્ષમાં 53 સોમવાર આવવાની સંભાવના?', '1/7', ['2/7', '53/365', '0'], '52 અઠવાડિયાં + 1 દિવસ'), ('અશક્ય ઘટનાની સંભાવના કેટલી?', '0', ['1', '−1', '1/2'], 'કદી ન બને = 0'), ('સંભાવના તરીકે કઈ સંખ્યા શક્ય નથી?', '1.2', ['0', '0.75', '1/3'], '0 થી 1 ની વચ્ચે જ હોય'), ('વરસાદ પડવાની સંભાવના 0.35 હોય, તો ન પડવાની?', '0.65', ['0.35', '1.35', '0.75'], '1 − 0.35'), ("'GUJARAT' ના અક્ષરમાંથી એક પસંદ કરતાં A આવવાની સંભાવના?", '2/7', ['1/7', '3/7', '1/6'], '7 માં 2 A'), ("'STATISTICS' ના અક્ષરમાંથી એક પસંદ કરતાં સ્વર આવવાની સંભાવના?", '3/10', ['1/5', '2/5', '1/2'], 'A, I, I = 3; કુલ 10')])

# ---------- data interpretation
Di = T + 'data-interpretation'
def table(head, rows): return '\n'.join(' | '.join(map(str, x)) for x in [head] + rows)

@q(Di, 'table')
def _(r):
    ys = [2021 + i for i in range(5)]; A_, B_ = [r.randrange(120, 400, 10) for _ in ys], [r.randrange(100, 380, 10) for _ in ys]; k = r.choice(['ratio', 'pct', 'avg', 'more', 'share']); t = table(['વર્ષ'] + ys, [['ટેબલેટ'] + A_, ['લૅપટૉપ'] + B_]); i, j = sorted(r.sample(range(5), 2)); h = 'વેચાણ (નંગ):\n' + t + '\n'
    if k == 'ratio': g = F(A_[i], B_[i]); need(g.denominator < 20 and g != 1); f = lambda x: f'{x.numerator} : {x.denominator}'; return h + f'{ys[i]} માં ટેબલેટ અને લૅપટૉપના વેચાણનો ગુણોત્તર?', f(g), [f(1 / g), f(F(A_[j], B_[j])), f(F(g.numerator + 1, g.denominator)), f(F(g.numerator, g.denominator + 1))], f'{A_[i]} : {B_[i]}'
    if k == 'pct': p = F(100 * (A_[j] - A_[i]), A_[i]); need(p.denominator == 1 and abs(p) > 4); s = 'વધારો' if p > 0 else 'ઘટાડો'; return h + f'{ys[i]} થી {ys[j]} માં ટેબલેટના વેચાણમાં કેટલા ટકા {s}?', f'{abs(p)}%', near(r, abs(p), [F(abs(A_[j] - A_[i]) * 100, A_[j]).limit_denominator(1), F(abs(A_[j] - A_[i]))], fmt=lambda v: f'{n(v)}%'), f'{abs(A_[j]-A_[i])} ÷ {A_[i]} × 100'
    if k == 'avg': need(sum(B_) % 5 == 0); return h + 'લૅપટૉપનું સરેરાશ વાર્ષિક વેચાણ?', sum(B_) // 5, near(r, sum(B_) // 5, [sum(A_) // 5]), f'{sum(B_)} ÷ 5'
    if k == 'more': d = [a + b for a, b in zip(A_, B_)]; need(len(set(d)) == 5); a = ys[d.index(max(d))]; return h + 'કયા વર્ષે કુલ વેચાણ સૌથી વધુ હતું?', a, r.sample([y for y in ys if y != a], 3), f'કુલ: {", ".join(map(str, d))}'
    p = F(100 * A_[i], A_[i] + B_[i]); need(p.denominator == 1); return h + f'{ys[i]} ના કુલ વેચાણમાં ટેબલેટનો ભાગ કેટલા ટકા?', f'{p}%', near(r, p, [100 - p], fmt=lambda v: f'{n(v)}%'), f'{A_[i]} ÷ {A_[i]+B_[i]} × 100'

@q(Di, 'bar-chart')
def _(r):
    nm = ['સોમ', 'મંગળ', 'બુધ', 'ગુરુ', 'શુક્ર']; v = [r.randrange(20, 101, 10) for _ in nm]; need(len(set(v)) >= 4)
    b = '<path d="M40 10V130H300"/>' + ''.join(txt(26, 134 - x * 1.1, x, 10) + f'<path d="M36 {130-x*1.1:.0f}H296" stroke-width=".5" opacity=".5"/>' for x in range(20, 101, 20)) + ''.join(f'<rect x="{55+i*49}" y="{130-x*1.1:.0f}" width="28" height="{x*1.1:.0f}" fill="#059669" fill-opacity=".55" stroke="#059669"/>' + txt(69 + i * 49, 126 - x * 1.1, x, 10) + txt(69 + i * 49, 146, nm[i], 12) for i, x in enumerate(v)); fig = svg(305, 152, b)
    k = r.choice(['avg', 'pct', 'diff', 'frac']); i, j = r.sample(range(5), 2)
    if k == 'avg': need(sum(v) % 5 == 0); return 'આલેખમાં દરરોજ આવેલી અરજીની સંખ્યા છે. રોજની સરેરાશ?', sum(v) // 5, near(r, sum(v) // 5, step=2), f'{sum(v)} ÷ 5', fig
    if k == 'pct': p = F(100 * v[i], v[j]); need(p.denominator == 1 and p != 100); return f'આલેખમાં દરરોજની અરજી છે. {nm[i]}વારની અરજી {nm[j]}વારની અરજીના કેટલા ટકા છે?', f'{p}%', near(r, p, [F(abs(v[i] - v[j]) * 100, v[j]).limit_denominator(1), F(100 * v[j], v[i]).limit_denominator(1)], fmt=lambda x: f'{n(x)}%'), f'{v[i]} ÷ {v[j]} × 100', fig
    if k == 'diff': m = sorted(v); return 'આલેખમાં દરરોજની અરજી છે. સૌથી વધુ અને સૌથી ઓછી અરજી વચ્ચેનો તફાવત?', m[-1] - m[0], near(r, m[-1] - m[0], [m[-2] - m[0], m[-1] - m[1]], step=10), f'{m[-1]} − {m[0]}', fig
    c = sum(x > sum(v) / 5 for x in v); return 'આલેખમાં દરરોજની અરજી છે. કેટલા દિવસ અરજી સરેરાશ કરતાં વધુ હતી?', c, near(r, c, step=1), f'સરેરાશ {n(F(sum(v),5))}', fig

@q(Di, 'pie')
def _(r):
    nm = ['પગાર', 'સાધનો', 'તાલીમ', 'મુસાફરી', 'અન્ય']; d = [r.randrange(36, 145, 18) for _ in range(4)]; d.append(360 - sum(d)); need(d[4] >= 36 and len(set(d)) >= 4); tot = r.choice([7200, 36000, 18000, 54000, 90000, 10000, 20000, 40000]); a = 0; b = '<circle cx="90" cy="90" r="80"/>'
    for x, l in zip(d, nm):
        t = math.radians(a); b += f'<path d="M90 90L{90+80*math.sin(t):.0f} {90-80*math.cos(t):.0f}"/>'; m = math.radians(a + x / 2); b += txt(round(90 + 52 * math.sin(m)), round(88 - 52 * math.cos(m)), l, 11) + txt(round(90 + 52 * math.sin(m)), round(101 - 52 * math.cos(m)), f'{x}°', 11); a += x
    fig = svg(180, 180, b); i, j = r.sample(range(5), 2); k = r.choice(['amt', 'pct', 'diff'])
    if k == 'amt': return f'કચેરીનો કુલ ખર્ચ {rs(tot)} છે. {nm[i]} પર કેટલો ખર્ચ?', rs(tot * d[i] // 360), near(r, tot * d[i] // 360, [tot * d[j] // 360, tot * d[i] // 100], fmt=rs), f'{d[i]}/360 × {n(tot)}', fig
    if k == 'pct': return f'{nm[i]} પરનો ખર્ચ કુલ ખર્ચના કેટલા ટકા છે?', f'{n(F(100*d[i],360))}%', near(r, F(100 * d[i], 360), [F(100 * d[j], 360), F(d[i])], fmt=lambda v: f'{n(v)}%'), f'{d[i]} ÷ 360 × 100', fig
    need(d[i] > d[j]); return f'કુલ ખર્ચ {rs(tot)} છે. {nm[i]} પર {nm[j]} કરતાં કેટલો વધુ ખર્ચ?', rs(tot * (d[i] - d[j]) // 360), near(r, tot * (d[i] - d[j]) // 360, [tot * d[i] // 360], fmt=rs), f'({d[i]} − {d[j]})/360 × {n(tot)}', fig

@q(Di, 'line-graph')
def _(r):
    nm = ['જાન્યુ', 'ફેબ્રુ', 'માર્ચ', 'એપ્રિલ', 'મે', 'જૂન']; v = [r.randrange(10, 61, 5) for _ in nm]; need(all(a != b for a, b in zip(v, v[1:]))); P = [(55 + i * 46, 130 - 2 * x) for i, x in enumerate(v)]
    fig = svg(320, 152, '<path d="M36 8V130H310"/><path stroke="#059669" d="M' + 'L'.join(f'{x} {y}' for x, y in P) + '"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#059669"/>' + txt(x, y - 7, v[i], 11) + txt(x, 146, nm[i], 11) for i, (x, y) in enumerate(P)))
    k = r.choice(['rise', 'total', 'pct']); d = [b - a for a, b in zip(v, v[1:])]
    if k == 'rise': need(max(d) > 0 and d.count(max(d)) == 1); a = nm[d.index(max(d)) + 1]; return 'આલેખમાં દર મહિને ઉકેલાયેલી ફરિયાદ છે. આગલા મહિના કરતાં સૌથી મોટો વધારો (સંખ્યામાં) કયા મહિને?', a, r.sample([x for x in nm[1:] if x != a], 3), f'વધારો {max(d)}', fig
    if k == 'total': return 'આલેખમાં દર મહિને ઉકેલાયેલી ફરિયાદ છે. છ મહિનામાં કુલ કેટલી?', sum(v), near(r, sum(v), [sum(v) - v[0], sum(v) + 10], step=5), ' + '.join(map(str, v)), fig
    i = r.randrange(5); p = F(100 * d[i], v[i]); need(p.denominator == 1); return f'આલેખમાં ઉકેલાયેલી ફરિયાદ છે. {nm[i]} થી {nm[i+1]} માં કેટલા ટકા {"વધારો" if p>0 else "ઘટાડો"}?', f'{abs(p)}%', near(r, abs(p), [F(abs(d[i])), F(100 * abs(d[i]), v[i + 1]).limit_denominator(1)], fmt=lambda x: f'{n(x)}%'), f'{abs(d[i])} ÷ {v[i]} × 100', fig

# ---------- maths operations
Mo = T + 'maths-operations'
def ev(s): return eval(''.join(f'F({c})' if c.isdigit() else {'×': '*', '÷': '/', '−': '-', '+': '+'}[c] for c in s.split()) if False else ' '.join({'×': '*', '÷': '/', '−': '-', '+': '+', '=': '=='}.get(c, f'F({c})') for c in s.split()))

@q(Mo, 'swap-meaning')
def _(r):
    o = list('+−×÷'); p = o[:]; r.shuffle(p); need(all(a != b for a, b in zip(o, p))); m = dict(zip(o, p)); a, b, c, d, e = [r.randint(2, 24) for _ in range(5)]; s = [str(a)]; ops = r.sample(o, 4)
    for x, y in zip(ops, (b, c, d, e)): s += [x, str(y)]
    t = ' '.join(m.get(x, x) for x in s); v = ev(t); i = t.split().index('÷'); need(v.denominator == 1 and 0 < v < 400 and int(t.split()[i - 1]) % int(t.split()[i + 1]) == 0)
    return 'જો ' + ', '.join(f"'{x}' = {m[x]}" for x in o) + f' હોય, તો {" ".join(s)} = ?', n(v), near(r, v, [ev(' '.join(s)) if ev(' '.join(s)).denominator == 1 else None]), t

@q(Mo, 'interchange-signs')
def _(r):
    a, b, c, d = [r.randint(2, 24) for _ in range(4)]; ops = r.sample('+−×÷', 3); s = f'{a} {ops[0]} {b} {ops[1]} {c} {ops[2]} {d}'; P = list(combinations('+−×÷', 2)); sw = lambda s, p: ' '.join({p[0]: p[1], p[1]: p[0]}.get(x, x) for x in s.split()); i = s.split().index('÷') if '÷' in ops else None
    g = r.choice(P); v = ev(sw(s, g)); need(v.denominator == 1 and 0 < v < 200 and ev(s) != v); good = [p for p in P if ev(sw(s, p)) == v]; need(len(good) == 1); f = lambda p: f'{p[0]} અને {p[1]}'
    return f'કયાં બે ચિહ્નની અદલાબદલી કરવાથી સમીકરણ સાચું થાય?\n{s} = {n(v)}', f(g), [f(p) for p in r.sample([p for p in P if p != g], 3)], sw(s, g) + f' = {n(v)}'

@q(Mo, 'custom-operator')
def _(r):
    t, f = r.choice([('a² + b² − ab', lambda a, b: a * a + b * b - a * b), ('2a + 3b', lambda a, b: 2 * a + 3 * b), ('ab + a − b', lambda a, b: a * b + a - b), ('(a + b)² − ab', lambda a, b: (a + b) ** 2 - a * b), ('a² − 2b', lambda a, b: a * a - 2 * b)]); s = r.choice('★◆⊕@#'); a, b, c = r.randint(3, 9), r.randint(1, 5), r.randint(1, 5)
    if r.random() < .5: v = f(a, b); return f'a {s} b = {t} હોય, તો {a} {s} {b} = ?', n(v), near(r, v, [f(b, a), v + b]), f'a = {a}, b = {b} મૂકો'
    a = r.randint(2, 4); w = f(a, b); need(0 < w < 20); v = f(w, c); need(0 < v < 600); return f'a {s} b = {t} હોય, તો ({a} {s} {b}) {s} {c} = ?', n(v), near(r, v, [f(a, f(b, c)), v + c]), f'પહેલાં કૌંસ: {a} {s} {b} = {w}'

@q(Mo, 'fill-signs')
def _(r):
    a, b, c = [r.randint(2, 12) for _ in range(3)]; al = list(product('+−×÷', repeat=2)); g = r.choice(al); f = lambda p: f'{a} {p[0]} {b} {p[1]} {c}'; v = ev(f(g)); need(v.denominator == 1 and v > 0); w = [p for p in al if ev(f(p)) != v]; r.shuffle(w); need(sum(ev(f(p)) == v for p in al) == 1)
    return f'{a} _ {b} _ {c} = {n(v)}. ખાલી જગ્યામાં ક્રમમાં કયાં ચિહ્ન આવે?', ', '.join(g), [', '.join(p) for p in w[:3]], f'{f(g)} = {n(v)}'

# ---------- analytical ability
An = T + 'analytical-ability'

@q(An, 'heads-legs')
def _(r):
    c, h = r.randint(6, 30), r.randint(6, 30); a = r.random() < .5
    return f'વાડામાં ગાય અને મરઘી છે. કુલ માથાં {c+h} અને પગ {4*c+2*h} છે. {"ગાય" if a else "મરઘી"} કેટલી?', c if a else h, near(r, c if a else h, [h if a else c], step=1), f'બધી મરઘી હોય તો {2*(c+h)} પગ; વધારાના {2*c} ÷ 2 = {c} ગાય'

@q(An, 'climber')
def _(r):
    u, d = r.randint(3, 8), r.randint(1, 4); need(u > d); k = r.randint(4, 14); H = (u - d) * (k - 1) + u - r.randint(0, u - d - 1); a = 0; day = 0
    while True:
        day += 1; a += u
        if a >= H: break
        a -= d
    return f'ગોકળગાય {H} m ઊંડા કૂવામાં દિવસે {u} m ચઢે અને રાત્રે {d} m સરકે છે. કેટલામા દિવસે બહાર આવશે?', f'{day}મા', near(r, day, [-(-H // (u - d)), day + 1], step=1, fmt=lambda v: f'{v}મા'), f'છેલ્લા દિવસે સરકવાનું નહીં: ({H} − {u}) ÷ {u-d}, પછી +1'

@q(An, 'knockout')
def _(r):
    m = r.choice([16, 24, 32, 37, 50, 64, 75, 100, 128]); return f'{m} ખેલાડીની નોકઆઉટ સ્પર્ધામાં (હારે તે બહાર) વિજેતા નક્કી કરવા કેટલી મેચ જોઈએ?', m - 1, near(r, m - 1, [m, m // 2, m * (m - 1) // 2], step=2), f'દરેક મેચમાં એક બહાર; {m} − 1'

@q(An, 'ladder-middle')
def _(r):
    a, b, c = r.randint(3, 6), r.randint(4, 9), r.randint(5, 12); k = a - b + c; need(k > 0); t = 2 * k + 1
    return f'એક માણસ સીડીના બરાબર વચલા પગથિયે ઊભો છે. {a} ચઢે, {b} ઊતરે, પછી {c} ચઢે એટલે છેલ્લા (સૌથી ઉપરના) પગથિયે પહોંચે. કુલ પગથિયાં?', t, near(r, t, [2 * k, k, a + b + c], step=2), f'વચ્ચેથી ઉપર {a} − {b} + {c} = {k}; 2 × {k} + 1'

@q(An, 'coins-notes')
def _(r):
    a, b = r.choice([(5, 10), (10, 20), (20, 50), (50, 100), (100, 500)]); x, y = r.randint(8, 30), r.randint(6, 25); return f'{x+y} નોટમાં ફક્ત ₹{a} અને ₹{b} ની નોટ છે. કુલ {rs(a*x+b*y)}. ₹{b} ની કેટલી નોટ?', y, near(r, y, [x], step=1), f'({n(a*x+b*y)} − {x+y} × {a}) ÷ {b-a}'

@q(An, 'posts-trees')
def _(r):
    g = r.choice([4, 5, 6, 8, 10, 12]); k = r.randint(8, 40); L = g * k; c = r.random() < .5
    return f'{L} m {"ગોળ બગીચાની ધાર ફરતે" if c else "લાંબા સીધા રસ્તાની એક બાજુ, બંને છેડે પણ,"} દર {g} m એ એક ઝાડ વાવવું છે. કેટલાં ઝાડ જોઈએ?', k if c else k + 1, near(r, k if c else k + 1, [k + 1 if c else k, k - 1], step=1), f'{L} ÷ {g}' + ('' if c else ' + 1')

@q(An, 'work-machines', cap=8)
def _(r):
    m = r.choice([3, 4, 5, 6, 7, 8]); M = r.choice([50, 100, 20, 30]); return f'{m} પ્રિન્ટર {m} મિનિટમાં {m} પાનાં છાપે છે. {M} પ્રિન્ટર {M} પાનાં કેટલી મિનિટમાં છાપશે?', m, near(r, m, [M, 1], step=1), f'1 પ્રિન્ટર 1 પાનું {m} મિનિટમાં; બધાં સાથે ચાલે છે'

# ---------- seating
Se = T + 'seating-arrangement'

def clues_line(r, o):
    L = len(o); c = []
    for i in range(L):
        for j in range(L):
            if i == j: continue
            a, b = o[i], o[j]
            if j == i + 1: c.append((f'{a}, {b} ની તરત ડાબે છે', lambda p, a=a, b=b: p.index(b) - p.index(a) == 1))
            if j - i == 2: c.append((f'{a}, {b} ની ડાબે બીજા સ્થાને છે', lambda p, a=a, b=b: p.index(b) - p.index(a) == 2))
            if j - i == 3: c.append((f'{a} અને {b} ની વચ્ચે બે જણ છે', lambda p, a=a, b=b: abs(p.index(b) - p.index(a)) == 3))
    c.append((f'{o[0]} એક છેડે છે', lambda p, a=o[0]: p.index(a) in (0, L - 1))); c.append((f'{o[-1]} જમણા છેડે છે', lambda p, a=o[-1]: p.index(a) == L - 1))
    m = r.randrange(1, L - 1); c.append((f'{o[m]} છેડે નથી', lambda p, a=o[m]: 0 < p.index(a) < L - 1)); return c

def unique(r, o, cl, perms):
    r.shuffle(cl); S = list(perms); use = []
    for t, f in cl:
        S2 = [p for p in S if f(p)]
        if len(S2) < len(S): use.append(t); S = S2
        if len(S) == 1: return use
    raise Skip

@q(Se, 'line')
def _(r):
    L = r.choice([5, 6]); o = r.sample('ABCDEFGHPQRST', L); use = unique(r, o, clues_line(r, o), permutations(sorted(o))); need(3 <= len(use) <= 5); k = r.choice(['end', 'mid', 'right', 'between'])
    t = f'{", ".join(sorted(o))} ઉત્તર તરફ મોં રાખી એક હરોળમાં બેઠા છે. ' + '. '.join(use) + '. '
    if k == 'end': return t + 'ડાબા છેડે કોણ?', o[0], r.sample(o[1:], 3), 'ડાબેથી: ' + ', '.join(o)
    if k == 'mid': i = r.randrange(1, L - 1); return t + f'ડાબેથી {["","બીજા","ત્રીજા","ચોથા","પાંચમા"][i]} સ્થાને કોણ?', o[i], r.sample([x for x in o if x != o[i]], 3), 'ડાબેથી: ' + ', '.join(o)
    if k == 'right': i = r.randrange(0, L - 1); return t + f'{o[i]} ની તરત જમણે કોણ?', o[i + 1], r.sample([x for x in o if x not in (o[i], o[i + 1])], 3), 'ડાબેથી: ' + ', '.join(o)
    i, j = sorted(r.sample(range(L), 2)); return t + f'{o[i]} અને {o[j]} ની વચ્ચે કેટલા જણ છે?', ['કોઈ નહીં', 'એક', 'બે', 'ત્રણ', 'ચાર'][j - i - 1], [x for m, x in enumerate(['કોઈ નહીં', 'એક', 'બે', 'ત્રણ', 'ચાર']) if m != j - i - 1][:3], 'ડાબેથી: ' + ', '.join(o)

@q(Se, 'circle')
def _(r):
    L = r.choice([5, 6]); o = r.sample('ABCDEFGHPQRST', L); c = []  # o in clockwise order, all face the centre: next clockwise = left
    for i in range(L):
        a, b, d = o[i], o[(i + 1) % L], o[(i + 2) % L]
        c.append((f'{b}, {a} ની તરત ડાબે છે', lambda p, a=a, b=b: (p.index(b) - p.index(a)) % L == 1)); c.append((f'{d}, {a} ની ડાબે બીજા સ્થાને છે', lambda p, a=a, d=d: (p.index(d) - p.index(a)) % L == 2)); c.append((f'{b}, {a} અને {d} ની બરાબર વચ્ચે છે', lambda p, a=a, b=b, d=d: {(p.index(a) - p.index(b)) % L, (p.index(d) - p.index(b)) % L} == {1, L - 1}))
        if L == 6: e = o[(i + 3) % L]; c.append((f'{a}, {e} ની બરાબર સામે છે', lambda p, a=a, e=e: (p.index(e) - p.index(a)) % L == 3))
    s = sorted(o); use = unique(r, o, c, [(s[0],) + p for p in permutations(s[1:])]); need(len(use) <= 5); i = r.randrange(L); k = r.choice(['L', 'R'] + (['O'] if L == 6 else [])); j = {'L': 1, 'R': -1, 'O': 3}[k]; a = o[(i + j) % L]
    return f'{", ".join(s)} કેન્દ્ર તરફ મોં રાખી ગોળ ટેબલ ફરતે બેઠા છે. ' + '. '.join(use) + f'. {o[i]} ની {dict(L="તરત ડાબે", R="તરત જમણે", O="બરાબર સામે")[k]} કોણ?', a, r.sample([x for x in o if x not in (a, o[i])], 3), 'ઘડિયાળની દિશામાં: ' + ', '.join(o) + ' (કેન્દ્ર તરફ મોં → ડાબી બાજુ ઘડિયાળની દિશામાં)'

# ---------- puzzles
Pz = T + 'puzzles'

@q(Pz, 'schedule')
def _(r):
    L = 5; o = r.sample('ABCDEFGHPQRST', L); D5 = DAYS[:5]; c = []
    for i in range(L):
        c.append((f'{o[i]} ની મીટિંગ {D5[i]}ે છે'.replace('રે', 'રે'), lambda p, a=o[i], i=i: p[i] == a)); c.append((f'{o[i]} ની મીટિંગ {D5[(i+2)%5]}ે નથી', lambda p, a=o[i], i=(i + 2) % 5: p[i] != a))
        for j in range(i + 1, L):
            c.append((f'{o[i]} ની મીટિંગ {o[j]} થી ' + ('બરાબર એક દિવસ પહેલાં છે' if j == i + 1 else 'પહેલાં છે'), (lambda p, a=o[i], b=o[j]: p.index(b) - p.index(a) == 1) if j == i + 1 else (lambda p, a=o[i], b=o[j]: p.index(a) < p.index(b))))
    use = unique(r, o, c, permutations(sorted(o))); need(3 <= len(use) <= 5 and sum('નથી' not in u and 'વારે' in u for u in use) <= 1); i = r.randrange(L)
    return f'{", ".join(sorted(o))} ની મીટિંગ સોમવારથી શુક્રવાર, રોજ એક છે. ' + '. '.join(use) + f'. {D5[i]}ે કોની મીટિંગ?', o[i], r.sample([x for x in o if x != o[i]], 3), 'સોમથી શુક્ર: ' + ', '.join(o)

@q(Pz, 'floors')
def _(r):
    L = r.choice([5, 6]); o = r.sample('ABCDEFGHPQRST', L); c = []; O = ['પહેલા', 'બીજા', 'ત્રીજા', 'ચોથા', 'પાંચમા', 'છઠ્ઠા']
    for i in range(L):
        c.append((f'{o[i]} {"બેકી" if i%2 else "એકી"} ક્રમના માળે છે', lambda p, a=o[i], m=i % 2: p.index(a) % 2 == m))
        for j in range(i + 1, L):
            if j == i + 1: c.append((f'{o[j]}, {o[i]} ની તરત ઉપર રહે છે', lambda p, a=o[i], b=o[j]: p.index(b) - p.index(a) == 1))
            else: c.append((f'{o[i]} અને {o[j]} ની વચ્ચે {["","એક","બે","ત્રણ","ચાર"][j-i-1]} માળ છે', lambda p, a=o[i], b=o[j], d=j - i: abs(p.index(b) - p.index(a)) == d)); c.append((f'{o[j]}, {o[i]} થી ઉપર રહે છે', lambda p, a=o[i], b=o[j]: p.index(a) < p.index(b)))
    use = unique(r, o, c, permutations(sorted(o))); need(3 <= len(use) <= 5); i = r.randrange(L)
    return f'{L} માળના મકાનમાં (નીચેનો માળ પહેલો) દરેક માળે એક જણ રહે છે: {", ".join(sorted(o))}. ' + '. '.join(use) + f'. {O[i]} માળે કોણ રહે છે?', o[i], r.sample([x for x in o if x != o[i]], 3), 'નીચેથી: ' + ', '.join(o)

@q(Pz, 'person-city-job')
def _(r):
    p = r.sample(['અમિત', 'બીના', 'ચિરાગ', 'દીપા', 'જય', 'નેહા'], 3); ci = r.sample(['સુરત', 'રાજકોટ', 'વડોદરા', 'ભુજ', 'જામનગર'], 3); jo = r.sample(['શિક્ષક', 'વકીલ', 'ડૉક્ટર', 'એન્જિનિયર', 'કલાર્ક'], 3); W_ = [(a, b) for a in permutations(range(3)) for b in permutations(range(3))]; c = []
    for i in range(3):
        c += [(f'{p[i]} {jo[(i+1)%3]} નથી', lambda w, i=i: w[1][i] != (i + 1) % 3), (f'{p[i]} {ci[(i+2)%3]}માં રહેતા નથી', lambda w, i=i: w[0][i] != (i + 2) % 3), (f'{jo[i]} {ci[i]}માં રહે છે', lambda w, i=i: w[0][w[1].index(i)] == i), (f'{p[i]} {jo[i]} છે', lambda w, i=i: w[1][i] == i)]
    use = unique(r, None, c, W_); need(3 <= len(use) <= 5); i = r.randrange(3); s1, s2 = ci[:], jo[:]; r.shuffle(s1); r.shuffle(s2)
    t = f'{", ".join(p)} જુદાં શહેરમાં ({", ".join(s1)}) રહે છે અને જુદો વ્યવસાય ({", ".join(s2)}) કરે છે. ' + '. '.join(use) + '. '
    if r.random() < .5: return t + f'{p[i]} ક્યાં રહે છે?', ci[i], [x for x in ci if x != ci[i]] + ['નક્કી ન થઈ શકે'], '; '.join(f'{a} – {b} – {c_}' for a, b, c_ in zip(p, ci, jo))
    return t + f'{ci[i]}માં રહેનારનો વ્યવસાય?', jo[i], [x for x in jo if x != jo[i]] + ['નક્કી ન થઈ શકે'], '; '.join(f'{a} – {b} – {c_}' for a, b, c_ in zip(p, ci, jo))

# ---------- syllogism (checked by trying every possible world)
Sl = T + 'syllogism'
WORLDS = []
REG = [x for x in product((0, 1), repeat=3) if any(x)]
for bits in range(1, 2 ** 7):
    w = [REG[i] for i in range(7) if bits >> i & 1]
    if all(any(x[k] for x in w) for k in range(3)): WORLDS.append(w)
def holds(s, w):
    q_, a, b = s
    if q_ == 'all': return all(x[b] for x in w if x[a])
    if q_ == 'no': return not any(x[a] and x[b] for x in w)
    if q_ == 'some': return any(x[a] and x[b] for x in w)
    return any(x[a] and not x[b] for x in w)

@q(Sl, 'two-statements')
def _(r):
    g = r.sample(['પુસ્તકો', 'ટેબલો', 'મકાનો', 'વાહનો', 'ફળો', 'ફૂલો', 'પ્રાણીઓ', 'પક્ષીઓ', 'રમકડાં', 'વાસણો', 'મશીનો', 'સાધનો', 'કપડાં', 'જહાજો', 'કમ્પ્યુટરો', 'શહેરો', 'ગામડાં', 'બજારો'], 3); r.shuffle(g)
    say = lambda s: {'all': 'બધાં {} {} છે', 'no': 'એક પણ {} {} નથી', 'some': 'કેટલાંક {} {} છે', 'not': 'કેટલાંક {} {} નથી'}[s[0]].format(g[s[1]], g[s[2]])
    st = [(r.choice(['all', 'some', 'no', 'all']), 0, 1), (r.choice(['all', 'some', 'no', 'all']), *r.choice([(1, 2), (2, 1)]))]; ws = [w for w in WORLDS if all(holds(s, w) for s in st)]; need(ws)
    cs = [(k, a, b) for k in ('all', 'some', 'no', 'not') for a, b in ((0, 2), (2, 0), (1, 0), (2, 1))]; c = r.sample([x for x in cs if x not in st], 2); need(c[0][1:] != c[1][1:])
    t = [all(holds(x, w) for w in ws) for x in c]; anyf = [any(holds(x, w) for w in ws) for x in c]
    if not any(t): need(not all(any(holds(x, w) for x in c) for w in ws))  # no "either I or II" case
    a = 'માત્ર I અનુસરે' if t == [1, 0] else 'માત્ર II અનુસરે' if t == [0, 1] else 'બંને અનુસરે' if all(t) else 'એકેય અનુસરતું નથી'
    if not any(t): need(r.random() < .5)
    return f'વિધાન: {say(st[0])}. {say(st[1])}.\nતારણ: I. {say(c[0])}. II. {say(c[1])}.', a, [x for x in ['માત્ર I અનુસરે', 'માત્ર II અનુસરે', 'બંને અનુસરે', 'એકેય અનુસરતું નથી'] if x != a], 'વેન આકૃતિ દોરી બધી શક્યતા તપાસો: ' + ', '.join(f'{"I" if i==0 else "II"} {"હંમેશાં સાચું" if t[i] else "દરેક વખતે સાચું નથી"}' for i in range(2))
