#!/usr/bin/env python3
"""goats.py RAW.xlsx (figshare 6951686): the six tests of goats-plan.md. Standard library only."""
import sys, os, itertools, random, collections, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx import rows
R = [r + [None] * (12 - len(r)) for r in next(iter(rows(sys.argv[1]).values()))[1:]]
T = []
for r in R:
    if r[4] is None or r[3] is None: continue
    T.append(dict(goat=r[4].strip(), pic=int(r[1]), right=int(r[2]) == 2, trial=int(r[3]), sex=r[5], first=r[7], dn=r[8], nn=r[9], dp=r[10], np=r[11]))
print(len(T), 'trials,', len({t['goat'] for t in T}), 'goats; rows left out:', len(R) - len(T))
c = collections.Counter((t['pic'], t['right']) for t in T); print('design (picture, happy right):', dict(c))
def look(t, how):                         # 1 = happy, 0 = angry, None = neither / equal
    if how == 'first': return None if t['first'] is None or isinstance(t['first'], str) else int(t['first'])
    a, b = (t['dp'], t['dn']) if how == 'longer' else (t['np'], t['nn'])
    if a is None or b is None or isinstance(a, str) or isinstance(b, str) or a == b: return None
    return int(a > b)
def binom(k, n):
    p = [math.comb(n, i) / 2 ** n for i in range(n + 1)]; return min(1, sum(x for x in p if x <= p[k] * (1 + 1e-9)))
def shuffle(S, how, times=200000, seed=1):
    """each goat keeps the sides she chose; in which of her trials the happy face hung right is dealt out anew"""
    G = collections.defaultdict(list)
    for t in S:
        k = look(t, how); G[t['goat']].append((t['right'], None if k is None else (t['right'] == bool(k))))  # (happy right, chose right)
    obs = sum(h == c for g in G.values() for h, c in g if c is not None)
    # exact distribution by goat, then convolution
    D = {0: 1.0}
    for g in G.values():
        n, r = len(g), sum(h for h, _ in g); d = collections.Counter(); m = math.comb(n, r)
        for s in itertools.combinations(range(n), r):
            d[sum((i in s) == c for i, (_, c) in enumerate(g) if c is not None)] += 1 / m
        E = collections.Counter()
        for a, x in D.items():
            for b, y in d.items(): E[a + b] += x * y
        D = E
    mean = sum(k * v for k, v in D.items())
    return obs, mean, sum(v for k, v in D.items() if abs(k - mean) >= abs(obs - mean) - 1e-9)
for how in ('first', 'longer', 'oftener'):
    K = [(t, look(t, how)) for t in T]; V = [(t, k) for t, k in K if k is not None]
    print('\n==', how, '| no answer or equal:', len(K) - len(V))
    for side in (True, False):
        x = [k for t, k in V if t['right'] == side]; print('  happy on the', 'right' if side else 'left ', ':', sum(x), 'of', len(x), 'to the happy face = %.2f' % (sum(x) / len(x)))
    h = sum(k for _, k in V); r = sum(t['right'] == bool(k) for t, k in V)
    print('  1. happy %d of %d, binomial P = %.3f | right side %d of %d, P = %.4f' % (h, len(V), binom(h, len(V)), r, len(V), binom(r, len(V))))
    print('  2/3. sides kept, happy dealt anew: %d, expected %.1f, P = %.3f' % shuffle(T, how))
    g = collections.defaultdict(int)
    for t, k in V: g[t['goat']] += 1 if k else -1
    p, m = sum(x > 0 for x in g.values()), sum(x < 0 for x in g.values()); print('  4. goats more happy %d, more angry %d, even %d, P = %.3f' % (p, m, sum(x == 0 for x in g.values()), binom(p, p + m)))
    x = [k for t, k in V if t['trial'] == 1]; print('  5. first trial: %d of %d happy, P = %.3f' % (sum(x), len(x), binom(sum(x), len(x))))
    for pic, name in ((1, 'woman'), (2, 'man')):
        x = [k for t, k in V if t['pic'] == pic]; print('  6. pictures of the %s: %d of %d happy, P = %.3f' % (name, sum(x), len(x), binom(sum(x), len(x))))
d = sorted((t['dp'] or 0) + (t['dn'] or 0) for t in T if isinstance(t['dp'], float) and isinstance(t['dn'], float))
print('\nseconds spent with both pictures together, of 30: middle %.1f, quarter %.1f, three quarters %.1f, most %.1f' % (d[len(d)//2], d[len(d)//4], d[3*len(d)//4], d[-1]))
