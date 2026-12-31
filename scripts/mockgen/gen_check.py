"""Makes many questions of every type and reports types that fail or run out. python3 gen_check.py"""
import core, sys, collections
import importlib
for _m in sys.argv[1:] or "reasoning1 reasoning2 reasoning3 reasoning4 maths1 maths2 maths3 tech".split(): importlib.import_module(_m)
from fractions import Fraction as F
def val(o):
    o = o.replace(',', '').replace('−', '-').strip()
    try:
        if ' : ' in o: a, b = o.split(' : '); return F(a) / F(b)
        return F(o.strip('%₹°'))
    except Exception: return None
bad = 0
by = collections.Counter()
for t in core.TYPES:
    seen = set()
    for i in range(min(40, t['cap'])):
        try: x = core.make(t, i)
        except Exception as e: print('ERR', t['topic'], t['key'], i, repr(e)); bad += 1; break
        v = [val(o) for o in x['options']]
        if any(a is not None and v.count(a) > 1 for a in v): print('SAME', t['key'], x['question'][:80], x['options'])
        seen.add((x['question'], x.get('figure'), *sorted(x['options'])))
        for f in [x['question'], x['reason'], *x['options']]:
            if any(w in f for w in ('None', 'Fraction', '--', '+ −', ' 0x')) or not f.strip(): print('TEXT', t['key'], f[:120]); break
    by[t['topic']] += 1
    if len(seen) < 10: print('FEW', t['topic'], t['key'], len(seen), 'cap', t['cap'])
print(bad, 'errors', len(core.TYPES), 'types'); print(dict(by))
import os
for s in ('ta-reasoning', 'ta-maths'):
    for f in sorted(os.listdir('../../content/' + s)):
        k = s + '/' + f[3:-3]
        if k not in by: print('NO TYPE', k)
