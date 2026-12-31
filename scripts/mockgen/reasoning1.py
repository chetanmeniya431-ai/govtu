from core import *
from datetime import date, timedelta
T = 'ta-reasoning/'

# ---------- coding-decoding
C = T + 'coding-decoding'

@q(C, 'shift')
def _(r):
    a, b = r.sample(WORDS, 2); k = r.choice([1, 2, 3, 4, -1, -2, -3])
    return f'{a} = {shift(a, k)} હોય, તો {b} = ?', shift(b, k), [shift(b, -k), shift(b, k + 1), shift(b, k)[:-1] + let(pos(b[-1]) + k + 1)], f'દરેક અક્ષર {"+" if k > 0 else "−"}{abs(k)}'

@q(C, 'growing-shift')
def _(r):
    a, b = r.sample(SHORT, 2); s = r.choice([1, 2]); g = lambda w, s=s, d=1: ''.join(let(pos(c) + d * (s + i)) for i, c in enumerate(w))
    return f'{a} = {g(a)} હોય, તો {b} = ?', g(b), [g(b, s, -1), g(b, s + 1), shift(b, s)], 'અક્ષર ક્રમ પ્રમાણે ' + ', '.join(f'+{s+i}' for i in range(4))

@q(C, 'alternate-shift')
def _(r):
    a, b = r.sample(WORDS, 2); k = r.choice([1, 2, 3]); g = lambda w, k=k: ''.join(let(pos(c) + (k if i % 2 == 0 else -k)) for i, c in enumerate(w))
    return f'{a} = {g(a)} હોય, તો {b} = ?', g(b), [g(b, -k), shift(b, k), g(b, k + 1)], f'વારાફરતી +{k}, −{k}'

@q(C, 'opposite')
def _(r):
    a, b = r.sample(SHORT, 2); g = lambda w: ''.join(let(27 - pos(c)) for c in w)
    return f'{a} = {g(a)} હોય, તો {b} = ?', g(b), [shift(g(b), 1), g(b)[::-1], shift(g(b), -1)], 'સામેનો અક્ષર: 27 − ક્રમ'

@q(C, 'reverse-shift')
def _(r):
    a, b = r.sample(WORDS, 2); k = r.choice([1, 2, -1]); g = lambda w: shift(w[::-1], k)
    return f'{a} ને {g(a)} લખાય, તો {b} ને શું લખાય?', g(b), [shift(b, k), b[::-1], shift(b[::-1], -k)], f'શબ્દ ઊલટાવો, પછી દરેક અક્ષર {"+" if k > 0 else "−"}{abs(k)}'

@q(C, 'letter-sum')
def _(r):
    a, b = r.sample(SHORT, 2); s = lambda w: sum(map(pos, w)); m = r.choice(['sum', 'len', 'rev'])
    f = {'sum': s, 'len': lambda w: s(w) + len(w), 'rev': lambda w: sum(27 - pos(c) for c in w)}[m]
    why = {'sum': 'અક્ષરના ક્રમનો સરવાળો (A = 1)', 'len': 'ક્રમનો સરવાળો + અક્ષરની સંખ્યા', 'rev': 'ઊલટા ક્રમનો સરવાળો (A = 26, Z = 1)'}[m]
    return f'{a} = {f(a)} હોય, તો {b} = ?', f(b), near(r, f(b), step=1), why

