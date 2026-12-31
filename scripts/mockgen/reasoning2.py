from core import *
from itertools import permutations, combinations
T = 'ta-reasoning/'

# ---------- ranking
R = T + 'ranking-order'

@q(R, 'total')
def _(r):
    a, b = r.randint(7, 40), r.randint(7, 40); m = r.choice(NAMES); f = r.choice([0, 0, 4, 5, 7])
    return f'{"પાસ થયેલામાં " if f else "હરોળમાં "}{m}નો ક્રમ આગળથી {a}મો અને પાછળથી {b}મો છે.' + (f' {f} વિદ્યાર્થી નાપાસ થયા.' if f else '') + ' કુલ કેટલા?', a + b - 1 + f, near(r, a + b - 1 + f, [a + b + f, a + b + 1 + f, a + b - 1 if f else None], step=2), f'{a} + {b} − 1' + (f' + {f}' if f else '')

@q(R, 'other-end')
def _(r):
    N = r.randint(35, 110); a = r.randint(9, N - 8)
    return f'{N} વિદ્યાર્થીની હરોળમાં {r.choice(NAMES)}નો ક્રમ ડાબેથી {a}મો છે. જમણેથી ક્રમ?', f'{N-a+1}મો', near(r, N - a + 1, [N - a, N - a + 2], step=1, fmt=lambda v: f'{v}મો'), f'{N} − {a} + 1'

@q(R, 'interchange')
def _(r):
    a, b = r.randint(8, 18), r.randint(8, 18); c = r.randint(a + 4, a + 18); x, y = r.sample(NAMES, 2); N = c + b - 1; ask = r.random() < .5
    # x: a from left; y: b from right. After the swap x is c from left (= y's old place).
    old_y = c; new_y_right = N - a + 1
    if ask: return f'હરોળમાં {x} ડાબેથી {a}મા અને {y} જમણેથી {b}મા સ્થાને છે. બંને જગ્યા બદલે તો {x} ડાબેથી {c}મા સ્થાને આવે છે. હરોળમાં કુલ કેટલા?', N, near(r, N, [N + 1, a + b - 1, a + c - 1], step=1), f'{y}નું જૂનું સ્થાન: ડાબેથી {c}, જમણેથી {b} → {c} + {b} − 1'
    return f'હરોળમાં {x} ડાબેથી {a}મા અને {y} જમણેથી {b}મા સ્થાને છે. બંને જગ્યા બદલે તો {x} ડાબેથી {c}મા સ્થાને આવે છે. હવે {y} જમણેથી કયા સ્થાને?', f'{new_y_right}મા', near(r, new_y_right, [new_y_right - 1, c - a + b + 1], step=2, fmt=lambda v: f'{v}મા'), f'કુલ {N}; {N} − {a} + 1'

@q(R, 'between')
def _(r):
    N = r.randint(40, 80); a, b = r.randint(6, 18), r.randint(6, 18); g = N - a - b; need(g > 3); x, y = r.sample(NAMES, 2)
    return f'{N} લોકોની હરોળમાં {x} ડાબેથી {a}મા અને {y} જમણેથી {b}મા છે. બંનેની વચ્ચે કેટલા લોકો?', g, near(r, g, [g - 1, g + 1, g + 2], step=1), f'{N} − {a} − {b}'

@q(R, 'minimum')
def _(r):
    a, b = r.randint(12, 25), r.randint(12, 25); g = r.randint(2, 6); need(a > g + 3 and b > g + 3); x, y = r.sample(NAMES, 2)
    return f'હરોળમાં {x} ડાબેથી {a}મા, {y} જમણેથી {b}મા છે અને બંનેની વચ્ચે {g} લોકો છે. હરોળમાં ઓછામાં ઓછા કેટલા લોકો?', a + b - g - 2, near(r, a + b - g - 2, [a + b + g, a + b - g, a + b - g - 1], step=2), f'બંને એકબીજાને ઓળંગે: {a} + {b} − {g} − 2'

@q(R, 'boys-girls')
def _(r):
    g = r.choice([12, 14, 16, 18, 20, 22]); k = r.choice([2, 3]); N = g * (k + 1); a = r.randint(12, 24); b = r.randint(4, 9); need(b < a - 2 and g - b > 2); ans = N - a - (g - b); need(0 < ans < k * g)
    return f'{N} વિદ્યાર્થીના વર્ગમાં છોકરાઓ છોકરીઓથી {k} ગણા છે. {r.choice(["અમિત", "પારસ", "સાગર"])}નો ક્રમ ઉપરથી {a}મો છે અને તેની આગળ {b} છોકરી છે. તેની પાછળ કેટલા છોકરા?', ans, near(r, ans, [N - a, ans + 1, k * g - a], step=2), f'પાછળ કુલ {N-a}, તેમાં છોકરી {g-b}'

# ---------- arithmetic progression
A = T + 'arithmetic-progression'

@q(A, 'nth')
def _(r):
    a, d, k = r.randint(3, 40), r.choice([3, 4, 6, 7, 8, 9, 11, 13, -3, -4, -6]), r.randint(12, 40); t = a + (k - 1) * d
    return f'સમાંતર શ્રેણીનું પહેલું પદ {a} અને સામાન્ય તફાવત {n(d)} છે. {k}મું પદ?', n(t), near(r, t, [t + d, t - d, a + d * (k + 2)], positive=False), f'{a} + {k-1} × {"(" + n(d) + ")" if d < 0 else d}'

