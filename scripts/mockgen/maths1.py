from core import *
import math
T = 'ta-maths/'
SUP = str.maketrans('0123456789-/n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᐟⁿ')
p_ = lambda x: str(x).translate(SUP)
cm = lambda u: (lambda v: f'{n(v)} {u}')
pc = lambda v: f'{n(v)}%'
whole = lambda x: need(F(x).denominator == 1)

# ---------- number system
N = T + 'number-system'
@q(N, 'unit-digit')
def _(r):
    a, b = r.choice([2, 3, 7, 8, 12, 13, 17, 23, 27, 38, 43, 47]), r.randint(25, 199); c, d = r.choice([4, 9, 3, 7, 6, 2]), r.randint(20, 90); u = pow(a, b, 10)
    if r.random() < .5: return f'{a}{p_(b)} નો એકમનો અંક?', u, [x for x in r.sample(range(10), 6) if x != u], f'ચક્ર 4 નું; {b} ÷ 4 શેષ {b%4}'
    s = (pow(a, b, 10) + pow(c, d, 10)) % 10; return f'{a}{p_(b)} + {c}{p_(d)} નો એકમનો અંક?', s, [x for x in r.sample(range(10), 6) if x != s], f'{pow(a,b,10)} + {pow(c,d,10)}'
@q(N, 'remainder')
def _(r):
    d = r.choice([7, 9, 11, 13, 17, 19, 23]); k = r.randint(12, 60); rm = r.randint(2, d - 1); m = r.choice([2, 3, 5]); a = (rm * m) % d
    return f'એક સંખ્યાને {d} વડે ભાગતાં શેષ {rm} વધે છે. તે સંખ્યાના {m} ગણાને {d} વડે ભાગતાં શેષ?', a, [x for x in (rm, m, (a + 1) % d, (a + 3) % d, (a + 4) % d) if x != a], f'{rm} × {m} = {rm*m}; ÷ {d} → શેષ {a}'
