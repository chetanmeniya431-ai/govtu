"""Small framework for question generators. Every generator computes its own answer."""
import functools
import math
import random
from fractions import Fraction as F

TYPES = []  # dicts: topic, key, fn, cap


class Skip(Exception):
    """The random numbers did not give a clean question; try the next seed."""


def need(ok):
    if not ok:
        raise Skip


def q(topic, key, cap=99):
    """Register a generator: fn(r) -> (question, answer, wrongs, reason[, figure])."""
    def deco(fn):
        TYPES.append(dict(topic=topic, key=key, fn=fn, cap=cap))
        return fn
    return deco


def bank(topic, key, items):
    """Register hand-written items (question, answer, wrongs, reason); each is used once."""
    TYPES.append(dict(topic=topic, key=key, items=items, cap=len(items)))


def gcd(*a): return functools.reduce(math.gcd, a)


def lcm(*a): return functools.reduce(lambda x, y: x * y // math.gcd(x, y), a)


def n(x):
    """Number as the pages write it: 12,500 / 2.5 / 3/8 with a real minus sign."""
    if isinstance(x, F):
        if x.denominator == 1:
            x = x.numerator
        else:
            d = x.denominator
            while d % 2 == 0: d //= 2
            while d % 5 == 0: d //= 5
            if d == 1 and x.denominator <= 1000:
                x = float(x)
            else:
                return ('−' if x < 0 else '') + f'{abs(x.numerator)}/{x.denominator}'
    if isinstance(x, float):
        x = round(x, 4)
        if x == int(x): x = int(x)
    s = str(abs(x))
    whole, dot, frac = s.partition('.')
    if len(whole) > 3:  # Indian grouping
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        whole = ','.join(parts + [tail]) if len(s) > 4 or True else whole
    return ('−' if x < 0 else '') + whole + dot + frac


def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def rs(x): return '₹' + n(x)


def near(r, ans, wrongs=(), step=None, fmt=n, positive=True):
    """Wrong options: the given typical mistakes first, then close values."""
    out, seen = [], {fmt(ans)}
    for w in list(wrongs):
        if w is None or (positive and w <= 0): continue
        if fmt(w) not in seen and len(fmt(w)) < 14:
            out.append(fmt(w)); seen.add(fmt(w))
    out = out[:3]
    if step is None:
        a = abs(ans)
        step = 1 if a < 20 else 2 if a < 50 else 5 if a < 200 else 10 if a < 1000 else 10 ** (len(str(int(a))) - 2)
    ks = [-3, -2, -1, 1, 2, 3, 4, 5]
    r.shuffle(ks)
    for k in ks:
        if len(out) >= 3: break
        w = ans + k * step
        if positive and w <= 0: continue
        if fmt(w) not in seen:
            out.append(fmt(w)); seen.add(fmt(w))
    need(len(out) >= 3)
    return out


def make(t, i):
    """Question number i of a type, as a dict."""
    if 'items' in t:
        got = t['items'][i]
        r = random.Random(f"{t['key']}-{i}")
        return finish(t, r, *got)
    for attempt in range(400):
        r = random.Random(f"{t['topic']}/{t['key']}/{i}/{attempt}")
        try:
            return finish(t, r, *t['fn'](r))
        except Skip:
            continue
    raise RuntimeError('no clean question: ' + t['key'])


def tidy(s):
    """'કિરણ થી' -> 'કિરણથી' (names are put in with a space)."""
    for nm in NAMES:
        for p in ('થી', 'ને', 'ની', 'નો', 'ના', 'નું'):
            s = s.replace(f'{nm} {p} ', f'{nm}{p} ')
    return s


def finish(t, r, question, ans, wrongs, reason, figure=None):
    ans = str(ans)
    opts = []
    for w in map(str, wrongs):
        if w != ans and w not in opts: opts.append(w)
    need(len(opts) >= 3)
    opts = opts[:3] + [ans]
    r.shuffle(opts)
    if all(o.startswith('આકૃતિ ') for o in opts): opts.sort()
    question, reason = tidy(question), tidy(reason)
    d = dict(section=t['topic'].split('/')[0], topic=t['topic'], question=question, options=opts,
             answer='ABCD'[opts.index(ans)], reason=reason)
    if figure: d['figure'] = ' '.join(figure.split())
    return d


NAMES = ['અમિત', 'બીના', 'ચિરાગ', 'દીપા', 'ઈશા', 'ફાલ્ગુની', 'ગૌરવ', 'હેતલ', 'જય', 'કિરણ', 'લતા', 'મેહુલ', 'નેહા', 'પારસ', 'રીમા', 'સાગર', 'તૃષા', 'વિપુલ', 'યશ', 'કાજલ']
DAYS = ['સોમવાર', 'મંગળવાર', 'બુધવાર', 'ગુરુવાર', 'શુક્રવાર', 'શનિવાર', 'રવિવાર']
MONTHS = ['જાન્યુઆરી', 'ફેબ્રુઆરી', 'માર્ચ', 'એપ્રિલ', 'મે', 'જૂન', 'જુલાઈ', 'ઑગસ્ટ', 'સપ્ટેમ્બર', 'ઑક્ટોબર', 'નવેમ્બર', 'ડિસેમ્બર']
AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
pos = lambda c: AZ.index(c) + 1
let = lambda k: AZ[(k - 1) % 26]
shift = lambda w, k: ''.join(let(pos(c) + k) for c in w)
WORDS = 'SERVER ROUTER CLOUD MODEM LAPTOP SCREEN PRINTER TABLET FOLDER PYTHON BINARY CURSOR DESKTOP NETWORK BROWSER WINDOW DRIVER KERNEL PACKET SWITCH MEMORY SIGNAL SYSTEM PORTAL STREAM VECTOR GARDEN MARKET BRIDGE TEMPLE FOREST PLANET SCHOOL DOCTOR ORANGE BASKET CAMERA SILVER WINTER FLOWER'.split()
SHORT = 'CODE DATA FILE DISK CHIP BYTE LINK PORT NODE HOST PAGE FONT GAME LOCK MAIL MENU ICON WIRE RAIN BOOK LAMP FISH GOLD MOON TREE ROAD BIRD MILK HAND KING'.split()


def svg(w, h, body, width=None):
    return f'<svg viewBox="0 0 {w} {h}" width="{width or w}" role="img" aria-label="પ્રશ્નની આકૃતિ" style="max-width:100%;height:auto" fill="none" stroke="currentColor" stroke-width="2">{body}</svg>'


def txt(x, y, s, size=14, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="currentColor" stroke="none" {extra}>{s}</text>'