@q(C, 'letter-average')
def _(r):
    a, b = r.sample(SHORT, 2); k = r.choice([2, 3]); f = lambda w: sum(map(pos, w)) * k
    return f'{a} = {f(a)} અને A = {k} હોય, તો {b} = ?', f(b), near(r, f(b), [f(b) // k, f(b) + k, f(b) - k]), f'ક્રમનો સરવાળો × {k}'

@q(C, 'word-chain')
def _(r):
    facts = [('આકાશનો રંગ કયો?', 'વાદળી'), ('લોહીનો રંગ કયો?', 'લાલ'), ('દૂધનો રંગ કયો?', 'સફેદ'), ('ઘાસનો રંગ કયો?', 'લીલો'), ('હળદરનો રંગ કયો?', 'પીળો'), ('કોલસાનો રંગ કયો?', 'કાળો')]
    qn, col = r.choice(facts); cs = [c for _, c in facts]; r.shuffle(cs); i = cs.index(col); need(i < 5)
    chain = ', '.join(f"'{cs[j]}' ને '{cs[j+1]}'" for j in range(5))
    return f'જો {chain} કહેવાય, તો {qn}', cs[i + 1], [col] + [c for c in cs if c not in (col, cs[i + 1])], f"{col} ને '{cs[i+1]}' કહેવાય છે"

@q(C, 'sentence-code')
def _(r):
    eng = r.sample(['server', 'is', 'fast', 'data', 'very', 'secure', 'cloud', 'new', 'system', 'good', 'network', 'big'], 7); code = r.sample(['ka', 'pi', 'to', 'na', 'ri', 'mo', 'lu', 'ze', 'ta', 'vo'], 7)
    a, b, c, d, e, f, g = eng; m = dict(zip(eng, code))
    def s(ws):
        k = [m[w] for w in ws]; w2 = ws[:]; r.shuffle(k); r.shuffle(w2); return f"'{' '.join(w2)}' = '{' '.join(k)}'"
    return f"એક કોડમાં {s([a, b, c])}, {s([a, d, e])} અને {s([b, f, g])}. તો '{a}' માટેનો કોડ કયો?", m[a], [m[b], m[c], m[d]], f"પહેલા બે વાક્યમાં સરખો શબ્દ '{a}' અને સરખો કોડ '{m[a]}'"

@q(C, 'digit-map')
def _(r):
    a, b = r.sample([w for w in SHORT + WORDS if len(set(w)) == len(w)], 2); ls = sorted(set(a + b)); need(len(ls) <= 9)
    ds = r.sample('123456789', len(ls)); m = dict(zip(ls, ds)); pool = [w for w in SHORT + WORDS if set(w) <= set(ls) and w not in (a, b)]; need(pool)
    w = r.choice(pool); c = lambda x: ''.join(m[k] for k in x); x = c(w)
    ws = [x[1] + x[0] + x[2:], x[:-2] + x[-1] + x[-2], x[0] + x[2] + x[1] + x[3:]]
    return f'{a} = {c(a)} અને {b} = {c(b)} હોય, તો {w} = ?', x, ws, 'દરેક અક્ષરનો અંક ઉપરથી વાંચો'

@q(C, 'decode')
def _(r):
    a, b = r.sample(WORDS, 2); need(len(a) and True); k = r.choice([1, 2, 3])
    others = [w for w in WORDS if len(w) == len(b) and w != b]; need(len(others) >= 3)
    return f'{a} ને {shift(a, k)} લખાય છે. તો {shift(b, k)} કયા શબ્દનો કોડ છે?', b, r.sample(others, 3), f'દરેક અક્ષર પાછળ {k}'

@q(C, 'vowel-consonant')
def _(r):
    a, b = r.sample(WORDS, 2); g = lambda w, v=1, c=-1: ''.join(let(pos(x) + (v if x in 'AEIOU' else c)) for x in w)
    return f'{a} = {g(a)} હોય, તો {b} = ?', g(b), [g(b, -1, 1), shift(b, 1), shift(b, -1)], 'સ્વર +1, વ્યંજન −1'

# ---------- blood relations: (words of the chain, result for a male / female last person)
B = T + 'blood-relations'
CH = [('પિતાના પિતા', 'દાદા'), ('પિતાની માતા', 'દાદી'), ('માતાના પિતા', 'નાના'), ('માતાની માતા', 'નાની'), ('પિતાની બહેન', 'ફોઈ'), ('માતાના ભાઈ', 'મામા'), ('માતાની બહેન', 'માસી'), ('પિતાના ભાઈ', 'કાકા'),
      ('ભાઈની પત્ની', 'ભાભી'), ('બહેનના પતિ', 'બનેવી'), ('પતિના પિતા', 'સસરા'), ('પત્નીના ભાઈ', 'સાળો'), ('પતિની બહેન', 'નણંદ'), ('પુત્રની પત્ની', 'પુત્રવધૂ'), ('પુત્રીના પતિ', 'જમાઈ'), ('ભાઈનો પુત્ર', 'ભત્રીજો'), ('બહેનનો પુત્ર', 'ભાણેજ'), ('પુત્રનો પુત્ર', 'પૌત્ર'), ('પુત્રીનો પુત્ર', 'દોહિત્ર'), ('પતિના નાના ભાઈ', 'દિયર'), ('પત્નીની માતા', 'સાસુ')]

def rel3(r, right):
    return r.sample([b for _, b in CH if b != right], 3)

@q(B, 'pointing-long', cap=12)
def _(r):
    P = [('મારી માતાના એકમાત્ર પુત્રની પુત્રી', 'પુત્રી', 'પુરુષ'), ('મારા પિતાના એકમાત્ર પુત્રનો પુત્ર', 'પુત્ર', 'પુરુષ'), ('મારા દાદાના એકમાત્ર પુત્રની પત્ની', 'માતા', ''), ('મારી માતાની માતાનો એકમાત્ર પુત્ર', 'મામા', ''), ('મારા પિતાની માતાની એકમાત્ર પુત્રી', 'ફોઈ', ''), ('મારી પુત્રીના ભાઈના પિતાની પત્ની', 'પત્ની', 'પુરુષ'), ('મારી પત્નીના પિતાનો એકમાત્ર પુત્ર', 'સાળો', 'પુરુષ'), ('મારા મામાના પિતાની એકમાત્ર પુત્રીનો પતિ', 'પિતા', ''), ('મારા પિતાના સસરાની પત્ની', 'નાની', ''), ('મારા ભાઈની માતાના પતિની માતા', 'દાદી', ''), ('મારા પુત્રના પિતાના પિતા', 'પિતા', 'પુરુષ'), ('મારી બહેનના પિતાના એકમાત્ર ભાઈ', 'કાકા', '')]
    t, a, sex = r.choice(P); nm = r.choice(['રમેશ', 'વિજય', 'અનિલ', 'મુકેશ', 'હિતેશ'])
    return f"એક ફોટો બતાવી {nm}ભાઈએ કહ્યું: 'આ {t} છે.' ફોટાની વ્યક્તિ {nm}ભાઈની શું થાય?", a, rel3(r, a), 'છેડેથી શરૂ કરી એક-એક સંબંધ ખોલો'

@q(B, 'two-step')
def _(r):
    t, a = r.choice([c for c in CH if not c[0].startswith(('પતિ', 'પત્ની'))]); x, y = r.sample('ABCDEFGHKLMNPQRS', 2)
    return f'{x} એ {y} ' + ('ની ' if t.startswith(('માતા', 'બહેન', 'પુત્રી')) else 'ના ') + f'{t} છે. તો {x} એ {y} ને શું થાય?', a, rel3(r, a), f'{t} = {a}'

@q(B, 'symbol-code')
def _(r):
    # people tree: P op1 Q op2 R, computed from sex + generation + side
    ops = {'પિતા': ('M', 'parent'), 'માતા': ('F', 'parent'), 'ભાઈ': ('M', 'sib'), 'બહેન': ('F', 'sib')}
    res = {('પિતા', 'પિતા'): 'દાદા', ('માતા', 'પિતા'): 'દાદી', ('પિતા', 'માતા'): 'નાના', ('માતા', 'માતા'): 'નાની', ('ભાઈ', 'પિતા'): 'કાકા', ('બહેન', 'પિતા'): 'ફોઈ', ('ભાઈ', 'માતા'): 'મામા', ('બહેન', 'માતા'): 'માસી', ('પિતા', 'ભાઈ'): 'પિતા', ('માતા', 'બહેન'): 'માતા', ('ભાઈ', 'બહેન'): 'ભાઈ', ('બહેન', 'ભાઈ'): 'બહેન'}
    sy = r.sample('+−×÷', 4); names = list(ops); r.shuffle(names); m = dict(zip(names, sy)); (a, b), ans = r.choice(list(res.items()))
    p = r.sample('KLMNPQRST', 3); gd = {'પિતા': 'ના', 'માતા': 'ની', 'ભાઈ': 'નો', 'બહેન': 'ની'}
    rule = '; '.join(f"'A {m[k]} B' = A, B {gd[k]} {k}" for k in names)
    return f'{rule}. તો {p[0]} {m[a]} {p[1]} {m[b]} {p[2]} માં {p[0]} એ {p[2]} ને શું થાય?', ans, rel3(r, ans)[:2] + ['ભાઈ' if ans != 'ભાઈ' else 'કાકા'], f'{p[1]} = {p[2]} {gd[b]} {b}; {p[0]} = {p[1]} {gd[a]} {a}'

@q(B, 'family-count', cap=10)
def _(r):
    b, g = r.randint(2, 5), 0; k = r.choice([1, 2])
    if k == 1:
        s = r.randint(2, 6)
        return f'એક પરિવારમાં માતા-પિતા અને {s} પુત્ર છે. દરેક પુત્રને એક જ બહેન છે. પરિવારમાં ઓછામાં ઓછા કેટલા સભ્ય?', s + 3, [2 * s + 2, s + 2, s + 4], 'બધા પુત્રની એ એક જ બહેન'
    s = r.randint(3, 6)
    return f'દાદા-દાદીને {s} પરણેલા પુત્ર છે. દરેક પુત્રને 2 બાળકો છે. બધા સાથે રહે છે. કુલ સભ્ય?', 2 + 2 * s + 2 * s, [2 + 3 * s, 4 * s, 2 + 4 * s + 1], f'2 + {s} પુત્ર + {s} પત્ની + {2*s} બાળકો'

bank(B, 'family-puzzle', [
 ('A અને B પતિ-પત્ની છે. C, A નો પુત્ર છે. D, C ની બહેન છે. E, B ના પિતા છે અને A પુરુષ છે. E એ D ને શું થાય?', 'નાના', ['દાદા', 'મામા', 'કાકા'], 'B = D ની માતા; E = માતાના પિતા'),
 ('P, Q નો ભાઈ છે. R, Q ની માતા છે. S, R ના પિતા છે. T, S ની પત્ની છે. P એ T ને શું થાય?', 'દોહિત્ર', ['પૌત્ર', 'પુત્ર', 'ભત્રીજો'], 'P, R નો પુત્ર; R, T ની પુત્રી'),
 ('K, L ની બહેન છે. M, L ના પિતા છે. N, M ની માતા છે. K એ N ને શું થાય?', 'પૌત્રી', ['દોહિત્રી', 'પુત્રી', 'ભત્રીજી'], 'K, M ની પુત્રી; M, N નો પુત્ર'),
 ('X નો પુત્ર Y છે. Z, Y ની પત્ની છે. W, Z ની પુત્રી છે. X પુરુષ છે. W એ X ને શું થાય?', 'પૌત્રી', ['પુત્રવધૂ', 'દોહિત્રી', 'ભાણેજી'], 'W, Y ની પુત્રી'),
 ('A, B નો ભાઈ છે. C, D ના પિતા છે. E, B ની માતા છે. A અને D ભાઈ છે. E એ C ને શું થાય?', 'પત્ની', ['બહેન', 'માતા', 'પુત્રી'], 'A, B, D ભાઈ-બહેન; C પિતા, E માતા'),
 ('રીમાના પિતાના પિતા, વિપુલના દાદા છે. વિપુલને સગી બહેન નથી અને રીમાના પિતા, વિપુલના કાકા છે. રીમા વિપુલને શું થાય?', 'કાકાની દીકરી બહેન', ['ભત્રીજી', 'ફોઈ', 'ભાણેજી'], 'બંનેના દાદા એક, પિતા જુદા'),
 ('M, N ની પત્ની છે. O, N ની બહેન છે. P, O ના પિતા છે. M એ P ને શું થાય?', 'પુત્રવધૂ', ['પુત્રી', 'બહેન', 'ભત્રીજી'], 'N, P નો પુત્ર'),
 ('G, H ના પતિ છે. I, H ના ભાઈ છે. J, G નો પુત્ર છે. I એ J ને શું થાય?', 'મામા', ['કાકા', 'બનેવી', 'નાના'], 'H = J ની માતા; I = માતાના ભાઈ'),
 ('એક પરિવારમાં બે પિતા, બે પુત્ર અને એક પૌત્ર છે. ઓછામાં ઓછા કેટલા સભ્ય?', '3', ['5', '4', '2'], 'દાદા, પિતા, પુત્ર'),
 ('U ના બે પુત્ર V અને W છે. V ની પત્ની X છે. Y, X નો પુત્ર છે. W એ Y ને શું થાય?', 'કાકા', ['મામા', 'ભાઈ', 'બનેવી'], 'W = Y ના પિતાનો ભાઈ'),
])

# ---------- age and height
A = T + 'age-height'

@q(A, 'ratio-after')
def _(r):
    a, b = r.sample(range(2, 10), 2); k = r.randint(2, 8); t = r.choice([3, 4, 5, 6, 8, 10]); x, y = a * k, b * k; g = F(x + t, y + t); need(g.denominator < 14 and F(a, b).denominator == b and x < 70 and y < 70)
    n1, n2 = r.sample(NAMES, 2)
    return f'{n1} અને {n2}ની ઉંમરનો ગુણોત્તર {a} : {b} છે. {t} વર્ષ પછી તે {g.numerator} : {g.denominator} થશે. {n1}ની હાલની ઉંમર?', f'{x} વર્ષ', near(r, x, [y, x + t], fmt=lambda v: f'{n(v)} વર્ષ'), f'({a}x + {t}) : ({b}x + {t}) → x = {k}'

@q(A, 'ratio-before')
def _(r):
    a, b = r.sample(range(3, 10), 2); k = r.randint(3, 8); t = r.choice([2, 3, 4, 5, 6]); x, y = a * k, b * k; need(min(x, y) > t + 4); g = F(x - t, y - t); need(g.denominator < 14 and F(a, b).denominator == b and x < 70 and y < 70)
    return f'બે મિત્રની હાલની ઉંમરનો ગુણોત્તર {a} : {b} છે. {t} વર્ષ પહેલાં તે {g.numerator} : {g.denominator} હતો. બંનેની હાલની ઉંમરનો સરવાળો?', f'{x+y} વર્ષ', near(r, x + y, [x + y - 2 * t, x + y + t], fmt=lambda v: f'{n(v)} વર્ષ'), f'({a}x − {t}) : ({b}x − {t}) → x = {k}'

@q(A, 'father-times')
def _(r):
    s = r.randint(8, 18); m = r.choice([3, 4]); f = s * m; t = r.choice([4, 5, 6, 8, 10, 12, 15, 16, 20]); g = F(f + t, s + t); need(g in (2, F(5, 2), 3) and f < 65)
    return f'પિતાની ઉંમર પુત્રની ઉંમર કરતાં {m} ગણી છે. {t} વર્ષ પછી તે {n(g)} ગણી થશે. પુત્રની હાલની ઉંમર?', f'{s} વર્ષ', near(r, s, [f, s + t], fmt=lambda v: f'{n(v)} વર્ષ'), f'{m}x + {t} = {n(g)}(x + {t})'

@q(A, 'sum-years-ago')
def _(r):
    s = r.randint(9, 16); t = r.choice([3, 4, 5, 6]); m = r.choice([4, 5, 6]); f = (s - t) * m + t; need(28 <= f <= 58 and s > t + 2)
    return f'પિતા અને પુત્રની ઉંમરનો સરવાળો {f+s} વર્ષ છે. {t} વર્ષ પહેલાં પિતાની ઉંમર પુત્રથી {m} ગણી હતી. પિતાની હાલની ઉંમર?', f'{f} વર્ષ', near(r, f, [f - t, s], fmt=lambda v: f'{n(v)} વર્ષ'), f'{t} વર્ષ પહેલાં સરવાળો {f+s-2*t} = {m+1} ભાગ → પુત્ર {s-t}, પિતા {f-t}'

@q(A, 'average-age')
def _(r):
    k = r.choice([4, 5, 6, 8]); a = r.randint(20, 34); d = r.choice([1, 2, 3]); x = a + d * (k + 1)
    return f'{k} વ્યક્તિની સરેરાશ ઉંમર {a} વર્ષ છે. એક નવી વ્યક્તિ આવતાં સરેરાશ {d} વર્ષ વધે છે. નવી વ્યક્તિની ઉંમર?', f'{x} વર્ષ', near(r, x, [a + d, a + d * k, x + d], fmt=lambda v: f'{n(v)} વર્ષ'), f'{a} + {d} × {k+1}'

@q(A, 'age-difference')
def _(r):
    y = r.randint(8, 30); d = r.randint(4, 12); t = r.randint(3, 9); m = y + t; ans = 2 * y + d; p, s = r.sample(NAMES, 2)
    return f'{p}, {s} થી {d} વર્ષ મોટા છે. {t} વર્ષ પછી {s}ની ઉંમર {m} વર્ષ થશે. બંનેની હાલની ઉંમરનો સરવાળો?', f'{ans} વર્ષ', near(r, ans, [2 * m + d, 2 * y - d], fmt=lambda v: f'{n(v)} વર્ષ'), f'{s} = {m} − {t} = {y}; {p} = {y+d}'

@q(A, 'percent-age')
def _(r):
    y = r.choice([5, 8, 10, 12]); then = r.choice([20, 25, 30, 40]); now = then + y; p = F(now * 100, then); need(p.denominator == 1); d = r.choice([2, 3, 4, 6])
    return f'એક વ્યક્તિનાં લગ્ન {y} વર્ષ પહેલાં થયાં. હાલની ઉંમર લગ્ન વખતની ઉંમરના {n(p)}% છે. લગ્ન વખતે બહેન તેમનાથી {d} વર્ષ નાની હતી. બહેનની હાલની ઉંમર?', f'{now-d} વર્ષ', near(r, now - d, [then - d, now, now + d], fmt=lambda v: f'{n(v)} વર્ષ'), f'વધારો {n(p-100)}% = {y} વર્ષ → ત્યારે {then}, હાલ {now}'

@q(A, 'height-order')
def _(r):
    o = r.sample('ABCDEFKLMPQRST', 5); pairs = [(o[i], o[i + 1]) for i in range(4)]; r.shuffle(pairs); s = '. '.join(f'{a}, {b} થી ઊંચો છે' if r.random() < .5 else f'{b}, {a} થી નીચો છે' for a, b in pairs)
    k, w = r.choice([(0, 'સૌથી ઊંચો'), (1, 'ઊંચાઈમાં બીજો'), (2, 'બરાબર વચ્ચે'), (3, 'નીચેથી બીજો'), (4, 'સૌથી નીચો')])
    return f'{s}. {w} કોણ?', o[k], [x for x in o if x != o[k]], ' > '.join(o)

@q(A, 'height-not-tallest')
def _(r):
    a, b, c, d, e = r.sample(NAMES, 5)
    return f'{a}, {b} થી ઊંચા છે પણ {c} જેટલા ઊંચા નથી. {d}, {e} થી ઊંચા છે પણ {b} થી નીચા છે. ઊંચાઈમાં ઉપરથી ચોથું કોણ?', d, [a, b, e], f'{c} > {a} > {b} > {d} > {e}'

# ---------- direction
D = T + 'direction-sense'
DN = {(0, 1): 'ઉત્તર', (1, 0): 'પૂર્વ', (0, -1): 'દક્ષિણ', (-1, 0): 'પશ્ચિમ', (1, 1): 'ઉત્તર-પૂર્વ', (1, -1): 'દક્ષિણ-પૂર્વ', (-1, -1): 'દક્ષિણ-પશ્ચિમ', (-1, 1): 'ઉત્તર-પશ્ચિમ'}
C8 = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]
sgn = lambda v: (v > 0) - (v < 0)
TR = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25)]