@q(N, 'nested-divisor')
def _(r):
    a, b = r.choice([(56, 8), (36, 9), (72, 12), (63, 7), (91, 13), (65, 13), (84, 12), (88, 11), (96, 16)]); rm = r.randint(b + 1, a - 1); need(rm % b); return f'એક સંખ્યાને {a} વડે ભાગતાં શેષ {rm} વધે છે. તે જ સંખ્યાને {b} વડે ભાગતાં શેષ?', rm % b, near(r, rm % b, [rm // b], step=1), f'{a} એ {b} નો ગુણક છે; {rm} ÷ {b} શેષ {rm%b}'
@q(N, 'power-remainder')
def _(r):
    a, d = r.choice([(2, 3), (2, 5), (2, 7), (3, 5), (3, 7), (3, 8), (5, 6), (5, 7), (7, 8), (4, 5), (9, 10), (7, 5), (6, 7)]); e = r.randint(20, 120); v = pow(a, e, d); return f'{a}{p_(e)} ને {d} વડે ભાગતાં શેષ?', v, [x for x in r.sample(range(d + 3), min(d + 3, 6)) if x != v], f'શેષનું ચક્ર શોધો; અહીં {v}'
@q(N, 'divisible-digit')
def _(r):
    d = r.choice([9, 11, 3, 8]); a = [r.randint(1, 9) for _ in range(5)]; i = r.randint(1, 3); need(d != 8 or i > 1); s = ''.join('x' if j == i else str(v) for j, v in enumerate(a)); g = [x for x in range(10) if int(s.replace('x', str(x))) % d == 0]; need(len(g) == 1 or d == 3)
    if d == 3: need(len(g) >= 3); return f'સંખ્યા {s} એ 3 થી ભાગી શકાય, તો x ની સૌથી નાની કિંમત?', g[0], [x for x in r.sample(range(10), 7) if x != g[0]], f'અંકોનો સરવાળો 3 નો ગુણક થવો જોઈએ'
    return f'પાંચ અંકની સંખ્યા {s} એ {d} થી ભાગી શકાય, તો x = ?', g[0], [x for x in r.sample(range(10), 6) if x != g[0]], {9: 'અંકોનો સરવાળો 9 નો ગુણક', 11: 'એકી-બેકી સ્થાનના સરવાળાનો ફરક 0 કે 11', 8: 'છેલ્લા ત્રણ અંક 8 થી ભાગી શકાય'}[d]
def fac(x):
    f = {}; d = 2
    while x > 1:
        while x % d == 0: f[d] = f.get(d, 0) + 1; x //= d
        d += 1
    return f
fs = lambda f: ' × '.join(f'{k}{p_(v) if v > 1 else ""}' for k, v in f.items())
@q(N, 'factor-count')
def _(r):
    x = r.choice([48, 60, 72, 80, 84, 90, 96, 100, 108, 120, 126, 132, 140, 144, 150, 160, 168, 180, 196, 200, 210, 216, 225, 240, 252, 300, 360]); f = fac(x); c = 1
    for v in f.values(): c *= v + 1
    if r.random() < .6 or x % 2: return f'{x} ના કુલ કેટલા અવયવ (Factors) છે?', c, near(r, c, [sum(f.values()), c - 2, c + 2], step=2), f'{fs(f)} → ' + ' × '.join(f'({v} + 1)' for v in f.values())
    e = c // (f[2] + 1) * f[2]; return f'{x} ના કેટલા અવયવ બેકી સંખ્યા છે?', e, near(r, e, [c, c - e], step=2), f'કુલ {c} − એકી {c-e}'
@q(N, 'trailing-zeros')
def _(r):
    m = r.choice([15, 20, 25, 30, 35, 40, 50, 60, 75, 80, 100, 120, 125, 150]); z = 0; k = 5
    while k <= m: z += m // k; k *= 5
    return f'{m}! ના છેડે કેટલાં શૂન્ય આવે?', z, near(r, z, [m // 5, m // 10], step=1), ' + '.join(str(m // 5 ** i) for i in range(1, 4) if m // 5 ** i)
@q(N, 'binary')
def _(r):
    k = r.choice(['b2d', 'd2b', 'h2d', 'd2h', 'b2h', 'o2d', 'add']); x = r.randint(18, 120); B = lambda v: f'({v:b})₂'; H = lambda v: f'({v:X})₁₆'; O = lambda v: f'({v:o})₈'; ws = [x + 1, x - 1, x + 2, x - 2, x + 4]; r.shuffle(ws)
    if k == 'b2d': return f'{B(x)} ની દશાંશ કિંમત?', x, near(r, x, step=2), 'સ્થાનકિંમત 1, 2, 4, 8, 16 …'
    if k == 'd2b': return f'{x} ને દ્વિઅંકી (Binary) માં લખો.', B(x), [B(w) for w in ws], '2 વડે ભાગી શેષ નીચેથી ઉપર વાંચો'
    if k == 'h2d': x = r.randint(20, 250); return f'{H(x)} ની દશાંશ કિંમત?', x, near(r, x, [x // 16 * 10 + x % 16, x + 16]), f'{x//16} × 16 + {x%16}'
    if k == 'd2h': x = r.randint(30, 250); return f'{x} ને હેક્સાડેસિમલ (Hexadecimal) માં લખો.', H(x), [H(x + 1), H(x - 1), H(x + 16), O(x).replace('₈', '₁₆')], f'{x} = {x//16} × 16 + {x%16}'
    if k == 'b2h': x = r.randint(40, 250); return f'{B(x)} ને હેક્સાડેસિમલમાં લખો.', H(x), [H(x + 1), H(x - 16), H(x + 16), H(x - 1)], 'જમણેથી 4-4 બિટનાં જૂથ'
    if k == 'o2d': x = r.randint(20, 200); return f'{O(x)} ની દશાંશ કિંમત?', x, near(r, x, [int(f'{x:o}'), x + 8]), '8 ની ઘાતનાં સ્થાન'
    a, b = r.randint(5, 30), r.randint(5, 30); s = a + b; return f'{B(a)} + {B(b)} = ?', B(s), [B(s + 1), B(s - 1), B(s + 2)], f'{a} + {b} = {s}'
@q(N, 'number-relations')
def _(r):
    k = r.choice(['cons', 'digits', 'diff']); 
    if k == 'cons': c = r.choice([3, 5]); m = r.randint(12, 60); e = r.choice([1, 2]); s = c * m; big = m + (c // 2) * e; need(e == 1 or True); t = 'ક્રમિક' if e == 1 else ('ક્રમિક બેકી' if m % 2 == 0 else 'ક્રમિક એકી'); return f'{c} {t} સંખ્યાનો સરવાળો {s} છે. સૌથી મોટી સંખ્યા?', big, near(r, big, [m, m - (c // 2) * e], step=1), f'વચલી {s} ÷ {c} = {m}'
    if k == 'digits': m = r.choice([3, 4, 5]); g = {3: 999, 4: 9999, 5: 99999}[m]; d = r.choice([12, 15, 18, 24, 28, 35, 45, 48]); v = g - g % d; return f'{m} અંકની મોટામાં મોટી કઈ સંખ્યા {d} થી ભાગી શકાય?', n(v), near(r, v, [v - d, v + d, g - d], step=d), f'{n(g)} ÷ {d} શેષ {g%d}'
    a, b = r.randint(20, 90), r.randint(5, 19); return f'બે સંખ્યાનો સરવાળો {a+b} અને તફાવત {a-b} છે. તેમનો ગુણાકાર?', n(a * b), near(r, a * b, [(a + b) * (a - b)]), f'સંખ્યાઓ {a} અને {b}'

# ---------- LCM HCF
L = T + 'lcm-hcf'; from core import lcm, gcd
@q(L, 'product-rule')
def _(r):
    h = r.randint(4, 25); a, b = r.sample(range(2, 12), 2); need(gcd(a, b) == 1); return f'બે સંખ્યાનો ગુ.સા.અ. {h} અને લ.સા.અ. {h*a*b} છે. એક સંખ્યા {h*a} હોય, તો બીજી?', h * b, near(r, h * b, [h * a, h * (b + 1), a * b]), f'{h} × {h*a*b} ÷ {h*a}'
@q(L, 'least-remainder')
def _(r):
    s = r.sample([4, 5, 6, 8, 9, 10, 12, 15, 18, 20], 3); l = lcm(*s); need(l <= 720); k = r.randint(1, 3); return f'{", ".join(map(str, sorted(s)))} થી ભાગતાં દરેક વખતે {k} શેષ વધે તેવી સૌથી નાની સંખ્યા (શેષથી મોટી)?', l + k, near(r, l + k, [l, l - k, 2 * l + k]), f'લ.સા.અ. {l} + {k}'
@q(L, 'equal-gap')
def _(r):
    s = r.sample([6, 8, 9, 10, 12, 15, 16, 18, 20], 3); d = r.randint(2, 5); l = lcm(*s); need(l <= 720); s.sort(); return f'{s[0]}, {s[1]}, {s[2]} થી ભાગતાં અનુક્રમે {s[0]-d}, {s[1]-d}, {s[2]-d} શેષ વધે તેવી સૌથી નાની સંખ્યા?', l - d, near(r, l - d, [l + d, l, l - d + 1]), f'દરેકમાં {d} ઓછા; {l} − {d}'
@q(L, 'greatest-divisor')
def _(r):
    h = r.randint(7, 30); a = [h * x for x in r.sample(range(3, 14), 3)]; need(gcd(*a) == h); k = r.randint(1, min(6, h - 1)); return f'{", ".join(str(x + k) for x in a)} ને ભાગતાં દરેક વખતે {k} શેષ વધે તેવી મોટામાં મોટી સંખ્યા?', h, near(r, h, [h + k, 2 * h, h - k]), f'({a[0]}, {a[1]}, {a[2]}) નો ગુ.સા.અ.'
@q(L, 'bells')
def _(r):
    s = sorted(r.sample([6, 8, 9, 10, 12, 15, 18, 20, 24, 30], 3)); l = lcm(*s); need(60 <= l <= 360); h = r.randint(6, 9); f = lambda m: f'{(h*60+m)//60}:{m%60:02d}'; return f'ત્રણ ઘંટ {s[0]}, {s[1]} અને {s[2]} મિનિટે વાગે છે. સવારે {h}:00 વાગ્યે સાથે વાગ્યા, હવે ફરી ક્યારે સાથે વાગશે?', f(l), [f(l + 30), f(l - 15), f(l + 12), f(l + 60)], f'લ.સા.અ. = {l} મિનિટ'
@q(L, 'tiles-pieces')
def _(r):
    h = r.choice([15, 20, 25, 30, 40, 50, 60]); a, b = r.sample(range(4, 16), 2); need(gcd(a, b) == 1)
    if r.random() < .5: return f'{n(F(h*a,100))} m × {n(F(h*b,100))} m ના ઓરડામાં મોટામાં મોટી સરખી ચોરસ લાદી (તોડ્યા વગર) કેટલી જોઈએ?', a * b, near(r, a * b, [a + b, 2 * a * b, a * b + a]), f'ગુ.સા.અ. {h} cm; {a} × {b}'
    c = r.randint(4, 15); need(gcd(a, b, c) == 1); return f'{h*a} cm, {h*b} cm અને {h*c} cm લાંબી પટ્ટીમાંથી સરખી, વધુમાં વધુ લાંબા ટુકડા કાપવા છે (કંઈ વધે નહીં). કુલ કેટલા ટુકડા?', a + b + c, near(r, a + b + c, [h, a + b + c + 1], step=2), f'ગુ.સા.અ. {h}; {a} + {b} + {c}'
@q(L, 'ratio-lcm')
def _(r):
    a, b, c = sorted(r.sample(range(2, 8), 3)); need(gcd(a, b, c) == 1); x = r.randint(3, 15); l = lcm(a, b, c) * x; if_ = r.random() < .5
    return f'ત્રણ સંખ્યા {a} : {b} : {c} ના પ્રમાણમાં છે અને તેમનો લ.સા.અ. {l} છે. {"ગુ.સા.અ." if if_ else "સૌથી મોટી સંખ્યા"}?', x if if_ else c * x, near(r, x if if_ else c * x, [a * x, b * x, x + 1]), f'લ.સા.અ. = {lcm(a,b,c)}x → x = {x}'
@q(L, 'fractions')
def _(r):
    a, b, c, d = [r.randint(2, 15) for _ in range(4)]; x, y = F(a, b), F(c, d); need(x != y and x.denominator > 1 and y.denominator > 1); L_, H = F(lcm(x.numerator, y.numerator), gcd(x.denominator, y.denominator)), F(gcd(x.numerator, y.numerator), lcm(x.denominator, y.denominator)); k = r.random() < .5; v = L_ if k else H
    return f'{fr(x)} અને {fr(y)} નો {"લ.સા.અ." if k else "ગુ.સા.અ."}?', fr(v), [fr(z) for z in (H if k else L_, F(lcm(x.numerator, y.numerator), lcm(x.denominator, y.denominator)), F(gcd(x.numerator, y.numerator), gcd(x.denominator, y.denominator)), x * y) if z != v], 'લ.સા.અ. = અંશનો લ.સા.અ. ÷ છેદનો ગુ.સા.અ.' if k else 'ગુ.સા.અ. = અંશનો ગુ.સા.અ. ÷ છેદનો લ.સા.અ.'

# ---------- simplification
S = T + 'simplification'
@q(S, 'bodmas')
def _(r):
    a, b, c, d, e = r.randint(20, 90), r.randint(2, 9), r.randint(2, 12), r.randint(2, 9), r.randint(1, 9); need(c * d % b == 0 and d > 1); v = a - c * d // b + e; w = [(a - c) * d + e, a - c * d + e, a + c * d // b - e]; need(v > 0); return f'{a} − {c*d} ÷ {b} + {e} = ?', v, near(r, v, w + [a - c * d // b - e]), f'પહેલાં ભાગાકાર: {c*d} ÷ {b} = {c*d//b}'
@q(S, 'of-division')
def _(r):
    a, b, c, d, e = r.choice([2, 3, 4, 5, 6]), r.choice([2, 3, 4, 5]), r.randint(2, 6), r.randint(2, 9), r.randint(2, 6); x = a * b * c; v = c + d * e; return f'{x} ÷ {a} ના {b} + {d} × {e} = ?', v, near(r, v, [x // a * b + d * e, (c + d) * e]), f"'ના' પહેલાં: {a} × {b} = {a*b}; {x} ÷ {a*b} = {c}"
@q(S, 'nested')
def _(r):
    a, b, c, d, e = r.randint(20, 60), r.randint(2, 5), r.randint(10, 20), r.randint(5, 12), r.randint(1, 5); x = d - e; need(x > 0); y = c - x; need(y > 0); z = b * y; v = a - z; need(v > 0); return f'{a} − [{b} × {{{c} − ({d} − {e})}}] = ?', v, near(r, v, [a - b * (c - d - e) if a - b * (c - d - e) > 0 else None, a - b * c + x]), f'અંદરથી: {x} → {y} → {z}'
@q(S, 'fractions')
def _(r):
    a, b, c = [F(r.randint(1, 9), r.randint(2, 8)) for _ in range(3)]; k = r.choice([0, 1]); v = a + b * c if k else a / b - c; need(v > 0 and v.denominator < 40 and all(x.denominator > 1 for x in (a, b, c))); w = [(a + b) * c, a * b + c, a + b + c] if k else [a * b - c, a / (b - c) if b != c else 1, a / b + c]
    return f'{fr(a)} + {fr(b)} × {fr(c)} = ?' if k else f'{fr(a)} ÷ {fr(b)} − {fr(c)} = ?', fr(v), [fr(x) for x in w if x > 0 and x != v] + [fr(v + F(1, v.denominator)), fr(v + 1)], 'પહેલાં ' + (f'ગુણાકાર: {fr(b*c)}' if k else f'ભાગાકાર: {fr(a/b)}')
@q(S, 'telescoping')
def _(r):
    d = r.choice([1, 1, 2, 3]); s = r.randint(1, 5); m = r.randint(5, 9); a = [s + d * i for i in range(m + 1)]; v = F(1, d) * (F(1, a[0]) - F(1, a[-1])); return f'1/({a[0]}×{a[1]}) + 1/({a[1]}×{a[2]}) + … + 1/({a[-2]}×{a[-1]}) = ?', fr(v), [fr(x) for x in (F(1, a[0]) - F(1, a[-2]), F(1, a[0]) + F(1, a[-1]), F(1, a[-1]), v + F(1, a[-1]), F(1, a[0] * a[-1])) if x != v], (f'1/{d} × ' if d > 1 else '') + f'(1/{a[0]} − 1/{a[-1]})'
@q(S, 'decimals')
def _(r):
    a, b = r.randint(12, 99), r.randint(2, 9); i, j = r.choice([1, 2]), r.choice([1, 2, 3]); x, y = F(a * b, 10 ** i), F(b, 10 ** j); v = x / y; return f'{n(x)} ÷ {n(y)} = ?', n(v), [n(z) for z in (v * 10, v / 10, v * 100, v / 100)], 'બંનેને 10 ની ઘાતથી ગુણી પોઇન્ટ કાઢો'
@q(S, 'fraction-remaining')
def _(r):
    a, b = F(r.randint(1, 3), r.choice([4, 5, 7, 9])), F(r.randint(1, 3), r.choice([4, 5, 8])); left = (1 - a) * (1 - b); t = left.denominator * r.randint(4, 20); rem = left * t; whole(rem); need(t <= 600 and a < 1 and b < 1 and (a * t).denominator == 1); k = r.choice([('પુસ્તકના', 'પાનાં', 'પહેલા દિવસે', 'બીજા દિવસે', 'વાંચ્યો'), ('ટાંકીના પાણીના', 'લિટર', 'સવારે', 'સાંજે', 'વાપર્યો')])
    return f'{k[0]} {fr(a)} ભાગ {k[2]} અને બાકીનાનો {fr(b)} ભાગ {k[3]} {k[4]}. હવે {n(rem)} {k[1]} બાકી છે. કુલ કેટલા {k[1]}?', n(t), near(r, t, [int(rem / (1 - a - b)) if a + b < 1 else None, t + int(rem)]), f'બાકી = {fr(1-a)} × {fr(1-b)} = {fr(left)}'
@q(S, 'compare-fractions')
def _(r):
    L_ = set()
    while len(L_) < 4: L_.add(F(r.randint(2, 12), r.randint(3, 15)))
    L_ = [x for x in L_ if x < 1]; need(len(L_) == 4); big = r.random() < .5; v = max(L_) if big else min(L_); s = sorted(L_); need(s[-1] - s[-2] > F(1, 60) and s[1] - s[0] > F(1, 60)); return f'સૌથી {"મોટો" if big else "નાનો"} અપૂર્ણાંક કયો?', fr(v), [fr(x) for x in L_ if x != v], ', '.join(f'{fr(x)} ≈ {float(x):.2f}' for x in s)

# ---------- percentage
P = T + 'percentage'
@q(P, 'basic')
def _(r):
    p = r.choice([12.5, 37.5, 62.5, 15, 35, 45, 16, 24, 64, 72, 84]); x = r.choice([40, 80, 120, 160, 200, 240, 400, 600, 800]); v = F(p).limit_denominator(100) * x / 100; whole(v)
    if r.random() < .5: return f'કોઈ સંખ્યાના {n(p)}% = {n(v)} હોય, તો તે સંખ્યા?', x, near(r, x, [int(v * F(p).limit_denominator(100) / 100) or None, x + int(v)]), f'{n(v)} × 100 ÷ {n(p)}'
    k = r.randrange(20, 200, 5); return f'એક સંખ્યાના {n(p)}% માંથી {k} બાદ કરતાં {n(v)} રહે છે. સંખ્યા?', n((v + k) * 100 / F(p).limit_denominator(100)), near(r, (v + k) * 100 / F(p).limit_denominator(100), [x, v + k]) if ((v + k) * 100 / F(p).limit_denominator(100)).denominator == 1 else need(False), f'({n(v)} + {k}) × 100 ÷ {n(p)}'
@q(P, 'successive')
def _(r):
    a, b = r.choice([10, 15, 20, 25, 30, 40, 50]), r.choice([-50, -40, -30, -25, -20, -10, 10, 20, 30]); v = F(a + b) + F(a * b, 100); need(v != 0 and a != b); s = lambda v: f'{n(abs(v))}% {"વધારો" if v > 0 else "ઘટાડો"}'; w = [F(a + b), F(a + b) - F(a * b, 100), -v, v + 2, v - 3]
    return f'કિંમતમાં પહેલાં {a}% વધારો, પછી {abs(b)}% {"વધારો" if b > 0 else "ઘટાડો"} કરતાં કુલ ફેરફાર?', s(v), [s(x) for x in w if x], f'{a} {"+" if b>0 else "−"} {abs(b)} {"+" if b>0 else "−"} {n(F(a*abs(b),100))}'
@q(P, 'consumption')
def _(r):
    a = r.choice([10, 15, 20, 25, 30, 40, 50, 60, 100]); up = r.random() < .6; need(up or a < 100); v = F(100 * a, 100 + a) if up else F(100 * a, 100 - a); need(v.denominator <= 13); f = lambda v: (n(v) if F(v).denominator in (1, 2) else f'{F(v).numerator//F(v).denominator} {F(v).numerator%F(v).denominator}/{F(v).denominator}') + '%'
    return f'ખાંડનો ભાવ {a}% {"વધે" if up else "ઘટે"} છે. ખર્ચ એટલો જ રાખવા વપરાશ કેટલો {"ઘટાડવો" if up else "વધારી શકાય"}?', f(v), [f(x) for x in (F(a), F(100 * a, 100 - a) if up and a < 100 else F(100 * a, 100 + a), v + 5, v - F(5, 2) if v > 3 else v + 8) if x != v], f'{a} ÷ {100+a if up else 100-a} × 100'
@q(P, 'more-less')
def _(r):
    a = r.choice([10, 20, 25, 50, 60, 100, 150]); up = r.random() < .5; need(up or a < 100); v = F(100 * a, 100 + a) if up else F(100 * a, 100 - a); need(v.denominator <= 11); f = lambda v: (n(v) if F(v).denominator in (1, 2) else f'{F(v).numerator//F(v).denominator} {F(v).numerator%F(v).denominator}/{F(v).denominator}') + '%'; x, y = r.sample(NAMES, 2)
    return f'{x}નો પગાર {y}થી {a}% {"વધારે" if up else "ઓછો"} છે. {y}નો પગાર {x}થી કેટલા ટકા {"ઓછો" if up else "વધારે"}?', f(v), [f(z) for z in (F(a), v + 5, F(100 * a, 100 - a) if up and a < 100 else F(100 * a, 100 + a), v + 8, F(100 - a) if a < 100 else F(75)) if z != v], f'{a} ÷ {100+a if up else 100-a} × 100'
@q(P, 'election')
def _(r):
    p = r.choice([52, 54, 55, 56, 58, 60, 62, 64, 65]); T_ = r.choice([4000, 5000, 6000, 7500, 8000, 10000, 12000]); d = T_ * (2 * p - 100) // 100; return f'બે ઉમેદવારની ચૂંટણીમાં વિજેતાને {p}% મત મળ્યા અને તે {n(d)} મતથી જીત્યા. કુલ માન્ય મત?', n(T_), near(r, T_, [d * 100 // p, d * 100 // (100 - p)]), f'{p}% − {100-p}% = {2*p-100}% = {n(d)}'
@q(P, 'pass-marks')
def _(r):
    p, q_ = r.choice([(30, 40), (25, 40), (32, 40), (30, 45), (20, 35), (36, 45)]); M = r.choice([200, 300, 400, 500, 600]); x = r.randrange(5, 41, 5); w = M * p // 100; ps = w + x; b = M * q_ // 100 - ps; need(b > 0 and M * p % 100 == 0 and M * q_ % 100 == 0)
    return f'{p}% ગુણ મેળવનાર {x} ગુણથી નાપાસ થાય છે. {q_}% મેળવનારને પાસ થવા કરતાં {b} ગુણ વધારે મળે છે. કુલ ગુણ?', M, near(r, M, [M + 50, M - 100], step=50), f'{q_-p}% = {x} + {b} = {x+b}'
@q(P, 'population')
def _(r):
    P0 = r.choice([10000, 20000, 25000, 40000, 50000, 80000, 160000, 260000]); a = r.choice([4, 5, 8, 10, 20]); back = r.random() < .3; v = F(P0) * F(100 + a, 100) ** 2; whole(v)
    if back: return f'ગામની વસ્તી દર વર્ષે {a}% વધે છે. હાલ {n(v)} છે. 2 વર્ષ પહેલાં કેટલી હતી?', n(P0), near(r, P0, [int(v * F(100 - a, 100) ** 2)]), f'{n(v)} ÷ ({n(F(100+a,100))})²'
    return f'શહેરની વસ્તી {n(P0)} છે અને દર વર્ષે {a}% વધે છે. 2 વર્ષ પછી વસ્તી?', n(v), near(r, v, [F(P0 * (100 + 2 * a), 100)]), f'{n(P0)} × {n(F(100+a,100))} × {n(F(100+a,100))}'
@q(P, 'income-saving')
def _(r):
    s, i, e = r.choice([20, 25, 30, 40]), r.choice([10, 20, 25, 30]), r.choice([5, 10, 15, 20]); ex = 100 - s; ns = F(100 + i) - F(ex * (100 + e), 100); v = (ns - s) * 100 / s; need(v > 0 and v.denominator in (1, 2)); return f'એક વ્યક્તિ આવકના {s}% બચાવે છે. આવક {i}% અને ખર્ચ {e}% વધે, તો બચત કેટલા ટકા વધે?', pc(v), near(r, v, [F(i - e) if i > e else None, F(i), ns - s], fmt=pc), f'આવક {100+i}, ખર્ચ {n(F(ex*(100+e),100))} → બચત {n(ns)} (પહેલાં {s})'
@q(P, 'mixture')
def _(r):
    V = r.choice([20, 25, 30, 40, 50, 60]); a, b = r.choice([(10, 20), (20, 25), (20, 40), (25, 50), (10, 25), (15, 20), (30, 40)]); x = F(V * (b - a), 100 - b); whole(x); return f'{V} લિટર દ્રાવણમાં {a}% મીઠું છે. તેને {b}% કરવા કેટલા kg મીઠું ઉમેરવું? (1 લિટર = 1 kg ગણો)', f'{n(x)} kg', near(r, x, [F(V * (b - a), 100), x + 1], fmt=cm('kg')), f'પાણી એ જ રહે: {n(F(V*(100-a),100))} = નવા દ્રાવણના {100-b}%'
@q(P, 'percent-ratio')
def _(r):
    a, b = r.sample([12, 15, 18, 20, 24, 25, 30, 35, 36, 40, 45, 48, 60, 72], 2); g = F(b, a); f = lambda x: f'{F(x).numerator} : {F(x).denominator}'; need(g.denominator < 12 and g.numerator < 12); return f'A ના {a}% = B ના {b}% હોય, તો A : B = ?', f(g), [f(1 / g), f(g + 1), f(F(g.numerator + 1, g.denominator)), f(F(g.numerator, g.denominator + 1))], f'A/B = {b}/{a}'

# ---------- partnership
Pa = T + 'partnership'
@q(Pa, 'time-money')
def _(r):
    x, y = r.randrange(6000, 40001, 2000), r.randrange(6000, 40001, 2000); m = r.randint(2, 8); a, b = x * 12, y * (12 - m); g = F(a, b); t = g.numerator + g.denominator; need(t < 30); pr = t * r.choice([600, 900, 1000, 1200, 1500]); return f'A {rs(x)} રોકી ધંધો શરૂ કરે છે. {m} મહિના પછી B {rs(y)} સાથે જોડાય છે. વર્ષના અંતે {rs(pr)} નફામાં B નો ભાગ?', rs(pr * g.denominator // t), near(r, pr * g.denominator // t, [pr * g.numerator // t, pr * y // (x + y)], fmt=rs), f'{n(x)} × 12 : {n(y)} × {12-m} = {g.numerator} : {g.denominator}'
@q(Pa, 'three')
def _(r):
    a, b, c = r.sample(range(2, 10), 3); u = r.choice([1000, 2000, 5000]); pr = (a + b + c) * r.choice([500, 800, 1000, 1200]); return f'A, B, C એ {rs(a*u)}, {rs(b*u)}, {rs(c*u)} રોક્યા. કુલ નફો {rs(pr)}. C નો ભાગ?', rs(pr * c // (a + b + c)), near(r, pr * c // (a + b + c), [pr * a // (a + b + c), pr * b // (a + b + c)], fmt=rs), f'{a} : {b} : {c}'
@q(Pa, 'find-investment')
def _(r):
    a, b = r.sample(range(2, 9), 2); m = r.choice([6, 8, 9, 10, 4]); x = r.randrange(8000, 40001, 4000); need(gcd(a, b) == 1); y = F(x * 12 * b, a * m); whole(y); need(y % 500 == 0 and y < 150000); return f'A એ {rs(x)} આખા વર્ષ માટે અને B એ અમુક રકમ {m} મહિના માટે રોકી. નફો {a} : {b} માં વહેંચાયો. B ની રકમ?', rs(int(y)), near(r, int(y), [x * b // a, int(y) * m // 12], fmt=rs), f'{n(x)} × 12 : y × {m} = {a} : {b}'
@q(Pa, 'working-partner')
def _(r):
    a, b = r.sample(range(2, 8), 2); p = r.choice([10, 20, 25]); base = (a + b) * r.choice([600, 900, 1200, 1500, 1800]); pr = F(base * 100, 100 - p); whole(pr); v = int(pr) - base + base * a // (a + b); return f'A અને B નું રોકાણ {a} : {b} છે. કામ સંભાળવા બદલ A ને નફાના {p}% વધારાના મળે છે. કુલ નફો {rs(int(pr))} હોય, તો A ને કુલ કેટલા?', rs(v), near(r, v, [base * a // (a + b), int(pr) * a // (a + b)], fmt=rs), f'{rs(int(pr)-base)} + બાકીના {rs(base)} ના {a}/{a+b}'
@q(Pa, 'change-midway')
def _(r):
    x, y = r.randrange(10000, 40001, 5000), r.randrange(10000, 40001, 5000); w = r.choice([5000, 10000]); m = r.choice([3, 4, 6, 8]); add = r.random() < .5; need(add or x > w); a = x * m + (x + (w if add else -w)) * (12 - m); g = F(a, y * 12); need(g.numerator + g.denominator < 40); f = lambda g: f'{g.numerator} : {g.denominator}'; return f'A એ {rs(x)} અને B એ {rs(y)} થી ધંધો શરૂ કર્યો. {m} મહિના પછી A એ {rs(w)} {"વધુ ઉમેર્યા" if add else "પાછા લીધા"}. વર્ષના અંતે નફાનો ગુણોત્તર A : B?', f(g), [f(z) for z in (F(x, y), 1 / g, F(x + (w if add else -w), y), F(g.numerator + 1, g.denominator)) if z != g] + [f(F(g.numerator, g.denominator + 1))], f'{n(x)} × {m} + {n(x+(w if add else -w))} × {12-m} : {n(y)} × 12'

# ---------- profit and loss
Q = T + 'profit-loss'
PL = lambda v: f'{n(abs(F(v)))}% {"નફો" if v > 0 else "ખોટ"}'
@q(Q, 'percent')
def _(r):
    c = r.choice([80, 120, 150, 200, 240, 250, 400, 500, 640, 750, 800]); p = r.choice([-30, -25, -20, -15, -10, 5, 10, 12, 15, 20, 25, 30, 35]); s = F(c * (100 + p), 100); whole(s); return f'{rs(c)} માં ખરીદેલી વસ્તુ {rs(int(s))} માં વેચતાં કેટલો નફો/ખોટ?', PL(p), [PL(x) for x in (F(int((s - c) * 10000 / s), 100).limit_denominator(1) or 7, -p, p + 5 or 3, p - 3 or 4)], f'{n(abs(s-c))} ÷ {c} × 100'
@q(Q, 'cost-from-sale')
def _(r):
    c = r.choice([200, 240, 300, 360, 400, 450, 500, 600, 720, 800, 1200]); p = r.choice([-25, -20, -10, 10, 12, 15, 20, 25, 30]); s = F(c * (100 + p), 100); whole(s); return f'એક વસ્તુ {rs(int(s))} માં વેચતાં {abs(p)}% {"નફો" if p>0 else "ખોટ"} થાય છે. પડતર કિંમત?', rs(c), near(r, c, [int(s * (100 - p) / 100), c + 20], fmt=rs), f'{n(s)} × 100 ÷ {100+p}'
@q(Q, 'new-sale')
def _(r):
    a, b = r.choice([-20, -15, -10, -5, 10, 5]), r.choice([10, 15, 20, 25, 30]); c = r.choice([200, 300, 400, 500, 600, 800, 1000]); need(b > a); s, t = F(c * (100 + a), 100), F(c * (100 + b), 100); return f'એક વસ્તુ {rs(int(s))} માં વેચતાં {abs(a)}% {"નફો" if a>0 else "ખોટ"} થાય છે. {b}% નફો મેળવવા કેટલામાં વેચવી?', rs(int(t)), near(r, int(t), [int(s * (100 + b) / 100), c], fmt=rs), f'પડતર {n(c)}; × {100+b}/100'
@q(Q, 'equal-articles')
def _(r):
    a, b = r.choice([(20, 16), (15, 12), (12, 15), (25, 20), (18, 15), (20, 25), (30, 24), (10, 8), (12, 10), (40, 32), (21, 18), (16, 20), (24, 20)]); v = F(100 * (a - b), b); f = lambda x: PL(x) if F(x).denominator <= 2 or n(F(x)).find('/') < 0 else f'{abs(F(x)).numerator//F(x).denominator} {abs(F(x)).numerator%F(x).denominator}/{F(x).denominator}% {"નફો" if x>0 else "ખોટ"}'
    return f'{a} વસ્તુની પડતર કિંમત = {b} વસ્તુની વેચાણ કિંમત. નફો કે ખોટ?', f(v), [f(x) for x in (F(100 * (a - b), a), -v, F(a - b), v + 5) if x != v], f'{abs(a-b)} ÷ {b} × 100'
@q(Q, 'successive-discount')
def _(r):
    a, b = r.sample([5, 10, 15, 20, 25, 30, 40], 2); v = F(a + b) - F(a * b, 100)
    if r.random() < .5: return f'{a}% અને {b}% નું ક્રમિક વળતર એકલ કેટલા ટકા વળતર બરાબર?', pc(v), near(r, v, [F(a + b), F(a + b) + F(a * b, 100), F(a + b, 2)], fmt=pc), f'{a} + {b} − {n(F(a*b,100))}'
    m = r.choice([400, 500, 800, 1000, 1200, 2000]); s = m * (100 - v) / 100; whole(s); return f'{rs(m)} છાપેલી કિંમત પર {a}% અને પછી {b}% વળતર મળે, તો કેટલા ચૂકવવા પડે?', rs(int(s)), near(r, int(s), [m * (100 - a - b) // 100, m * (100 - a) // 100], fmt=rs), f'{n(m)} × {n(F(100-a,100))} × {n(F(100-b,100))}'
@q(Q, 'marked-price')
def _(r):
    d, p = r.choice([10, 20, 25, 30, 40, 5]), r.choice([8, 10, 12, 15, 17, 20, 25, 26, 35, 40]); v = F((100 + p) * 100, 100 - d) - 100; need(v.denominator in (1, 2)); return f'{d}% વળતર આપ્યા પછી પણ {p}% નફો મેળવવા પડતરથી કેટલા ટકા વધુ કિંમત છાપવી?', pc(v), near(r, v, [F(d + p), F(p) + F(d * p, 100)], fmt=pc), f'{100+p} × 100 ÷ {100-d} = {n(v+100)}'
@q(Q, 'markup-discount')
def _(r):
    m, d = r.choice([20, 25, 30, 40, 50, 60]), r.choice([5, 10, 15, 20, 25, 30, 40]); v = F(m - d) - F(m * d, 100); need(v != 0); return f'વેપારી પડતરથી {m}% વધુ કિંમત છાપી {d}% વળતર આપે છે. નફો કે ખોટ?', PL(v), [PL(x) for x in (F(m - d) or 3, -v, v + 5 or 6, v - 3 or 2) if x != v], f'{m} − {d} − {n(F(m*d,100))}'
@q(Q, 'false-weight')
def _(r):
    w = r.choice([800, 900, 950, 750, 960, 850, 875]); v = F(100 * (1000 - w), w); f = lambda v: (n(v) if '/' not in n(F(v)) else f'{F(v).numerator//F(v).denominator} {F(v).numerator%F(v).denominator}/{F(v).denominator}') + '%'; return f'દુકાનદાર પડતર ભાવે વેચવાનું કહી 1 kg ને બદલે {w} g તોલે છે. નફો કેટલા ટકા?', f(v), [f(x) for x in (F(1000 - w, 10), v + 5, v + F(5, 2), F(1000 - w, 10) + 1) if x != v], f'{1000-w} ÷ {w} × 100'
@q(Q, 'same-price-two')
def _(r):
    p = r.choice([10, 20, 30, 25, 15, 5, 12]); s = r.choice([990, 1980, 2400, 9600, 4500, 1200, 3600]); v = F(p * p, 100); return f'બે વસ્તુ {rs(s)} લેખે વેચી. એક પર {p}% નફો અને બીજી પર {p}% ખોટ. કુલ પરિણામ?', PL(-v), ['ન નફો, ન ખોટ', PL(v), PL(-F(p, 10)), PL(-2 * v)], f'હંમેશાં ખોટ: {p}² ÷ 100'
@q(Q, 'buy-sell-count')
def _(r):
    a, b, c, d = r.randint(4, 12), r.randint(5, 20), r.randint(4, 12), r.randint(5, 20); v = (F(d, c) - F(b, a)) / F(b, a) * 100; need(v != 0 and v.denominator in (1, 2) and abs(v) < 80 and (a, b) != (c, d)); return f'₹{b} ના {a} લેખે લીંબુ ખરીદી ₹{d} ના {c} લેખે વેચ્યાં. નફો કે ખોટ?', PL(v), [PL(x) for x in (-v, v + 5 or 4, v - 4 or 3, F(d - b) or 6) if x != v], f'ખરીદ {b}/{a}, વેચાણ {d}/{c}'
@q(Q, 'extra-rupees')
def _(r):
    a, b = r.choice([(-10, 10), (-5, 15), (-20, 5), (5, 20), (-12, 8), (10, 25), (-15, 10)]); c = r.choice([200, 300, 400, 500, 600, 800, 1000]); x = c * (b - a) // 100; return f'{abs(a)}% {"નફે" if a>0 else "ખોટે"} વેચેલી વસ્તુ {rs(x)} વધુ લઈને વેચી હોત, તો {b}% નફો થાત. પડતર કિંમત?', rs(c), near(r, c, [x * 100 // b, x * 100 // max(1, abs(b) - abs(a)) if abs(b) != abs(a) else None], fmt=rs), f'{b-a}% = {x}'

# ---------- interest
I = T + 'simple-compound-interest'
@q(I, 'simple')
def _(r):
    P0, R, t = r.choice([2000, 4000, 5000, 6000, 8000, 12000, 15000]), r.choice([4, 5, 6, 7.5, 8, 9, 10, 12, 12.5]), r.choice([2, 3, 4, 5]); i = F(P0) * F(R) * t / 100; whole(i); k = r.choice(['i', 'r', 't', 'p'])
    if k == 'i': return f'{rs(P0)} પર {n(R)}% દરે {t} વર્ષનું સાદું વ્યાજ?', rs(int(i)), near(r, int(i), [int(i) + P0 * 2 // 100, P0 + int(i)], fmt=rs), f'{n(P0)} × {n(R)} × {t} ÷ 100'
    if k == 'r': return f'{rs(P0)} ના {t} વર્ષમાં સાદા વ્યાજે {rs(P0+int(i))} થાય છે. વ્યાજનો દર?', pc(F(R)), near(r, F(R), [F(R) * t if R * t < 60 else None], fmt=pc, step=1), f'વ્યાજ {n(i)}; × 100 ÷ ({n(P0)} × {t})'
    if k == 't': return f'{rs(P0)} પર {n(R)}% સાદા વ્યાજે {rs(int(i))} વ્યાજ મળતાં કેટલાં વર્ષ લાગે?', f'{t} વર્ષ', near(r, t, step=1, fmt=cm('વર્ષ')), f'{n(i)} × 100 ÷ ({n(P0)} × {n(R)})'
    return f'{n(R)}% સાદા વ્યાજે {t} વર્ષમાં {rs(int(i))} વ્યાજ મળે, તો મુદ્દલ?', rs(P0), near(r, P0, [P0 + 500, P0 * 2], fmt=rs), f'{n(i)} × 100 ÷ ({n(R)} × {t})'
@q(I, 'multiple')
def _(r):
    m, t = r.choice([2, 3, 4]), r.choice([5, 8, 10, 12, 15, 16, 20]); R = F(100 * (m - 1), t); k = r.random() < .5; m2 = r.choice([x for x in (3, 4, 5, 6, 7) if x != m]); 
    if k: need(R.denominator in (1, 2)); return f'સાદા વ્યાજે રકમ {t} વર્ષમાં {m} ગણી થાય છે. વ્યાજનો દર?', pc(R), near(r, R, [F(100 * m, t)], fmt=pc, step=F(5, 2) if R.denominator == 2 else 1), f'વ્યાજ = {m-1} × મુદ્દલ; {(m-1)*100} ÷ {t}'
    v = F(t * (m2 - 1), m - 1); whole(v); return f'સાદા વ્યાજે રકમ {t} વર્ષમાં {m} ગણી થાય છે. કેટલાં વર્ષમાં {m2} ગણી થશે?', f'{v} વર્ષ', near(r, v, [F(t * m2, m) if t * m2 % m == 0 else None, F(t * m2)], fmt=cm('વર્ષ')), f'{m-1} ગણું વ્યાજ {t} વર્ષમાં → {m2-1} ગણું'
@q(I, 'compound')
def _(r):
    P0, R, t = r.choice([1000, 2000, 4000, 5000, 8000, 10000, 12000, 16000, 20000, 25000]), r.choice([4, 5, 8, 10, 12, 15, 20]), r.choice([2, 2, 3]); A = F(P0) * F(100 + R, 100) ** t; whole(A); amt = r.random() < .5; v = int(A) - (0 if amt else P0); si = P0 * R * t // 100; return f'{rs(P0)} પર {R}% દરે {t} વર્ષે વાર્ષિક ચક્રવૃદ્ધિ {"રકમ" if amt else "વ્યાજ"}?', rs(v), near(r, v, [si + (P0 if amt else 0), v + P0 * R // 1000], fmt=rs), f'{n(P0)} × ({n(F(100+R,100))}){p_(t)}' + ('' if amt else f' − {n(P0)}')
@q(I, 'ci-si-difference')
def _(r):
    P0, R = r.choice([1500, 2500, 4000, 5000, 6000, 8000, 10000, 12500, 15000]), r.choice([4, 5, 6, 8, 10, 12, 20]); d = F(P0 * R * R, 10000); whole(d)
    if r.random() < .5: return f'{rs(P0)} પર {R}% દરે 2 વર્ષના ચક્રવૃદ્ધિ અને સાદા વ્યાજનો તફાવત?', rs(int(d)), near(r, int(d), [int(d) * 2, P0 * R // 1000], fmt=rs), f'{n(P0)} × ({R}/100)²'
    return f'{R}% દરે 2 વર્ષના ચક્રવૃદ્ધિ અને સાદા વ્યાજનો તફાવત {rs(int(d))} છે. મુદ્દલ?', rs(P0), near(r, P0, [int(d) * 100 // R, P0 * 2], fmt=rs), f'{n(d)} × (100/{R})²'
@q(I, 'half-yearly')
def _(r):
    P0, R = r.choice([4000, 8000, 10000, 16000, 20000, 40000]), r.choice([8, 10, 12, 20]); m = r.choice([2, 3]); A = F(P0) * F(200 + R, 200) ** m; whole(A); v = int(A) - P0; return f'{rs(P0)} પર વાર્ષિક {R}% દરે, વ્યાજ છ માસે ઉમેરાય તો {"1" if m==2 else "1½"} વર્ષનું ચક્રવૃદ્ધિ વ્યાજ?', rs(v), near(r, v, [P0 * R * m // 200, int(P0 * F(100 + R, 100) ** 2) - P0], fmt=rs), f'દર {n(F(R,2))}%, {m} વાર: {n(P0)} × ({n(F(200+R,200))}){p_(m)} − {n(P0)}'
@q(I, 'ci-times')
def _(r):
    m, t = r.choice([2, 3]), r.choice([3, 4, 5, 6]); k = r.choice([2, 3, 4]); return f'ચક્રવૃદ્ધિ વ્યાજે રકમ {t} વર્ષમાં {m} ગણી થાય છે. {m**k} ગણી કેટલાં વર્ષમાં થશે?', f'{t*k} વર્ષ', near(r, t * k, [t * m ** (k - 1), t + k, t * (m ** k - 1) // (m - 1)], fmt=cm('વર્ષ')), f'{m**k} = {m}{p_(k)} → {t} × {k}'
@q(I, 'depreciation')
def _(r):
    P0, R = r.choice([20000, 40000, 50000, 60000, 80000, 100000]), r.choice([5, 10, 15, 20, 25]); t = r.choice([2, 2, 3]); v = F(P0) * F(100 - R, 100) ** t; whole(v); return f'{rs(P0)} નું કમ્પ્યુટર દર વર્ષે {R}% ઘસાય છે. {t} વર્ષ પછી કિંમત?', rs(int(v)), near(r, int(v), [P0 * (100 - R * t) // 100, int(P0 * F(100 - R, 100))], fmt=rs), f'{n(P0)} × ({n(F(100-R,100))}){p_(t)}'
@q(I, 'two-amounts')
def _(r):
    P0, R = r.choice([2000, 3000, 4000, 5000, 6000]), r.choice([5, 6, 8, 10, 12]); a, b = r.choice([(2, 5), (3, 5), (2, 4), (3, 7), (4, 6)]); A, B = P0 + P0 * R * a // 100, P0 + P0 * R * b // 100; return f'સાદા વ્યાજે એક રકમ {a} વર્ષમાં {rs(A)} અને {b} વર્ષમાં {rs(B)} થાય છે. મુદ્દલ?', rs(P0), near(r, P0, [P0 + P0 * R // 100, A - (B - A)], fmt=rs), f'1 વર્ષનું વ્યાજ {(B-A)//(b-a)}; {n(A)} − {a} × {(B-A)//(b-a)}'
