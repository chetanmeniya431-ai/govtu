from core import *
from maths1 import T, p_, cm, pc, whole, fac, fs
import math
sg = lambda v: '+' if v >= 0 else '−'
def pol(*c, x='x'):
    """Coefficients (highest power first) as text: 2x² − 5x + 3."""
    o = ''; d = len(c) - 1
    for i, a in enumerate(c):
        if a == 0: continue
        e = d - i; m = abs(a); t = ('' if m == 1 and e else n(F(m)) if F(m).denominator == 1 else fr(m)) + (x if e else '') + (p_(e) if e > 1 else '')
        o += (f' {sg(a)} ' if o else '−' if a < 0 else '') + t
    return o or '0'
br = lambda a, b=None, x='x': f'({pol(1, a, x=x)})' if b is None else f'({pol(a, b, x=x)})'
srt = lambda k: f'√{k}'
def surd(a, k):  # a√k
    return n(F(a)) if k == 1 else ('' if a == 1 else fr(a) if F(a).denominator > 1 else str(a)) + f'√{k}'

# ---------- brackets and expansions
B = T + 'brackets-expansions'
@q(B, 'open-brackets')
def _(r):
    a, b, c, d, e = [r.randint(2, 9) for _ in range(5)]; v = (a - (b - (c - 1)), -d) # ax − [bx − {cx − (x − d)}]
    return f'{a}x − [{b}x − {{{c}x − (x − {d})}}] = ?', pol(a - b + c - 1, d), [pol(a - b + c - 1, -d), pol(a - b - c + 1, d), pol(a - b + c + 1, -d), pol(a - b + c + 1, d)], 'અંદરથી ખોલો; આગળ − હોય તો બધાં ચિહ્ન ઊલટાં'
@q(B, 'square')
def _(r):
    a, b = r.randint(2, 9), r.randint(1, 9); m = r.choice([1, -1]); v = pol(a * a, 2 * a * b * m, b * b); return f'({a}x {sg(m)} {b})² = ?', v, [pol(a * a, a * b * m, b * b), pol(a * a, 0, b * b * m), pol(a * a, -2 * a * b * m, b * b), pol(a * a, 2 * a * b * m, -b * b)], '(a ± b)² = a² ± 2ab + b²'
@q(B, 'sum-product')
def _(r):
    a, b = r.sample(range(2, 12), 2); s, p = a + b, a * b; k = r.choice(['s2', 'c3', 'd2', 'diff']); x = {'s2': ('a² + b²', a * a + b * b, '(a + b)² − 2ab'), 'c3': ('a³ + b³', a ** 3 + b ** 3, '(a + b)³ − 3ab(a + b)'), 'd2': ('(a − b)²', (a - b) ** 2, '(a + b)² − 4ab'), 'diff': ('a − b (a > b)', abs(a - b), '√((a + b)² − 4ab)')}[k]; return f'a + b = {s} અને ab = {p} હોય, તો {x[0]} = ?', n(x[1]), near(r, x[1], [s * s, s * s - p, s ** 3 - 3 * p] if k != 'diff' else [s - 1]), x[2]
@q(B, 'x-plus-inverse')
def _(r):
    a = r.randint(3, 12); k = r.choice(['p2', 'm2', 'p3', 'p4', 'm3', 'back'])
    if k == 'back': return f'x² + 1/x² = {a*a-2} (x > 0) હોય, તો x + 1/x = ?', a, near(r, a, [a * a, a + 2], step=1), f'√({a*a-2} + 2)'
    x = {'p2': ('+', 'x² + 1/x²', a * a - 2, 'વર્ગ − 2'), 'm2': ('−', 'x² + 1/x²', a * a + 2, 'વર્ગ + 2'), 'p3': ('+', 'x³ + 1/x³', a ** 3 - 3 * a, 'ઘન − 3 × કિંમત'), 'm3': ('−', 'x³ − 1/x³', a ** 3 + 3 * a, 'ઘન + 3 × કિંમત'), 'p4': ('+', 'x⁴ + 1/x⁴', (a * a - 2) ** 2 - 2, 'બે વાર: વર્ગ − 2')}[k]; return f'x {x[0]} 1/x = {a} હોય, તો {x[1]} = ?', n(x[2]), near(r, x[2], [a * a, a * a + 2 if k == 'p2' else a * a - 2, a ** 3 if '3' in k else None]), x[3]
@q(B, 'mental')
def _(r):
    b = r.choice([50, 100, 200, 300, 500, 1000]); x, y = r.randint(1, 9), r.randint(1, 9); k = r.choice(['pm', 'pp', 'sq', 'd']); 
    if k == 'pm': return f'{n(b+x)} × {n(b-x)} = ?', n(b * b - x * x), near(r, b * b - x * x, [b * b + x * x, b * b - 2 * x, b * b - x]), f'{n(b)}² − {x}²'
    if k == 'pp': b = r.choice([100, 200, 1000]); return f'{n(b+x)} × {n(b+y)} = ?', n((b + x) * (b + y)), near(r, (b + x) * (b + y), [b * b + (x + y) * b + x + y, b * b + x * y]), f'{n(b)}² + {n(b)} × {x+y} + {x*y}'
    if k == 'sq': m = r.choice([1, -1]); return f'{n(b+m*x)}² = ?', n((b + m * x) ** 2), near(r, (b + m * x) ** 2, [b * b + m * b * x + x * x, b * b + x * x]), f'{n(b)}² {sg(m)} 2 × {n(b)} × {x} + {x*x}'
    a, c = r.randint(20, 99), r.randint(11, 60); need(a > c); return f'{a}² − {c}² = ?', n(a * a - c * c), near(r, a * a - c * c, [(a - c) ** 2]), f'{a+c} × {a-c}'
@q(B, 'three-terms')
def _(r):
    a, b, c = r.sample(range(1, 10), 3); s = a + b + c; p = a * b + b * c + c * a; q2 = a * a + b * b + c * c; k = r.choice([0, 1, 2]); f = '(a + b + c)² = a² + b² + c² + 2(ab + bc + ca)'
    if k == 0: return f'a + b + c = {s} અને ab + bc + ca = {p} હોય, તો a² + b² + c² = ?', q2, near(r, q2, [s * s, s * s - p]), f
    if k == 1: return f'a + b + c = {s} અને a² + b² + c² = {q2} હોય, તો ab + bc + ca = ?', p, near(r, p, [s * s - q2]), f
    return f'a + b + c = 0 અને abc = {a*b} હોય, તો a³ + b³ + c³ = ?', 3 * a * b, near(r, 3 * a * b, [a * b, (a * b) ** 3 if a * b < 6 else 9 * a * b]), 'a + b + c = 0 → a³ + b³ + c³ = 3abc'
