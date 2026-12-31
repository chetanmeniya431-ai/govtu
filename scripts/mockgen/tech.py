"""Computed Part B questions. C snippets are also compiled and run by check_c.py."""
from core import *
import math
C_ITEMS = []  # (code body, printed answer) for check_c.py

def ctrace(r, body, out, wrongs, why):
    out = str(out); C_ITEMS.append((body, out))
    return f'આ C code નું output શું આવે?\n{body}', out, [w for w in map(str, wrongs)], why
def nums(r, v, extra=()): return list(extra) + r.sample([v + 1, v - 1, v + 2, v - 2, v + 3, v + 5], 5)
CT = 'ta-programming/code-tracing'
@q(CT, 'loop-sum')
def _(r):
    a, b, c = r.randint(0, 3), r.randint(6, 12), r.randint(1, 3); v = sum(range(a, b, c)); return ctrace(r, f'int s = 0, i;\nfor (i = {a}; i < {b}; i += {c}) s += i;\nprintf("%d", s);', v, nums(r, v, [sum(range(a, b + 1, c)) if sum(range(a, b + 1, c)) != v else v + 4]), ' + '.join(map(str, range(a, b, c))))
@q(CT, 'loop-continue')
def _(r):
    b, m, k = r.randint(8, 12), r.choice([2, 3]), r.randint(5, 8); s = 0
    for i in range(1, b + 1):
        if i % m == 0: continue
        if i > k: break
        s += i
    return ctrace(r, f'int i, s = 0;\nfor (i = 1; i <= {b}; i++) {{\n  if (i % {m} == 0) continue;\n  if (i > {k}) break;\n  s += i;\n}}\nprintf("%d", s);', s, nums(r, s, [sum(range(1, k + 1))]), f'{m} ના ગુણક છોડો, {k} થી મોટો આવે એટલે બંધ')
@q(CT, 'int-division')
def _(r):
    a, b = r.randint(11, 60), r.randint(3, 9); need(a % b); c = r.randint(2, 9); v = a // b * c + a % b; return ctrace(r, f'int a = {a}, b = {b}, c = {c};\nprintf("%d", a / b * c + a % b);', v, nums(r, v, [a * c // b, a // b * c]), f'{a} / {b} = {a//b} (પૂર્ણાંક), {a} % {b} = {a%b}')
@q(CT, 'increment')
def _(r):
    x = r.randint(3, 20); k = r.choice([0, 1]); a = f'int x = {x};\nint y = {"x++" if k else "++x"};\nprintf("%d %d", x, y);'; v = f'{x+1} {x if k else x+1}'; return ctrace(r, a, v, [f'{x} {x}', f'{x} {x+1}', f'{x+1} {x+1 if k else x}', f'{x+2} {x+1}'], 'x++ પહેલાં વાપરે, પછી વધારે; ++x પહેલાં વધારે')
@q(CT, 'bitwise')
def _(r):
    a, b = r.randint(5, 30), r.randint(5, 30); need(a != b and a & b); v = f'{a&b} {a|b}'; return ctrace(r, f'int a = {a}, b = {b};\nprintf("%d %d", a & b, a | b);', v, [f'{a|b} {a&b}', f'1 1', f'{a^b} {a|b}', f'{a&b} {a^b}', f'{a&b} {a+b}'], f'{a:05b} અને {b:05b}')
@q(CT, 'shift')
def _(r):
    a, k = r.randint(3, 40), r.randint(1, 3); l = r.random() < .5; v = a << k if l else a >> k; return ctrace(r, f'int a = {a};\nprintf("%d", a {"<<" if l else ">>"} {k});', v, nums(r, v, [a + k if l else a - k, a * k if l else a >> (k - 1)]), f'{"× " if l else "÷ "}2^{k}')
@q(CT, 'nested-count')
def _(r):
    m = r.randint(3, 7); k = r.choice([0, 1]); v = m * (m + 1) // 2 if k else m * (m - 1) // 2; return ctrace(r, f'int i, j, c = 0;\nfor (i = 0; i < {m}; i++)\n  for (j = {"i" if k else "i + 1"}; j < {m}; j++) c++;\nprintf("%d", c);', v, nums(r, v, [m * m, m * (m - 1) // 2 if k else m * (m + 1) // 2]), ' + '.join(map(str, range(m if k else m - 1, 0, -1))))
