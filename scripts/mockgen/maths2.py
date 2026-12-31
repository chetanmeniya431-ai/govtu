from core import *
from maths1 import T, p_, cm, pc, whole, fac, fs
import math

# ---------- ratio and proportion
R_ = T + 'ratio-proportion'; ra = lambda *a: ' : '.join(str(x // gcd(*a)) for x in a)
@q(R_, 'combine')
def _(r):
    a, b, c, d = [r.randint(2, 9) for _ in range(4)]; need(gcd(a, b) == 1 and gcd(c, d) == 1 and b != c); v = ra(a * c, b * c, b * d); return f'a : b = {a} : {b} અને b : c = {c} : {d} હોય, તો a : b : c = ?', v, [x for x in (f'{a} : {b} : {d}', ra(a * d, b * c, b * d), ra(a * c, b * d, b * c), ra(a * b, b * c, c * d)) if x != v], f'b ને {lcm(b,c)} કરો'
@q(R_, 'divide-amount')
def _(r):
    a = r.sample(range(2, 10), 3); u = r.choice([50, 80, 100, 120, 150, 200]); i, j = r.sample(range(3), 2); s = sum(a); need(a[i] > a[j]); 
    if r.random() < .5: return f'{rs(s*u)} ને {a[0]} : {a[1]} : {a[2]} માં વહેંચતાં સૌથી મોટો ભાગ?', rs(max(a) * u), near(r, max(a) * u, [min(a) * u, sorted(a)[1] * u], fmt=rs), f'{s} ભાગ → 1 ભાગ {u}'
    P_ = 'ABC'; return f'રકમ A, B, C વચ્ચે {a[0]} : {a[1]} : {a[2]} માં વહેંચાઈ. {P_[i]} ને {P_[j]} થી {rs((a[i]-a[j])*u)} વધુ મળ્યા. કુલ રકમ?', rs(s * u), near(r, s * u, [(s + 1) * u, a[i] * u], fmt=rs), f'{a[i]-a[j]} ભાગ = {(a[i]-a[j])*u} → 1 ભાગ {u}'
@q(R_, 'add-to-ratio')
def _(r):
    a, b, c, d = [r.randint(2, 12) for _ in range(4)]; x = r.randint(2, 12); k = r.randint(2, 12); A, B = a * k, b * k; g = F(A + x, B + x); need(gcd(a, b) == 1 and a != b and g.denominator < 16); return f'બે સંખ્યા {a} : {b} માં છે. બંનેમાં {x} ઉમેરતાં ગુણોત્તર {g.numerator} : {g.denominator} થાય છે. {"મોટી" if max(A,B) else ""} સંખ્યા?', max(A, B), near(r, max(A, B), [min(A, B), max(A, B) + x]), f'({a}k + {x}) : ({b}k + {x}) → k = {k}'
@q(R_, 'proportionals')
def _(r):
    k = r.choice(['mean', 'third', 'fourth'])
    if k == 'mean': a, b, m = r.randint(1, 6), r.randint(2, 9), r.randint(1, 4); need(a != b); x, y = a * a * m, b * b * m; return f'{x} અને {y} નું મધ્યમ પ્રમાણપદ (Mean proportional)?', a * b * m, near(r, a * b * m, [(x + y) // 2]), f'√({x} × {y})'
    a, m = r.randint(2, 12), r.randint(2, 4); s = r.randint(1, 4); x, y = a * s, a * m * s
    if k == 'third': return f'{x} અને {y} નું ત્રીજું પ્રમાણપદ (Third proportional)?', y * y // x, near(r, y * y // x, [2 * y - x, x * y]), f'{y}² ÷ {x}'
    c = r.randint(3, 15); need(c != y); return f'{x}, {y}, {c} નું ચોથું પ્રમાણપદ (Fourth proportional)?', y * c // x, near(r, y * c // x, [y + c - x]), f'{y} × {c} ÷ {x}'
@q(R_, 'coins')
def _(r):
    a, b, c = r.sample(range(1, 8), 3); need(gcd(a, b, c) == 1); k = r.randint(10, 40); need((b * k) % 2 == 0 and True); v = F(a * k) + F(b * k * 2) + F(c * k * 5); return f'થેલીમાં ₹1, ₹2 અને ₹5 ના સિક્કા {a} : {b} : {c} માં છે. કુલ {rs(int(v))} છે. ₹2 ના કેટલા સિક્કા?', b * k, near(r, b * k, [a * k, c * k, 2 * b * k]), f'{a} + {2*b} + {5*c} = {a+2*b+5*c}; {n(v)} ÷ {a+2*b+5*c} = {k}'
@q(R_, 'milk-water')
def _(r):
    a, b = r.choice([(3, 1), (4, 1), (5, 2), (7, 2), (7, 3), (5, 3), (3, 2), (8, 3), (4, 3)]); k = r.randint(3, 12); c, d = r.choice([(2, 1), (3, 2), (1, 1), (5, 4), (4, 3), (3, 1)]); x = F(a * k * d, c) - b * k; whole(x); need(x > 0); return f'{(a+b)*k} લિટર મિશ્રણમાં દૂધ અને પાણી {a} : {b} છે. ગુણોત્તર {c} : {d} કરવા કેટલું પાણી ઉમેરવું?', f'{n(x)} લિટર', near(r, x, [b * k, x + b], step=1, fmt=cm('લિટર')), f'દૂધ {a*k} એ જ રહે; પાણી {n(F(a*k*d,c))} જોઈએ, છે {b*k}'
@q(R_, 'income-expense')
def _(r):
    a, b, c, d = [r.randint(2, 9) for _ in range(4)]; s = r.choice([1000, 2000, 3000, 4000]); D = a * d - b * c; need(D != 0 and gcd(a, b) == 1 and gcd(c, d) == 1); k = F(s * (d - c), D); m = F(s * (b - a), -D) if False else F(a * k - s, c); need(k > 0 and m > 0 and k.denominator == 1 and m.denominator == 1 and k * a < 90000); return f'A અને B ની આવક {a} : {b} અને ખર્ચ {c} : {d} માં છે. દરેક {rs(s)} બચાવે છે. A ની આવક?', rs(int(a * k)), near(r, int(a * k), [int(b * k), int(c * m)], fmt=rs), f'{a}x − {c}y = {b}x − {d}y = {s} → x = {n(k)}'

# ---------- time and work
W = T + 'time-work'
DPS = [(10, 15, 6), (12, 24, 8), (20, 30, 12), (12, 6, 4), (15, 30, 10), (18, 9, 6), (24, 8, 6), (20, 5, 4), (30, 20, 12), (36, 18, 12), (40, 60, 24), (45, 30, 18), (12, 4, 3), (24, 12, 8), (28, 21, 12), (36, 45, 20), (14, 35, 10)]
dy = cm('દિવસ')
@q(W, 'together')
def _(r):
    a, b, t = r.choice(DPS); 
    if r.random() < .5: return f'A એક કામ {a} દિવસમાં અને B {b} દિવસમાં કરે છે. બંને સાથે?', dy(t), near(r, t, [F(a + b, 2) if (a + b) % 2 == 0 else a + b, abs(a - b)], step=1, fmt=dy), f'{a} × {b} ÷ ({a} + {b})'
    return f'A અને B સાથે કામ {t} દિવસમાં કરે છે. A એકલો {a} દિવસમાં કરે, તો B એકલો?', dy(b), near(r, b, [a - t, a + t], fmt=dy), f'1/{t} − 1/{a} = 1/{b}'
@q(W, 'three-pairs')
def _(r):
    a, b, c = r.sample([10, 12, 15, 20, 24, 30, 40, 60], 3); s = F(1, a) + F(1, b) + F(1, c); t = 1 / s; need(t.denominator in (1, 2)); x, y, z = 1 / (F(1, a) + F(1, b)), 1 / (F(1, b) + F(1, c)), 1 / (F(1, a) + F(1, c)); need(all(v.denominator == 1 for v in (x, y, z))); return f'A-B સાથે {x} દિવસમાં, B-C {y} દિવસમાં અને A-C {z} દિવસમાં કામ કરે છે. ત્રણેય સાથે?', dy(t), near(r, t, [2 * t, t / 2], step=1, fmt=dy), f'(1/{x} + 1/{y} + 1/{z}) ÷ 2 = 1/{n(t)}'
@q(W, 'leaves')
def _(r):
    a, b, _t = r.choice(DPS); m = r.randint(2, 6); left = 1 - m * (F(1, a) + F(1, b)); need(left > 0); v = left * b; need(v.denominator in (1, 2)); return f'A કામ {a} દિવસમાં, B {b} દિવસમાં કરે છે. {m} દિવસ સાથે કામ કરી A જતો રહે છે. બાકીનું B કેટલા દિવસમાં કરશે?', dy(v), near(r, v, [b - m, v + m], step=1, fmt=dy), f'બાકી {fr(left)} × {b}'
@q(W, 'efficiency')
def _(r):
    k = r.choice([2, 3, F(3, 2), F(5, 4), F(4, 3)]); d = r.choice([6, 8, 10, 12, 15, 18, 20, 24]); v = F(d) * (k + 1) / k * 1; # A alone
    b = F(d) * (k + 1); whole(v); whole(b); t = {2: '2 ગણો', 3: '3 ગણો', F(3, 2): '50% વધુ', F(5, 4): '25% વધુ', F(4, 3): '1/3 ભાગ વધુ'}[k]; return f'A, B થી {t} કાર્યક્ષમ છે. બંને સાથે કામ {d} દિવસમાં કરે, તો A એકલો?', dy(v), near(r, v, [b, d * 2], fmt=dy), f'ક્ષમતા {fr(k).replace("/", " : ") if k.denominator>1 else str(k)+" : 1"}; {d} × {n(k+1)} ÷ {n(k)}' if isinstance(k, F) else f'ક્ષમતા {k} : 1; {d} × {k+1} ÷ {k}'
@q(W, 'pipes')
def _(r):
    a, b, _t = r.choice(DPS); c = r.choice([20, 24, 30, 36, 40, 60]); hr = cm('કલાક'); k = r.random() < .5
    if k: need(a < c); v = 1 / (F(1, a) - F(1, c)); need(v.denominator in (1, 2)); return f'નળ ટાંકી {a} કલાકમાં ભરે છે, પણ લીકેજને લીધે {n(v)} કલાક લાગે છે. લીકેજ એકલું ભરેલી ટાંકી કેટલા કલાકમાં ખાલી કરે?', hr(c), near(r, c, [v - a, v + a], fmt=hr), f'1/{a} − 1/{n(v)} = 1/{c}' if v.denominator == 1 else f'1/{a} − 2/{v.numerator} = 1/{c}'
    s = F(1, a) + F(1, b) - F(1, c); need(s > 0); v = 1 / s; need(v.denominator in (1, 2)); return f'બે નળ ટાંકી {a} અને {b} કલાકમાં ભરે છે; ત્રીજો {c} કલાકમાં ખાલી કરે છે. ત્રણેય ખુલ્લા હોય તો ભરાતાં?', hr(v), near(r, v, [_t, 1 / (F(1, a) + F(1, b) + F(1, c)) if (1 / (F(1, a) + F(1, b) + F(1, c))).denominator == 1 else None], step=1, fmt=hr), f'1/{a} + 1/{b} − 1/{c} = {fr(s)}'
@q(W, 'alternate-days')
def _(r):
    a, b, _t = r.choice(DPS); L_ = lcm(a, b); x, y = L_ // a, L_ // b; c, d = divmod(L_, x + y); t = F(2 * c); 
    if d: t += F(d, x) if d <= x else 1 + F(d - x, y)
    need(t.denominator in (1, 2)); return f'A કામ {a} દિવસમાં અને B {b} દિવસમાં કરે છે. A થી શરૂ કરી વારાફરતી એક-એક દિવસ કામ કરે, તો કેટલા દિવસ?', dy(t), near(r, t, [F(_t), t + 1, t - 1], step=1, fmt=dy), f'કુલ {L_} એકમ; 2 દિવસમાં {x+y}'
@q(W, 'fraction-work')
def _(r):
    f = r.choice([F(1, 4), F(2, 5), F(1, 3), F(3, 8), F(2, 3), F(3, 5), F(5, 8), F(3, 4)]); T_ = r.choice([20, 24, 30, 32, 40, 48, 60]); a = f * T_; whole(a); return f'એક વ્યક્તિ કામનો {fr(f)} ભાગ {a} દિવસમાં કરે છે. બાકીનું કામ કેટલા દિવસમાં?', dy(T_ - a), near(r, T_ - a, [T_, a], fmt=dy), f'આખું કામ {T_} દિવસ'

# ---------- wages, chain rule
Wc = T + 'wages-chain-rule'
@q(Wc, 'men-days-hours')
def _(r):
    a, d, h = r.randint(6, 30), r.randint(6, 24), r.choice([6, 7, 8, 9]); h2 = r.choice([5, 6, 8, 9, 10]); d2 = r.randint(5, 24); v = F(a * d * h, d2 * h2); whole(v); need(d2 != d); return f'{a} માણસ રોજ {h} કલાક કામ કરી {d} દિવસમાં કામ પૂરું કરે છે. રોજ {h2} કલાક કામ કરી {d2} દિવસમાં પૂરું કરવા કેટલા માણસ?', n(v), near(r, v, [F(a * d, d2) if a * d % d2 == 0 else None, a], step=1 if v < 20 else 2), f'{a} × {d} × {h} ÷ ({d2} × {h2})'
@q(Wc, 'work-size')
def _(r):
    a, d, w = r.randint(4, 20), r.randint(5, 20), r.choice([40, 50, 60, 80, 100, 120]); b, w2 = r.randint(4, 24), r.choice([60, 90, 100, 120, 150, 200]); v = F(a * d * w2, b * w); whole(v); need(a != b); return f'{a} મજૂર {w} m દીવાલ {d} દિવસમાં બનાવે છે. {b} મજૂર {w2} m દીવાલ કેટલા દિવસમાં બનાવશે?', dy(v), near(r, v, [F(a * d, b) if a * d % b == 0 else None, v + d], step=1, fmt=dy), f'{a} × {d} × {w2} ÷ ({b} × {w})'
@q(Wc, 'food-stock')
def _(r):
    m, d, x, e = r.choice([300, 400, 500, 600, 800, 1000, 1200]), r.choice([20, 24, 30, 36, 40, 45, 60]), r.randint(5, 15), r.choice([100, 200, 300, 400, 500, -100, -200]); v = F(m * (d - x), m + e); need(m + e > 0 and v.denominator == 1); return f'છાવણીમાં {n(m)} સૈનિકો માટે {d} દિવસનું અનાજ છે. {x} દિવસ પછી {abs(e)} સૈનિક {"આવે" if e>0 else "જતા રહે"} છે. બાકીનું અનાજ કેટલા દિવસ ચાલશે?', dy(v), near(r, v, [d - x, F(m * d, m + e) if m * d % (m + e) == 0 else None], step=1 if v < 30 else 2, fmt=dy), f'{n(m)} × {d-x} ÷ {n(m+e)}'
@q(Wc, 'share-wages')
def _(r):
    a, b, _t = r.choice(DPS); g = F(b, a); s = g.numerator + g.denominator; w = s * r.choice([200, 300, 400, 500, 600]); return f'A કામ {a} દિવસમાં અને B {b} દિવસમાં કરે છે. સાથે કામ કરી {rs(w)} મળ્યા. A નો ભાગ?', rs(w * g.numerator // s), near(r, w * g.numerator // s, [w * g.denominator // s, w // 2], fmt=rs), f'ક્ષમતા {g.numerator} : {g.denominator}'
@q(Wc, 'three-wages')
def _(r):
    a, b, t = r.choice([(6, 8, 3), (12, 15, 5), (10, 15, 4), (8, 12, 4), (20, 30, 10), (15, 20, 6)]); c = F(1, t) - F(1, a) - F(1, b); need(c > 0); L_ = lcm(a, b, t); w = L_ * r.choice([50, 60, 100, 150]); 
    if w < 1200: w *= 4
    return f'A કામ {a} દિવસમાં અને B {b} દિવસમાં કરે છે. C ની મદદથી ત્રણેય {t} દિવસમાં પૂરું કરે છે. કુલ મજૂરી {rs(w)} માંથી C ને?', rs(int(c * t * w)), near(r, int(c * t * w), [int(F(t, a) * w), int(F(t, b) * w), int(w / 3)], fmt=rs), f'C નો ભાગ = 1 − {t}/{a} − {t}/{b} = {fr(c*t)}'
@q(Wc, 'men-women')
def _(r):
    m, w = r.choice([(4, 6), (3, 5), (5, 8), (6, 9), (8, 12), (10, 15), (12, 18), (6, 10)]); d = r.choice([10, 12, 15, 18, 20, 24]); a, b = r.randint(2, 12), r.randint(2, 12); v = F(d) / (F(a, m) + F(b, w)); whole(v); need(v != d); return f'{m} પુરુષ અથવા {w} સ્ત્રી કામ {d} દિવસમાં કરે છે. {a} પુરુષ અને {b} સ્ત્રી સાથે કેટલા દિવસમાં?', dy(v), near(r, v, step=1, fmt=dy), f'{m} પુ = {w} સ્ત્રી; {a}/{m} + {b}/{w} = {fr(F(a,m)+F(b,w))} → {d} ÷ {fr(F(a,m)+F(b,w))}'
@q(Wc, 'join-midway')
def _(r):
    m, d, x, e = r.choice([12, 15, 16, 18, 20, 24, 30]), r.choice([12, 15, 18, 20, 24, 30]), r.randint(3, 10), r.choice([3, 4, 5, 6, 8, 10, 12]); v = F(m * (d - x), m + e); need(d > x and v.denominator == 1); return f'{m} માણસ એક કામ {d} દિવસમાં કરે છે. {x} દિવસ પછી બીજા {e} માણસ જોડાય છે. બાકીનું કામ કેટલા દિવસમાં?', dy(v), near(r, v, [d - x, v + x], step=1, fmt=dy), f'{m} × {d-x} ÷ {m+e}'

# ---------- speed, time, distance
Sp = T + 'speed-time-distance'; kh = cm('km/h'); km = cm('km')
@q(Sp, 'convert')
def _(r):
    k = r.randint(2, 12) * 18; t = r.choice([6, 8, 9, 12, 15, 20]); return f'{k} km/h ની ઝડપે {t} સેકન્ડમાં કેટલું અંતર કપાય?', f'{k*5//18*t} m', near(r, k * 5 // 18 * t, [k * t, k * 5 // 18 * t // 2], fmt=cm('m')), f'{k} × 5/18 = {k*5//18} m/s; × {t}'
@q(Sp, 'average-speed')
def _(r):
    a, b = r.choice([(60, 40), (30, 20), (40, 24), (60, 30), (12, 4), (45, 30), (50, 75), (80, 120), (90, 60), (36, 12), (48, 24), (20, 5), (70, 30), (15, 10)]); v = F(2 * a * b, a + b)
    if r.random() < .55: return f'એક વ્યક્તિ {a} km/h થી જાય અને એ જ રસ્તે {b} km/h થી પાછી આવે છે. સરેરાશ ઝડપ?', kh(v), near(r, v, [F(a + b, 2)], step=2, fmt=kh), f'2 × {a} × {b} ÷ {a+b}'
    x, y = r.randint(2, 5), r.randint(1, 4); v = F(a * x + b * y, x + y); need(v.denominator in (1, 2, 5) and x != y); return f'કાર {x} કલાક {a} km/h થી અને {y} કલાક {b} km/h થી ચાલે છે. આખી મુસાફરીની સરેરાશ ઝડપ?', kh(v), near(r, v, [F(a + b, 2), F(2 * a * b, a + b)] if F(2 * a * b, a + b).denominator <= 5 else [F(a + b, 2)], step=2, fmt=kh), f'({a*x} + {b*y}) ÷ {x+y}'
@q(Sp, 'late-early')
def _(r):
    a, b = r.choice([(4, 5), (5, 6), (3, 4), (10, 12), (12, 15), (40, 50), (30, 40), (20, 25), (15, 20)]); l, e = r.choice([(5, 5), (10, 5), (6, 6), (10, 10), (12, 8), (15, 5), (15, 15), (7, 5), (9, 6)]); v = F(a * b * (l + e), (b - a) * 60); need(v.denominator in (1, 2, 4)); return f'{a} km/h થી ચાલતાં {l} મિનિટ મોડા અને {b} km/h થી ચાલતાં {e} મિનિટ વહેલા પહોંચાય છે. અંતર?', km(v), near(r, v, [v * 2, F(a * b, b - a)], step=1 if v < 20 else 5, fmt=km), f'{a} × {b} ÷ ({b} − {a}) × {l+e}/60'
@q(Sp, 'fraction-speed')
def _(r):
    p, q_ = r.choice([(3, 4), (4, 5), (5, 6), (6, 7), (2, 3), (7, 8)]); T_ = r.choice([20, 30, 40, 45, 60, 80, 90, 120, 150]); x = F(T_ * (q_ - p), p); whole(x); mi = cm('મિનિટ'); return f'સામાન્ય ઝડપના {p}/{q_} ભાગે ચાલતાં {x} મિનિટ મોડું થાય છે. સામાન્ય સમય?', mi(T_), near(r, T_, [int(T_ + x), int(x) * q_], fmt=mi), f'સમય {q_}/{p} ગણો; વધારો {q_-p}/{p} = {x} મિનિટ'
@q(Sp, 'remaining-speed')
def _(r):
    D, t = r.choice([(12, 45), (30, 60), (60, 120), (48, 60), (90, 120), (24, 60), (40, 60)]); f, g = r.choice([(F(2, 3), F(3, 4)), (F(1, 2), F(2, 3)), (F(1, 3), F(1, 2)), (F(3, 4), F(5, 6)), (F(1, 4), F(2, 5)), (F(1, 2), F(3, 5))]); v = (1 - f) * D / ((1 - g) * F(t, 60)); need(v.denominator in (1, 2)); return f'{D} km અંતર {t} મિનિટમાં કાપવાનું છે. {fr(f)} અંતર {fr(g)} સમયમાં કાપ્યું. બાકીનું સમયસર કાપવા કેટલી ઝડપ જોઈએ?', kh(v), near(r, v, [F(D * 60, t)], step=4, fmt=kh), f'{fr((1-f)*D)} km ÷ {fr((1-g)*t)} મિનિટ × 60'
@q(Sp, 'chase')
def _(r):
    a, b = r.choice([(40, 60), (30, 45), (50, 75), (36, 60), (45, 60), (8, 10), (48, 72), (60, 80), (20, 30)]); h = r.choice([1, 2, 3, F(1, 2)]); d = a * h; t = d / (b - a); need(F(t).denominator in (1, 2)); return f'ચોર {a} km/h થી ભાગે છે. {n(h)} કલાક પછી પોલીસ {b} km/h થી પીછો કરે છે. પોલીસ કેટલા અંતરે પકડશે?', km(F(b * t)), near(r, F(b * t), [F(d), F(a * t)], fmt=km), f'આગળ {n(d)} km; સાપેક્ષ ઝડપ {b-a}; સમય {n(F(t))} કલાક'
@q(Sp, 'meet')
def _(r):
    a, b = r.randrange(30, 81, 5), r.randrange(30, 81, 5); t = r.choice([2, 3, 4, F(5, 2), F(3, 2)]); D = (a + b) * t; whole(D); need(a != b); return f'{n(D)} km દૂરનાં બે શહેરમાંથી બે કાર {a} અને {b} km/h થી એકબીજા તરફ નીકળે છે. કેટલા કલાકે મળશે?', f'{n(t)} કલાક', near(r, F(t), [F(D, a).limit_denominator(1), F(D, abs(a - b)) if D % abs(a - b) == 0 else None], step=F(1, 2), fmt=cm('કલાક')), f'{n(D)} ÷ ({a} + {b})'
@q(Sp, 'race')
def _(r):
    L_ = r.choice([100, 200, 400, 500, 1000]); x = r.choice([5, 10, 20, 25, 40, 50]); y = r.choice([10, 20, 25, 5, 40]); need(x < L_ // 3 and y < L_ // 3 and x != y); v = L_ - F((L_ - x) * (L_ - y), L_); need(v.denominator in (1, 2)); return f'{L_} m ની દોડમાં A, B ને {x} m થી અને B, C ને {y} m થી હરાવે છે. A, C ને કેટલા m થી હરાવશે?', f'{n(v)} m', near(r, v, [F(x + y), F(abs(x - y))], step=1, fmt=cm('m')), f'{L_} − {L_-x} × {L_-y} ÷ {L_}'

# ---------- trains and boats
Tb = T + 'trains-boats'; se = cm('સેકન્ડ')
@q(Tb, 'pole-platform')
def _(r):
    v = r.choice([36, 45, 54, 72, 90, 108]); m = v * 5 / 18; L_ = r.randrange(100, 401, 10); p = r.choice([0, 0, 100, 150, 200, 250, 300]); t = F(L_ + p) / F(v * 5, 18); need(t.denominator in (1, 2)); return f'{L_} m લાંબી ટ્રેન {v} km/h થી ' + (f'{p} m લાંબા પ્લૅટફૉર્મને' if p else 'થાંભલાને') + ' કેટલી સેકન્ડમાં પસાર કરે?', se(t), near(r, t, [F(L_, v).limit_denominator(1), F(L_) / F(v * 5, 18) if p and (F(L_) / F(v * 5, 18)).denominator <= 2 else None], step=2, fmt=se), f'{L_+p} ÷ {n(F(v*5,18))}'
@q(Tb, 'two-trains')
def _(r):
    a, b = r.choice([36, 45, 54, 60, 72, 90, 42, 48]), r.choice([30, 36, 48, 54, 63, 72]); x, y = r.randrange(100, 301, 10), r.randrange(100, 301, 10); op = r.random() < .6; s = a + b if op else a - b; need(s > 0); t = F(x + y) / F(s * 5, 18); need(t.denominator in (1, 2) and t < 200); return f'{x} m અને {y} m લાંબી ટ્રેન {a} અને {b} km/h થી {"સામસામે" if op else "એક જ દિશામાં"} ચાલે છે. એકબીજીને પસાર કરતાં સમય?', se(t), near(r, t, [t * 2, F(x) / F(s * 5, 18) if (F(x) / F(s * 5, 18)).denominator <= 2 else None], step=2, fmt=se), f'{x+y} ÷ ({s} × 5/18)'
@q(Tb, 'length-from-two')
def _(r):
    m = r.choice([10, 15, 20, 25, 30]); a = r.randint(6, 20); p = r.randrange(60, 401, 20); b = F(p, m) + a; whole(b); return f'ટ્રેન થાંભલાને {a} સેકન્ડમાં અને {p} m લાંબા પુલને {b} સેકન્ડમાં પસાર કરે છે. ટ્રેનની લંબાઈ?', f'{m*a} m', near(r, m * a, [m * int(b), p], fmt=cm('m')), f'ઝડપ {p} ÷ ({b} − {a}) = {m} m/s; × {a}'
@q(Tb, 'boat-speed')
def _(r):
    b, s = r.randint(6, 25), r.randint(1, 5); t1, t2 = r.randint(2, 6), r.randint(2, 6); k = r.choice(['still', 'stream', 'dist']); d, u = b + s, b - s
    if k == 'dist': D = d * u; need(D <= 200); return f'સ્થિર પાણીમાં હોડીની ઝડપ {b} km/h અને વહેણની {s} km/h છે. {D} km જઈને પાછા આવતાં કુલ સમય?', f'{d+u} કલાક', near(r, d + u, [F(2 * D, b) if 2 * D % b == 0 else None], fmt=cm('કલાક')), f'{D}/{d} + {D}/{u} = {u} + {d}'
    return f'હોડી વહેણની દિશામાં {d*t1} km {t1} કલાકમાં અને સામે વહેણે {u*t2} km {t2} કલાકમાં જાય છે. {"સ્થિર પાણીમાં હોડીની" if k=="still" else "વહેણની"} ઝડપ?', kh(b if k == 'still' else s), near(r, b if k == 'still' else s, [s if k == 'still' else b, d, 2 * s if k != 'still' else u], step=1, fmt=kh), f'({d} {"+" if k=="still" else "−"} {u}) ÷ 2'
@q(Tb, 'boat-ratio')
def _(r):
    k = r.choice([2, 3, F(3, 2), F(5, 3)]); s = r.choice([2, 3, 4, 5, 6]); b = F(s) * (k + 1) / (k - 1); need(b.denominator in (1, 2)); return f'સામે વહેણે જતાં લાગતો સમય, વહેણ સાથે જતાં લાગતા સમય કરતાં {n(F(k)) if F(k).denominator<=2 else fr(k)} ગણો છે. વહેણની ઝડપ {s} km/h હોય, તો હોડીની ઝડપ?', kh(b), near(r, b, [F(k) * s if (F(k) * s).denominator <= 2 else None, b + s], step=1, fmt=kh), f'(b + {s}) = {fr(k)}(b − {s})'
@q(Tb, 'man-train')
def _(r):
    v, m = r.choice([60, 63, 54, 48, 66, 72, 75]), r.choice([3, 6, 9, 12]); op = r.random() < .5; s = v + m if op else v - m; t = r.choice([6, 9, 10, 12, 15, 18, 20, 24]); L_ = F(s * 5, 18) * t; whole(L_); return f'ટ્રેન {v} km/h થી ચાલે છે. {"સામેથી" if op else "એ જ દિશામાં"} {m} km/h થી ચાલતા માણસને {t} સેકન્ડમાં પસાર કરે છે. ટ્રેનની લંબાઈ?', f'{L_} m', near(r, L_, [F(v * 5 * t, 18) if v * 5 * t % 18 == 0 else None, F((v - m if op else v + m) * 5 * t, 18) if (v - m if op else v + m) * 5 * t % 18 == 0 else None], fmt=cm('m')), f'({v} {"+" if op else "−"} {m}) × 5/18 × {t}'

# ---------- average
Av = T + 'average'
@q(Av, 'new-old')
def _(r):
    k = r.choice([8, 10, 12, 15, 20, 25]); d = r.choice([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3]); o = r.randint(40, 65); v = o + k * d; whole(v); need(d * 2 == int(d * 2)); return f'{k} વ્યક્તિમાંથી {o} kg વાળી એક વ્યક્તિની જગ્યાએ નવી આવતાં સરેરાશ વજન {n(F(d))} kg વધે છે. નવી વ્યક્તિનું વજન?', f'{n(F(v))} kg', near(r, F(v), [F(o - k * d), F(o) + d], step=2, fmt=cm('kg')), f'{o} + {k} × {n(F(d))}'
@q(Av, 'overlap')
def _(r):
    k = r.choice([5, 6, 7]); N_ = 2 * k - 1; a, b, c = [r.randint(18, 60) for _ in range(3)]; v = k * a + k * b - N_ * c; need(5 < v < 120 and len({a, b, c}) == 3); return f'{N_} સંખ્યાની સરેરાશ {c} છે. પહેલી {k} ની સરેરાશ {a} અને છેલ્લી {k} ની {b} છે. {k}મી સંખ્યા?', v, near(r, v, [a + b - c, v + k], step=2), f'{k*a} + {k*b} − {N_*c}'
@q(Av, 'correction')
def _(r):
    k = r.choice([10, 20, 25, 40, 50, 100]); a = r.randint(30, 70); w, c = r.randint(20, 90), r.randint(20, 90); v = a + F(c - w, k); need(w != c and v.denominator in (1, 2, 5, 10, 20, 25, 50)); return f'{k} સંખ્યાની સરેરાશ {a} મળી. પછી ખબર પડી કે {c} ને બદલે {w} લખાયું હતું. સાચી સરેરાશ?', n(v), near(r, v, [2 * a - v], step=F(1, 2)), f'{a} {"+" if c>w else "−"} {abs(c-w)}/{k}'
@q(Av, 'cricket')
def _(r):
    k = r.randint(8, 19); d = r.randint(1, 4); a = r.randint(20, 48); s = a + d * (k + 1); return f'એક ખેલાડી {k+1}મી ઇનિંગ્સમાં {s} રન કરે છે, એટલે સરેરાશ {d} વધે છે. હવે સરેરાશ?', a + d, near(r, a + d, [a, s - k], step=1), f'{s} − {k} × {d}'
@q(Av, 'combined')
def _(r):
    a, b = r.choice([20, 24, 25, 30, 36, 40]), r.choice([10, 15, 16, 20, 30, 35]); x, y = r.randint(40, 80), r.randint(40, 80); v = F(a * x + b * y, a + b); need(v.denominator in (1, 2, 5) and x != y and a != b)
    if r.random() < .5: return f'{a} છોકરાની સરેરાશ {x} અને {b} છોકરીની સરેરાશ {y} ગુણ છે. આખા વર્ગની સરેરાશ?', n(v), near(r, v, [F(x + y, 2)], step=1), f'({a*x} + {b*y}) ÷ {a+b}'
    g = F(abs(y - v), abs(x - v)); need(v.denominator == 1); return f'વર્ગની સરેરાશ {n(v)}, છોકરાની {x} અને છોકરીની {y} છે. છોકરા : છોકરી?', f'{a//gcd(a,b)} : {b//gcd(a,b)}', [f'{b//gcd(a,b)} : {a//gcd(a,b)}', f'{x} : {y}', f'{a//gcd(a,b)+1} : {b//gcd(a,b)}'], f'|{y} − {n(v)}| : |{x} − {n(v)}|'
@q(Av, 'missing-values')
def _(r):
    L_ = [r.randint(12, 50) for _ in range(4)]; a = r.randint(20, 45); s = a * 6 - sum(L_); need(20 < s < 110); d = r.choice([2, 4, 6, 8, 5, 7]); need((s + d) % 2 == 0); x, y = (s + d) // 2, (s - d) // 2; need(y > 5); f = lambda a, b: f'{a} અને {b}'; return f'{L_[0]}, {L_[1]}, X, Y, {L_[2]}, {L_[3]} ની સરેરાશ {a} છે અને X, Y થી {d} મોટી છે. X અને Y?', f(x, y), [f(x + 1, y + 1), f(x + 2, y + 2), f(x - 2, y - 2), f(y, x)], f'X + Y = {6*a} − {sum(L_)} = {s}'
@q(Av, 'natural-numbers')
def _(r):
    k = r.choice([25, 30, 35, 40, 49, 50, 75, 99]); m = r.choice(['n', 'e', 'o', 't']); d = r.randint(3, 13); v = {'n': F(k + 1, 2), 'e': F(k + 1), 'o': F(k), 't': F(d * 11, 2)}[m]; t = {'n': f'પહેલી {k} પ્રાકૃતિક સંખ્યાની', 'e': f'પહેલી {k} બેકી સંખ્યાની', 'o': f'પહેલી {k} એકી સંખ્યાની', 't': f'{d} ના પહેલા 10 ગુણકની'}[m]; return f'{t} સરેરાશ?', n(v), near(r, v, [F(k), F(k + 1), F(k, 2), F(d * 5)], step=1), {'n': '(n + 1) ÷ 2', 'e': 'n + 1', 'o': 'n', 't': f'{d} × 5.5'}[m]

# ---------- mean median mode
Mm = T + 'mean-median-mode'
@q(Mm, 'relation')
def _(r):
    m, d = r.randint(15, 50), r.randint(1, 5) * r.choice([1, -1]); md = m + d; mo = 3 * md - 2 * m; need(mo > 0); k = r.choice(['mo', 'md', 'me']); why = 'બહુલક = 3 × મધ્યસ્થ − 2 × મધ્યક'
    if k == 'mo': return f'મધ્યક {m} અને મધ્યસ્થ {md} હોય, તો બહુલક આશરે?', mo, near(r, mo, [3 * m - 2 * md, 2 * md - m], step=1), why
    if k == 'md': return f'બહુલક {mo} અને મધ્યક {m} હોય, તો મધ્યસ્થ આશરે?', md, near(r, md, [(mo + m) // 2], step=1), why
    return f'બહુલક {mo} અને મધ્યસ્થ {md} હોય, તો મધ્યક આશરે?', m, near(r, m, [(mo + md) // 2], step=1), why
@q(Mm, 'median')
def _(r):
    k = r.choice([5, 7, 6, 8]); L_ = [r.randint(2, 40) for _ in range(k)]; s = sorted(L_); v = F(s[k // 2]) if k % 2 else F(s[k // 2 - 1] + s[k // 2], 2); raw = L_[k // 2]; need(L_ != s and raw != v); return f'{", ".join(map(str, L_))} નો મધ્યસ્થ?', n(v), near(r, v, [F(raw), F(sum(L_), k).limit_denominator(1)], step=1), 'ગોઠવો: ' + ', '.join(map(str, s))
@q(Mm, 'mean-table')
def _(r):
    x = sorted(r.sample(range(1, 16), 4)); f = [r.randint(1, 8) for _ in x]; v = F(sum(a * b for a, b in zip(x, f)), sum(f)); need(v.denominator in (1, 2, 5)); return 'મધ્યક શોધો.\nx: ' + ', '.join(map(str, x)) + '\nf: ' + ', '.join(map(str, f)), n(v), near(r, v, [F(sum(x), 4), F(sum(a * b for a, b in zip(x, f)), 4)] if F(sum(x), 4).denominator <= 4 else [], step=F(1, 2)), f'{sum(a*b for a,b in zip(x,f))} ÷ {sum(f)}'
@q(Mm, 'mode-range')
def _(r):
    m = r.randint(3, 15); L_ = [m] * 3 + r.sample([x for x in range(2, 25) if x != m], 4); y = r.choice([x for x in L_ if x != m]); L_.append(y); r.shuffle(L_); rg = max(L_) - min(L_); return f'{", ".join(map(str, L_))} માટે બહુલક અને વિસ્તાર (Range) અનુક્રમે?', f'{m}, {rg}', [f'{y}, {rg}', f'{m}, {max(L_)}', f'{m}, {rg+1}', f'3, {rg}'], f'{m} ત્રણ વાર; {max(L_)} − {min(L_)}'
@q(Mm, 'effect')
def _(r):
    m, k = r.randint(12, 40), r.randint(2, 9); t = r.choice(['add', 'mul', 'sub', 'both']); a, b = {'add': (f'{k} ઉમેરતાં', m + k), 'mul': (f'{k} થી ગુણતાં', m * k), 'sub': (f'{k} બાદ કરતાં', m - k), 'both': (f'2 થી ગુણી {k} ઉમેરતાં', 2 * m + k)}[t]; return f'કેટલીક સંખ્યાનો મધ્યક {m} છે. દરેક સંખ્યા{"માંથી" if t == "sub" else "માં" if t == "add" else "ને"} {a} નવો મધ્યક?', b, near(r, b, [m, m * 2 + 2 * k if t == 'both' else m + 2 * k]), 'દરેક સંખ્યા પર થતી ક્રિયા મધ્યક પર પણ થાય'
@q(Mm, 'grouped-mode')
def _(r):
    l, h = r.choice([10, 20, 30, 40]), r.choice([5, 10, 20]); f1 = r.randint(12, 30); f0, f2 = r.randint(4, f1 - 2), r.randint(4, f1 - 2); v = l + F(f1 - f0, 2 * f1 - f0 - f2) * h; need(v.denominator in (1, 2, 4, 5)); return f'બહુલક વર્ગ {l}–{l+h}, f₁ = {f1}, f₀ = {f0}, f₂ = {f2}. બહુલક?', n(v), near(r, v, [F(2 * l + h, 2), l + F(f1 - f2, 2 * f1 - f0 - f2) * h if (F(f1 - f2, 2 * f1 - f0 - f2) * h).denominator <= 5 else None], step=1), f'{l} + ({f1-f0} ÷ {2*f1-f0-f2}) × {h}'
@q(Mm, 'grouped-median')
def _(r):
    N_ = r.choice([20, 40, 50, 60, 80, 100]); l, h = r.choice([10, 20, 30, 40]), r.choice([5, 10]); cf = r.randint(4, N_ // 2 - 2); f = r.randint(N_ // 2 - cf + 1, N_ // 2 + 5); v = l + F(N_ // 2 - cf, f) * h; need(v.denominator in (1, 2, 4, 5)); return f'કુલ આવૃત્તિ {N_}, મધ્યસ્થ વર્ગ {l}–{l+h}, તેની આવૃત્તિ {f} અને તેની આગળની સંચયી આવૃત્તિ {cf}. મધ્યસ્થ?', n(v), near(r, v, [F(2 * l + h, 2)], step=1), f'{l} + (({N_//2} − {cf}) ÷ {f}) × {h}'
@q(Mm, 'variance')
def _(r):
    m, d = r.randint(6, 30), r.choice([1, 2, 3, 4, 5]); L_ = [m - 2 * d, m - d, m, m + d, m + 2 * d]; need(L_[0] > 0); v = 2 * d * d; return f'{", ".join(map(str, L_))} નું વિચરણ (Variance)?', v, near(r, v, [d * d, 10 * d * d, 4 * d]), f'મધ્યક {m}; વર્ગ-ફરકનો સરવાળો {10*d*d} ÷ 5'