@q(B, 'binomial')
def _(r):
    m = r.choice([4, 5, 6, 7, 8]); k = r.choice(['coef', 'terms', 'sum', 'mid']); C = lambda n_, i: math.factorial(n_) // math.factorial(i) // math.factorial(n_ - i); i = r.randint(1, m - 1)
    if k == 'coef': return f'(a + b){p_(m)} ના વિસ્તરણમાં a{p_(m-i) if m-i>1 else ""}b{p_(i) if i>1 else ""} નો સહગુણક?', C(m, i), near(r, C(m, i), [m * i, C(m, i - 1), C(m + 1, i)], step=1), f'{m}C{i}'
    if k == 'terms': m = r.randint(5, 25); return f'(x + y){p_(m)} ના વિસ્તરણમાં કેટલાં પદ?', m + 1, near(r, m + 1, [m, 2 * m], step=1), 'n + 1'
    if k == 'sum': return f'(1 + x){p_(m)} ના બધા સહગુણકનો સરવાળો?', 2 ** m, near(r, 2 ** m, [2 * m, 2 ** (m - 1), m * m]), f'x = 1 મૂકો: 2{p_(m)}'
    m = r.choice([4, 6, 8]); return f'(a + b){p_(m)} ના વચલા પદનો સહગુણક?', C(m, m // 2), near(r, C(m, m // 2), [C(m, m // 2 - 1), 2 ** m // 2], step=2), f'{m}C{m//2}'

# ---------- roots and surds
S = T + 'roots-surds'
@q(S, 'decimal-root')
def _(r):
    a = r.randint(6, 35); k = r.choice([2, 2, 3]); d = r.choice([1, 2]); 
    if k == 3: a = r.randint(3, 15); need(a % 10)
    x = F(a ** k, 10 ** (d * k)); s = f'{int(a**k)}'.rjust(d * k + 1, '0'); t = (s[:-d * k] + '.' + s[-d * k:]); need(not t.endswith('0')); v = lambda e: format(float(F(a, 10 ** e)), 'f').rstrip('0').rstrip('.'); return f'{"√" if k == 2 else "∛"}{t} = ?', v(d), [v(d + 1), v(d - 1), v(d + 2), format(float(F(a + 1, 10 ** d)), 'f').rstrip('0').rstrip('.')], f'{"√" if k==2 else "∛"}{n(a**k)} = {a}; પોઇન્ટ પછી {d*k} ÷ {k} = {d} અંક'
@q(S, 'big-root')
def _(r):
    k = r.choice([2, 2, 3]); a = r.randint(31, 99) if k == 2 else r.randint(11, 49); need(a % 10); return f'{"√" if k==2 else "∛"}{n(a**k)} = ?', a, near(r, a, [a // 10 * 10 + (10 - a % 10), a + 10, a - 10], step=10), 'છેલ્લા અંક અને બાકીના ભાગ પરથી'
@q(S, 'make-square')
def _(r):
    k = r.choice([2, 2, 3]); sq = r.choice([4, 9, 16, 25, 36] if k == 2 else [8, 27]); m = r.choice([2, 3, 5, 6, 7, 10, 11, 14, 15] if k == 2 else [2, 3, 5, 4, 9]); x = sq * m; f = fac(x); mul = r.random() < .5; v = 1
    for p, e in f.items():
        if e % k: v *= p ** ((k - e % k) if mul else e % k)
    need(1 < v < x); return f'{x} ને નાનામાં નાની કઈ સંખ્યાથી {"ગુણવાથી" if mul else "ભાગવાથી"} પૂર્ણ {"વર્ગ" if k==2 else "ઘન"} મળે?', v, near(r, v, [m, 2 * v, sq], step=1), f'{x} = {fs(f)}'
@q(S, 'nested')
def _(r):
    a = r.randint(3, 12); pl = r.random() < .5; x = a * (a - 1); return f'√({x} {"+" if pl else "−"} √({x} {"+" if pl else "−"} √({x} {"+" if pl else "−"} …))) = ?', a if pl else a - 1, near(r, a if pl else a - 1, [a - 1 if pl else a, x // 2], step=1), f'{x} = {a-1} × {a}; {"+ → મોટી" if pl else "− → નાની"}'
@q(S, 'nested-finite')
def _(r):
    a, b, c = r.randint(3, 12), r.randint(2, 12), r.randint(5, 15); x = a * a - b; y = b * b - c; need(x > 0 and y > 0 and True); z = c * c; return f'√({x} + √({y} + √{z})) = ?', a, near(r, a, [b, a * a], step=1), f'√{z} = {c}; √{y+c} = {b}; √{x+b} = {a}'
@q(S, 'simplify')
def _(r):
    k = r.choice([2, 3, 5, 6, 7]); a, b, c = r.sample(range(2, 10), 3); need(a + b - c != 0); v = a + b - c; need(v > 0); return f'√{a*a*k} + √{b*b*k} − √{c*c*k} = ?', surd(v, k), [surd(v + 1, k), surd(a + b + c, k), surd(v, k * 2) if k != 2 else surd(v, 6), srt(abs(a * a + b * b - c * c) * k)], f'{surd(a,k)} + {surd(b,k)} − {surd(c,k)}'
@q(S, 'rationalise')
def _(r):
    b = r.randint(1, 9); a = b + r.choice([1, 2, 3, 4, 5]); d = a - b; f = lambda x: str(int(x ** .5)) if int(x ** .5) ** 2 == x else f'√{x}'; need(not (f(a).isdigit() and f(b).isdigit())); k = r.choice([1, d]); pl = r.random() < .5; o, i = ('+', '−') if pl else ('−', '+'); den = F(k, d); v = f'{f(a)} {i} {f(b)}' if den == 1 else f'({f(a)} {i} {f(b)})/{den.denominator}'; return f'{k} ÷ ({f(a)} {o} {f(b)}) = ?', v, [v.replace(i, o, 1), f'({f(a)} {i} {f(b)})/{d+1}', f'({f(a)} {o} {f(b)})/{a+b}', f'{f(a+b)}'], f'{f(a)} {i} {f(b)} થી ગુણો; નીચે {a} − {b} = {d}'
@q(S, 'compare-surds')
def _(r):
    a = r.sample([(2, 7), (3, 3), (2, 5), (4, 2), (3, 2), (2, 11), (5, 2), (2, 6), (3, 5), (2, 13), (4, 3), (6, 1)], 4); val = lambda x: x[0] ** 2 * x[1]; need(len({val(x) for x in a}) == 4); big = r.random() < .5; v = (max if big else min)(a, key=val); return f'સૌથી {"મોટી" if big else "નાની"} સંખ્યા કઈ?', surd(*v), [surd(*x) for x in a if x != v], 'વર્ગ કરો: ' + ', '.join(f'{surd(*x)} → {val(x)}' for x in a)

# ---------- exponents
E = T + 'exponents'
@q(E, 'fraction-power')
def _(r):
    b, k = r.choice([(2, 3), (2, 4), (2, 5), (2, 6), (3, 3), (3, 4), (3, 5), (5, 3), (4, 3), (5, 4), (6, 3), (7, 3)]); m = r.randint(2, k - 1) if k > 2 else 2; ng = r.random() < .4; g = gcd(m, k); v = F(b) ** (-m if ng else m); need(v <= 1300 and v >= F(1, 1300)); return f'({b**k})^({"−" if ng else ""}{m//g}/{k//g}) = ?', fr(v), [fr(x) for x in (1 / v, F(b) ** (m + 1), F(b * m), F(b ** k * m, k), F(b) ** (m - 1))], f'({b}{p_(k)})^({"−" if ng else ""}{m//g}/{k//g}) = {b}{p_(-m if ng else m)}'
@q(E, 'solve')
def _(r):
    b = r.choice([2, 3, 5]); x = r.randint(1, 7); a, c = r.randint(1, 3), r.randint(-3, 5); e = a * x + c; need(1 <= e <= (9 if b == 2 else 6 if b == 3 else 4)); return f'{b}^({pol(a, c)}) = {n(b**e)} હોય, તો x = ?', x, near(r, x, [e, x + 1], step=1), f'{n(b**e)} = {b}{p_(e)} → {pol(a,c)} = {e}'
@q(E, 'laws')
def _(r):
    b = r.choice([2, 3, 5, 7]); a, c, d = r.randint(3, 9), r.randint(2, 7), r.randint(2, 9); e = a + c - d; need(-3 <= e <= 6 and e != 0); v = F(b) ** e; return f'{b}{p_(a)} × {b}{p_(c)} ÷ {b}{p_(d)} = ?', fr(v), [fr(x) for x in (F(b) ** (e + 1), F(b) ** (e - 1), F(b) ** (-e), F(b * e) if e > 0 else F(1))], f'ઘાત {a} + {c} − {d} = {n(e)}'
@q(E, 'same-base-sum')
def _(r):
    b = r.choice([2, 3, 5]); m = r.randint(4, 12); k = r.choice([1, 2, 3]); t = r.random() < .5
    if t: v = F(b ** k - 1); return f'({b}{p_(m+k)} − {b}{p_(m)}) ÷ {b}{p_(m)} = ?', n(v), near(r, v, [F(b ** k), F(k), F(b ** k + 1)], step=1), f'{b}{p_(m)} સામાન્ય: {b}{p_(k)} − 1'
    v = F(b ** k + 1); return f'{b}{p_(m+k)} + {b}{p_(m)} = {b}{p_(m)} × ?', n(v), near(r, v, [F(b ** k), F(b ** k - 1), F(k + 1)], step=1), f'{b}{p_(k)} + 1'
@q(E, 'compare')
def _(r):
    g = r.choice([10, 12, 15, 20, 25]); a = r.sample([(2, 6), (3, 4), (5, 3), (7, 2), (2, 7), (6, 2), (3, 5), (4, 3), (10, 2), (9, 2)], 4); val = lambda x: x[0] ** x[1]; need(len({val(x) for x in a}) == 4); big = r.random() < .6; v = (max if big else min)(a, key=val); s = lambda x: f'{x[0]}{p_(x[1]*g)}'; return f'સૌથી {"મોટી" if big else "નાની"} સંખ્યા કઈ?', s(v), [s(x) for x in a if x != v], f'ઘાત {g} સામાન્ય: ' + ', '.join(str(val(x)) for x in a)
@q(E, 'zero-negative')
def _(r):
    a, b, c = r.randint(2, 6), r.randint(2, 5), r.randint(3, 99); v = F(1) + F(1, a) ** -b * 1; k = r.choice([0, 1, 2])
    if k == 0: w = a ** b + 1; return f'{c}⁰ + (1/{a})⁻{p_(b)} = ?', w, near(r, w, [w - 1, F(1, a ** b) and w + 1, a * b + 1]), f'1 + {a}{p_(b)}'
    if k == 1: x = F(a, b); need(x != 1 and x.denominator > 1); v = 1 / x ** 2; return f'({fr(x)})⁻² = ?', fr(v), [fr(z) for z in (x ** 2, -x ** 2, 2 / x, 1 / x)], f'ઊલટાવો: ({fr(1/x)})²'
    v = F(1, a) + F(1, b); need(a != b); return f'{a}⁻¹ + {b}⁻¹ = ?', fr(v), [fr(z) for z in (F(1, a + b), F(1, a * b), 1 / v, v / 2)], f'1/{a} + 1/{b}'
@q(E, 'exponent-equation-chain')
def _(r):
    b = r.choice([2, 3, 5, 10]); x, y = r.randint(3, 8), r.randint(1, 5); need(x > y and x * y > 0); s, d = x + y, x - y; return f'{b}^(x + y) = {b}{p_(s)} અને {b}^(x − y) = {b}{p_(d)} હોય, તો xy = ?', x * y, near(r, x * y, [s * d, s], step=2), f'x + y = {s}, x − y = {d} → {x}, {y}'

# ---------- polynomials
Po = T + 'polynomials-factorisation'
@q(Po, 'remainder')
def _(r):
    c = [r.choice([1, 1, 2]), r.randint(-6, 6), r.randint(-7, 7), r.randint(-9, 9)]; a = r.choice([1, 2, 3, -1, -2]); f = lambda x: ((c[0] * x + c[1]) * x + c[2]) * x + c[3]; v = f(a); need(abs(v) < 60 and c[3]); return f'{pol(*c)} ને {br(-a)} વડે ભાગતાં શેષ?', n(v), near(r, v, [f(-a), v + 2, c[3]], step=2, positive=False), f'x = {n(a)} મૂકો'
@q(Po, 'factor')
def _(r):
    p, a, s, b = r.choice([1, 1, 2, 3]), r.randint(-7, 7), 1, r.randint(-7, 7); need(a and b and gcd(p, a) == 1 and a != b); f = lambda p, a, s, b: br(p, a) + br(s, b); return f'{pol(p, a+p*b, a*b)} ના અવયવ?', f(p, a, s, b), [f(p, -a, s, -b), f(p, -a, s, b), f(p, a, s, -b), f(p, b, s, a)], f'ગુણાકાર {n(p*a*b)}, સરવાળો {n(a+p*b)} → {n(a)}, {n(p*b)}'
@q(Po, 'find-k')
def _(r):
    a, b = r.choice([1, 2, 3, -1, -2]), r.randint(-6, 6); need(b and b != a); s, p = a + b, a * b; return f'{br(-a)} એ x² + kx {sg(p)} {abs(p)} નો અવયવ હોય, તો k = ?', n(-s), near(r, -s, [s, -s + 1, b], step=1, positive=False), f'x = {n(a)} મૂકતાં 0'
@q(Po, 'sum-product')
def _(r):
    a = r.choice([1, 2, 3, 4, 5]); b, c = r.choice([x for x in range(-11, 12) if x]), r.choice([x for x in range(-9, 10) if x]); k = r.random() < .5; v = F(-b, a) if k else F(c, a); return f'{pol(a, b, c)} નાં શૂન્યોનો {"સરવાળો" if k else "ગુણાકાર"}?', fr(v).replace('-', '−'), [fr(x).replace('-', '−') for x in (-v, F(c, a) if k else F(-b, a), 1 / v, v + 1)], '−b/a' if k else 'c/a'
@q(Po, 'alpha-beta')
def _(r):
    a, b = r.sample(range(1, 10), 2); s, p = a + b, a * b; k = r.choice(['sq', 'inv', 'diff', 'cube']); v, w = {'sq': (F(s * s - 2 * p), '(α + β)² − 2αβ'), 'inv': (F(s, p), '(α + β) ÷ αβ'), 'diff': (F((a - b) ** 2), '(α + β)² − 4αβ'), 'cube': (F(a ** 3 + b ** 3), '(α + β)³ − 3αβ(α + β)')}[k]; t = {'sq': 'α² + β²', 'inv': '1/α + 1/β', 'diff': '(α − β)²', 'cube': 'α³ + β³'}[k]; return f'x² − {s}x + {p} નાં શૂન્ય α, β હોય, તો {t} = ?', fr(v), [fr(x) for x in (F(s * s), F(p, s), F(s * s + 2 * p), F(s * s - p), v + 2, v + 1) if x != v], w
@q(Po, 'form-from-zeros')
def _(r):
    a, b = r.choice([x for x in range(-7, 8) if x]), r.choice([x for x in range(-7, 8) if x]); need(a != b and a + b); f = lambda s, p: pol(1, -s, p); return f'જેનાં શૂન્ય {n(a)} અને {n(b)} હોય તે દ્વિઘાત બહુપદી?', f(a + b, a * b), [f(-a - b, a * b), f(a + b, -a * b), f(-a - b, -a * b), f(a * b, a + b)], 'x² − (સરવાળો)x + (ગુણાકાર)'
bank(Po, 'names', [('x³ − 4x + 7 ની ઘાત કેટલી?', 3, [1, 2, 7], 'સૌથી મોટી ઘાત'), ('કઈ અભિવ્યક્તિ બહુપદી નથી?', '√x + 3', ['x² + 3', '√3 x + 1', '7'], 'x ની ઘાત ½ થઈ જાય'), ('દ્વિઘાત બહુપદીનાં વધુમાં વધુ કેટલાં શૂન્ય હોય?', 2, [1, 3, 'અનંત'], 'ઘાત જેટલાં'), ('બહુપદીનો આલેખ x-અક્ષને 3 બિંદુમાં છેદે છે. વાસ્તવિક શૂન્ય કેટલાં?', 3, [1, 2, 0], 'છેદબિંદુ જેટલાં'), ('p(x) = 5 (અચળ) ની ઘાત?', 0, [1, 5, 'વ્યાખ્યાયિત નથી'], '5 = 5x⁰'), ('x³ − 3x² + 5x − 3 નો એક અવયવ કયો?', '(x − 1)', ['(x + 1)', '(x − 2)', '(x + 3)'], 'સહગુણકનો સરવાળો 0'), ('x⁴ − 16 ના વાસ્તવિક અવયવ કયા?', '(x² + 4)(x + 2)(x − 2)', ['(x² − 4)²', '(x + 2)²(x − 2)²', '(x² + 4)²'], '(x² + 4)(x² − 4)'), ('ax + ay + bx + by ના અવયવ?', '(a + b)(x + y)', ['(a + x)(b + y)', '(a + y)(b + x)', 'ab(x + y)'], 'જૂથ: a(x + y) + b(x + y)'), ('ત્રિઘાત બહુપદી 2x³ − 6x² + 5x − 7 નાં શૂન્યોનો સરવાળો?', 3, ['−3', '7/2', '5/2'], '−b/a = 6/2')])

# ---------- linear equations
L = T + 'linear-equations'
@q(L, 'solve')
def _(r):
    x, y = r.randint(1, 12), r.randint(1, 12); a, b, c, d = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6), r.randint(1, 6); m = r.choice([1, -1]); need(a * d * m - b * c and x != y); e = lambda a, b: f'{pol(a, 0)[:]} {sg(b)} {"" if abs(b)==1 else abs(b)}y'; k = r.choice(['x', 'y', 'x + y']); v = {'x': x, 'y': y, 'x + y': x + y}[k]; return f'{e(a, b)} = {a*x+b*y} અને {e(c, m*d)} = {n(c*x+m*d*y)} હોય, તો {k} = ?', v, near(r, v, [y if k == 'x' else x, x + y if k != 'x + y' else x * y], step=1), f'x = {x}, y = {y}; બંનેમાં મૂકી ચકાસો'
@q(L, 'solution-type')
def _(r):
    a, b, c = r.randint(1, 5), r.choice([-4, -3, -2, 1, 2, 3, 4]), r.randint(2, 9); m = r.choice([2, 3, 4]); k = r.choice([0, 1, 2]); y = lambda b: f'{sg(b)} {"" if abs(b)==1 else abs(b)}y'; A, B_, C = (m * a, m * b, m * c) if k == 0 else (m * a, m * b, m * c + r.randint(1, 5)) if k == 1 else (m * a, m * b + 1 or 3, m * c); need(B_); O = ['અનંત ઉકેલ', 'એક પણ ઉકેલ નહીં', 'એક જ ઉકેલ']; need(k != 2 or a * B_ != b * A); return f'{pol(a, 0)} {y(b)} = {c} અને {pol(A, 0)} {y(B_)} = {C} ને કેટલા ઉકેલ છે?', O[k], [o for o in O if o != O[k]] + ['બરાબર બે ઉકેલ'], ['ત્રણેય ગુણોત્તર સરખા', 'x, y ના ગુણોત્તર સરખા, સંખ્યાનો જુદો (સમાંતર)', 'x, y ના ગુણોત્તર જુદા (છેદે)'][k]
@q(L, 'find-k')
def _(r):
    a, b, m = r.randint(1, 6), r.randint(1, 7), r.choice([2, 3, 4, 5]); c = r.randint(2, 9); inf = r.random() < .5; d = m * c if inf else m * c + r.randint(1, 4); y = lambda b: f'{"" if b==1 else b}y'; return f'{pol(a, 0)} + {y(b)} = {c} અને {pol(m*a, 0)} + ky = {d} ને {"અનંત ઉકેલ હોય" if inf else "ઉકેલ ન હોય"}, તો k = ?', m * b, near(r, m * b, [b, m, m * b + 1], step=1), f'x {m} ગણો → y પણ {m} ગણો'
@q(L, 'two-digit')
def _(r):
    a, b = r.randint(1, 8), r.randint(1, 9); need(b > a); s, d = a + b, 9 * (b - a); up = r.random() < .5; v = 10 * a + b if up else 10 * b + a; return f'બે અંકની સંખ્યાના અંકોનો સરવાળો {s} છે. અંક ઊલટાવતાં સંખ્યા {d} {"વધે" if up else "ઘટે"} છે. મૂળ સંખ્યા?', v, near(r, v, [int(str(v)[::-1]) if v % 10 else None, v + 9, v - 9], step=9), f'અંકોનો ફરક {d} ÷ 9 = {b-a}'
@q(L, 'price-pair')
def _(r):
    x, y = r.randrange(5, 60, 5), r.randrange(5, 60, 5); a, b, c, d = [r.randint(1, 6) for _ in range(4)]; need(a * d != b * c and x != y); p, q_ = r.choice([('પેન', 'નોટ'), ('સફરજન', 'કેળાં'), ('ચા', 'કૉફી'), ('ખુરશી', 'સ્ટૂલ')]); u = 10 if p == 'ખુરશી' else 1; return f'{a} {p} અને {b} {q_} ના {rs((a*x+b*y)*u)}; {c} {p} અને {d} {q_} ના {rs((c*x+d*y)*u)}. એક {p} ની કિંમત?', rs(x * u), near(r, x * u, [y * u, (x + 5) * u], step=5 * u, fmt=rs), f'{p} {rs(x*u)}, {q_} {rs(y*u)}'
@q(L, 'fraction')
def _(r):
    a, b = r.randint(1, 9), r.randint(2, 12); need(a < b and gcd(a, b) == 1); i, j = r.randint(1, 3), r.randint(1, 3); u, v = F(a + i, b + i), F(a - 1, b - 1) if a > 1 else None; need(v and v > 0 and u != v); return f'એક અપૂર્ણાંકના અંશ અને છેદ બંનેમાં {i} ઉમેરતાં {fr(u)} અને બંનેમાંથી 1 બાદ કરતાં {fr(v)} થાય છે. અપૂર્ણાંક?', f'{a}/{b}', [f'{a+1}/{b+1}', f'{a}/{b+1}', f'{a+1}/{b}', f'{a}/{b+2}'], f'({a} + {i})/({b} + {i}) = {fr(u)}'

# ---------- quadratic equations
Q = T + 'quadratic-equations'
rt = lambda a, b: f'{fr(a)} અને {fr(b)}'.replace('-', '−')
@q(Q, 'roots')
def _(r):
    p = r.choice([1, 1, 2, 3]); a, b = r.choice([x for x in range(-9, 10) if x]), r.choice([x for x in range(-9, 10) if x]); need(a != b and gcd(p, a) == 1); x, y = F(a, p), F(b); need(x != -y); return f'{pol(p, -(a+p*b), a*b)} = 0 નાં બીજ?', rt(x, y), [rt(-x, -y), rt(-x, y), rt(x, -y), rt(x + 1, y)], f'{br(p, -a)}{br(-b)} = 0'
@q(Q, 'nature')
def _(r):
    a, b, c = r.randint(1, 4), r.randint(-9, 9), r.randint(1, 9); D = b * b - 4 * a * c; O = ['બે જુદાં વાસ્તવિક', 'બે સરખાં વાસ્તવિક', 'વાસ્તવિક બીજ નથી']; t = r.choice([0, 1, 2]); need((D > 0, D == 0, D < 0)[t] and b); return f'{pol(a, b, c)} = 0 નાં બીજ કેવાં છે?', O[t], [o for o in O if o != O[t]] + ['ફક્ત એક જ બીજ શૂન્ય'], f'D = {b*b} − {4*a*c} = {n(D)}'
@q(Q, 'equal-roots')
def _(r):
    a, m = r.choice([1, 1, 4, 9]), r.randint(2, 9); s = int(a ** .5); b = 2 * s * m; k = r.random() < .5
    if k: return f'{pol(a, -b)[:-0 or None]}'.replace(pol(a, -b), f'{"" if a==1 else a}x² − {b}x + k = 0 નાં બીજ સરખાં હોય, તો k = ?'), m * m, near(r, m * m, [m, b, 2 * m * m], step=2), f'{b*b} − {4*a}k = 0'
    return f'{"" if a==1 else a}x² + kx + {m*m} = 0 નાં બીજ સરખાં હોય, તો k ની ધન કિંમત?', b, near(r, b, [m, b // 2, m * m], step=2), f'k² = 4 × {a} × {m*m}'
@q(Q, 'form')
def _(r):
    a, b = r.choice([x for x in range(-9, 10) if x]), r.choice([x for x in range(-9, 10) if x]); need(a != b and a + b); f = lambda s, p: pol(1, -s, p) + ' = 0'; return f'જેનાં બીજ {n(a)} અને {n(b)} હોય તે સમીકરણ?', f(a + b, a * b), [f(-a - b, a * b), f(a + b, -a * b), f(-a - b, -a * b), f(a * b, a + b)], 'x² − (સરવાળો)x + (ગુણાકાર) = 0'
@q(Q, 'word')
def _(r):
    k = r.choice(['cons', 'rect', 'inv', 'sumsq']); a = r.randint(6, 20)
    if k == 'cons': return f'બે ક્રમિક ધન સંખ્યાનો ગુણાકાર {a*(a+1)} છે. મોટી સંખ્યા?', a + 1, near(r, a + 1, [a, a + 2], step=1), f'{a} × {a+1}'
    if k == 'rect': d = r.randint(2, 9); return f'લંબચોરસની લંબાઈ પહોળાઈથી {d} m વધુ અને ક્ષેત્રફળ {a*(a+d)} m² છે. પહોળાઈ?', f'{a} m', near(r, a, [a + d], step=1, fmt=cm('m')), f'w(w + {d}) = {a*(a+d)}'
    if k == 'inv': a = r.randint(2, 9); v = F(a * a + 1, a); return f'એક ધન પૂર્ણાંક અને તેના વ્યસ્તનો સરવાળો {fr(v)} છે. સંખ્યા?', a, near(r, a, [a * a, a + 1], step=1), f'{a} + 1/{a}'
    b = a + r.randint(1, 5); return f'બે ધન સંખ્યાનો તફાવત {b-a} અને વર્ગનો સરવાળો {a*a+b*b} છે. તેમનો ગુણાકાર?', a * b, near(r, a * b, [a * b * 2, a + b]), f'({a*a+b*b} − {(b-a)**2}) ÷ 2'
@q(Q, 'speed-word')
def _(r):
    u = r.choice([20, 30, 40, 50, 60, 75]); d = r.choice([5, 10, 15, 20, 25]); D = r.randrange(100, 901, 50); t = F(D, u) - F(D, u + d); need(t in (1, 2, F(1, 2), 3)); return f'ટ્રેન {D} km જાય છે. ઝડપ {d} km/h વધુ હોત, તો {n(t)} કલાક ઓછો લાગત. મૂળ ઝડપ?', f'{u} km/h', near(r, u, [u + d, u - d], step=5, fmt=cm('km/h')), f'{n(F(D,u))} કલાક અને {n(F(D,u+d))} કલાક' if F(D, u).denominator < 9 and '/' not in n(F(D, u)) else f'{D}/{u} − {D}/{u+d} = {n(t)}'
@q(Q, 'compare')
def _(r):
    a, b, c, d = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.randint(1, 9); need(a < b and c < d); O = ['x > y', 'x < y', 'x ≥ y', 'x ≤ y', 'સંબંધ નક્કી ન થાય']; v = O[0] if a > d else O[1] if b < c else O[2] if a == d else O[3] if b == c else O[4]; need(v != O[4] or r.random() < .4); return f'{pol(1, -(a+b), a*b)} = 0 અને {pol(1, -(c+d), c*d, x="y")} = 0. x અને y નો સંબંધ?', v, r.sample([o for o in O if o != v and not ({o, v} == {'x > y', 'x ≥ y'} and False)], 3), f'x = {a}, {b}; y = {c}, {d}'
@q(Q, 'min-max')
def _(r):
    h, k = r.randint(1, 6), r.randint(1, 12); up = r.random() < .6; t = pol(1, -2 * h, h * h + k) if up else pol(-1, 2 * h, k - h * h); need(k != h * h); return f'{t} ની {"ન્યૂનતમ" if up else "મહત્તમ"} કિંમત?', k, near(r, k, [h, h * h + k], step=1), f'x = {h} મૂકો'

# ---------- area
A2 = T + 'mensuration-2d'; c2 = cm('cm²'); c1 = cm('cm')
@q(A2, 'rect-square')
def _(r):
    k = r.choice(['pa', 'diag', 'wire', 'sq']); a, b = r.randint(8, 40), r.randint(5, 25); need(a > b)
    if k == 'pa': return f'લંબચોરસની પરિમિતિ {2*(a+b)} cm અને લંબાઈ {a} cm છે. ક્ષેત્રફળ?', c2(a * b), near(r, a * b, [a * (2 * (a + b) - a), 2 * a * b], fmt=c2), f'પહોળાઈ {a+b} − {a} = {b}'
    if k == 'diag': x, y, h = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]); m = r.choice([1, 2, 3]); return f'લંબચોરસની લંબાઈ {y*m} cm અને વિકર્ણ {h*m} cm છે. ક્ષેત્રફળ?', c2(x * y * m * m), near(r, x * y * m * m, [y * h * m * m, 2 * (x + y) * m], fmt=c2), f'પહોળાઈ √({h*m}² − {y*m}²) = {x*m}'
    if k == 'wire': s = r.choice([11, 22, 33, 44]); R = 4 * s * 7 // 44; need(4 * s * 7 % 44 == 0 and R % 7 == 0); return f'{s} cm બાજુના ચોરસના તારને વાળી વર્તુળ બનાવ્યું. વર્તુળનું ક્ષેત્રફળ? (π = 22/7)', c2(22 * R * R // 7), near(r, 22 * R * R // 7, [s * s], fmt=c2), f'પરિઘ {4*s} → r = {R}'
    d = r.choice([6, 8, 10, 12, 14, 16, 20]); return f'ચોરસનો વિકર્ણ {d} cm છે. ક્ષેત્રફળ?', c2(d * d // 2), near(r, d * d // 2, [d * d, 2 * d], fmt=c2), 'વિકર્ણ² ÷ 2'
@q(A2, 'triangle')
def _(r):
    k = r.choice(['heron', 'eq', 'right', 'base']); 
    if k == 'heron': a, b, c = r.choice([(13, 14, 15), (5, 12, 13), (9, 10, 17), (7, 15, 20), (10, 13, 13), (10, 17, 21), (8, 15, 17), (13, 20, 21), (17, 25, 28)]); s = F(a + b + c, 2); v = int(math.isqrt(int(s * (s - a) * (s - b) * (s - c)))) ; return f'{a}, {b}, {c} cm બાજુના ત્રિકોણનું ક્ષેત્રફળ?', c2(v), near(r, v, [a * b // 2 if a * b // 2 != v else None, b * c // 2], fmt=c2), f's = {n(s)}; √(s(s−a)(s−b)(s−c))'
    if k == 'eq': a = r.choice([4, 6, 8, 10, 12, 14, 16]); g = lambda x: surd(x, 3) + ' cm²'; return f'{a} cm બાજુના સમબાજુ ત્રિકોણનું ક્ષેત્રફળ?', g(a * a // 4), [g(a * a // 2), g(a), g(a * a), g(a * a // 4 + 3)], '√3/4 × બાજુ²'
    if k == 'right': x, y, h = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (9, 12, 15), (7, 24, 25)]); return f'કાટકોણ ત્રિકોણનો કર્ણ {h} cm અને એક બાજુ {x} cm છે. ક્ષેત્રફળ?', c2(x * y // 2), near(r, x * y // 2, [x * h // 2, x * y], fmt=c2), f'બીજી બાજુ {y}; ½ × {x} × {y}'
    b, h = r.randrange(6, 31, 2), r.randint(5, 20); return f'ત્રિકોણનું ક્ષેત્રફળ {b*h//2} cm² અને પાયો {b} cm છે. ઊંચાઈ?', c1(h), near(r, h, [F(h, 2), F(2 * h)], step=1, fmt=c1), f'2 × {b*h//2} ÷ {b}'
@q(A2, 'path')
def _(r):
    a, b, w = r.randrange(20, 81, 5), r.randrange(15, 61, 5), r.choice([1, 2, 2.5, 3, 5]); w = F(w).limit_denominator(2); need(a > b); k = r.choice(['out', 'in', 'cross']); v = {'out': (a + 2 * w) * (b + 2 * w) - a * b, 'in': a * b - (a - 2 * w) * (b - 2 * w), 'cross': (a + b - w) * w}[k]; t = {'out': f'ફરતે બહાર {n(w)} m પહોળો રસ્તો', 'in': f'અંદરની બાજુ ફરતે {n(w)} m પહોળો રસ્તો', 'cross': f'વચ્ચેથી બાજુઓને સમાંતર બે {n(w)} m પહોળા, એકબીજાને છેદતા રસ્તા'}[k]; return f'{a} m × {b} m ના બગીચામાં {t} છે. રસ્તાનું ક્ષેત્રફળ?', cm('m²')(v), near(r, v, [2 * (a + b) * w, (a + b) * w], fmt=cm('m²')), {'out': '(l + 2w)(b + 2w) − lb', 'in': 'lb − (l − 2w)(b − 2w)', 'cross': '(l + b − w) × w'}[k]
@q(A2, 'circle')
def _(r):
    R = r.choice([7, 14, 21, 28, 35, 3.5, 10.5]); R = F(R).limit_denominator(2); k = r.choice(['c2a', 'a2c', 'semi', 'sector', 'ring']); C = 2 * F(22, 7) * R; A_ = F(22, 7) * R * R
    if k == 'c2a': return f'વર્તુળનો પરિઘ {n(C)} cm છે. ક્ષેત્રફળ? (π = 22/7)', c2(A_), near(r, A_, [C * R, A_ / 2], fmt=c2), f'r = {n(R)}'
    if k == 'a2c': return f'વર્તુળનું ક્ષેત્રફળ {n(A_)} cm² છે. પરિઘ? (π = 22/7)', c1(C), near(r, C, [C / 2, 2 * C], fmt=c1), f'r = {n(R)}'
    if k == 'semi': v = F(22, 7) * R + 2 * R; return f'{n(R)} cm ત્રિજ્યાના અર્ધવર્તુળની પરિમિતિ? (π = 22/7)', c1(v), near(r, v, [F(22, 7) * R, C], fmt=c1), 'πr + 2r'
    if k == 'sector': R = r.choice([7, 14, 21]); d = r.choice([30, 60, 90, 120, 45]); v = F(d, 360) * F(22, 7) * R * R; need(v.denominator in (1, 2, 4)); return f'{R} cm ત્રિજ્યાના વર્તુળમાં {d}° ના વૃત્તાંશ (Sector) નું ક્ષેત્રફળ? (π = 22/7)', c2(v), near(r, v, [F(d, 360) * 2 * F(22, 7) * R if (F(d, 360) * 2 * F(22, 7) * R).denominator < 5 else None, 2 * v], fmt=c2), f'{d}/360 × πr²'
    R1, R2 = r.choice([(14, 7), (21, 14), (10, 4), (17, 10), (25, 18), (13, 6), (12, 9 - 7 + 0 + 0 or 5)]); v = F(22, 7) * (R1 * R1 - R2 * R2); whole(v); return f'સમકેન્દ્રી વર્તુળોની ત્રિજ્યા {R1} cm અને {R2} cm છે. વચ્ચેના વલયનું ક્ષેત્રફળ? (π = 22/7)', c2(v), near(r, v, [F(22, 7) * (R1 - R2) ** 2 if (R1 - R2) % 7 == 0 else None], fmt=c2), 'π(R² − r²)'
@q(A2, 'wheel')
def _(r):
    d = r.choice([35, 70, 140, 42, 84, 56, 28]); k = r.choice([100, 200, 250, 500, 1000]); m = F(22 * d * k, 700); whole(m); return f'{d} cm વ્યાસનું પૈડું {k} આંટામાં કેટલા મીટર જશે? (π = 22/7)', cm('m')(m), near(r, m, [m * 2, m / 2], fmt=cm('m')), f'પરિઘ {22*d//7} cm × {k}'
@q(A2, 'quadrilaterals')
def _(r):
    k = r.choice(['rh', 'tr', 'pa', 'side']); a, b, h = r.randrange(6, 31, 2), r.randrange(8, 31, 2), r.randint(4, 15)
    if k == 'rh': return f'સમચતુર્ભુજના વિકર્ણ {a} cm અને {b} cm છે. ક્ષેત્રફળ?', c2(a * b // 2), near(r, a * b // 2, [a * b, 2 * (a + b)], fmt=c2), '½ × d₁ × d₂'
    if k == 'tr': return f'સમલંબની સમાંતર બાજુ {a} cm અને {b} cm, વચ્ચેનું અંતર {h} cm છે. ક્ષેત્રફળ?', c2((a + b) * h // 2), near(r, (a + b) * h // 2, [(a + b) * h, a * b * h // 2 if a * b * h < 3000 else None], fmt=c2), f'½ × ({a} + {b}) × {h}'
    if k == 'pa': return f'સમાંતરબાજુ ચતુષ્કોણનો પાયો {b} cm અને ક્ષેત્રફળ {b*h} cm² છે. ઊંચાઈ?', c1(h), near(r, h, [2 * h, h + 2], step=1, fmt=c1), 'ક્ષેત્રફળ ÷ પાયો'
    x, y, z = r.choice([(6, 8, 5), (12, 16, 10), (10, 24, 13), (16, 30, 17), (18, 24, 15)]); return f'સમચતુર્ભુજના વિકર્ણ {x} cm અને {y} cm છે. પરિમિતિ?', c1(4 * z), near(r, 4 * z, [x * y // 2, 2 * (x + y)], fmt=c1), f'બાજુ √({x//2}² + {y//2}²) = {z}'
@q(A2, 'percent-change')
def _(r):
    a = r.choice([10, 20, 25, 30, 40, 50]); b = r.choice([10, 20, 30, -10, -20, a]); v = F(a + b) + F(a * b, 100); need(v and b != -a); s = lambda v: f'{n(abs(F(v)))}% {"વધારો" if v>0 else "ઘટાડો"}'; t = f'ચોરસની બાજુ {a}% વધારતાં' if b == a else f'લંબચોરસની લંબાઈ {a}% વધારી પહોળાઈ {abs(b)}% {"વધારતાં" if b>0 else "ઘટાડતાં"}'; return f'{t} ક્ષેત્રફળમાં ફેરફાર?', s(v), [s(x) for x in (F(a + b) or F(5), -v, v + 5 or F(3), v - 3 or F(2)) if x != v], f'{a} {sg(b)} {abs(b)} {sg(b)} {n(F(a*abs(b),100))}'
@q(A2, 'tiles-cost')
def _(r):
    a, b = r.randint(4, 15), r.randint(3, 12); s = r.choice([20, 25, 30, 40, 50]); need(a * 100 % s == 0 and b * 100 % s == 0); v = (a * 100 // s) * (b * 100 // s); return f'{a} m × {b} m ના ઓરડામાં {s} cm બાજુની ચોરસ લાદી કેટલી જોઈએ?', n(v), near(r, v, [a * b * 100 // s], step=max(5, v // 20)), f'{a*100//s} × {b*100//s}'

# ---------- volume
V3 = T + 'mensuration-3d'; c3 = cm('cm³'); PI = F(22, 7)
@q(V3, 'cuboid')
def _(r):
    a, b, c = r.randint(5, 20), r.randint(4, 15), r.randint(2, 12); k = r.choice(['v', 's', 'h', 'd']); need(a > b > c)
    if k == 'v': return f'{a} × {b} × {c} m ની ટાંકીમાં કેટલા લિટર પાણી સમાય?', n(a * b * c * 1000), near(r, a * b * c * 1000, [a * b * c * 100, a * b * c, a * b * c * 10000]), '1 m³ = 1000 લિટર'
    if k == 's': return f'{a} × {b} × {c} cm ના લંબઘનનું કુલ પૃષ્ઠફળ?', c2(2 * (a * b + b * c + c * a)), near(r, 2 * (a * b + b * c + c * a), [a * b + b * c + c * a, a * b * c, 2 * c * (a + b)], fmt=c2), '2(lb + bh + hl)'
    if k == 'h': return f'ઓરડો {a} m લાંબો, {b} m પહોળો અને {c} m ઊંચો છે. ચાર દીવાલનું ક્ષેત્રફળ?', cm('m²')(2 * c * (a + b)), near(r, 2 * c * (a + b), [c * (a + b), 2 * (a * b + b * c + c * a)], fmt=cm('m²')), '2h(l + b)'
    x, y, z, d = r.choice([(2, 3, 6, 7), (1, 2, 2, 3), (2, 6, 9, 11), (3, 4, 12, 13), (4, 4, 7, 9), (8, 9, 12, 17), (1, 4, 8, 9), (2, 10, 11, 15)]); m = r.choice([1, 2, 3]); return f'{x*m} × {y*m} × {z*m} m ના ઓરડામાં મૂકી શકાય તેવો લાંબામાં લાંબો સળિયો?', cm('m')(d * m), near(r, d * m, [(x + y + z) * m, z * m], step=1, fmt=cm('m')), '√(l² + b² + h²)'
@q(V3, 'cube')
def _(r):
    a = r.randint(3, 15); k = r.choice(['s2v', 'v2s', 'melt', 'pct'])
    if k == 's2v': return f'ઘનનું કુલ પૃષ્ઠફળ {6*a*a} cm² છે. ઘનફળ?', c3(a ** 3), near(r, a ** 3, [6 * a, a * a], fmt=c3), f'બાજુ {a}'
    if k == 'v2s': return f'ઘનનું ઘનફળ {n(a**3)} cm³ છે. કુલ પૃષ્ઠફળ?', c2(6 * a * a), near(r, 6 * a * a, [4 * a * a, a * a], fmt=c2), f'બાજુ {a}'
    if k == 'melt': x = r.choice([1, 2, 3]); return f'{3*x}, {4*x} અને {5*x} cm બાજુના ત્રણ ઘન ઓગાળી એક ઘન બનાવ્યો. તેની બાજુ?', c1(6 * x), near(r, 6 * x, [12 * x, 5 * x + 2], step=1, fmt=c1), f'{(3*x)**3} + {(4*x)**3} + {(5*x)**3} = {(6*x)**3}'
    p, v, s = r.choice([(10, F(331, 10), 21), (20, F(728, 10), 44), (50, F(2375, 10), 125), (100, 700, 300)]); return f'ઘનની દરેક બાજુ {p}% વધારતાં ઘનફળ કેટલા ટકા વધે?', pc(F(v)), near(r, F(v), [F(3 * p), F(s), F(p)], fmt=pc), f'({n(F(100+p,100))})³ − 1'
@q(V3, 'cylinder')
def _(r):
    R, h = r.choice([7, 14, 21, 3.5]), r.randint(4, 30); R = F(R).limit_denominator(2); k = r.choice(['v', 'c', 't', 'h']); V, C, S = PI * R * R * h, 2 * PI * R * h, 2 * PI * R * (R + h); need(V.denominator <= 2)
    if k == 'h': return f'નળાકારનું ઘનફળ {n(V)} cm³ અને ત્રિજ્યા {n(R)} cm છે. ઊંચાઈ? (π = 22/7)', c1(h), near(r, h, [2 * h, F(h, 2)], step=1, fmt=c1), 'V ÷ πr²'
    v = {'v': V, 'c': C, 't': S}[k]; u = c3 if k == 'v' else c2; return f'નળાકારની ત્રિજ્યા {n(R)} cm અને ઊંચાઈ {h} cm છે. {dict(v="ઘનફળ", c="વક્ર સપાટી", t="કુલ પૃષ્ઠફળ")[k]}? (π = 22/7)', u(v), near(r, v, [V / 3 if k == 'v' and V % 3 == 0 else C / 2 if k != 'v' else 2 * V, C + V if k == 't' else 2 * v], fmt=u), dict(v='πr²h', c='2πrh', t='2πr(r + h)')[k]
@q(V3, 'cone')
def _(r):
    R, h, l = r.choice([(7, 24, 25), (3, 4, 5), (5, 12, 13), (6, 8, 10), (21, 28, 35), (8, 15, 17), (9, 12, 15), (21, 20, 29), (14, 48, 50)]); k = r.choice(['v', 'c', 'l'])
    if k == 'l': return f'શંકુની ત્રિજ્યા {R} cm અને ઊંચાઈ {h} cm છે. તિર્યક ઊંચાઈ (Slant height)?', c1(l), near(r, l, [R + h, h - R], step=1, fmt=c1), f'√({R}² + {h}²)'
    if R % 7 == 0: v = PI * R * R * h / 3 if k == 'v' else PI * R * l; need(v.denominator == 1); u = c3 if k == 'v' else c2; return f'શંકુની ત્રિજ્યા {R} cm અને ઊંચાઈ {h} cm છે. {"ઘનફળ" if k=="v" else "વક્ર સપાટી"}? (π = 22/7)', u(v), near(r, v, [3 * v if k == 'v' else PI * R * h, 2 * v], fmt=u), '⅓πr²h' if k == 'v' else f'πrl, l = {l}'
    g = lambda x, u: f'{n(F(x))}π {u}'; v = F(R * R * h, 3) if k == 'v' else F(R * l); whole(v); u = 'cm³' if k == 'v' else 'cm²'; return f'શંકુની ત્રિજ્યા {R} cm અને ઊંચાઈ {h} cm છે. {"ઘનફળ" if k=="v" else "વક્ર સપાટી"}?', g(v, u), [g(x, u) for x in (3 * v, 2 * v, v + R, F(R * h)) if x != v], '⅓πr²h' if k == 'v' else f'πrl, l = {l}'
@q(V3, 'sphere')
def _(r):
    k = r.choice(['s', 'v', 'hs', 'hv', 'small']); g = lambda x, u: f'{n(F(x))}π {u}'; R = r.choice([3, 6, 9, 12, 15]) if k in ('v', 'hv') else r.randint(3, 14)
    if k == 'small': m = r.choice([2, 3, 4, 5, 6]); s = r.choice([1, 2, 3]); return f'{m*s} cm ત્રિજ્યાના ગોળાને ઓગાળી {s} cm ત્રિજ્યાના કેટલા ગોળા બને?', m ** 3, near(r, m ** 3, [m, m * m, 4 * m], step=3), f'({m*s}/{s})³'
    t, v, w, u = {'s': ('ગોળાનું પૃષ્ઠફળ', 4 * R * R, '4πr²', 'cm²'), 'v': ('ગોળાનું ઘનફળ', F(4 * R ** 3, 3), '4/3 πr³', 'cm³'), 'hs': ('અર્ધગોળાનું કુલ પૃષ્ઠફળ', 3 * R * R, '3πr²', 'cm²'), 'hv': ('અર્ધગોળાનું ઘનફળ', F(2 * R ** 3, 3), '2/3 πr³', 'cm³')}[k]; return f'{R} cm ત્રિજ્યાના {t}?', g(v, u), [g(x, u) for x in (F(v) * 2, F(v) / 2, F(R ** 3) if u == 'cm³' else F(2 * R * R), F(v) + R) if x != v and F(x).denominator <= 2], w
@q(V3, 'recast')
def _(r):
    if r.random() < .5: R = r.choice([3, 6, 9, 12]); h = 4 * R; rr = r.choice([1, 2, 3, R]); H = F(4 * R ** 3, 3 * rr * rr); whole(H); return f'{R} cm ત્રિજ્યાના ગોળાને ઓગાળી {rr} cm ત્રિજ્યાનો નળાકાર તાર બનાવ્યો. લંબાઈ?', c1(H), near(r, H, [H * 3, H / 4], fmt=c1), f'4/3 × {R}³ = {rr}² × h'
    h = r.randint(5, 30); return f'સરખી ત્રિજ્યા અને {h*3} cm ઊંચાઈનો શંકુ પાણીથી ભરેલો છે. તે પાણી એ જ ત્રિજ્યાના નળાકારમાં રેડતાં કેટલી ઊંચાઈ સુધી આવે?', c1(h), near(r, h, [9 * h, F(3 * h, 2), 3 * h], step=2, fmt=c1), 'શંકુ = ⅓ નળાકાર'
@q(V3, 'ratio-volume')
def _(r):
    a, b = r.sample(range(1, 7), 2); need(gcd(a, b) == 1); k = r.choice(['cube', 'sphere', 'cyl']); f = lambda x, y: f'{F(x,y).numerator} : {F(x,y).denominator}'
    if k == 'cyl': c, d = r.sample(range(1, 7), 2); need(gcd(c, d) == 1); v = f(a * a * c, b * b * d); need(v != f(a * c, b * d)); return f'બે નળાકારની ત્રિજ્યા {a} : {b} અને ઊંચાઈ {c} : {d} માં છે. ઘનફળનો ગુણોત્તર?', v, [f(a * c, b * d), f(a * c * c, b * d * d), f(b * b * d, a * a * c), f(a * a * c + 1, b * b * d)], 'r² × h'
    t = 'ઘન' if k == 'cube' else 'ગોળા'; return f'બે {t}ના પૃષ્ઠફળનો ગુણોત્તર {a*a} : {b*b} છે. ઘનફળનો ગુણોત્તર?', f(a ** 3, b ** 3), [f(a, b), f(a * a, b * b), f(b ** 3, a ** 3), f(a ** 4, b ** 4)], f'બાજુ/ત્રિજ્યા {a} : {b}; ઘન કરો'

# ---------- coordinate geometry
G = T + 'coordinate-geometry'; pt = lambda x, y: f'({n(F(x))}, {n(F(y))})'
@q(G, 'distance')
def _(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]); x, y = r.randint(-6, 6), r.randint(-6, 6); a, b = r.choice([(a, b), (b, a), (-a, b), (a, -b)]); return f'{pt(x, y)} અને {pt(x+a, y+b)} વચ્ચેનું અંતર?', c, near(r, c, [abs(a) + abs(b), abs(abs(a) - abs(b))], step=1), f'√({abs(a)}² + {abs(b)}²)'
@q(G, 'midpoint')
def _(r):
    x, y, u, v = [r.randint(-9, 9) for _ in range(4)]; need((x + u) % 2 == 0 and (y + v) % 2 == 0 and (x, y) != (u, v)); m = ((x + u) // 2, (y + v) // 2)
    if r.random() < .5: return f'{pt(x, y)} અને {pt(u, v)} નું મધ્યબિંદુ?', pt(*m), [pt(x + u, y + v), pt(m[0] + 1, m[1]), pt(m[0], m[1] - 1), pt(F(x - u, 2), F(y - v, 2))], 'બંને યામની સરેરાશ'
    return f'રેખાખંડનો એક છેડો {pt(x, y)} અને મધ્યબિંદુ {pt(*m)} છે. બીજો છેડો?', pt(u, v), [pt(-u, v) if u else pt(u + 1, v), pt(u + 2, v), pt(u, v - 2), pt(m[0] + x, m[1] + y)], '2 × મધ્યબિંદુ − આપેલો છેડો'
@q(G, 'section')
def _(r):
    m, k = r.randint(1, 4), r.randint(1, 4); need(m != k and gcd(m, k) == 1); x, y, u, v = [r.randint(-6, 9) for _ in range(4)]; a, b = F(m * u + k * x, m + k), F(m * v + k * y, m + k); whole(a); whole(b); need((x, y) != (u, v)); return f'{pt(x, y)} અને {pt(u, v)} ને જોડતી રેખાને {m} : {k} માં અંદરથી વિભાજિત કરતું બિંદુ?', pt(a, b), [pt(F(k * u + m * x, m + k).limit_denominator(1), F(k * v + m * y, m + k).limit_denominator(1)), pt(a + 1, b), pt(a, b - 1), pt(a - 1, b + 1)], '((mx₂ + nx₁)/(m + n), (my₂ + ny₁)/(m + n))'
@q(G, 'slope')
def _(r):
    x, y, u, v = [r.randint(-7, 9) for _ in range(4)]; need(x != u and y != v); s = F(v - y, u - x); g = lambda x: fr(x).replace('-', '−'); k = r.choice(['pts', 'perp', 'line'])
    if k == 'line': a, b, c = r.randint(1, 7), r.randint(1, 7), r.randint(1, 12); s = F(-a, b); return f'રેખા {pol(a, 0)} + {"" if b==1 else b}y = {c} નો ઢાળ?', g(s), [g(-s), g(1 / s), g(F(c, b)), g(s - 1)], '−a/b'
    if k == 'perp': return f'એક રેખાનો ઢાળ {g(s)} છે. તેને લંબ રેખાનો ઢાળ?', g(-1 / s), [g(z) for z in (s, -s, 1 / s, -1 / s + 1)], 'ઢાળનો ગુણાકાર −1'
    return f'{pt(x, y)} અને {pt(u, v)} માંથી પસાર થતી રેખાનો ઢાળ?', g(s), [g(z) for z in (-s, 1 / s, s + 1, s - 1)], f'({n(v)} − ({n(y)})) ÷ ({n(u)} − ({n(x)}))'
@q(G, 'triangle-area')
def _(r):
    P = [(r.randint(-5, 8), r.randint(-5, 8)) for _ in range(3)]; (a, b), (c, d), (e, f) = P; D = abs(a * (d - f) + c * (f - b) + e * (b - d)); need(4 < D < 90); v = F(D, 2); return f'શિરોબિંદુ {pt(a,b)}, {pt(c,d)}, {pt(e,f)} વાળા ત્રિકોણનું ક્ષેત્રફળ (ચોરસ એકમ)?', n(v), near(r, v, [F(D), v + 2], step=1), f'½ × {D}'
@q(G, 'centroid')
def _(r):
    a = [r.randint(-6, 12) for _ in range(6)]; x, y = F(a[0] + a[2] + a[4], 3), F(a[1] + a[3] + a[5], 3); whole(x); whole(y); return f'ત્રિકોણનાં શિરોબિંદુ {pt(*a[:2])}, {pt(*a[2:4])}, {pt(*a[4:])} છે. મધ્યકેન્દ્ર (Centroid)?', pt(x, y), [pt(x + 1, y), pt(x, y + 1), pt(3 * x, 3 * y), pt(x - 1, y + 2)], 'x અને y ની સરેરાશ'
@q(G, 'quadrant')
def _(r):
    x, y = r.choice([1, -1]) * r.randint(1, 9), r.choice([1, -1]) * r.randint(1, 9); k = r.choice(['q', 'rx', 'ry', 'o']); Q_ = ['પ્રથમ', 'દ્વિતીય', 'તૃતીય', 'ચતુર્થ']; i = 0 if x > 0 and y > 0 else 1 if y > 0 else 2 if x < 0 else 3
    if k == 'q': return f'બિંદુ {pt(x, y)} કયા ચરણમાં છે?', Q_[i], [z for z in Q_ if z != Q_[i]], 'I (+, +), II (−, +), III (−, −), IV (+, −)'
    if k == 'o': a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]); x, y = r.choice([(a, -b), (-a, b), (-b, -a), (b, a)]); return f'બિંદુ {pt(x, y)} નું ઊગમબિંદુથી અંતર?', c, near(r, c, [a + b, b - a], step=1), '√(x² + y²)'
    v = pt(x, -y) if k == 'rx' else pt(-x, y); need(abs(x) != abs(y)); return f'બિંદુ {pt(x, y)} નું {"x" if k=="rx" else "y"}-અક્ષમાં પ્રતિબિંબ?', v, [z for z in (pt(-x, -y), pt(x, y), pt(y, x), pt(x, -y), pt(-x, y)) if z != v], 'x-અક્ષમાં y નું ચિહ્ન બદલાય, y-અક્ષમાં x નું'
@q(G, 'collinear')
def _(r):
    m = r.choice([1, 2, 3, -1, -2]); c = r.randint(-5, 5); a, b, d = r.sample(range(-4, 9), 3); f = lambda x: m * x + c; return f'{pt(a, f(a))}, {pt(b, f(b))} અને ({n(d)}, k) એક જ રેખા પર હોય, તો k = ?', n(f(d)), near(r, f(d), [f(d) + m, f(d) - m], step=2, positive=False), f'ઢાળ {n(m)} સરખો'

# ---------- trigonometry
Tr = T + 'trigonometry'
VAL = {0: ('0', '1', '0'), 30: ('1/2', '√3/2', '1/√3'), 45: ('1/√2', '1/√2', '1'), 60: ('√3/2', '1/2', '√3'), 90: ('1', '0', '')}
SQ = {'sin': {0: F(0), 30: F(1, 4), 45: F(1, 2), 60: F(3, 4), 90: F(1)}, 'cos': {0: F(1), 30: F(3, 4), 45: F(1, 2), 60: F(1, 4), 90: F(0)}, 'tan': {0: F(0), 30: F(1, 3), 45: F(1), 60: F(3)}}
@q(Tr, 'values-squared')
def _(r):
    t = [(r.choice(['sin', 'cos', 'tan']), r.choice([30, 45, 60])) for _ in range(3)]; k = r.choice([1, 2, 3, 4]); s2 = r.choice([1, -1]); v = k * SQ[t[0][0]][t[0][1]] + SQ[t[1][0]][t[1][1]] + s2 * SQ[t[2][0]][t[2][1]]; need(v > 0 and len(set(t)) == 3); w = lambda x: f'{x[0]}²{x[1]}°'; return f'{k if k>1 else ""}{w(t[0])} + {w(t[1])} {sg(s2)} {w(t[2])} = ?', fr(v), [fr(x) for x in (v + F(1, 2), v + 1, v + F(1, 4), v / 2) if x != v], f'{k if k>1 else ""}{" × " if k>1 else ""}{fr(SQ[t[0][0]][t[0][1]])} + {fr(SQ[t[1][0]][t[1][1]])} {sg(s2)} {fr(SQ[t[2][0]][t[2][1]])}'
@q(Tr, 'find-ratio')
def _(r):
    a, b, h = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (7, 24, 25), (24, 7, 25), (20, 21, 29)]); R = {'sin θ': F(a, h), 'cos θ': F(b, h), 'tan θ': F(a, b), 'cot θ': F(b, a), 'sec θ': F(h, b), 'cosec θ': F(h, a)}; g, w = r.sample(list(R), 2); need(R[g] != 1 / R[w]); return f'{g} = {fr(R[g])} (θ લઘુકોણ) હોય, તો {w} = ?', fr(R[w]), [fr(x) for k, x in r.sample(list(R.items()), 6) if x != R[w]], f'સામેની {a}, પાસેની {b}, કર્ણ {h}'
@q(Tr, 'complementary')
def _(r):
    a = r.randint(5, 40); f, g = r.choice([('sin', 'cos'), ('tan', 'cot'), ('sec', 'cosec')]); k = r.choice([0, 1, 2])
    if k == 0: return f'{f} {a}° ÷ {g} {90-a}° = ?', 1, [0, f'{f} {a}°', 2], f'{f} θ = {g}(90° − θ)'
    if k == 1: m = r.randint(2, 5); t = 90 // (m + 1) if 90 % (m + 1) == 0 else None; need(t and f != 'sec'); return f'{f} {m}θ = {g} θ હોય (બંને ખૂણા લઘુ), તો θ = ?', f'{t}°', near(r, t, [90 // m if 90 % m == 0 else None, t * 2], step=2, fmt=lambda v: f'{n(v)}°'), f'{m}θ + θ = 90°'
    return f'sin²{a}° + sin²{90-a}° = ?', 1, [0, 2, '1/2'], f'sin {90-a}° = cos {a}°'
@q(Tr, 'heights')
def _(r):
    d = r.choice([10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 50, 60, 75, 90, 100]); an = r.choice([30, 45, 60]); k = r.choice(['h', 'd', 'ladder']); m = lambda a, k: surd(a, k) + ' m'
    if k == 'h': need(an != 30 or d % 3 == 0); v = {30: m(d // 3, 3), 45: m(d, 1), 60: m(d, 3)}[an]; return f'મિનારાથી {d} m દૂરથી ટોચનો ઉત્સેધકોણ {an}° છે. મિનારાની ઊંચાઈ?', v, [x for x in (m(d, 3), m(d, 1), m(F(d, 2), 1), m(2 * d, 1), m(d // 3, 3) if d % 3 == 0 else m(d // 2, 3)) if x != v], f'h = {d} × tan {an}°'
    if k == 'd': need(an != 60 or d % 3 == 0); v = {30: m(d, 3), 45: m(d, 1), 60: m(d // 3, 3)}[an]; return f'{d} m ઊંચા મકાનની ટોચ પરથી જમીન પરની કારનો અવસેધકોણ {an}° છે. કાર મકાનથી કેટલી દૂર?', v, [x for x in (m(d, 3), m(d, 1), m(F(d, 2), 1), m(2 * d, 1), m(d // 3, 3) if d % 3 == 0 else m(d // 2, 3)) if x != v], f'{d} ÷ tan {an}°'
    need(d % 2 == 0); v = {30: m(d // 2, 1), 45: m(d // 2, 2), 60: m(d // 2, 3)}[an]; return f'{d} m લાંબી સીડી જમીન સાથે {an}° નો ખૂણો બનાવી દીવાલને અડે છે. તે દીવાલ પર કેટલી ઊંચાઈએ પહોંચે?', v, [x for x in (m(d // 2, 1), m(d // 2, 2), m(d // 2, 3), m(d, 3), m(d, 1)) if x != v], f'{d} × sin {an}°'
@q(Tr, 'shadow')
def _(r):
    k = r.choice(['sim', 'angle']); 
    if k == 'sim': a, b = r.randint(2, 9), r.randint(2, 12); m = r.randint(3, 12); need(a != b); return f'{a} m ઊંચા થાંભલાનો પડછાયો {b} m છે. એ જ સમયે {b*m} m પડછાયાવાળા મકાનની ઊંચાઈ?', f'{a*m} m', near(r, a * m, [b * m, a * m + a], fmt=cm('m')), f'{b*m} × {a}/{b}'
    v, t = r.choice([(30, 'થાંભલાની ઊંચાઈના √3 ગણો'), (45, 'થાંભલાની ઊંચાઈ જેટલો'), (60, 'થાંભલાની ઊંચાઈના 1/√3 ભાગ જેટલો')]); return f'થાંભલાનો પડછાયો {t} છે. સૂર્યનો ઉત્સેધકોણ?', f'{v}°', [f'{x}°' for x in (30, 45, 60, 90) if x != v], 'tan θ = ઊંચાઈ ÷ પડછાયો'
bank(Tr, 'identities', [('(1 − sin²θ) × sec²θ = ?', 1, [0, 'tan²θ', 'cos²θ'], 'cos²θ × sec²θ'), ('sec²θ − tan²θ = ?', 1, [0, '−1', 'sin²θ'], 'મૂળ નિત્યસમ'), ('(sec θ + tan θ) = 4 હોય, તો sec θ − tan θ = ?', '1/4', [4, '1/2', 2], 'ગુણાકાર 1'), ('sin θ + cos θ = √2 હોય, તો sin θ × cos θ = ?', '1/2', [1, '√2', '1/4'], '(2 − 1) ÷ 2'), ('tan θ × cot θ = ?', 1, [0, 'sin θ', 'tan²θ'], 'એકબીજાના વ્યસ્ત'), ('sin θ ની મહત્તમ કિંમત?', 1, [0, '∞', '1/2'], 'sin 90° = 1'), ('(1 + cot²θ) × sin²θ = ?', 1, ['cos²θ', 0, 'tan²θ'], 'cosec²θ × sin²θ'), ('tan 1° × tan 2° × … × tan 89° = ?', 1, [0, '√3', 'વ્યાખ્યાયિત નથી'], 'tan θ × tan(90° − θ) = 1'), ('cos 1° × cos 2° × … × cos 90° = ?', 0, [1, '1/2', '−1'], 'cos 90° = 0'), ('tan θ + cot θ = 2 હોય, તો tan²θ + cot²θ = ?', 2, [4, 1, 0], '2² − 2'), ('π/3 રેડિયન = કેટલા અંશ?', '60°', ['30°', '45°', '90°'], '180 ÷ 3'), ('sin 2θ = 1 હોય (0° < θ < 90°), તો θ = ?', '45°', ['90°', '30°', '60°'], '2θ = 90°'), ('sin θ = cos θ હોય (લઘુકોણ), તો 2tan²θ + sin²θ − 1 = ?', '3/2', ['1/2', 2, 1], 'θ = 45°: 2 + 1/2 − 1')])