@q(CT, 'digits')
def _(r):
    a = r.randint(123, 9876); s = sum(map(int, str(a))); rv = int(str(a)[::-1]); k = r.random() < .5; need(a % 10)
    if k: return ctrace(r, f'int n = {a}, s = 0;\nwhile (n > 0) {{ s += n % 10; n /= 10; }}\nprintf("%d", s);', s, nums(r, s), ' + '.join(str(a)))
    need(rv != a); return ctrace(r, f'int n = {a}, r = 0;\nwhile (n > 0) {{ r = r * 10 + n % 10; n /= 10; }}\nprintf("%d", r);', rv, [a, s, rv + 10, rv - 1], 'સંખ્યા ઊલટાય')
@q(CT, 'ternary')
def _(r):
    a, b, c = r.sample(range(2, 30), 3); k = r.choice(['>', '<']); f = max if k == '>' else min; v = f(a, b, c); return ctrace(r, f'int a = {a}, b = {b}, c = {c};\nint m = a {k} b ? a : b;\nm = m {k} c ? m : c;\nprintf("%d", m);', v, [x for x in (a, b, c, a + b, 1) if x != v], f'ત્રણમાંથી સૌથી {"મોટો" if k == ">" else "નાનો"}')
@q(CT, 'array-pointer')
def _(r):
    L = [r.randint(2, 40) for _ in range(5)]; i, j = r.randint(1, 3), r.randint(1, 5); need(len(set(L)) == 5); v = f'{L[i]} {L[0]+j}'; return ctrace(r, f'int a[] = {{{", ".join(map(str, L))}}};\nint *p = a;\nprintf("%d %d", *(p + {i}), *p + {j});', v, [f'{L[i-1]} {L[0]+j}', f'{L[0]+i} {L[0]+j}', f'{L[i]} {L[1]+j}', f'{L[i]} {L[0]}'], f'*(p + {i}) = a[{i}]; *p + {j} = {L[0]} + {j}')
@q(CT, 'switch')
def _(r):
    x = r.randint(1, 3); o = {1: 'A', 2: 'B', 3: 'C'}; br = r.randint(1, 3); s = ''
    for i in range(x, 4):
        s += o[i]
        if i == br: break
    else: s += 'D'
    return ctrace(r, f'int x = {x};\nswitch (x) {{\n' + ''.join(f'  case {i}: printf("{o[i]}");{" break;" if i == br else ""}\n' for i in o) + '  default: printf("D");\n}', s, [w for w in ('A', 'B', 'C', 'D', 'BC', 'BCD', 'ABCD', 'CD', 'AB') if w != s][:0] + r.sample([w for w in ('A', 'B', 'C', 'BC', 'BCD', 'ABCD', 'CD', 'AB', 'ABC') if w != s], 4), 'break ન મળે ત્યાં સુધી નીચે ચાલે')
@q('ta-programming/recursion', 'recursion-value')
def _(r):
    k = r.choice(['fact', 'sum', 'fib', 'pow']); m = r.randint(4, 7)
    if k == 'fact': return f'f(n) = n × f(n − 1), f(0) = 1. f({m}) = ?', n(math.factorial(m)), [n(x) for x in (math.factorial(m - 1), m * m, math.factorial(m) + m, 2 ** m)], 'Factorial'
    if k == 'sum': m += 4; return f'f(n) = n + f(n − 1), f(0) = 0. f({m}) = ?', m * (m + 1) // 2, nums(r, m * (m + 1) // 2, [m * m]), f'{m} × {m+1} ÷ 2'
    if k == 'fib':
        a = [0, 1]
        while len(a) <= m + 3: a.append(a[-1] + a[-2])
        m += r.randint(0, 3); return f'f(n) = f(n − 1) + f(n − 2), f(0) = 0, f(1) = 1. f({m}) = ?', a[m], [x for x in (a[m - 1], a[m] + a[m - 2], m, a[m] + 1, a[m] - 1) if x != a[m]], ', '.join(map(str, a[:m + 1]))
    b = r.choice([2, 3]); m = min(m, 5) if b == 3 else m; return f'f(b, n) = b × f(b, n − 1), f(b, 0) = 1. f({b}, {m}) = ?', b ** m, nums(r, b ** m, [b * m, b ** (m - 1)]), f'{b} ની {m} ઘાત'
@q('ta-programming/stack-queue', 'stack-ops')
def _(r):
    st, ops, out = [], [], []
    for _ in range(8):
        if len(st) > 1 and r.random() < .4: out.append(st.pop()); ops.append('pop')
        else: x = r.randint(1, 50); st.append(x); ops.append(f'push {x}')
    need(len(out) >= 2 and len(st) >= 2); return f'ખાલી stack પર: {", ".join(ops)}. હવે ઉપર (top) શું છે?', st[-1], [x for x in (st[0], out[-1], st[-2], out[0], st[-1] + 1) if x != st[-1]], f'બાકી: {", ".join(map(str, st))} (જમણે = top)'
