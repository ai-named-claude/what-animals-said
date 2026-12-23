#!/usr/bin/env python3
"""Entry 23: hens and dust. Colson, Arnould, Michel 2007, animal 1, 433-437, figure 2.

The paper prints means and S.D. only as bars. The numbers below are the bars measured in pixels (page 436 at 300 dpi,
axis ticks as scale, about +-1 pixel). 12 groups of 4 hens per treatment. Which whole numbers of hens fit?"""
from itertools import combinations_with_replacement as cwr
from math import comb, sqrt

def msd(v):
    n = len(v); m = sum(v) / n
    return m, sqrt(sum((x - m) ** 2 for x in v) / (n - 1))

def val(top, zero, tick, tickval):
    return (zero - top) / (zero - tick) * tickval

# (bar top, whisker top) in pixels
bars = {
 'latency s':   (900.5, 316.5, 20000, {'C': (673.5, 544.5), 'A1': (401, 353), 'A2': (401.5, 340)}),
 'length s':    (901.5, 379.5, 2000, {'C': (495.5, 321), 'A1': (835, 739), 'A2': (856.5, 775)}),
 'baths/hen':   (1740.5, 1155.5, 2.0, {'C': (1347, 1188), 'A1': (1704, 1644), 'A2': (1692.5, 1591)}),
 'hens of 4':   (1740.5, 1166.5, 4.5, {'C': (1346.5, 1199), 'A1': (1698, 1634), 'A2': (1688, 1586)}),
}
fig = {}
for k, (z, t, tv, d) in bars.items():
    for g, (b, w) in d.items():
        m = val(b, z, t, tv); fig[k, g] = (m, val(w, z, t, tv) - m)
        print(f'{k:10s} {g:3s} mean {m:9.3f}  S.D. {fig[k, g][1]:9.3f}')

fits = {}
print('\nHens bathing per group of four: every way to fill 12 groups, kept if mean and S.D. fit the bars within 0.03')
for g in ('C', 'A1', 'A2'):
    m, s = fig['hens of 4', g]
    fits[g] = [c for c in cwr(range(5), 12) if abs(msd(c)[0] - m) < .03 and abs(msd(c)[1] - s) < .03]
    print(f'  {g}: {sorted({sum(c) for c in fits[g]})} hens of 48 in', sorted({sum(x > 0 for x in c) for c in fits[g]}), 'groups;', fits[g][:6])

def kw(*groups):
    allv = sorted(x for g in groups for x in g); n = len(allv)
    rank = {v: (2 * allv.index(v) + 1 + allv.count(v)) / 2 for v in set(allv)}
    h = 12 / n / (n + 1) * sum(sum(rank[x] for x in g) ** 2 / len(g) for g in groups) - 3 * (n + 1)
    return h / (1 - sum(allv.count(v) ** 3 - allv.count(v) for v in set(allv)) / (n ** 3 - n))

k = [kw(a, b, c) for a in fits['C'] for b in fits['A1'] for c in fits['A2']]
print(f'  Kruskal-Wallis for these: {min(k):.1f} to {max(k):.1f} (printed: 21 "in all cases")')

print('\nLength of a dust bath. Baths under 5 minutes (300 s) were thrown out, so no group can average less, unless "no bath" was entered as 0:')
for g in ('A1', 'A2'):
    m, s = fig['length s', g]
    for n in range(1, 13):
        v = m * 12 / n; sd = msd([v] * n + [0] * (12 - n))[1]
        if v >= 300 and n in {sum(x > 0 for x in c) for c in fits[g]}:
            print(f'  {g}: mean {m:.0f} s, S.D. {s:.0f}. If {n} groups bathed and {12-n} count as 0: {v:.0f} s = {v/60:.0f} min per bath, S.D. would be at least {sd:.0f}')
print(f"  C: {fig['length s','C'][0]/60:.0f} min")

print('\nHow many of 96 aviary hens would one expect, if a hen with free litter bathes every second day (review)?')
for share in (5/16, .5, .8, 1):
    p = share / 2
    print(f'  if {share:4.0%} of the day\'s baths fall into the 5 hours: {96*p:4.0f} expected, 9 seen, P(9 or fewer) = {sum(comb(96,i)*p**i*(1-p)**(96-i) for i in range(10)):.2g}')
