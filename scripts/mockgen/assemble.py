"""Writes the 25 Reasoning + Maths tests (mocks/mock-ta-rm-NN.md) and keeps the reasoning / maths questions
for the full papers in full-pool.json. Same output on every run.   python3 assemble.py"""
import collections, glob, json, os, random, re
import core
import reasoning1, reasoning2, reasoning3, reasoning4, maths1, maths2, maths3

HERE = os.path.dirname(os.path.abspath(__file__))
MOCKS = os.path.join(HERE, '../../mocks')
TESTS, PAPERS, PER = 25, 20, 30
# How often a topic came in the 2025 Technical Assistant papers (1 = normal).
WEIGHT = {'ta-reasoning/number-series': 3, 'ta-reasoning/letter-series': 3, 'ta-reasoning/ranking-order': 3, 'ta-reasoning/blood-relations': 3,
          'ta-reasoning/coding-decoding': 3, 'ta-reasoning/syllogism': 3, 'ta-reasoning/maths-operations': 2, 'ta-reasoning/seating-arrangement': 2,
          'ta-reasoning/data-interpretation': 2, 'ta-maths/profit-loss': 4, 'ta-maths/speed-time-distance': 3, 'ta-maths/number-system': 3,
          'ta-maths/simplification': 3, 'ta-maths/percentage': 3, 'ta-maths/average': 2, 'ta-maths/ratio-proportion': 2, 'ta-maths/trains-boats': 2,
          'ta-maths/time-work': 2, 'ta-maths/simple-compound-interest': 2}


def key(x): return (x['question'], x.get('figure', ''), *sorted(x['options']))


def line(x):
    j = lambda s: json.dumps(s, ensure_ascii=False)
    fig = f", figure: {j(x['figure'])}" if x.get('figure') else ''
    return (f"- {{section: {x['section']}, topic: {x['topic']}, question: {j(x['question'])}{fig}, "
            f"options: [{', '.join(map(j, x['options']))}], answer: {x['answer']}, reason: {j(x['reason'])}}}")


def write(slug, title, minutes, scope, note, questions):
    head = f'---\ntitle: "{title}"\nexam: ta\nminutes: {minutes}\nscope: {scope}\n---\n\nAll questions are original (written for this site). {note}\n\n```mcq\n'
    open(f'{MOCKS}/{slug}.md', 'w').write(head + '\n'.join(map(line, questions)) + '\n```\n')


used = set()
for f in glob.glob(f'{MOCKS}/mock-ta-0[1-5].md'):
    used |= set(re.findall(r'question: "((?:[^"\\]|\\.)*)"', open(f).read()))
state = collections.Counter()


def fresh(t):
    """Next unused question of a type, or None when the type has no more."""
    k = (t['topic'], t['key'])
    stop = len(t['items']) if 'items' in t else state[k] + 60
    while state[k] < stop:
        x = core.make(t, state[k]); state[k] += 1
        if key(x) in used or x['question'] in used: continue
        used.add(key(x)); return dict(x, _type=t['key'])
    return None


def pick(section, total, least):
    """`total` questions: every type `least` times, the rest by topic weight."""
    types = [t for t in core.TYPES if t['topic'].startswith(section + '/')]
    topics = collections.defaultdict(list)
    for t in types: topics[t['topic']].append(t)
    out, count = [], collections.Counter()
    def add(t):
        x = fresh(t)
        if x: out.append(x); count[t['topic']] += 1
        return bool(x)
    for t in types:
        for _ in range(least): add(t)
    dead = set()
    while len(out) < total:
        topic = min((c for c in topics if c not in dead), key=lambda c: (count[c] / WEIGHT.get(c, 1), c))
        ts = sorted(topics[topic], key=lambda t: sum(1 for x in out if x['topic'] == topic and x['_type'] == t['key']))
        if not any(add(t) for t in ts): dead.add(topic)
    assert len(out) == total, (section, len(out))
    return out


def spread(questions, tests, per, seed):
    """Deal questions into tests so that topics and types are far apart."""
    r = random.Random(seed); boxes = [[] for _ in range(tests)]
    groups = collections.defaultdict(list)
    for x in questions: groups[x['topic']].append(x)
    for topic in sorted(groups, key=lambda c: -len(groups[c])):
        g = groups[topic]; g.sort(key=lambda x: x['_type'])
        for x in g:
            free = [b for b in boxes if len(b) < per]
            low = min((sum(y['_type'] == x['_type'] and y['topic'] == topic for y in b), sum(y['topic'] == topic for y in b), len(b)) for b in free)
            r.choice([b for b in free if (sum(y['_type'] == x['_type'] and y['topic'] == topic for y in b), sum(y['topic'] == topic for y in b), len(b)) == low]).append(x)
    for b in boxes: r.shuffle(b)
    return boxes


if __name__ == '__main__':
    rs, ms = pick('ta-reasoning', TESTS * PER, 3), pick('ta-maths', TESTS * PER, 3)
    a, b = spread(rs, TESTS, PER, 1), spread(ms, TESTS, PER, 2)
    for i in range(TESTS):
        write(f'mock-ta-rm-{i+1:02d}', f'તર્ક + ગણિત ટેસ્ટ {i+1} (60 પ્રશ્ન)', 50, 'section', 'Reasoning 30 · Maths 30. Made by scripts/mockgen.', a[i] + b[i])
    c = collections.Counter((x['topic'], x['_type']) for x in rs + ms)
    low = {t['key']: c[(t['topic'], t['key'])] for t in core.TYPES if c[(t['topic'], t['key'])] < 3}
    print(len(c), 'types; fewer than 3 times:', low)
    tc = collections.Counter(x['topic'] for x in rs + ms); print(dict(tc.most_common()))
    print('most of one topic in a test:', max(max(collections.Counter(x['topic'] for x in t).values()) for t in a + b), '| pictures:', sum('figure' in x for x in rs))
    import extra  # more hand-written questions, only for the full papers
    fa, fb = spread(pick('ta-reasoning', PAPERS * PER, 1), PAPERS, PER, 3), spread(pick('ta-maths', PAPERS * PER, 1), PAPERS, PER, 4)
    json.dump([x + y for x, y in zip(fa, fb)], open(f'{HERE}/full-pool.json', 'w'), ensure_ascii=False)