@q('ta-programming/stack-queue', 'postfix')
def _(r):
    a, b, c, d = [r.randint(2, 9) for _ in range(4)]; k = r.choice([0, 1]); v = (a + b) * c - d if k else a + b * c - d; need(v > 0); return f'Postfix ની કિંમત: {a} {b} {"+ " if k else ""}{c} * {"" if k else "+ "}{d} −', v, nums(r, v, [a + b * c - d if k else (a + b) * c - d]), f'({a} + {b}) × {c} − {d}' if k else f'{a} + {b} × {c} − {d}'
@q('ta-programming/trees-bst', 'bst')
def _(r):
    L = r.sample(range(5, 90), 6); T = {}
    def ins(t, x):
        if not t: t.update(v=x, l={}, r={}); return
        ins(t['l'] if x < t['v'] else t['r'], x)
    for x in L: ins(T, x)
    pre = lambda t: [t['v']] + pre(t['l']) + pre(t['r']) if t else []
    post = lambda t: post(t['l']) + post(t['r']) + [t['v']] if t else []
    h = lambda t: 1 + max(h(t['l']), h(t['r'])) if t else 0; S = lambda x: ', '.join(map(str, x)); k = r.choice(['pre', 'post', 'h']); hd = f'ખાલી BST માં ક્રમે ઉમેર્યાં: {S(L)}. '
    if k == 'h': return hd + 'કેટલાં સ્તર (levels) બને?', h(T), [x for x in range(2, 8) if x != h(T)][:4], 'નાનું ડાબે, મોટું જમણે'
    v = pre(T) if k == 'pre' else post(T); w = [S(x) for x in (sorted(L), post(T) if k == 'pre' else pre(T), L, v[::-1], sorted(L)[::-1]) if x != v]; return hd + ('Preorder' if k == 'pre' else 'Postorder') + '?', S(v), w, 'મૂળ, ડાબું, જમણું' if k == 'pre' else 'ડાબું, જમણું, મૂળ'
@q('ta-programming/trees-bst', 'binary-tree-count')
def _(r):
    h = r.randint(3, 7); k = r.choice(['max', 'leaf', 'minh'])
    if k == 'max': return f'{h} સ્તરવાળા binary tree માં વધુમાં વધુ કેટલા node?', 2 ** h - 1, nums(r, 2 ** h - 1, [2 ** h, 2 ** (h - 1)]), f'2^{h} − 1'
    if k == 'leaf': return f'Binary tree ના {h}મા સ્તર પર (મૂળ = 1લું) વધુમાં વધુ કેટલા node?', 2 ** (h - 1), nums(r, 2 ** (h - 1), [2 ** h, 2 * h]), f'2^({h} − 1)'
    m = 2 ** h - 1; return f'{m} node માટે binary tree નાં ઓછામાં ઓછાં કેટલાં સ્તર?', h, [h + 1, h - 1, h + 2], f'2^{h} − 1 = {m}'