@q(A, 'sum')
def _(r):
    a, d, k = r.randint(2, 12), r.choice([2, 3, 4, 5, 6]), r.choice([10, 12, 15, 16, 20, 24, 25, 30]); s = k * (2 * a + (k - 1) * d) // 2
    return f'{a}, {a+d}, {a+2*d}, … ના પહેલા {k} પદનો સરવાળો?', n(s), near(r, s, [s + k * d, s - k * d, k * (2 * a + k * d) // 2]), f'{k}/2 × [2 × {a} + {k-1} × {d}]'

@q(A, 'how-many')
def _(r):
    a, d, k = r.randint(3, 25), r.randint(3, 9), r.randint(14, 45); l = a + (k - 1) * d
    return f'{a}, {a+d}, {a+2*d}, …, {l} માં કુલ કેટલાં પદ છે?', k, near(r, k, [k - 1, k + 1], step=2), f'({l} − {a}) ÷ {d} + 1'

@q(A, 'two-terms')
def _(r):
    a, d = r.randint(2, 15), r.randint(2, 9); i = r.randint(3, 6); j = i + r.randint(3, 8); k = j + r.randint(4, 12); f = lambda x: a + (x - 1) * d
    return f'સમાંતર શ્રેણીનું {i}મું પદ {f(i)} અને {j}મું પદ {f(j)} છે. {k}મું પદ?', f(k), near(r, f(k), [f(k) + d, f(k) - d, f(k) + 2 * d]), f'd = ({f(j)} − {f(i)}) ÷ {j-i} = {d}, a = {a}'

@q(A, 'multiples-count')
def _(r):
    m = r.choice([6, 7, 8, 9, 11, 12, 13]); lo, hi = r.choice([(100, 999), (10, 99), (100, 500), (200, 600), (50, 300)]); c = hi // m - (lo - 1) // m
    return f'{lo} થી {hi} સુધીમાં {m} થી ભાગી શકાય તેવી કેટલી સંખ્યા છે?', c, near(r, c, [c - 1, c + 1, hi // m]), f'{hi} ÷ {m} → {hi//m}; {lo-1} ÷ {m} → {(lo-1)//m}; બાદબાકી'

@q(A, 'multiples-sum')
def _(r):
    m = r.choice([3, 4, 5, 6, 7, 8, 9]); hi = r.choice([50, 100, 150, 200]); k = hi // m; s = m * k * (k + 1) // 2
    return f'1 થી {hi} સુધીના {m} ના બધા ગુણકનો સરવાળો?', n(s), near(r, s, [s - m * k, s + m * (k + 1), s // 2]), f'{m} × ({k} × {k+1} ÷ 2)'

@q(A, 'arithmetic-mean')
def _(r):
    d = r.randint(2, 7); m = r.randint(9, 30); k = r.choice([3, 5]); ts = [m + (i - k // 2) * d for i in range(k)]; need(ts[0] > 0); s = sum(ts); big = r.random() < .5; ans = ts[-1] if big else ts[0]
    return f'સમાંતર શ્રેણીનાં {k} ક્રમિક પદનો સરવાળો {s} અને સામાન્ય તફાવત {d} છે. {"સૌથી મોટું" if big else "સૌથી નાનું"} પદ?', ans, near(r, ans, [m, m + d, m - d], step=1), f'વચલું પદ {s} ÷ {k} = {m}'

# ---------- word order
W = T + 'word-order'
DW = ['Data Database Date Daily Dark', 'Network Netbook Nerve Neutral Never', 'Program Project Process Produce Profit', 'Computer Compute Company Compare Common', 'Secure Section Second Secret Sector', 'Server Service Series Serial Serious', 'Policy Police Polite Politics Pollution', 'Report Repeat Repair Replace Reply', 'Station Statue Status State Static', 'Control Contract Content Contact Continue', 'Transfer Transit Translate Transport Transform', 'Virtual Virtue Virus Visible Vision', 'Internet Interval Interview Interest Internal', 'Machine Macro Magnet Magic Machinery']

@q(W, 'dictionary', cap=14)
def _(r):
    ws = r.choice(DW).split(); r.shuffle(ws); so = sorted(ws, key=str.lower); seq = lambda o: ', '.join(str(ws.index(w) + 1) for w in o); a = seq(so); sw = []
    for i, j in ((0, 1), (1, 2), (3, 4), (2, 3)):
        o = so[:]; o[i], o[j] = o[j], o[i]; sw.append(seq(o))
    r.shuffle(sw)
    return 'અંગ્રેજી શબ્દકોશ (Dictionary) ના ક્રમમાં ગોઠવો: ' + ' '.join(f'{i+1}. {w}' for i, w in enumerate(ws)), a, sw, ' → '.join(so)

LG = ['બીજ, છોડ, ફૂલ, ફળ, ફળનો રસ', 'જન્મ, બાળપણ, યુવાની, પ્રૌઢાવસ્થા, વૃદ્ધાવસ્થા', 'ગામ, તાલુકો, જિલ્લો, રાજ્ય, દેશ', 'અરજી, પરીક્ષા, ઇન્ટરવ્યૂ, પસંદગી, નિમણૂક', 'Bit, Byte, Kilobyte, Megabyte, Gigabyte', 'કપાસ, સૂતર, કાપડ, ખમીસ, ગ્રાહક', 'અક્ષર, શબ્દ, વાક્ય, ફકરો, પ્રકરણ', 'ગુનો, ફરિયાદ, તપાસ, સુનાવણી, સજા', 'વાદળ, વરસાદ, નદી, ડૅમ, નહેર', 'સેકન્ડ, મિનિટ, કલાક, દિવસ, અઠવાડિયું', 'જમીન, પાયો, દીવાલ, છત, રંગકામ', 'માંદગી, ડૉક્ટર, નિદાન, દવા, સાજા થવું', 'ખેડવું, વાવવું, સિંચાઈ, લણણી, વેચાણ', 'ટેન્ડર જાહેરાત, બિડ, મૂલ્યાંકન, વર્ક ઑર્ડર, ચુકવણી', 'બિલ, સંસદમાં ચર્ચા, મતદાન, રાષ્ટ્રપતિની સંમતિ, કાયદો', 'પથ્થર, તાંબું, લોખંડ, વરાળ એન્જિન, કમ્પ્યુટર']

@q(W, 'logical', cap=16)
def _(r):
    so = r.choice(LG).split(', '); ws = so[:]; r.shuffle(ws); need(ws != so); seq = lambda o: ', '.join(str(ws.index(w) + 1) for w in o); sw = []
    for i, j in ((0, 2), (1, 3), (2, 4), (0, 4), (1, 2)):
        o = so[:]; o[i], o[j] = o[j], o[i]; sw.append(seq(o))
    r.shuffle(sw)
    return 'તાર્કિક ક્રમમાં ગોઠવો: ' + ' '.join(f'{i+1}. {w}' for i, w in enumerate(ws)), seq(so), sw, ' → '.join(so)

@q(W, 'letters-in-place')
def _(r):
    w = r.choice([x for x in WORDS if len(x) >= 6]); desc = r.random() < .3; s = sorted(w, reverse=desc); c = sum(a == b for a, b in zip(w, s)); need(len(set(w)) == len(w)); 
    return f"'{w}' ના અક્ષરોને અંગ્રેજી મૂળાક્ષરના {'ઊલટા ક્રમમાં' if desc else 'ક્રમમાં'} ગોઠવીએ, તો કેટલા અક્ષરનું સ્થાન નહીં બદલાય?", ['એક પણ નહીં', 'એક', 'બે', 'ત્રણ', 'ચાર', 'પાંચ', 'છ'][c], [x for x in ['એક', 'બે', 'ત્રણ', 'એક પણ નહીં'] if x != ['એક પણ નહીં', 'એક', 'બે', 'ત્રણ', 'ચાર', 'પાંચ', 'છ'][c]], f'{w} → {"".join(s)}'

@q(W, 'letter-pairs')
def _(r):
    w = r.choice(WORDS); c = 0; p = []
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            if abs(pos(w[i]) - pos(w[j])) == j - i: c += 1; p.append(w[i] + w[j])
    need(c <= 4); g = ['એક પણ નહીં', 'એક', 'બે', 'ત્રણ', 'ચાર']
    return f"'{w}' માં એવી કેટલી અક્ષર-જોડી છે, જેની વચ્ચે એટલા જ અક્ષર છે જેટલા અંગ્રેજી મૂળાક્ષરમાં (આગળ કે પાછળ) હોય?", g[c], [x for x in g if x != g[c]], 'જોડી: ' + (', '.join(p) if p else 'નથી')

@q(W, 'word-from-letters')
def _(r):
    from collections import Counter
    big = r.choice(['ADMINISTRATION', 'COMMUNICATION', 'GOVERNMENT', 'INFORMATION', 'DEVELOPMENT', 'ENVIRONMENT', 'TRANSPORTATION', 'DEPARTMENT', 'CONSTITUTION', 'APPLICATION'])
    pool = 'STATION MINISTER NATION MOTION ROMAN TRAIN MOTOR NORMAL FORMAT ACTION UNION COMMON MANGO METER VOTER RIVER POTTER ENTER TEMPER PARENT LOCAL TITAN CUTTER NOTICE TUITION PILOT OCEAN MONITOR TENSION POSTER DOOR TRADER RATION MOVE GREEN VENOM TOWER POINT LEMON'.split()
    ok = [w for w in pool if not Counter(w) - Counter(big)]; no = [w for w in pool if Counter(w) - Counter(big) and len(set(w) - set(big)) <= 1]; need(len(ok) >= 3 and no); a = r.choice(no); miss = ''.join((Counter(a) - Counter(big)).elements())
    return f"'{big}' ના અક્ષરોથી (દરેક અક્ષર જેટલી વાર છે એટલી જ વાર વાપરીને) કયો શબ્દ ન બને?", a, r.sample(ok, 3), f'{miss} પૂરતા નથી'

# ---------- missing number
M = T + 'missing-number'
RULES = [('a² + b²', lambda a, b: a * a + b * b), ('a × b + a', lambda a, b: a * b + a), ('a × b + a + b', lambda a, b: a * b + a + b), ('(a + b)²', lambda a, b: (a + b) ** 2), ('a² − b', lambda a, b: a * a - b), ('a³ + b', lambda a, b: a ** 3 + b), ('a² + b', lambda a, b: a * a + b), ('2a + 3b', lambda a, b: 2 * a + 3 * b), ('a × b − 1', lambda a, b: a * b - 1), ('a³ − b²', lambda a, b: a ** 3 - b * b)]

@q(M, 'pair-rule')
def _(r):
    nm, f = r.choice(RULES); ps = []
    while len(ps) < 3:
        p = (r.randint(3, 9), r.randint(2, 8))
        if p[0] != p[1] and p not in ps and f(*p) > 0: ps.append(p)
    v = [f(*p) for p in ps]
    for nm2, g in RULES:  # only one rule may fit
        need(g is f or not (g(*ps[0]) == v[0] and g(*ps[1]) == v[1]) or g(*ps[2]) == v[2])
    a, b = ps[2]
    return f'{ps[0][0]}, {ps[0][1]} → {v[0]};  {ps[1][0]}, {ps[1][1]} → {v[1]};  {a}, {b} → ?', v[2], near(r, v[2], [v[2] + a, v[2] - b, a * b]), nm

@q(M, 'matrix-row')
def _(r):
    k = r.choice(['sum', 'prod', 'mulsub', 'avg', 'diffsq']); f = {'sum': lambda a, b: a + b, 'prod': lambda a, b: a * b, 'mulsub': lambda a, b: a * b - a - b, 'avg': lambda a, b: (a + b) // 2, 'diffsq': lambda a, b: a * a - b * b}[k]; rows = []
    while len(rows) < 3:
        a, b = r.randint(4, 14), r.randint(2, 11); need(k != 'avg' or (a + b) % 2 == 0 or True)
        if k == 'avg' and (a + b) % 2: continue
        if a > b and f(a, b) > 0: rows.append((a, b, f(a, b)))
    x = rows[2][2]; t = '\n'.join('   '.join(map(str, z)) for z in rows[:2]) + f'\n{rows[2][0]}   {rows[2][1]}   ?'
    why = {'sum': 'પહેલો + બીજો = ત્રીજો', 'prod': 'પહેલો × બીજો = ત્રીજો', 'mulsub': 'ગુણાકાર − સરવાળો', 'avg': 'બંનેની સરેરાશ', 'diffsq': 'પહેલાનો વર્ગ − બીજાનો વર્ગ'}[k]
    return f'દરેક હરોળમાં એક જ નિયમ છે. ? ની જગ્યાએ શું આવે?\n{t}', x, near(r, x, [rows[2][0] + rows[2][1], x + rows[2][1], x - 1]), why

TRI = lambda x, t, l, rr, m: f'<path d="M{x+50} 12L{x+8} 88H{x+92}Z"/>' + txt(x + 50, 9, t, 13) + txt(x + 8, 104, l, 13) + txt(x + 92, 104, rr, 13) + txt(x + 50, 68, m, 15)

@q(M, 'triangle')
def _(r):
    RT = [('ત્રણેય ખૂણાનો ગુણાકાર ÷ 2', lambda a, b, c: F(a * b * c, 2)), ('ઉપરનો × (ડાબો + જમણો)', lambda a, b, c: a * (b + c)), ('ડાબો × જમણો − ઉપરનો', lambda a, b, c: b * c - a), ('ત્રણેયના વર્ગનો સરવાળો', lambda a, b, c: a * a + b * b + c * c), ('ડાબો × જમણો + ઉપરનો', lambda a, b, c: b * c + a), ('(ત્રણેયનો સરવાળો) × 2', lambda a, b, c: 2 * (a + b + c))]; nm, f = r.choice(RT); L = []
    while len(L) < 3:
        t = tuple(r.randint(2, 9) for _ in range(3))
        if F(f(*t)).denominator == 1 and f(*t) > 0 and len(set(t)) == 3: L.append(t)
    v = [int(f(*t)) for t in L]
    for _n, g in RT: need(g is f or not all(g(*t) == w for t, w in zip(L[:2], v)))
    fig = svg(320, 110, ''.join(TRI(i * 108, *L[i], v[i] if i < 2 else '?') for i in range(3)))
    return f'ત્રણેય ત્રિકોણમાં એક જ નિયમ છે. ? = કેટલા?\n(ખૂણા: ઉપર, ડાબે, જમણે)', v[2], near(r, v[2], [sum(L[2]), v[2] + L[2][0], v[2] - L[2][1]]), nm, fig

@q(M, 'letter-matrix')
def _(r):
    rows = []; ks = r.sample([2, 3, 4, 5, 6], 3)
    for k in ks: s = r.randint(1, 26 - 2 * k); rows.append([let(s), let(s + k), let(s + 2 * k)])
    a = rows[2][2]
    return f'હરોળ: ({", ".join(rows[0])}), ({", ".join(rows[1])}), ({rows[2][0]}, {rows[2][1]}, ?). ખૂટતો અક્ષર?', a, [let(pos(a) + d) for d in r.sample([-2, -1, 1, 2], 3)], '; '.join(f'+{k}' for k in ks)

@q(M, 'circle')
def _(r):
    s = r.choice([20, 24, 30, 36, 40, 50]); mode = r.choice(['sum', 'mul']); L = []
    if mode == 'sum': L = [(a, s - a) for a in r.sample(range(4, s // 2), 4)]
    else: s = r.choice([48, 60, 72, 120]); L = [(d, s // d) for d in r.sample([d for d in range(2, 12) if s % d == 0], 4)]
    import math
    pts = [p for p in L]; body = '<circle cx="90" cy="90" r="75"/>'; vals = [p[0] for p in pts] + [p[1] for p in pts]; miss = r.randrange(8); a = vals[miss]
    for i in range(8):
        t = math.pi * (i + .5) / 4; u = math.pi * i / 4; body += txt(round(90 + 52 * math.sin(t)), round(95 - 52 * math.cos(t)), '?' if i == miss else vals[i], 15) + f'<path d="M90 90L{90+75*math.sin(u):.0f} {90-75*math.cos(u):.0f}"/>'
    return 'વર્તુળમાં સામસામેની સંખ્યાઓ વચ્ચે એક જ નિયમ છે. ? = કેટલા?', a, near(r, a, [a + 2, a - 1, a + 1]), f'સામસામેનો {"સરવાળો" if mode == "sum" else "ગુણાકાર"} {s}', svg(180, 180, body)

# ---------- number series
S = T + 'number-series'
def ser(r, xs, why, extra=()):
    return ', '.join(map(n, xs[:-1])) + ', ?', n(xs[-1]), near(r, xs[-1], list(extra) + [2 * xs[-2] - xs[-3]]), why

@q(S, 'growing-difference')
def _(r):
    a, d, s = r.randint(2, 20), r.randint(2, 7), r.randint(1, 4); x = [a]
    for i in range(5): x.append(x[-1] + d + i * s)
    return ser(r, x, 'તફાવત ' + ', '.join(str(d + i * s) for i in range(5)), [x[-1] + s, x[-1] - 1])

@q(S, 'multiply-add')
def _(r):
    a, m, c = r.randint(2, 7), r.choice([2, 3]), r.choice([1, 2, 3, -1, -2]); x = [a]
    for i in range(5): x.append(x[-1] * m + c)
    need(x[1] > x[0]); return ser(r, x, f'× {m} {"+" if c > 0 else "−"} {abs(c)}', [x[-2] * m, x[-1] + 1])

@q(S, 'square-cube')
def _(r):
    p, c, s = r.choice([2, 2, 3]), r.choice([0, 1, -1, 2]), r.randint(1, 6); x = [(s + i) ** p + c for i in range(6)]; need(x[0] > 0 or c == 0)
    return ser(r, x, f'n{"²" if p == 2 else "³"}' + (f' {"+" if c > 0 else "−"} {abs(c)}' if c else '') + f', n = {s} થી', [x[-1] + 2, x[-1] - 1, (s + 6) ** p + c])

@q(S, 'two-in-one')
def _(r):
    a, b, d, e = r.randint(2, 12), r.randint(20, 50), r.randint(2, 6), r.choice([-3, -4, -5, 4, 5, 6]); x = []
    for i in range(4): x += [a + d * i, b + e * i]
    need(min(x) > 0); k = r.choice([7, 8]); y = x[:k]; f = y[-1]
    return ', '.join(map(str, y[:-1])) + ', ?', f, near(r, f, [y[-2] + d, f + 1, f - 2]), f'બે ભેગી શ્રેણી: +{d} અને {"+" if e > 0 else "−"}{abs(e)}'

@q(S, 'n-n-plus')
def _(r):
    s = r.randint(1, 8); k = r.choice(['n(n+1)', 'n(n+2)', 'n³−n', 'n³+n']); f = {'n(n+1)': lambda i: i * (i + 1), 'n(n+2)': lambda i: i * (i + 2), 'n³−n': lambda i: i ** 3 - i, 'n³+n': lambda i: i ** 3 + i}[k]; s = max(s, 2); x = [f(s + i) for i in range(6)]
    return ser(r, x, k + f', n = {s} થી', [x[-1] + s, x[-1] - 2])

@q(S, 'growing-multiplier')
def _(r):
    a = r.choice([1, 2, 3, 4, 5]); h = r.choice([0, 1]); x = [F(a) * (4 if h else 1)]; ms = [F(1, 2) + i * F(1, 2) for i in range(1, 6)] if h else [1, 2, 3, 4, 5]
    for m in ms: x.append(x[-1] * m)
    need(all(v.denominator <= 2 for v in x)); x = x if h else x[1:]
    return ser(r, x, '× ' + ', '.join(n(m) for m in (ms if h else ms[1:])), [x[-2] * ms[-2], x[-1] + x[-2]])

@q(S, 'primes')
def _(r):
    P = [p for p in range(2, 120) if all(p % i for i in range(2, p))]; s = r.randint(0, 16); k = r.choice(['p', 'gap', 'sq'])
    if k == 'p': x = P[s:s + 6]; return ser(r, x, 'ક્રમિક અવિભાજ્ય સંખ્યા', [x[-1] + 2, x[-1] - 2])
    if k == 'sq': s = s % 5; x = [p * p for p in P[s:s + 5]]; return ser(r, x, 'અવિભાજ્ય સંખ્યાના વર્ગ', [(P[s + 4] - 1) ** 2, (P[s + 4] - 2) ** 2])
    a = r.randint(3, 30); x = [a]; 
    for p in P[:5]: x.append(x[-1] + p)
    return ser(r, x, 'તફાવત 2, 3, 5, 7, 11', [x[-1] - 2, x[-1] + 2])

@q(S, 'wrong-term')
def _(r):
    k = r.choice(['ap', 'gp', 'sq', 'cube', 'grow']); s = r.randint(2, 7)
    x = {'ap': [s + 7 * i for i in range(7)], 'gp': [s * 2 ** i for i in range(7)], 'sq': [(s + i) ** 2 for i in range(7)], 'cube': [(s // 2 + 1 + i) ** 3 for i in range(6)], 'grow': [s + i * (i + 1) for i in range(7)]}[k]
    i = r.randint(2, len(x) - 2); w = x[i] + r.choice([-3, -2, 2, 3, 4]); y = x[:]; y[i] = w; need(len(set(y)) == len(y)); 
    why = {'ap': 'દરેક વખતે +7', 'gp': 'દરેક વખતે × 2', 'sq': 'પૂર્ણ વર્ગ', 'cube': 'પૂર્ણ ઘન', 'grow': 'તફાવત 2, 4, 6, 8 …'}[k]
    return 'શ્રેણીમાં ખોટી સંખ્યા કઈ?\n' + ', '.join(map(n, y)), n(w), [n(v) for v in r.sample([v for v in y[1:] if v != w], 3)], f'{why}; સાચી {n(x[i])}'

@q(S, 'fibonacci-like')
def _(r):
    a, b = r.randint(1, 8), r.randint(2, 12); c = r.choice([0, 0, 1, 2]); x = [a, b]
    for i in range(5): x.append(x[-1] + x[-2] + c)
    return ser(r, x, 'આગલી બે સંખ્યાનો સરવાળો' + (f' + {c}' if c else ''), [x[-1] + 2, x[-1] - 3])

@q(S, 'alternate-operation')
def _(r):
    a, m, c = r.randint(3, 9), 2, r.randint(2, 6); sub = r.random() < .5; x = [a]
    for i in range(6): x.append(x[-1] * 2 if i % 2 == 0 else x[-1] + (-c if sub else c))
    need(min(x) > 0 and len(set(x)) == 7); return ser(r, x, f'વારાફરતી × 2, {"−" if sub else "+"} {c}', [x[-2] * 2, x[-1] + c])

# ---------- letter series
L = T + 'letter-series'

@q(L, 'triples')
def _(r):
    s = [r.randint(1, 26) for _ in range(3)]; d = [r.choice([1, 2, 3, 4, -1, -2, -3]) for _ in range(3)]; g = lambda i: ''.join(let(s[k] + d[k] * i) for k in range(3)); a = g(4)
    return ', '.join(g(i) for i in range(4)) + ', ?', a, [let(pos(a[0]) + 1) + a[1:], a[0] + let(pos(a[1]) - 1) + a[2], a[:2] + let(pos(a[2]) + 1)], 'અક્ષર પ્રમાણે ' + ', '.join(f'{"+" if x > 0 else "−"}{abs(x)}' for x in d)

@q(L, 'single-growing')
def _(r):
    s, d = r.randint(1, 26), r.randint(1, 4); x = [s]; back = r.random() < .3
    for i in range(5): x.append(x[-1] + (-(d + i) if back else d + i))
    a = let(x[-1]); return ', '.join(let(v) for v in x[:-1]) + ', ?', a, [let(x[-1] + k) for k in r.sample([-2, -1, 1, 2, 3], 3)], ('−' if back else '+') + ', '.join(str(d + i) for i in range(5))

@q(L, 'alphanumeric')
def _(r):
    s, d, a, e = r.randint(1, 26), r.randint(1, 4), r.randint(2, 9), r.randint(2, 6); sq = r.random() < .4; v = (lambda i: (a + i) ** 2) if sq else (lambda i: a + e * i * 1 + i * (i - 1) // 2); g = lambda i: let(s + d * i) + str(v(i)); x = g(4)
    return ', '.join(g(i) for i in range(4)) + ', ?', x, [x[0] + str(v(4) + 1), let(pos(x[0]) + 1) + x[1:], x[0] + str(v(4) - 2)], f'અક્ષર +{d}; સંખ્યા ' + ', '.join(str(v(i)) for i in range(5))

@q(L, 'fill-pattern')
def _(r):
    p = r.choice(['abc', 'aab', 'abb', 'abcc', 'aabb', 'abca', 'abcd', 'aabc', 'abbc']); k = 12 // len(p) if len(p) > 3 else 4; s = p * k; g = sorted(r.sample(range(2, len(s)), 4)); a = ''.join(s[i] for i in g); sh = ''.join('_' if i in g else c for i, c in enumerate(s)); w = set()
    ls = sorted(set(p))
    def fits(ans):  # any shorter period that also fits would make the question unclear
        t = list(sh); 
        for i, c in zip(g, ans): t[i] = c
        return any(len(t) % q_ == 0 and all(t[i] == t[i % q_] for i in range(len(t))) for q_ in range(2, len(t) // 2 + 1))
    from itertools import product
    al = [''.join(z) for z in product(ls, repeat=4)]; need(sum(map(fits, al)) == 1); w = [z for z in al if z != a and sum(x != y for x, y in zip(z, a)) <= 2]; need(len(w) >= 3)
    return f'ખાલી જગ્યા પૂરો: {sh}', a, r.sample(w, 3), f"'{p}' વારંવાર આવે છે"

@q(L, 'position')
def _(r):
    if r.random() < .5:
        a, b = r.randint(7, 20), r.randint(2, 6); d = r.choice(['જમણે', 'ડાબે']); p = 26 - a + 1; x = p + b if d == 'જમણે' else p - b; need(1 <= x <= 26)
        return f'અંગ્રેજી મૂળાક્ષરમાં જમણી બાજુથી {a}મા અક્ષરની {d} {b}મો અક્ષર કયો?', let(x), [let(x + 1), let(x - 1), let(a + b if d == 'જમણે' else a - b + 26)] + [let(x + 2)], f'જમણેથી {a}મો = ડાબેથી {p}મો; પછી {"+" if d=="જમણે" else "−"}{b}'
    a, b = r.randint(3, 10), r.randint(14, 24); need((a + b) % 2 == 0); x = (a + b) // 2
    return f'અંગ્રેજી મૂળાક્ષરમાં {let(a)} અને {let(b)} ની બરાબર વચ્ચે કયો અક્ષર છે?', let(x), [let(x - 1), let(x + 1), let(x + 2)], f'({a} + {b}) ÷ 2 = {x}'

@q(L, 'pairs-opposite')
def _(r):
    s, d = r.randint(1, 5), r.choice([1, 2, 3]); g = lambda i: let(s + d * i) + let(27 - s - d * i); need(s + 4 * d <= 26); a = g(4)
    return ', '.join(g(i) for i in range(4)) + ', ?', a, [a[::-1], a[0] + let(pos(a[1]) + 1), let(pos(a[0]) + 1) + a[1]], f'પહેલો +{d}; બીજો તેનો સામેનો અક્ષર (સરવાળો 27)'

# ---------- analogy
N = T + 'analogy'

@q(N, 'number')
def _(r):
    nm, f = r.choice([('n²', lambda x: x * x), ('n² + 1', lambda x: x * x + 1), ('n² − 1', lambda x: x * x - 1), ('n³', lambda x: x ** 3), ('n³ − 1', lambda x: x ** 3 - 1), ('n³ + 1', lambda x: x ** 3 + 1), ('n(n + 1)', lambda x: x * (x + 1)), ('n² + n + 1', lambda x: x * x + x + 1), ('2n² ', lambda x: 2 * x * x), ('n³ − n', lambda x: x ** 3 - x)]); a, b = r.sample(range(4, 14), 2)
    return f'{a} : {n(f(a))} :: {b} : ?', n(f(b)), near(r, f(b), [b * b + b, f(b) + b, F(b * f(a), a)] if F(b * f(a), a).denominator == 1 else [f(b) + b, f(b) - 2]), nm.strip()

@q(N, 'letters')
def _(r):
    a, b = r.sample(WORDS, 2); a, b = a[:4], b[:4]; k = r.choice(['s', 'rev', 'opp']); d = r.choice([2, 3, -2]); f = {'s': lambda w: shift(w, d), 'rev': lambda w: w[::-1], 'opp': lambda w: ''.join(let(27 - pos(c)) for c in w)}[k]; need(f(a) != a)
    return f'{a} : {f(a)} :: {b} : ?', f(b), [shift(f(b), 1), shift(f(b), -1), f(b)[1:] + f(b)[0], shift(f(b), 2)], {'s': f'દરેક અક્ષર {"+" if d>0 else "−"}{abs(d)}', 'rev': 'અક્ષર ઊલટા ક્રમમાં', 'opp': 'સામેનો અક્ષર (27 − ક્રમ)'}[k]

@q(N, 'digit-rule')
def _(r):
    nm, f = r.choice([('અંકોના વર્ગનો સરવાળો', lambda x: sum(int(c) ** 2 for c in str(x))), ('અંકોનો ગુણાકાર', lambda x: int(str(x)[0]) * int(str(x)[1])), ('સંખ્યા + અંકોનો સરવાળો', lambda x: x + sum(map(int, str(x)))), ('અંક ઊલટાવો', lambda x: int(str(x)[::-1])), ('અંકોના ઘનનો સરવાળો', lambda x: sum(int(c) ** 3 for c in str(x)))]); a, b, c = r.sample([x for x in range(23, 97) if x % 10 > 1 and x % 11], 3)
    return f'સરખો સંબંધ: {a} : {f(a)} :: {c} : {f(c)} :: {b} : ?', f(b), near(r, f(b), [f(b) + 2, f(b) - 1, b + 9]), nm

bank(N, 'words', [(f'{a} : {b} :: {c} : ?', d, w, y) for a, b, c, d, w, y in [
 ('ડૉક્ટર', 'હૉસ્પિટલ', 'શિક્ષક', 'શાળા', ['પુસ્તક', 'વિદ્યાર્થી', 'બ્લૅકબોર્ડ'], 'વ્યક્તિ : કામનું સ્થળ'), ('કલમ', 'લખવું', 'છરી', 'કાપવું', ['ધાર', 'રસોડું', 'લોખંડ'], 'સાધન : કામ'), ('ઘડિયાળ', 'સમય', 'થર્મોમીટર', 'તાપમાન', ['ગરમી', 'તાવ', 'પારો'], 'સાધન : શું માપે'), ('કિલોગ્રામ', 'વજન', 'લિટર', 'કદ', ['લંબાઈ', 'દૂધ', 'ઘનતા'], 'એકમ : રાશિ'), ('ગાય', 'વાછરડું', 'ઘોડી', 'વછેરું', ['બચ્ચું', 'લવારું', 'પાડું'], 'પ્રાણી : બચ્ચું'), ('જાપાન', 'યેન', 'બાંગ્લાદેશ', 'ટકા', ['રૂપિયો', 'દીનાર', 'યુઆન'], 'દેશ : ચલણ'), ('ગુજરાત', 'ગાંધીનગર', 'મધ્ય પ્રદેશ', 'ભોપાલ', ['ઇન્દોર', 'રાયપુર', 'લખનઉ'], 'રાજ્ય : રાજધાની'), ('કવિ', 'કવિતા', 'શિલ્પી', 'મૂર્તિ', ['પથ્થર', 'હથોડી', 'મંદિર'], 'સર્જક : સર્જન'), ('પ્રકાશ', 'અંધકાર', 'ઉદય', 'અસ્ત', ['સૂર્ય', 'સવાર', 'તેજ'], 'વિરોધી શબ્દ'), ('કીબોર્ડ', 'ઇનપુટ', 'પ્રિન્ટર', 'આઉટપુટ', ['કાગળ', 'સ્ટોરેજ', 'પ્રોસેસિંગ'], 'ઉપકરણ : કામનો પ્રકાર'), ('ભૂકંપ', 'રિક્ટર', 'ધ્વનિ', 'ડેસિબલ', ['હર્ટ્ઝ', 'વોલ્ટ', 'મીટર'], 'ઘટના : માપનો એકમ'), ('પક્ષી', 'પાંખ', 'માછલી', 'મીનપક્ષ (Fin)', ['પાણી', 'પૂંછડી', 'ભીંગડું'], 'પ્રાણી : હલનચલનનું અંગ'), ('વકીલ', 'અસીલ', 'ડૉક્ટર', 'દર્દી', ['દવા', 'નર્સ', 'હૉસ્પિટલ'], 'વ્યવસાયી : સેવા લેનાર'), ('ઘઉં', 'લોટ', 'દૂધ', 'દહીં', ['ગાય', 'ડેરી', 'પાણી'], 'કાચી વસ્તુ : બનતી વસ્તુ'), ('ત્રિકોણ', '3', 'ષટ્કોણ', '6', ['5', '8', '7'], 'આકાર : બાજુ'), ('Router', 'Network', 'CPU', 'Computer', ['Keyboard', 'Software', 'Internet'], 'ભાગ : આખી વ્યવસ્થા'), ('પુસ્તક', 'પ્રકાશક', 'ફિલ્મ', 'નિર્માતા', ['અભિનેતા', 'થિયેટર', 'દર્શક'], 'કૃતિ : બહાર પાડનાર'), ('હૃદય', 'Cardiologist', 'આંખ', 'Ophthalmologist', ['Dentist', 'Neurologist', 'Dermatologist'], 'અંગ : નિષ્ણાત'), ('નદી', 'ડૅમ', 'વાહનવ્યવહાર', 'સિગ્નલ', ['રસ્તો', 'વાહન', 'પોલીસ ચોકી'], 'પ્રવાહ : તેને રોકનાર/નિયમન'), ('Kilobyte', 'Megabyte', 'મીટર', 'કિલોમીટર', ['સેન્ટિમીટર', 'મિલિમીટર', 'કિલોગ્રામ'], 'નાનો એકમ : તેનાથી આશરે 1000 ગણો')]])

# ---------- odd one out
O = T + 'odd-one-out'

@q(O, 'numbers')
def _(r):
    P = lambda x: x > 1 and all(x % i for i in range(2, int(x ** .5) + 1)); sq = lambda x: int(x ** .5 + .5) ** 2 == x; cu = lambda x: round(x ** (1 / 3)) ** 3 == x
    k = r.choice(['prime', 'sq', 'cube', 'm7', 'digsum', 'm13'])
    f, why = {'prime': (P, 'બાકી અવિભાજ્ય'), 'sq': (sq, 'બાકી પૂર્ણ વર્ગ'), 'cube': (cu, 'બાકી પૂર્ણ ઘન'), 'm7': (lambda x: x % 7 == 0, 'બાકી 7 ના ગુણક'), 'digsum': (lambda x: sum(map(int, str(x))) == 11, 'બાકીના અંકોનો સરવાળો 11'), 'm13': (lambda x: x % 13 == 0, 'બાકી 13 ના ગુણક')}[k]
    rng = range(8, 1400) if k == 'cube' else range(30, 400) if k in ('sq', 'digsum') else range(30, 170); good = r.sample([x for x in rng if f(x)], 3); par = {x % 2 for x in good}; b = r.choice([x for x in rng if not f(x) and min(good) - 20 <= x <= max(good) + 20 and x % 2 in par and len(str(x)) in {len(str(g)) for g in good} and (k == 'prime' or not P(x))])
    if k != 'prime': need(not all(map(P, good)))
    return 'જુદી પડતી સંખ્યા કઈ?', n(b), [n(g) for g in good], why

@q(O, 'pairs')
def _(r):
    nm, f = r.choice([('n : n²', lambda x: x * x), ('n : n³', lambda x: x ** 3), ('n : n² + 1', lambda x: x * x + 1), ('n : n² − n', lambda x: x * x - x), ('n : 7n', lambda x: 7 * x)]); a = r.sample(range(4, 15), 4); p = [f'{x} : {n(f(x))}' for x in a[:3]]; w = f(a[3]) + r.choice([-2, 2, 3, -3])
    return 'જુદી પડતી જોડી કઈ?', f'{a[3]} : {n(w)}', p, f'બાકીમાં {nm}'

@q(O, 'letters')
def _(r):
    d = r.choice([(1, 2), (2, 2), (2, 3), (3, 3), (1, 3), (4, 4), (-2, -2)]); g = lambda s, d: let(s) + let(s + d[0]) + let(s + d[0] + d[1]); st = r.sample(range(1, 27), 4); w = g(st[3], (d[0], d[1] + r.choice([1, -1, 2])))
    return 'જુદો પડતો અક્ષર-સમૂહ કયો?', w, [g(s, d) for s in st[:3]], f'બાકીમાં {"+" if d[0]>0 else "−"}{abs(d[0])}, {"+" if d[1]>0 else "−"}{abs(d[1])}'

bank(O, 'words', [('જુદો પડતો શબ્દ કયો?', a, w, y) for a, w, y in [('ટમેટું', ['બટાટું', 'ગાજર', 'મૂળો'], 'બાકી જમીનની અંદર થાય'), ('ચામાચીડિયું', ['કાગડો', 'પોપટ', 'મોર'], 'સસ્તન પ્રાણી; બાકી પક્ષી'), ('ચંદ્ર', ['પૃથ્વી', 'મંગળ', 'શુક્ર'], 'ઉપગ્રહ; બાકી ગ્રહ'), ('પારો', ['લોખંડ', 'તાંબું', 'ઍલ્યુમિનિયમ'], 'સામાન્ય તાપમાને પ્રવાહી ધાતુ'), ('મોનિટર', ['માઉસ', 'કીબોર્ડ', 'સ્કેનર'], 'આઉટપુટ; બાકી ઇનપુટ'), ('Windows', ['MS Word', 'Excel', 'PowerPoint'], 'ઑપરેટિંગ સિસ્ટમ; બાકી એપ્લિકેશન'), ('લિટર', ['મીટર', 'ઇંચ', 'કિલોમીટર'], 'કદનો એકમ; બાકી લંબાઈના'), ('હાર્મોનિયમ', ['સિતાર', 'ગિટાર', 'વાયોલિન'], 'બાકી તારવાળાં વાદ્ય'), ('ચેન્નઈ', ['ઇન્દોર', 'સુરત', 'નાગપુર'], 'રાજ્યની રાજધાની; બાકી નહીં'), ('ત્રિકોણ', ['ચોરસ', 'લંબચોરસ', 'સમલંબ'], '3 બાજુ; બાકી 4 બાજુ'), ('ઑક્સિજન', ['પાણી', 'મીઠું', 'કાર્બન ડાયોક્સાઇડ'], 'તત્વ; બાકી સંયોજન'), ('જૂન', ['જાન્યુઆરી', 'માર્ચ', 'જુલાઈ'], '30 દિવસ; બાકી 31'), ('SQL Server', ['Router', 'Switch', 'Hub'], 'સોફ્ટવેર; બાકી નેટવર્ક ઉપકરણ'), ('કબડ્ડી', ['ક્રિકેટ', 'હૉકી', 'ટેનિસ'], 'સાધન વગરની રમત')]])

# ---------- dice and cube
K = T + 'dice-cube'

@q(K, 'opposite-by-views')
def _(r):
    f = r.sample(range(1, 7), 6); opp = {f[0]: f[1], f[1]: f[0], f[2]: f[3], f[3]: f[2], f[4]: f[5], f[5]: f[4]}
    com = f[0]; a, b, c, d = f[2], f[4], f[3], f[5]; v1 = [com, a, b]; v2 = [com, c, d]; r.shuffle(v1); r.shuffle(v2)
    # one common face: its opposite is the number in neither view
    return f'એક પાસાની બે સ્થિતિમાં દેખાતી ત્રણ બાજુ: ({", ".join(map(str, v1))}) અને ({", ".join(map(str, v2))}). {com} ની સામેની બાજુ પર કયો અંક?', f[1], [a, c, b, d], f'સામાન્ય અંક {com}; બંનેમાં ન દેખાતો અંક {f[1]} તેની સામે'

@q(K, 'opposite-two-common')
def _(r):
    f = r.sample('ABCDEF', 6); v1 = [f[0], f[2], f[4]]; v2 = [f[0], f[2], f[5]]; r.shuffle(v1); r.shuffle(v2)
    return f'એક ઘનની બે સ્થિતિમાં દેખાતા અક્ષર: ({", ".join(v1)}) અને ({", ".join(v2)}). {f[4]} ની સામે કયો અક્ષર?', f[5], [f[0], f[2], f[1]], f'બે અક્ષર {f[0]}, {f[2]} સામાન્ય → બાકીના {f[4]} અને {f[5]} સામસામે'

@q(K, 'standard-dice')
def _(r):
    if r.random() < .5:
        k = r.randint(2, 6); t = r.randint(k, 6 * k - 3); need(7 * k - t > 0); return f'{k} સામાન્ય પાસા (સામસામેનો સરવાળો 7) ટેબલ પર છે. ઉપરના અંકોનો સરવાળો {t} છે. નીચેના અંકોનો સરવાળો?', 7 * k - t, near(r, 7 * k - t, [6 * k - t, 7 * k, t], step=1), f'7 × {k} − {t}'
    a, b = r.sample(range(1, 7), 2); need(a + b != 7); s = 21 - a - b
    return f'સામાન્ય પાસાની બે અડીને આવેલી બાજુ પર {a} અને {b} છે. તેમની સામેની બાજુઓના અંકોનો ગુણાકાર?', (7 - a) * (7 - b), near(r, (7 - a) * (7 - b), [a * b, 14 - a - b], step=1), f'{7-a} × {7-b}'

@q(K, 'painted-cube')
def _(r):
    s, c = r.choice([(6, 1), (8, 2), (12, 3), (10, 2), (12, 2), (15, 3), (4, 1), (20, 4), (18, 3), (21, 3)]); m = s // c; k = r.choice([0, 1, 2, 3]); v = {3: 8, 2: 12 * (m - 2), 1: 6 * (m - 2) ** 2, 0: (m - 2) ** 3}
    return f'{s} cm બાજુના ઘનની બધી સપાટી રંગી {c} cm ના નાના ઘન કાપ્યા. {["એક પણ બાજુ રંગાયેલી ન હોય", "બરાબર એક બાજુ રંગાયેલી હોય", "બરાબર બે બાજુ રંગાયેલી હોય", "ત્રણ બાજુ રંગાયેલી હોય"][k]} તેવા નાના ઘન કેટલા?', v[k], near(r, v[k], [v[x] for x in (0, 1, 2, 3) if x != k] + [m ** 3]), f'એક ધાર પર {m} ઘન; ' + {3: 'ખૂણા 8', 2: f'12 × ({m} − 2)', 1: f'6 × ({m} − 2)²', 0: f'({m} − 2)³'}[k]

@q(K, 'net')
def _(r):
    f = r.sample('PQRSTU', 6); # cross net: row of four, one above and one below the second
    fig = svg(170, 130, ''.join(f'<rect x="{x}" y="{y}" width="38" height="38"/>' + txt(x + 19, y + 25, c, 16) for c, (x, y) in zip(f, [(6, 46), (44, 46), (82, 46), (120, 46), (44, 8), (44, 84)])))
    o = {f[0]: f[2], f[2]: f[0], f[1]: f[3], f[3]: f[1], f[4]: f[5], f[5]: f[4]}; a = r.choice(f)
    return f'આ જાળ (Net) વાળીને ઘન બનાવીએ, તો {a} ની સામે કયો અક્ષર આવે?', o[a], r.sample([x for x in f if x not in (a, o[a])], 3), 'સીધી હરોળમાં એક છોડીને; બાજુના બે એકબીજાની સામે', fig

@q(K, 'cube-count')
def _(r):
    a, b, c = r.choice([(4, 3, 2), (6, 4, 2), (5, 4, 3), (8, 6, 4), (6, 5, 3), (10, 8, 6), (9, 6, 3), (12, 8, 4)]); s = r.choice([1, 2]) if all(x % 2 == 0 for x in (a, b, c)) else 1
    t = (a * b * c) // s ** 3; return f'{a} × {b} × {c} cm ના લંબઘનમાંથી {s} cm બાજુના કેટલા ઘન કપાય?', t, near(r, t, [a * b * c // s if s > 1 else a * b, 2 * (a * b + b * c + a * c)]), f'{a//s} × {b//s} × {c//s}'
