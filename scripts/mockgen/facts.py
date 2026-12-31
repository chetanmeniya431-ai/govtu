"""Reads facts/*.txt and makes MCQs from them (term → meaning, meaning → term, wrong pair, right pair, matching, two statements)."""
import glob, os, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
FORMS = ['rev', 'fwd', 'wrong', 'rev', 'match', 'fwd', 'state', 'right']


CLASH = set()  # (label, a, b): the meaning of one also fits the other, so they never meet in a question
for _l in open(f'{HERE}/facts/clash.list'):
    _g, _t = _l.strip().split(': ', 1); _t = _t.split(' ~ ')
    CLASH |= {(_g, a, b) for a in _t for b in _t if a != b}


def mcq(r, topic, kind, question, answer, wrongs, reason):
    o = [answer] + wrongs[:3]
    assert len(set(o)) == 4, (question, o)
    r.shuffle(o)
    return dict(section=topic.split('/')[0], topic=topic, question=question, options=o, answer='ABCD'[o.index(answer)], reason=reason, _type=kind)


def load(only=None):
    groups, items = [], []
    for f in sorted(glob.glob(f'{HERE}/facts/*.txt')):
        if os.path.basename(f).startswith('comp-'): continue
        for l in open(f):
            l = l.strip()
            if not l: continue
            if l[0] == '#':
                topic, label = [x.strip() for x in l[1:].split('|')]; g = dict(topic=topic, label=label, facts=[]); groups.append(g)
            elif l[0] == '?':
                p = [x.strip() for x in l[1:].split(' | ')]; assert len(p) == 6 and len(set(p[1:5])) == 4, l; items.append((topic, p))
            else:
                a, b = l.split(' = ', 1); g['facts'].append((a.strip(), b.strip()))
    groups = [g for g in groups if g['facts']]
    for g in groups: assert len(g['facts']) >= 4 and len(dict(g['facts'])) == len(g['facts']), g
    names = {(g['label'], a) for g in groups for a, _ in g['facts']}
    for g, a, b in CLASH: assert (g, a) in names, (g, a)
    return groups, items


def leak(a, b): return a.lower() in b.lower() or b.lower() in a.lower()


def stream(g, seed):
    """Endless questions from one group; the caller drops repeats."""
    r = random.Random(seed); F, L, k = g['facts'], g['label'], g['topic'] + '|' + g['label']; order = F[:]; r.shuffle(order); at = 0
    apart = lambda a, b: (L, a, b) not in CLASH
    P = lambda a, b: f'{a} — {b}'
    for n in range(400):
        form = FORMS[(n + seed) % len(FORMS)]
        if form in ('rev', 'fwd'):
            a, b = order[at % len(order)]; at += 1
            if leak(a, b): continue
            i = form == 'fwd'; others = [x[i] for x in F if x[0] != a and x[1] != b and apart(a, x[0])]; others = sorted(set(others) - {(a, b)[i]})
            if len(others) < 3: continue
            w = r.sample(others, 3)
            yield mcq(r, g['topic'], k, f'{L} — {a} માટે સાચું શું?' if i else f'{L} — "{b}": આ કયું?', (a, b)[i], w, f'{a} = {b}')
            continue
        if form == 'match' and max(len(b) for _, b in F) > 60: form = 'wrong'
        s = r.sample(F, 4)
        if len({b for _, b in s}) < 4: continue
        if form in ('right', 'match') and any(not apart(x[0], y[0]) for x in s for y in s): continue
        if form == 'wrong':
            a, b = s[0]; shown = {x[1] for x in s}; free = [x[1] for x in F if x[1] != b and apart(a, x[0])]
            if not free: continue
            c = r.choice([x for x in free if x not in shown] or free)
            yield mcq(r, g['topic'], k, f'{L} — કઈ જોડી ખોટી છે?', P(a, c), [P(*x) for x in s[1:]], f'{a} = {b}')
        elif form == 'right':
            b = [x[1] for x in s]; yield mcq(r, g['topic'], k, f'{L} — કઈ જોડી સાચી છે?', P(*s[0]), [P(s[1][0], b[2]), P(s[2][0], b[3]), P(s[3][0], b[1])], '; '.join(f'{x} = {y}' for x, y in s[1:]))
        elif form == 'match':
            o = [0, 1, 2, 3]; r.shuffle(o); right = [o.index(i) + 1 for i in range(4)]; T = lambda v: ', '.join(f'{c}-{x}' for c, x in zip('PQRS', v)); w = set()
            while len(w) < 3:
                v = right[:]; i, j = r.sample(range(4), 2); v[i], v[j] = v[j], v[i]
                if r.random() < .5: i, j = r.sample(range(4), 2); v[i], v[j] = v[j], v[i]
                if v != right: w.add(T(v))
            q = f'{L} — જોડકાં જોડો:\n' + '\n'.join(f'{c}. {x[0]}' for c, x in zip('PQRS', s)) + '\n' + '\n'.join(f'{i+1}. {s[j][1]}' for i, j in enumerate(o))
            yield mcq(r, g['topic'], k, q, T(right), sorted(w), '; '.join(f'{x} = {y}' for x, y in s))
        else:
            ok = [r.random() < .5, r.random() < .5]; t = []
            if any(not any(x[1] != b and apart(a, x[0]) for x in F if x[1] not in (s[0][1], s[1][1])) for a, b in s[:2]): continue
            for (a, b), y in zip(s, ok): t.append((a, b if y else r.choice([x[1] for x in F if x[1] != b and apart(a, x[0]) and x[1] not in [z[1] for z in t]])))
            N = ['બંને સાચાં', 'ફક્ત 1 સાચું', 'ફક્ત 2 સાચું', 'બંને ખોટાં']; v = N[{(1, 1): 0, (1, 0): 1, (0, 1): 2, (0, 0): 3}[(int(ok[0]), int(ok[1]))]]
            x = mcq(r, g['topic'], k, f'{L} — વિધાન તપાસો:\nવિધાન 1: {P(*t[0])}\nવિધાન 2: {P(*t[1])}', v, [z for z in N if z != v], '; '.join(f'{a} = {b}' for a, b in s[:2]))
            x['options'] = [N[1], N[2], N[0], N[3]]; x['answer'] = 'ABCD'[x['options'].index(v)]; yield x


def passages(name, first, later, main):
    out = []; r = random.Random(name)
    for b in open(f'{HERE}/facts/{name}.txt').read().split('@ ')[1:]:
        text, *qs = b.strip().split('\n? '); block = []
        for i, q in enumerate(qs):
            p = [x.strip() for x in q.split(' | ')]; assert len(p) == 6, q
            deep = any(w in p[0] + p[5] for w in ('તારણ', 'તારવી', 'અનુમાન', 'બોધ', 'ભાવ', 'Inference', 'suggests', 'Main idea', 'author'))
            block.append(mcq(r, 'ta-comprehension/' + ('inference-interpretation' if deep else main), name, (f'{first}: {text}\n\n' if i == 0 else f'({later}) ') + p[0], p[1], p[2:5], p[5]))
        out.append(block)
    return out