@q('ta-programming/searching-sorting', 'binary-search-steps')
def _(r):
    if r.random() < .5: h = r.randint(4, 12); m = r.choice([2 ** h - 1, 2 ** (h - 1) + r.randint(0, 2 ** (h - 1) - 1)]); return f'{n(m)} ગોઠવેલા ઘટકોમાં binary search ને વધુમાં વધુ કેટલી સરખામણી જોઈએ?', h, [h + 1, h - 1, h + 3, m // 2], f'2^{h} > {n(m)}'
    L = [r.randint(1, 60) for _ in range(5)]; need(len(set(L)) == 5 and L != sorted(L)); M = L[:]
    for i in range(4):
        if M[i] > M[i + 1]: M[i], M[i + 1] = M[i + 1], M[i]
    S = lambda x: ', '.join(map(str, x)); need(M != sorted(L)); sel = L[:]; j = sel.index(min(sel)); sel[0], sel[j] = sel[j], sel[0]; return f'{S(L)} પર Bubble sort (ચડતો) નો પહેલો pass પૂરો થતાં યાદી?', S(M), [S(x) for x in (sorted(L), L, sel, sorted(L)[::-1], L[::-1]) if x != M], 'સૌથી મોટો છેડે પહોંચે'
@q('ta-programming/hashing', 'hash-slot')
def _(r):
    m = r.choice([7, 10, 11, 13]); L = r.sample(range(10, 99), 4); t = {}; c = 0; last = None
    for x in L:
        p = x % m
        while p in t: p = (p + 1) % m; c += 1
        t[p] = x; last = p
    need(c); return f'h(k) = k mod {m}, linear probing. ક્રમે {", ".join(map(str, L))} મૂકતાં {L[-1]} કયા ખાનામાં જાય?', last, [x for x in {(last + 1) % m, (last - 1) % m, L[-1] % m, (last + 2) % m, (last + 3) % m} if x != last], f'{L[-1]} mod {m} = {L[-1]%m}; ભરેલું હોય તો આગળનું ખાલી'
@q('ta-programming/arrays-strings', '2d-address')
def _(r):
    b, R, C, i, j, w = r.choice([100, 200, 1000, 2000]), r.randint(4, 8), r.randint(4, 9), 0, 0, r.choice([1, 2, 4]); i, j = r.randint(1, R - 1), r.randint(1, C - 1); need(i != j); v = b + (i * C + j) * w; return f'A[{R}][{C}], મૂળ સરનામું {b}, ઘટક {w} byte, row-major, index 0 થી. A[{i}][{j}] નું સરનામું?', v, [x for x in (b + (j * R + i) * w, b + (i * R + j) * w, v + w, v - w) if x != v], f'{b} + ({i} × {C} + {j}) × {w}'

# networks
IP = 'ta-networks/ip-addressing'
ip = lambda v: '.'.join(str(v >> s & 255) for s in (24, 16, 8, 0))
@q(IP, 'hosts')
def _(r):
    p = r.randint(20, 30); v = 2 ** (32 - p) - 2; return f'/{p} નેટવર્કમાં કેટલાં સાધનને IP આપી શકાય (usable hosts)?', n(v), [n(x) for x in (v + 2, v // 2, 2 ** (33 - p) - 2, v + 1)], f'2^{32-p} − 2'
@q(IP, 'network-broadcast')
def _(r):
    p = r.randint(25, 30); b = 2 ** (32 - p); h = r.randint(2, 253); base = 192 << 24 | 168 << 16 | r.randint(0, 30) << 8; a = base + h; net = a // b * b; need(net < a < net + b - 1); k = r.random() < .5; v = net if k else net + b - 1; return f'{ip(a)}/{p} નું {"network" if k else "broadcast"} સરનામું?', ip(v), [ip(x) for x in (net + b - 1 if k else net, base, base + 255, net + b if k and h + b < 255 else net + 1) if x != v], f'બ્લૉક {b}: {ip(net)} થી {ip(net+b-1)}'
@q(IP, 'mask')
def _(r):
    p = r.randint(17, 30); m = lambda p: ip((2 ** 32 - 1) << (32 - p) & (2 ** 32 - 1)); return (f'/{p} નો subnet mask?', m(p), [m(p + 1), m(p - 1), m(p + 2 if p < 29 else p - 2)], f'ડાબેથી {p} બિટ 1') if r.random() < .5 else (f'Subnet mask {m(p)} એટલે?', f'/{p}', [f'/{p+1}', f'/{p-1}', f'/{p-2}'], f'1 વાળા બિટ {p}')
@q(IP, 'subnets')
def _(r):
    a = r.choice([24, 16, 22]); k = r.randint(1, 5); return f'/{a} નેટવર્કને /{a+k} માં વહેંચતાં કેટલા subnet બને?', 2 ** k, [x for x in (2 ** k - 2, 2 * k, 2 ** (k + 1), k, 2 ** k + 2) if x > 0 and x != 2 ** k], f'2^{k}'
@q(IP, 'needed-prefix')
def _(r):
    h = r.choice([25, 50, 60, 100, 120, 200, 500, 12, 28, 10, 5]); p = 32 - math.ceil(math.log2(h + 2)); return f'{h} કમ્પ્યુટર માટે સૌથી નાનો પૂરતો subnet?', f'/{p}', [f'/{p+1}', f'/{p-1}', f'/{p+2}'], f'2^{32-p} − 2 = {2**(32-p)-2} ≥ {h}'
@q(IP, 'class')
def _(r):
    c, lo, hi = r.choice([('A', 1, 126), ('B', 128, 191), ('C', 192, 223), ('D', 224, 239)]); a = r.randint(lo, hi); return f'{a}.{r.randint(1,250)}.{r.randint(1,250)}.{r.randint(1,250)} કયા class નું સરનામું છે?', f'Class {c}', [f'Class {x}' for x in 'ABCDE' if x != c], 'A 1–126, B 128–191, C 192–223, D 224–239'
@q('ta-networks/transmission-media', 'transfer-time')
def _(r):
    s, b = r.choice([10, 25, 50, 100, 200, 500, 750]), r.choice([10, 20, 25, 50, 100, 200]); t = F(s * 8, b); need(t.denominator == 1 and t > 1); return f'{s} MB ની ફાઇલ {b} Mbps પર મોકલતાં ઓછામાં ઓછો સમય?', f'{t} સેકન્ડ', [f'{n(x)} સેકન્ડ' for x in (F(s, b), t * 2, t / 2, t + 8) if x != t], f'{s} × 8 = {s*8} Mb ÷ {b}'

# database
@q('ta-database/sql-queries-functions', 'aggregate-null')
def _(r):
    L = [r.choice([10, 20, 30, 40, 50, 60]) for _ in range(4)]; i = r.randint(0, 4); X = L[:]; X.insert(i, None); s = sum(L); k = r.choice(['COUNT(*)', 'COUNT(marks)', 'AVG(marks)']); v = {'COUNT(*)': F(5), 'COUNT(marks)': F(4), 'AVG(marks)': F(s, 4)}[k]; w = [F(s, 5), F(max(L)), F(s, 4) + 5, F(s, 2)] if k[0] == 'A' else [F(4), F(5), F(1), F(3), F(0)]; return f'marks કૉલમમાં: {", ".join("NULL" if x is None else str(x) for x in X)}. SELECT {k} નું પરિણામ?', n(v), [n(x) for x in w if x != v], 'AVG અને COUNT(કૉલમ) NULL ને છોડે; COUNT(*) બધી હાર ગણે'
@q('ta-database/joins-views', 'join-count')
def _(r):
    a = r.sample(range(1, 8), r.randint(3, 5)); b = r.sample(range(1, 8), r.randint(3, 5)); a.sort(); b.sort(); m = len(set(a) & set(b)); need(0 < m < min(len(a), len(b))); k = r.choice(['INNER JOIN', 'LEFT JOIN', 'RIGHT JOIN', 'FULL OUTER JOIN', 'CROSS JOIN']); V = {'INNER JOIN': m, 'LEFT JOIN': len(a), 'RIGHT JOIN': len(b), 'FULL OUTER JOIN': len(a) + len(b) - m, 'CROSS JOIN': len(a) * len(b)}; v = V[k]; return f'A.id = {{{", ".join(map(str, a))}}}, B.id = {{{", ".join(map(str, b))}}} (બધા અજોડ). A {k} B{"" if k[0]=="C" else " ON A.id = B.id"} માં કેટલી હાર?', v, [x for x in [*V.values(), v + 1, v + 2, v - 1] if x != v and x > 0], f'મળતા id {m}'
@q('ta-database/sql-queries-functions', 'group-having')
def _(r):
    D = r.sample(['IT', 'HR', 'Fin', 'Law', 'Ops'], 4); c = [r.randint(1, 9) for _ in D]; t = r.randint(2, 6); v = sum(x > t for x in c); need(0 < v < 4 and t in c); return f'કર્મચારી: {", ".join(f"{d} {x}" for d, x in zip(D, c))}. SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > {t}; કેટલી હાર આવે?', v, [x for x in (0, 1, 2, 3, 4, sum(x >= t for x in c)) if x != v], f'{t} થી વધુવાળા વિભાગ'
@q('ta-database/sql-queries-functions', 'where-filter')
def _(r):
    L = r.sample(range(10, 100, 5), 7); a, b = sorted(r.sample(L, 2)); need(b - a > 20); v = sum(a <= x <= b for x in L); return f'age કૉલમમાં: {", ".join(map(str, L))}. WHERE age BETWEEN {a} AND {b} થી કેટલી હાર?', v, [x for x in (v - 2, v - 1, v + 1, v + 2) if x > 0], 'BETWEEN માં બંને છેડા ગણાય'
@q('ta-database/keys-constraints', 'superkeys')
def _(r):
    m = r.randint(3, 7); A = 'ABCDEFG'[:m]; return f'R({", ".join(A)}) માં ફક્ત A candidate key છે. કેટલી super key બને?', 2 ** (m - 1), [x for x in (2 ** m, 2 ** m - 1, m, 2 ** (m - 1) - 1)], f'A ફરજિયાત, બાકી {m-1} હોય કે ન હોય: 2^{m-1}'

# software engineering
@q('ta-software-eng/project-management', 'pert')
def _(r):
    o, m = r.randint(2, 10), r.randint(6, 18); p = r.randint(m + 2, m + 16); need(o < m); v = F(o + 4 * m + p, 6); need(v.denominator == 1); return f'PERT: આશાવાદી {o}, સંભવિત {m}, નિરાશાવાદી {p} દિવસ. અપેક્ષિત સમય?', f'{v} દિવસ', [f'{x} દિવસ' for x in (v + 1, v - 1, (o + m + p) // 3 if (o + m + p) // 3 != v else v + 2, v + 3)], f'({o} + 4 × {m} + {p}) ÷ 6'
@q('ta-software-eng/project-management', 'critical-path')
def _(r):
    a, b, c, d = [r.randint(2, 9) for _ in range(4)]; need(b != c); v = a + max(b, c) + d; return f'A ({a} દિવસ) પછી B ({b}) અને C ({c}) સાથે-સાથે; બંને પૂરાં થાય પછી D ({d}). પ્રોજેક્ટ ઓછામાં ઓછા કેટલા દિવસમાં?', v, [x for x in (a + b + c + d, a + min(b, c) + d, max(b, c) + d, v + 1) if x != v], f'{a} + {max(b,c)} + {d}'
@q('ta-software-eng/testing', 'cyclomatic')
def _(r):
    e, N = r.randint(8, 20), r.randint(6, 15); v = e - N + 2; need(v > 1)
    if r.random() < .6: return f'Flow graph માં {e} edge અને {N} node છે. Cyclomatic complexity?', v, nums(r, v, [e - N, e + N])[:4] if v > 3 else [v + 1, v + 2, e - N], f'{e} − {N} + 2'
    k = r.randint(2, 9); return f'એક function માં {k} નિર્ણય (if / while) છે. Cyclomatic complexity?', k + 1, [k, k + 2, 2 * k], 'નિર્ણય + 1'
@q('ta-software-eng/agile-scrum', 'velocity')
def _(r):
    v = r.choice([20, 25, 30, 40, 24, 35]); k = r.randint(4, 9); extra = r.randint(0, v - 1); T = v * (k - 1) + max(1, extra); return f'બાકી backlog {T} story point અને velocity {v}. ઓછામાં ઓછા કેટલા sprint?', k, [k - 1, k + 1, k + 2], f'{T} ÷ {v} ને ઉપર પૂર્ણ કરો'
@q('ta-software-eng/quality-assurance', 'defect-density')
def _(r):
    k, d = r.choice([5, 10, 20, 25, 40, 50]), r.choice([F(1, 2), 1, 2, 3, 4, F(5, 2)]); D = k * d; need(D == int(D)); return f'{k} KLOC ના સોફ્ટવેરમાં {int(D)} ખામી મળી. Defect density?', f'{n(F(d))} / KLOC', [f'{n(F(x))} / KLOC' for x in (F(k, int(D)) if F(k, int(D)) != d else 9, d * 2, d + 5, D)], f'{int(D)} ÷ {k}'

# data centre
@q('ta-data-centre/storage-das-nas-san', 'raid-capacity')
def _(r):
    lv = r.choice([0, 1, 5, 6, 10]); s = r.choice([1, 2, 4, 6, 8, 10]); d = 2 if lv == 1 else r.choice([4, 6, 8]) if lv in (6, 10) else r.randint(3, 8); V = {0: d * s, 1: s, 5: (d - 1) * s, 6: (d - 2) * s, 10: d * s // 2}; v = V[lv]; return f'{s} TB ની {d} ડિસ્ક, RAID {lv}. વાપરી શકાય તેવી જગ્યા?', f'{v} TB', [f'{x} TB' for x in (d * s, (d - 1) * s, (d - 2) * s, d * s // 2, v + s, v + 2 * s) if x != v and x > 0], {0: 'બધી ડિસ્ક', 1: 'અડધી', 5: '(n − 1) ડિસ્ક', 6: '(n − 2) ડિસ્ક', 10: 'અડધી'}[lv]
@q('ta-data-centre/data-centre-basics', 'pue')
def _(r):
    it = r.choice([200, 400, 500, 800, 1000, 2000]); p = r.choice([F(12, 10), F(13, 10), F(14, 10), F(15, 10), F(16, 10), F(18, 10), F(2)]); T = it * p; return f'IT સાધન {n(it)} kW અને આખું ડેટા સેન્ટર {n(T)} kW વાપરે છે. PUE?', n(p), [n(x) for x in (p - 1 if p != 2 else F(5, 2), p + 1, p + F(1, 5), p + F(1, 2))], 'કુલ ÷ IT'
@q('ta-data-centre/ha-bcp-dr', 'availability')
def _(r):
    a, t = r.choice([(F(99), '87.6 કલાક'), (F(999, 10), '8.76 કલાક'), (F(9999, 100), '52.6 મિનિટ'), (F(99999, 1000), '5.26 મિનિટ')]); return f'{n(a)}% ઉપલબ્ધતા એટલે વર્ષે આશરે કેટલો સમય બંધ?', t, [x for x in ('87.6 કલાક', '8.76 કલાક', '52.6 મિનિટ', '5.26 મિનિટ') if x != t], '1 વર્ષ = 8,760 કલાક'
@q('ta-data-centre/ha-bcp-dr', 'series-parallel')
def _(r):
    a = r.choice([80, 90, 95, 70]); p = r.random() < .5; v = F(100) - F((100 - a) ** 2, 100) if p else F(a * a, 100); return f'બે સર્વર, દરેકની ઉપલબ્ધતા {a}%. {"એક ચાલે તોય સેવા ચાલે (parallel)" if p else "બંને ચાલવાં જરૂરી (series)"}. કુલ ઉપલબ્ધતા?', f'{n(v)}%', [f'{n(x)}%' for x in (F(a * a, 100) if p else F(100) - F((100 - a) ** 2, 100), F(a), F(2 * a - 100), F(100)) if x != v], '1 − (બંને બંધ)' if p else 'ગુણાકાર'
@q('ta-data-centre/backup-lifecycle', 'restore-count')
def _(r):
    D = ['સોમ', 'મંગળ', 'બુધ', 'ગુરુ', 'શુક્ર', 'શનિ']; i = r.randint(2, 5); inc = r.random() < .5; v = 1 + i if inc else 2; return f'રવિવારે full અને સોમથી રોજ રાત્રે {"incremental" if inc else "differential"} backup. {D[i]}વારે સવારે ડિસ્ક બગડી. Restore માટે કેટલી backup જોઈએ?', v, [x for x in (1, 2, i, i + 1, i + 2) if x != v], f'full + {"દરેક" if inc else "છેલ્લી એક"} {"incremental" if inc else "differential"}'

# analytics, AI, security, licences
@q('ta-data-analytics/statistics-basics', 'stats')
def _(r):
    L = [r.randint(2, 30) for _ in range(5)]; k = r.choice(['mean', 'median', 'range']); s = sorted(L); v = {'mean': F(sum(L), 5), 'median': F(s[2]), 'range': F(s[-1] - s[0])}[k]; need(v.denominator == 1 and s != L); o = {F(sum(L) // 5), F(s[2]), F(s[-1] - s[0]), v + 1, v + 2, v - 1}; return f'{", ".join(map(str, L))} નો {dict(mean="mean", median="median", range="range")[k]}?', n(v), [n(x) for x in sorted(o) if x != v][:4], {'mean': f'{sum(L)} ÷ 5', 'median': 'ગોઠવો: ' + ', '.join(map(str, s)), 'range': f'{s[-1]} − {s[0]}'}[k]
@q('ta-data-analytics/data-mining', 'rules')
def _(r):
    N, a = r.choice([100, 200, 400, 500]), r.choice([20, 40, 50, 80, 100]); ab = r.choice([10, 15, 20, 30, 40, 60]); need(ab < a < N); k = r.random() < .5; v = F(ab * 100, a) if k else F(ab * 100, N); need(v.denominator in (1, 2)); return f'{N} બિલમાં: ચા {a} માં, ચા + ખાંડ બંને {ab} માં. નિયમ "ચા → ખાંડ" નો {"confidence" if k else "support"}?', f'{n(v)}%', [f'{n(x)}%' for x in (F(ab * 100, N) if k else F(ab * 100, a), F(a * 100, N), v + 10, v + 5) if x != v and x.denominator in (1, 2)], f'{ab} ÷ {a if k else N}'
@q('ta-data-analytics/statistics-basics', 'zscore')
def _(r):
    m, s, z = r.randint(40, 70), r.choice([4, 5, 8, 10]), r.choice([1, 2, 3, F(3, 2), -1, -2]); x = m + z * s; need(F(x).denominator == 1); return f'સરેરાશ {m}, પ્રમાણિત વિચલન {s}. ગુણ {n(F(x))} નો z-score?', n(F(z)), [n(F(t)) for t in (-z, z + 1 if z != -1 else 3, z * s, z + F(1, 2))], f'({n(F(x))} − {m}) ÷ {s}'
@q('ta-emerging-tech/ml-algorithms', 'confusion')
def _(r):
    tp, fp, fn, tn = [r.choice([5, 10, 15, 20, 30, 40, 45, 50, 60, 70, 80, 90]) for _ in range(4)]; k = r.choice(['Accuracy', 'Precision', 'Recall']); A = {'Accuracy': F((tp + tn) * 100, tp + tn + fp + fn), 'Precision': F(tp * 100, tp + fp), 'Recall': F(tp * 100, tp + fn)}; v = A[k]; need(v.denominator == 1); w = {n(F(round(x))) for j, x in A.items() if round(x) != v} | {n(v + 5), n(v - 5), n(v - 10)}; return f'TP = {tp}, FP = {fp}, FN = {fn}, TN = {tn}. {k}?', f'{n(v)}%', [f'{x}%' for x in sorted(w)], {'Accuracy': '(TP + TN) ÷ કુલ', 'Precision': 'TP ÷ (TP + FP)', 'Recall': 'TP ÷ (TP + FN)'}[k]
@q('ta-cyber-security/encryption-hashing', 'key-count')
def _(r):
    m = r.choice([5, 6, 8, 10, 12, 15, 20, 25, 50]); k = r.random() < .5; return f'{m} લોકો એકબીજા સાથે ગુપ્ત વાત કરે તે માટે {"symmetric" if k else "asymmetric"} રીતમાં કુલ કેટલી key જોઈએ?', *((m * (m - 1) // 2, [2 * m, m, m * m, m * (m - 1)], f'{m} × {m-1} ÷ 2') if k else (2 * m, [m * (m - 1) // 2, m, m * m, 2 * m + 2], 'દરેકની public + private'))
@q('ta-cyber-security/encryption-hashing', 'caesar')
def _(r):
    w, k = r.choice(SHORT), r.randint(2, 6); e = shift(w, k); d = r.random() < .5; return (f'Caesar cipher (આગળ {k}) થી {w} નું ciphertext?', e, [shift(w, k + 1), shift(w, -k), shift(w, k - 1)], f'દરેક અક્ષર +{k}') if d else (f'Caesar cipher (આગળ {k}) થી બનેલું {e} ખોલતાં?', w, [shift(e, k), shift(w, 1), shift(w, -1)], f'દરેક અક્ષર −{k}')
@q('ta-cyber-security/best-practices', 'password-space')
def _(r):
    k, m = r.choice([(10, 'ફક્ત અંક'), (26, 'ફક્ત નાના અંગ્રેજી અક્ષર'), (62, 'મોટા-નાના અક્ષર અને અંક')]), r.randint(4, 8); return f'{k[1]}થી બનતા {m} લંબાઈના પાસવર્ડ કેટલા?', f'{k[0]}^{m}', [f'{m}^{k[0]}', f'{k[0]} × {m}', f'{k[0]}^{m-1}'], f'દરેક જગ્યાએ {k[0]} વિકલ્પ'
@q('ta-licenses/warranty-amc-lifecycle', 'amc-cost')
def _(r):
    q_, c, p, y = r.choice([20, 25, 40, 50, 80, 100]), r.choice([30000, 40000, 50000, 60000]), r.choice([4, 5, 6, 8, 10]), r.randint(2, 4); v = q_ * c * p * y // 100; return f'{q_} કમ્પ્યુટર, દરેક {rs(c)}. AMC વર્ષે કિંમતના {p}%. {y} વર્ષનો AMC ખર્ચ?', rs(v), [rs(v // y), rs(v * 2), rs(v + q_ * c // 100), rs(v // 2)], f'{q_} × {n(c)} × {p}% × {y}'
@q('ta-licenses/basics', 'units')
def _(r):
    a, b = r.choice([('GB', 'MB'), ('TB', 'GB'), ('MB', 'KB')]); k = r.choice([2, 4, 5, 8, 16]); return f'{k} {a} = કેટલા {b}? (1024 નો ગુણાકાર)', n(k * 1024), [n(k * 1000), n(k * 1024 * 1024), n(k * 512), n(k * 1048)], f'{k} × 1024'
@q('ta-licenses/software-licenses', 'license-count')
def _(r):
    u, s = r.choice([120, 150, 200, 240, 300]), r.choice([3, 4, 5]); need(u % s == 0); return f'{u} કર્મચારી {s} પાળીમાં સરખા વહેંચાઈને કામ કરે છે. Concurrent user લાઇસન્સ ઓછામાં ઓછાં કેટલાં?', u // s, [u, u // s + 10, u * s, u // s - 10], 'એકસાથે વાપરે તેટલાં જ'
