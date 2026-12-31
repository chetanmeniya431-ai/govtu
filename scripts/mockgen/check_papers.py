"""Reads the written papers 06–25 again and solves every fact question from the fact tables, without using the generator's answer."""
import collections, glob, json, os, re
import facts
D = collections.defaultdict(dict)
for g in facts.load()[0]: D[(g['topic'], g['label'])].update(g['facts'])
NM = ['ફક્ત 1 સાચું', 'ફક્ત 2 સાચું', 'બંને સાચાં', 'બંને ખોટાં']
n = bad = 0; kinds, seen = collections.Counter(), collections.Counter()
for f in sorted(glob.glob(facts.HERE + '/../../mocks/mock-ta-[0-9]*.md')):
    if int(f[-5:-3]) < 6: continue
    rows = [l for l in open(f) if l.startswith('- {')]; assert len(rows) == 210, f
    for l in rows:
        t = re.search(r'topic: ([^,]*)', l).group(1); q = json.loads(re.search(r'question: ("(?:[^"\\]|\\.)*")', l).group(1)); fig = 'figure: ' in l
        m = re.search(r'options: (\[.*\]), answer: (.), reason', l); o = json.loads(m.group(1)); ai = 'ABCD'.index(m.group(2)); seen[(q, l if fig else '', *sorted(o))] += 1
        assert len(set(o)) == 4 and all(o), (f, q); L = q.split(' — ')[0]
        if (t, L) not in D: continue
        F = D[(t, L)]; body = q[len(L) + 3:]; ok = lambda p: any(p == f'{a} — {b}' for a, b in F.items())
        if body.startswith('કઈ જોડી ખોટી'): k, good = 'wrong', [not ok(x) for x in o]
        elif body.startswith('કઈ જોડી સાચી'): k, good = 'right', [ok(x) for x in o]
        elif body.startswith('વિધાન'):
            a, b = [ok(x.split(': ', 1)[1]) for x in body.split('\n')[1:]]; k, good = 'state', [x == NM[2 if a and b else 0 if a else 1 if b else 3] for x in o]
        elif body.startswith('જોડકાં'):
            z = dict(x.split('. ', 1) for x in body.split('\n')[1:]); k, good = 'match', [all(F[z[p[0]]] == z[p[2]] for p in x.split(', ')) for x in o]
        elif body.endswith('માટે સાચું શું?'): k, good = 'fwd', [F[body[:-len(' માટે સાચું શું?')]] == x for x in o]
        elif body.endswith(': આ કયું?'): k, good = 'rev', [F[x] == body[1:-len('": આ કયું?')] for x in o]
        else: print('?', q); continue
        n += 1; kinds[k] += 1
        if sum(good) != 1 or not good[ai]: bad += 1; print(f, q, o, ai)
print(n, 'fact questions solved again,', bad, 'wrong;', dict(kinds), '; repeated questions:', sum(v - 1 for v in seen.values()))