@q(D, 'distance-turns')
def _(r):
    a, b, h = r.choice(TR); x = r.randint(2, 9); i = r.choice([0, 2, 4, 6]); t = r.choice([-2, 2]); u = r.choice(['m', 'km'])
    d1 = C8[i]; d2 = C8[(i + t) % 8]; left = t == -2
    legs = [(d1, a + x), (d2, b), (tuple(-v for v in d1), x)]; px = sum(d[0] * l for d, l in legs); py = sum(d[1] * l for d, l in legs); need(px * px + py * py == h * h)
    s = 'ડાબે' if left else 'જમણે'
    return f'એક વ્યક્તિ {DN[d1]} તરફ {a+x} {u} ચાલે છે, {s} વળી {b} {u} ચાલે છે, ફરી {s} વળી {x} {u} ચાલે છે. શરૂઆતના સ્થાનથી સીધું અંતર?', f'{h} {u}', near(r, h, [a + b, a + b + 2 * x, b], step=1, fmt=lambda v: f'{n(v)} {u}'), f'{DN[d1]} તરફ બાકી {a}, બાજુમાં {b} → √({a}² + {b}²)'

@q(D, 'which-direction')
def _(r):
    i = r.choice([0, 2, 4, 6]); x = y = 0; s = []; first = True; L = r.randint(3, 4)
    for k in range(L):
        l = r.choice([5, 10, 15, 20, 25])
        if first: s.append(f'{DN[C8[i]]} તરફ {l} m')
        else:
            t = r.choice([-2, 2]); i = (i + t) % 8; s.append(('ડાબે' if t < 0 else 'જમણે') + f' વળી {l} m')
        first = False; x += C8[i][0] * l; y += C8[i][1] * l
    need((x, y) != (0, 0)); a = DN[(sgn(x), sgn(y))]
    return f'એક છોકરી {", પછી ".join(s)} ચાલે છે. શરૂઆતના સ્થાનથી તે કઈ દિશામાં છે?', a, r.sample([v for v in DN.values() if v != a], 3), f'પૂર્વ-પશ્ચિમ બાકી {abs(x)}, ઉત્તર-દક્ષિણ બાકી {abs(y)}'

