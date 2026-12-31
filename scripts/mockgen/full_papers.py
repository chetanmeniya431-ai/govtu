"""Writes the full Technical Assistant papers mocks/mock-ta-06 … 25.md (run assemble.py first).   python3 full_papers.py"""
import collections, glob, json, os, re
import core, tech, facts
from assemble import key, write, spread, HERE, MOCKS
SPLIT = [('ta-constitution', 10), ('ta-current-affairs', 10), ('ta-comprehension', 10), ('ta-programming', 14), ('ta-software-eng', 10), ('ta-app-dev', 9), ('ta-database', 13), ('ta-licenses', 4),
         ('ta-networks', 13), ('ta-data-analytics', 8), ('ta-data-centre', 9), ('ta-cyber-security', 14), ('ta-egovernance', 10), ('ta-it-initiatives', 8), ('ta-emerging-tech', 6), ('ta-ict-trends', 2)]
N = 20
old = set()
for f in glob.glob(f'{MOCKS}/mock-ta-0[1-5].md'): old |= {json.loads(f'"{q}"') for q in re.findall(r'question: "((?:[^"\\]|\\.)*)"', open(f).read())}
groups, items = facts.load()


def section(name, total):
    out, seen = [], set()
    def add(x):
        if x['question'] in old or key(x) in seen: return False
        seen.add(key(x)); out.append(x); return True
    r = core.random.Random(name)
    for t, p in items:
        if t.startswith(name + '/'): add(facts.mcq(r, t, 'item:' + p[0], p[0], p[1], p[2:5], p[5]))
    types = [t for t in core.TYPES if t['topic'].startswith(name + '/')]
    each = min(N // 2, int(total * .3) // len(types)) if types else 0
    for t in types:
        i = got = 0
        while got < each and i < 60:
            got += add(dict(core.make(t, i), _type=t['key'])); i += 1
    G = [g for g in groups if g['topic'].startswith(name + '/')]; S = [facts.stream(g, i) for i, g in enumerate(G)]; c = [0] * len(G); forms = collections.Counter()
    tc = collections.Counter(x['topic'] for x in out)
    while len(out) < total:
        i = min(range(len(G)), key=lambda i: (c[i] / len(G[i]['facts']), i)); x = next(S[i])
        if add(x): c[i] += 1
    assert len(out) == total, (name, len(out))
    print(f'{name}: groups {len(G)}, from facts {sum(c)}, most per fact {max(a / len(g["facts"]) for a, g in zip(c, G)):.1f}, computed {each * len(types)}')
    return out


if __name__ == '__main__':
    pool = json.load(open(f'{HERE}/full-pool.json')); papers = [list(p) for p in pool]
    gu, en = facts.passages('comp-gu', 'ફકરો', 'ઉપરનો ફકરો', 'gujarati-gadyarthgrahan'), facts.passages('comp-en', 'Passage', 'Passage above', 'english-comprehension')
    for i, (name, per) in enumerate(SPLIT):
        boxes = [a + b for a, b in zip(gu, en)] if name == 'ta-comprehension' else spread(section(name, N * per), N, per, 10 + i)
        for p, b in zip(papers, boxes): p += b
    for i, p in enumerate(papers):
        assert len(p) == 210
        write(f'mock-ta-{i+6:02d}', f'TA મોક {i+6} — પૂર્ણ પેપર (210 પ્રશ્ન)', 180, 'full', 'Part A 90 (Reasoning 30 · Maths 30 · Constitution 10 · Current affairs 10 · Comprehension 10) · Part B 120 (technical). Made by scripts/mockgen.', p)
    al = [x for p in papers for x in p]; print(len(al), 'questions; repeated:', len(al) - len({key(x) for x in al}), '; answers', dict(collections.Counter(x['answer'] for x in al)))
    print('same group more than once in a paper:', sum(sum(v - 1 for v in collections.Counter((x['topic'], x['_type']) for x in p if x['section'] not in ('ta-comprehension', 'ta-reasoning', 'ta-maths')).values()) for p in papers))
