#!/usr/bin/env python3
"""Entry 28, do you want to know beforehand?   python3 -I knowing.py MOESM3.xlsx   (supplement 3 of Ajuwon and others, 10.1007/s10071-022-01698-2)
Without a file it only does the sums from printed numbers.

Asked before looking at the rats' table: (1) do the last three sessions give the printed 99.8, 90 and 98.8%?
(2) does every single rat end up with the announced side? (3) in which session does each one get there, and does any turn back?"""
import sys, zipfile, xml.etree.ElementTree as E
from math import comb, sqrt
from collections import defaultdict
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'

def rows(path):
    z = zipfile.ZipFile(path)
    ss = [''.join(t.text or '' for t in s.iter(NS+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(NS+'row'):
        yield [ss[int(c.findtext(NS+'v'))] if c.get('t') == 's' else c.findtext(NS+'v') for c in r.iter(NS+'c')]

if len(sys.argv) > 1:
    print("RATS 2022: choices of the announced side, of 20 a session")
    d = defaultdict(dict); it = rows(sys.argv[1]); print("  columns:", next(it))
    for s, rat, a, b, g in it: d[g, int(rat)][int(s)] = (int(a), int(b))
    for g in sorted({k[0] for k in d}):
        rats = [k for k in d if k[0] == g]; end = []
        print(" ", g, len(rats), "rats,", {len(d[k]) for k in rats}, "sessions, choices per session", {sum(v) for k in rats for v in d[k].values()})
        for k in sorted(rats):
            v = [d[k][s][0] / sum(d[k][s]) for s in sorted(d[k])]; e = sum(v[-3:]) / 3; end.append(e)
            first = next((i + 1 for i in range(len(v)) if all(x > .5 for x in v[i:])), None)
            print(f"    rat {k[1]:2d}  " + ' '.join(f"{100*x:3.0f}" for x in v) + f"   last three {100*e:5.1f}   above half for good from session {first}")
        m = sum(end) / len(end); sd = sqrt(sum((x - m)**2 for x in end) / (len(end) - 1))
        print(f"    last three sessions: mean {100*m:.1f}, s.e.m. {100*sd/sqrt(len(end)):.1f}, lowest {100*min(end):.1f}, above half {sum(x > .5 for x in end)} of {len(end)};"
              f" first session: mean {100*sum(d[k][1][0]/sum(d[k][1]) for k in rats)/len(rats):.0f}")
        w = [d[k][s][0] / sum(d[k][s]) for k in rats for s in sorted(d[k])[-3:]]; mw = sum(w) / len(w)
        print(f"    the same error over {len(w)} sessions instead of {len(end)} rats: {100*sqrt(sum((x - mw)**2 for x in w) / (len(w) - 1) / len(w)):.1f}")
    share = lambda v: v[0] / sum(v)
    for name, sel in (("began on the announced side", lambda x: x > .5), ("began on the other side", lambda x: x < .5)):
        ks = [k for k in d if sel(share(d[k][1]))]
        print(f"  {name}: {len(ks)} rats; in the last session on the announced side {sum(share(d[k][14]) > .5 for k in ks)}, lowest {100*min(share(d[k][14]) for k in ks):.0f}%")

print("\nMONKEYS 2015: water given up for being told 2.25 s earlier")
offer = (75 + 375) / 2 * .5
for who, diff in (('B', 74), ('H', 44)): print(f"  {who}: {diff} µl on the bar x 1/2 chance = {diff/2:.0f} µl, of a mean offer of {offer} µl: {100*diff/2/offer:.0f}%")

print("\nSTARLINGS 2015: food given up")
for p in (.20, .15, .10, .05): print(f"  {100*p:.0f}% instead of 50%: {100*(1-p/.5):.0f}% of the food")

print("\nRATS 1975: does t = 2.98 (14 df) fit 72% against 18%?")
print(f"  eight of eight, two-sided: P = {2/2**8:.4f}")
for lo in (9, 10, 11): print(f"  A 72 against B 82, t = 1.95: if the difference is {lo}, the squared errors of A and B together are {(lo/1.95)**2:.1f}")
# the two charts on page 193, read by eye off a 300 dpi image, +-1 point
fig3 = {'A, warned and safe': (72, [46, 45, 47, 74, 55.5, 80.5, 88, 91, 92.5, 93.5]), 'B, only safe': (82, [57, 57.5, 58, 87.5, 93.5, 89, 93, 92.5, 90, 97]),
        'C, warned and safe': (18, [31.5, 36, 15.5, 7.5, 6, 4, 4, 5.5, 6, 6])}
bars = {'A': 71.5, 'B': 81, 'C': 12}
for g, (text, v) in fig3.items(): print(f"  {g}: text {text}%, bar {bars[g[0]]}%, mean of the ten daily points {sum(v)/10:.1f}%, last five days {sum(v[5:])/5:.0f}%")
# every rat of group C was under 50% on the warned side: the widest spread possible has rats only at 0 and at 50
for m in (18, 12):
    best = max((sum((x - m)**2 for x in v) / 7) for k in range(8) for v in [[50.]*k + [0.]*(7-k) + [m*8 - 50*k]] if 0 <= v[-1] <= 50)
    print(f"  group C, every rat between 0 and 50, mean {m}: s.e.m. at most {sqrt(best/8):.1f}, so t for 72 against {m} is at least {(72-m)/sqrt((11/1.95)**2 + best/8):.1f}. Printed: 2.98")

print("\nRATS 1980 (Fanselow, table 1): share of time on the signalled side")
from itertools import combinations
sat, other = [.66, .63, .62, .50], [.71, .98, .75, .92]
ma, mb = sum(sat)/4, sum(other)/4
s2 = (sum((x-ma)**2 for x in sat) + sum((x-mb)**2 for x in other)) / 6
al = sat + other; k = [abs(sum(c)/4 - (sum(al)-sum(c))/4) >= mb - ma - 1e-9 for c in combinations(al, 4)]
print(f"  had sat on the silent side without shocks: {100*ma:.0f}%; had sat somewhere else: {100*mb:.0f}% (the text prints 48%)")
print(f"  t(6) = {(mb-ma)/sqrt(s2/2):.2f} (printed 4.76); exact, all ways to divide eight rats: P = {sum(k)}/{len(k)} = {sum(k)/len(k):.3f}")