@q(D, 'turn-degrees')
def _(r):
    i = r.randrange(8); t = [(r.choice([45, 90, 135, 180]), r.choice([1, -1])) for _ in range(r.choice([2, 3]))]; tot = sum(a * b for a, b in t); j = (i + tot // 45) % 8; need(i != j)
    s = ', પછી '.join(f'{a}° {"ઘડિયાળની દિશામાં" if b > 0 else "ઘડિયાળની ઊલટી દિશામાં"}' for a, b in t); a = DN[C8[j]]
    return f'{r.choice(NAMES)}નું મોં {DN[C8[i]]} તરફ છે. {s} ફરે, તો હવે મોં કઈ દિશામાં?', a, [DN[C8[(j + 4) % 8]], DN[C8[(j + 2) % 8]], DN[C8[(i - tot // 45) % 8]], DN[C8[(j + 1) % 8]]], f'કુલ ફેરફાર {abs(tot)}° ' + ('ઘડિયાળની દિશામાં' if tot > 0 else 'ઊલટી દિશામાં' if tot < 0 else '')

@q(D, 'shadow')
def _(r):
    morning = r.random() < .5; side = r.choice(['ડાબી', 'જમણી', 'સામે', 'પાછળ']); sh = 6 if morning else 2
    off = {'સામે': 0, 'જમણી': 2, 'પાછળ': 4, 'ડાબી': 6}[side]; f = (sh - off) % 8; a = DN[C8[f]]
    w = {'ડાબી': 'ડાબી બાજુ', 'જમણી': 'જમણી બાજુ', 'સામે': 'બરાબર સામે', 'પાછળ': 'બરાબર પાછળ'}[side]; m = r.choice(NAMES)
    return f'{"સૂર્યોદય પછી તરત" if morning else "સૂર્યાસ્ત પહેલાં"} {m}નો પડછાયો તેમની {w} પડે છે. {m}નું મોં કઈ દિશામાં છે?', a, [DN[C8[k]] for k in (0, 2, 4, 6) if k != f], f'{"સવારે પડછાયો પશ્ચિમમાં" if morning else "સાંજે પડછાયો પૂર્વમાં"}'

@q(D, 'relative-places')
def _(r):
    p = r.sample('ABCDEFGH', 4); ds = [r.choice([0, 2, 4, 6]) for _ in range(3)]; need(ds[0] != ds[1] and (ds[0] + 4) % 8 != ds[1]); L = [r.choice([4, 5, 6, 8]) for _ in range(3)]
    x = y = 0
    for d, l in zip(ds, L): x += C8[d][0] * l; y += C8[d][1] * l
    need((x, y) != (0, 0)); a = DN[(sgn(x), sgn(y))]
    s = '. '.join(f'{p[i+1]}, {p[i]} થી {L[i]} km {DN[C8[ds[i]]]}માં છે' for i in range(3))
    return f'{s}. {p[3]}, {p[0]} થી કઈ દિશામાં છે?', a, r.sample([v for v in DN.values() if v != a], 3), f'{p[0]} ને કેન્દ્રમાં મૂકી આકૃતિ દોરો'

@q(D, 'two-persons')
def _(r):
    a, b, h = r.choice(TR); k = r.choice([1, 2]); t = k
    n1, n2 = r.sample(NAMES, 2); d1, d2 = r.choice([('ઉત્તર', 'પૂર્વ'), ('દક્ષિણ', 'પશ્ચિમ'), ('ઉત્તર', 'પશ્ચિમ'), ('પૂર્વ', 'દક્ષિણ')])
    return f'{n1} અને {n2} એક જ જગ્યાએથી નીકળે છે. {n1} {d1} તરફ {a} km/h અને {n2} {d2} તરફ {b} km/h થી ચાલે છે. {t} કલાક પછી બંને વચ્ચે અંતર?', f'{h*t} km', near(r, h * t, [(a + b) * t, (b - a) * t], step=1, fmt=lambda v: f'{n(v)} km'), f'{a*t} અને {b*t} → √({a*t}² + {b*t}²)'

@q(D, 'wrong-compass')
def _(r):
    i = r.choice([0, 2, 4, 6]); k = r.choice([1, 2, 3, 5, 6, 7]); j = r.choice([x for x in range(8) if x != i]); a = DN[C8[(j - k) % 8]]
    return f'બગડેલા હોકાયંત્રમાં {DN[C8[i]]}ની જગ્યાએ {DN[C8[(i+k)%8]]} દેખાય છે. યંત્ર {DN[C8[j]]} બતાવે, તો સાચી દિશા કઈ?', a, [DN[C8[(j + k) % 8]], DN[C8[(j - k + 4) % 8]], DN[C8[(j - k + 1) % 8]], DN[C8[(j - k + 2) % 8]]], f'યંત્ર {k*45}° ઘડિયાળની દિશામાં ખસેલું છે, એટલે તેટલું પાછું જાઓ'

# ---------- clock
K = T + 'clock'
hm = lambda h, m: f'{h}:{m:02d}'

@q(K, 'angle')
def _(r):
    h, m = r.randint(1, 12), r.choice(range(5, 60, 5)); f = lambda h, m: abs(F(60 * (h % 12) - 11 * m, 2)); a = f(h, m); a = min(a, 360 - a); need(a > 0); w = abs(30 * (h % 12) - 6 * m); w = min(w, 360 - w)
    return f'{hm(h, m)} વાગ્યે ઘડિયાળના બે કાંટા વચ્ચેનો નાનો ખૂણો?', f'{n(a)}°', near(r, a, [w if w else None, a + 10, a - F(5, 2)], step=5, fmt=lambda v: f'{n(v)}°'), f'|30 × {h%12} − 5.5 × {m}|' + (' (180 થી વધુ હોય તો 360 માંથી બાદ)' if f(h, m) > 180 else '')

def when(h, deg):  # minutes after h when the angle first is deg
    c = sorted({F(2 * (30 * h + s * deg), 11) for s in (1, -1)} | {F(2 * (30 * h - 360 + deg), 11)}); c = [x for x in c if 0 <= x < 60]; return c
mix = lambda x: f'{x.numerator//x.denominator} {x.numerator%x.denominator}/{x.denominator}' if x.denominator > 1 else str(x)

@q(K, 'hands-meet')
def _(r):
    h = r.randint(1, 10); m = when(h, 0)[0]
    return f'{h} અને {h+1} વાગ્યાની વચ્ચે બંને કાંટા ક્યારે એકબીજા પર આવે?', f'{h} વાગી ને {mix(m)} મિનિટે', [f'{h} વાગી ને {mix(x)} મિનિટે' for x in (F(5 * h), m + F(12, 11), m - F(6, 11), F(60 * h, 13))], f'{5*h} × 12/11'

@q(K, 'hands-opposite')
def _(r):
    h = r.choice([1, 2, 3, 4, 7, 8, 9, 10]); m = F(2 * (30 * h + (180 if h < 6 else -180)), 11)
    return f'{h} અને {h+1} વાગ્યાની વચ્ચે બંને કાંટા એકબીજાની બરાબર વિરુદ્ધ (180°) ક્યારે આવે?', f'{h} વાગી ને {mix(m)} મિનિટે', [f'{h} વાગી ને {mix(x)} મિનિટે' for x in (F((5 * h + 30) % 60), F(60 * h, 11), m + F(9, 11), m - F(13, 11))], f'મિનિટ કાંટો {(5*h+30)%60} ખાના આગળ જોઈએ → × 12/11'

@q(K, 'mirror')
def _(r):
    h, m = r.randint(1, 11), r.choice([x for x in range(5, 60, 5)] + [12, 18, 24, 37, 48]); t = 720 - (h * 60 + m); H, M = divmod(t, 60); H = H or 12; f = lambda t: hm((t // 60) % 12 or 12, t % 60)
    return f'અરીસામાં ઘડિયાળ {hm(h, m)} બતાવે છે. સાચો સમય?', f(t), [f(t + 60), f(t - 10 if t > 20 else t + 10), f(t + 30), f(h * 60 + m + 360)], f'11:60 − {hm(h, m)}'

@q(K, 'gain-lose')
def _(r):
    g = r.choice([2, 3, 4, 5, 6, 10]); h = r.choice([6, 8, 10, 12, 18, 24]); st = r.choice([6, 7, 8, 9, 10]); fast = r.random() < .5; tot = g * h; need(tot < 180); t = (st * 60 + h * 60 + (tot if fast else -tot)) % 720; f = lambda t: hm((t // 60) % 12 or 12, t % 60)
    return f'ઘડિયાળ દર કલાકે {g} મિનિટ {"આગળ" if fast else "પાછળ"} જાય છે. સવારે {st}:00 વાગ્યે સાચી કરી. બરાબર {h} કલાક પછી તે કેટલા વાગ્યા બતાવશે?', f(t), [f((t + (-2 * tot if fast else 2 * tot)) % 720), f((t + g) % 720), f((t - g) % 720), f((st * 60 + h * 60) % 720)], f'{h} × {g} = {tot} મિનિટ {"વધુ" if fast else "ઓછી"}'

_W = '12 કલાકમાં 0°: 11 વાર, 180°: 11 વાર, 90°: 22 વાર'
bank(K, 'times-a-day', [(a, b, c, _W) for a, b, c in [('24 કલાકમાં બે કાંટા કેટલી વાર કાટખૂણે (90°) આવે?', 44, [48, 22, 24]), ('12 કલાકમાં બે કાંટા કેટલી વાર કાટખૂણે (90°) આવે?', 22, [24, 11, 44]), ('24 કલાકમાં બે કાંટા કેટલી વાર બરાબર વિરુદ્ધ (180°) આવે?', 22, [24, 44, 11]), ('12 કલાકમાં બે કાંટા કેટલી વાર એકબીજા પર આવે?', 11, [12, 22, 13]), ('24 કલાકમાં બે કાંટા કેટલી વાર એક સીધી રેખામાં (0° કે 180°) આવે?', 44, [22, 48, 24]), ('3 દિવસમાં બે કાંટા કેટલી વાર એકબીજા પર આવે?', 66, [72, 33, 132]), ('એક અઠવાડિયામાં બે કાંટા કેટલી વાર એકબીજા પર આવે?', 154, [168, 77, 161]), ('2 દિવસમાં બે કાંટા કેટલી વાર કાટખૂણે આવે?', 88, [96, 44, 92])]])

@q(K, 'hand-turn')
def _(r):
    if r.random() < .5:
        m = r.choice(range(5, 60, 5)); a = 6 * m; return f'{m} મિનિટમાં મિનિટ કાંટો કેટલા અંશ ફરે?', f'{a}°', near(r, a, [F(m, 2), 5 * m, 30 * m], fmt=lambda v: f'{n(v)}°'), f'{m} × 6°'
    h, m = r.randint(1, 6), r.choice([20, 30, 40, 50]); a = F(60 * h + m, 2); return f'સવારે 8:00 થી {8+h if 8+h<=12 else 8+h-12}:{m} સુધીમાં કલાક કાંટો કેટલા અંશ ફરે?', f'{n(a)}°', near(r, a, [6 * m, 30 * h, a + 15], fmt=lambda v: f'{n(v)}°'), f'{60*h+m} મિનિટ × 0.5°'

@q(K, 'strikes')
def _(r):
    a = r.choice([3, 4, 5, 6, 7]); g = r.choice([1, 2, 3, F(3, 2)]); b = r.choice([x for x in range(6, 13) if x != a]); s = (a - 1) * g; need(s.denominator == 1 if isinstance(s, F) else True); x = (b - 1) * g
    return f'ઘડિયાળ {a} ના ટકોરા {n(s)} સેકન્ડમાં પૂરા કરે છે. {b} ના ટકોરા કેટલી સેકન્ડમાં પૂરા કરશે?', n(x), near(r, x, [F(b) * s / a if F(b * s / a if not isinstance(s, F) else b * s / a).limit_denominator(10).denominator == 1 else None, b * g]), f'{a} ટકોરામાં {a-1} ગાળા → ગાળો {n(g)} સે.; {b-1} × {n(g)}'

# ---------- calendar
Q = T + 'calendar'
gd = lambda d: f'{d.day} {MONTHS[d.month-1]} {d.year}'

@q(Q, 'after-days')
def _(r):
    i = r.randrange(7); k = r.randint(30, 400); back = r.random() < .35; j = (i + (-k if back else k)) % 7
    return f'આજે {DAYS[i]} છે. {k} દિવસ {"પહેલાં કયો વાર હતો" if back else "પછી કયો વાર હશે"}?', DAYS[j], [DAYS[(j + s) % 7] for s in (1, 6, 2)], f'{k} ÷ 7, શેષ {k%7}'

@q(Q, 'date-to-date')
def _(r):
    a = date(r.randint(2024, 2029), r.randint(1, 12), r.randint(1, 28)); b = a + timedelta(days=r.randint(45, 330)); k = (b - a).days
    return f'{gd(a)} એ {DAYS[a.weekday()]} છે. {gd(b)} એ કયો વાર?', DAYS[b.weekday()], [DAYS[(b.weekday() + s) % 7] for s in (1, 6, 3)], f'વચ્ચે {k} દિવસ; શેષ {k%7}'

@q(Q, 'same-date-years')
def _(r):
    y = r.randint(2015, 2030); k = r.randint(2, 6); m, d = r.choice([(1, 26), (8, 15), (10, 2), (5, 1), (12, 25), (1, 1)]); a, b = date(y, m, d), date(y + k, m, d); s = (b - a).days % 7
    return f'{gd(a)} એ {DAYS[a.weekday()]} હતો. {gd(b)} એ કયો વાર?', DAYS[b.weekday()], [DAYS[(b.weekday() + t) % 7] for t in (6, 1, 5)], f'{k} વર્ષ + લીપ દિવસો → શેષ {s}'

@q(Q, 'direct-day')
def _(r):
    a = date(r.randint(1947, 2035), r.randint(1, 12), r.randint(1, 28))
    return f'{gd(a)} ના રોજ કયો વાર આવે?', DAYS[a.weekday()], [DAYS[(a.weekday() + t) % 7] for t in (1, 6, 4)], f'વિષમ દિવસ ગણો: વર્ષ, મહિના, તારીખ → {DAYS[a.weekday()]}'

@q(Q, 'same-calendar')
def _(r):
    y = r.randint(2010, 2035); g = lambda y: (date(y, 1, 1).weekday(), date(y, 12, 31).weekday(), (date(y, 12, 31) - date(y, 1, 1)).days); k = y + 1
    while g(k) != g(y): k += 1
    return f'વર્ષ {y} નું કેલેન્ડર હવે પછી પહેલી વાર કયા વર્ષમાં ફરી વાપરી શકાય?', k, [x for x in (y + 6, y + 11, y + 5, y + 28, y + 7, y + 12) if x != k][:3], f'વિષમ દિવસનો સરવાળો 7 નો ગુણક થાય અને વર્ષનો પ્રકાર સરખો: +{k-y}'

@q(Q, 'odd-days')
def _(r):
    if r.random() < .5:
        k = r.randint(50, 360); return f'{k} દિવસમાં વિષમ (વધારાના) દિવસ કેટલા?', k % 7, [x for x in ((k + 1) % 7, (k + 3) % 7, (k + 5) % 7)], f'{k} = 7 × {k//7} + {k%7}'
    y = r.choice([100, 200, 300, 400]); a = {100: 5, 200: 3, 300: 1, 400: 0}[y]; return f'{y} વર્ષમાં વિષમ દિવસ (Odd days) કેટલા?', a, [x for x in (5, 3, 1, 0, 2) if x != a], '100 → 5, 200 → 3, 300 → 1, 400 → 0'

@q(Q, 'leap-years')
def _(r):
    leap = lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0); L = r.choice([1600, 2000, 2400, 1996, 2012, 2028, 2036, 1948]); w = r.sample([1700, 1800, 1900, 2100, 2200, 2300], 2) + [r.choice([2018, 2022, 2026, 1994])]; assert leap(L) and not any(map(leap, w))
    return 'નીચેનામાંથી કયું લીપ વર્ષ છે?', L, w, 'સદીનું વર્ષ 400 થી, બાકીનું 4 થી ભાગી શકાવું જોઈએ'

@q(Q, 'day-puzzle')
def _(r):
    i = r.randrange(7); a, b, w1, w2 = r.choice([(-2, 3, 'ગઈકાલની આગલી દિવસે', 'આજથી ત્રણ દિવસ પછી'), (-1, 2, 'ગઈકાલે', 'આવતીકાલ પછીના દિવસે'), (2, -1, 'આવતીકાલ પછીના દિવસે', 'ગઈકાલે'), (1, 5, 'આવતીકાલે', 'આજથી પાંચ દિવસ પછી'), (-3, 1, 'આજથી ત્રણ દિવસ પહેલાં', 'આવતીકાલે')]); w1 = w1.replace('ગઈકાલની આગલી દિવસે', 'ગઈકાલના આગલા દિવસે')
    x, y = DAYS[(i + a) % 7], DAYS[(i + b) % 7]; v = lambda k: 'હતો' if k < 0 else 'હશે'
    return f'{w1} {x} {v(a)}. {w2} કયો વાર {v(b)}?', y, [DAYS[(i + b + t) % 7] for t in (1, 6, 2)], f'આજે {DAYS[i]}'

@q(Q, 'month-count')
def _(r):
    y = r.randint(2024, 2032); m = r.randint(1, 12); days = (date(y + (m == 12), m % 12 + 1, 1) - date(y, m, 1)).days; i = r.randrange(7); need(days > 28); c = 4 + ((i - date(y, m, 1).weekday()) % 7 < days - 28); first = date(y, m, 1).weekday()
    return f'{MONTHS[m-1]} {y} ની 1 તારીખે {DAYS[first]} છે. તે મહિનામાં કયો વાર 5 વખત આવશે?', DAYS[first], [DAYS[(first + t) % 7] for t in (3, 4, 5)], f'{days} દિવસ = 4 અઠવાડિયાં + {days-28}; પહેલા {days-28} વાર 5 વખત'

# ---------- venn
V = T + 'venn-diagram'

@q(V, 'both')
def _(r):
    tot = r.choice([60, 80, 100, 120, 150, 200]); a, b, no = r.randint(tot // 3, tot * 2 // 3), r.randint(tot // 3, tot * 2 // 3), r.randint(3, tot // 8); x = a + b + no - tot; need(5 < x < min(a, b) - 4)
    s = r.choice([('ચા', 'કૉફી', 'પીએ'), ('ક્રિકેટ', 'ફૂટબૉલ', 'રમે'), ('અંગ્રેજી', 'હિન્દી', 'બોલે')])
    return f'{tot} લોકોમાંથી {a} {s[0]}, {b} {s[1]} {s[2]} છે અને {no} લોકો બંનેમાંથી એકેય નહીં. {s[0]} અને {s[1]} બંને કેટલા?', x, near(r, x, [a + b - tot, tot - no - a, tot - no - b], step=2), f'{a} + {b} − ({tot} − {no})'

@q(V, 'only-one')
def _(r):
    a, b = r.randint(30, 70), r.randint(30, 70); x = r.randint(8, 25); m = r.choice(['only', 'exact'])
    if m == 'only': return f'{a} વિદ્યાર્થી ગણિત અને {b} વિદ્યાર્થી વિજ્ઞાન ભણે છે; {x} બંને ભણે છે. ફક્ત ગણિત ભણનારા?', a - x, near(r, a - x, [a, b - x, a + b - x]), f'{a} − {x}'
    return f'{a} વિદ્યાર્થી ગણિત અને {b} વિદ્યાર્થી વિજ્ઞાન ભણે છે; {x} બંને ભણે છે. બરાબર એક જ વિષય ભણનારા?', a + b - 2 * x, near(r, a + b - 2 * x, [a + b - x, a + b, a - x]), f'{a} + {b} − 2 × {x}'

@q(V, 'three-sets')
def _(r):
    g = r.randint(4, 12); ab, bc, ca = [g + r.randint(3, 12) for _ in range(3)]; A, B, C_ = ab + ca - g + r.randint(8, 25), ab + bc - g + r.randint(8, 25), bc + ca - g + r.randint(8, 25); u = A + B + C_ - ab - bc - ca + g; no = r.randint(3, 15)
    return f'{u+no} લોકોના સર્વેમાં {A} અખબાર, {B} ટીવી, {C_} મોબાઇલ પર સમાચાર જુએ છે. અખબાર-ટીવી {ab}, ટીવી-મોબાઇલ {bc}, અખબાર-મોબાઇલ {ca} અને ત્રણેય {g}. એકેય ન જોનારા?', no, near(r, no, [no + g, u - 100 if u > 100 else None], step=2), f'{A} + {B} + {C_} − {ab} − {bc} − {ca} + {g} = {u}'

@q(V, 'region-figure')
def _(r):
    v = r.sample(range(3, 30), 7); a, b, c, ab, bc, ca, g = v
    fig = svg(230, 200, '<circle cx="85" cy="75" r="60"/><circle cx="145" cy="75" r="60"/><circle cx="115" cy="125" r="60"/>' + txt(58, 62, a) + txt(172, 62, b) + txt(115, 168, c) + txt(115, 48, ab) + txt(152, 112, bc) + txt(78, 112, ca) + txt(115, 92, g) + txt(20, 20, 'P', 16) + txt(210, 20, 'Q', 16) + txt(190, 180, 'R', 16))
    k = r.choice(['PQ not R', 'only one', 'P total', 'at least two'])
    d = {'PQ not R': ('P અને Q માં હોય પણ R માં ન હોય', ab, [ab + g, g, a + b]), 'only one': ('બરાબર એક જ વર્તુળમાં હોય', a + b + c, [a + b + c + g, ab + bc + ca, sum(v)]), 'P total': ('P માં હોય (કુલ)', a + ab + ca + g, [a, a + ab + ca, a + g]), 'at least two': ('ઓછામાં ઓછાં બે વર્તુળમાં હોય', ab + bc + ca + g, [ab + bc + ca, g, a + b + c])}[k]
    return f'આકૃતિમાં દરેક ભાગમાં લોકોની સંખ્યા છે. {d[0]} તેવા કેટલા?', d[1], near(r, d[1], d[2]), 'યોગ્ય ભાગની સંખ્યાઓનો સરવાળો', fig

CI = lambda x, y, k: f'<circle cx="{x}" cy="{y}" r="{k}"/>'
VD = {'nested': CI(40, 40, 36) + CI(40, 44, 24) + CI(40, 48, 11), 'two-in': CI(40, 40, 37) + CI(24, 40, 13) + CI(56, 40, 13), 'overlap-in': CI(40, 40, 37) + CI(31, 40, 17) + CI(49, 40, 17), 'separate': CI(18, 24, 15) + CI(60, 24, 15) + CI(39, 62, 15), 'in-one-apart': CI(28, 40, 26) + CI(28, 44, 12) + CI(68, 40, 11), 'chain': CI(18, 40, 16) + CI(40, 40, 16) + CI(62, 40, 16), 'cross-in': CI(28, 40, 25) + CI(22, 40, 10) + CI(58, 40, 18)}
VI = [('ગુજરાત, ભારત, એશિયા', 'nested'), ('સેકન્ડ, મિનિટ, કલાક', 'nested'), ('પાંદડું, ડાળી, ઝાડ', 'nested'), ('ચોરસ, લંબચોરસ, ચતુષ્કોણ', 'nested'), ('કૂતરા, બિલાડી, પ્રાણી', 'two-in'), ('RAM, પ્રોસેસર, કમ્પ્યુટરના ભાગ', 'two-in'), ('બટાટા, ટામેટાં, શાક', 'two-in'), ('પુરુષ, સ્ત્રી, મનુષ્ય', 'two-in'), ('માતા, ડૉક્ટર, સ્ત્રી વર્ગ સિવાયના પણ આવતા લોકો (મનુષ્ય)', 'overlap-in'), ('ક્રિકેટર, ગાયક, મનુષ્ય', 'overlap-in'), ('શિક્ષક, લેખક, મનુષ્ય', 'overlap-in'), ('પેન, ગાય, મકાન', 'separate'), ('સૂર્ય, ખુરશી, પાણી', 'separate'), ('સાપ, પ્રાણી, પુસ્તક', 'in-one-apart'), ('કેરી, ફળ, ટેબલ', 'in-one-apart'), ('ગુલાબ, ફૂલ, કમ્પ્યુટર', 'in-one-apart')]
VI = [x for x in VI if 'વર્ગ સિવાયના' not in x[0]]

@q(V, 'choose-diagram', cap=14)
def _(r):
    t, k = r.choice(VI); o = [k] + r.sample([x for x in VD if x != k and not (k == 'two-in' and x == 'overlap-in')], 3); r.shuffle(o)
    fig = svg(400, 105, ''.join(f'<g transform="translate({i*100+8},0)">{VD[x]}{txt(40, 100, i+1)}</g>' for i, x in enumerate(o)))
    return f"'{t}' નો સંબંધ કઈ આકૃતિ બતાવે છે?", f'આકૃતિ {o.index(k)+1}', [f'આકૃતિ {i+1}' for i in range(4) if o[i] != k], {'nested': 'દરેક આગળનો સમૂહ પછીનામાં સમાય', 'two-in': 'પહેલા બે જુદા, બંને ત્રીજામાં', 'overlap-in': 'બે વચ્ચે થોડું સામાન્ય, બંને ત્રીજામાં', 'separate': 'ત્રણેય સાવ જુદા', 'in-one-apart': 'પહેલું બીજામાં, ત્રીજું અલગ'}[k], fig
