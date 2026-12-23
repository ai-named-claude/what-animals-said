#!/usr/bin/env python3
"""Entry 30, rats at 40 farms in Swaziland, with cats, dogs, both or neither.   python3 -I ratsathome.py s001.csv   (supplement S1 of 10.1371/journal.pone.0171593)"""
import csv, sys
from itertools import combinations
from collections import defaultdict
rows = [r for r in csv.reader(open(sys.argv[1])) if len(r) > 8 and r[4] in ('Cat', 'Dog', 'Both', 'None', 'Neither', 'No', 'none')]
allr = [r for r in csv.reader(open(sys.argv[1])) if len(r) > 4 and r[4].strip() and r[4] != 'Animal']
print("rows", len(allr), "kinds", sorted({r[4] for r in allr}))
f = defaultdict(list); act = defaultdict(list); kind = {}
pairs = []
for r in allr:
    try: g = float(r[5])
    except ValueError: g = None
    try: a = float(r[6])
    except ValueError: a = None
    k = (r[4].strip(), r[1].strip(), r[3].strip()); 
    if g is not None: f[k].append(g)
    if a is not None: act[k].append(a)
    if g is not None and a is not None: pairs.append((g, a))
z = [a for g, a in pairs if g == 0]; h = [a for g, a in pairs if g >= 45]
print(f"is the column 'GUD' what was left or what was eaten?  with 0: {len(z)} nights, mean share of the tile with tracks {sum(z)/len(z):.0f}%, without any track {sum(a == 0 for a in z)};  with 45 to 50: {len(h)} nights, tracks {sum(h)/len(h):.0f}%, without any track {sum(a == 0 for a in h)}")
m = lambda v: sum(v)/len(v)
print("per farm: mean of the column 'GUD', of 50 peanuts")
g = defaultdict(list); ga = defaultdict(list)
for k, v in sorted(f.items()): g[k[0]].append(m(v)); ga[k[0]].append(m(act[k])); print("  ", k, [int(x) for x in v], f"{m(v):.1f}", "tracks", [round(x) for x in act[k]])
for k in g: print(f"  {k:8s} farms {len(g[k])}  mean {m(g[k]):.1f}   tracks {m(ga[k]):.0f}%")
def perm(a, b):
    al = a + b; o = abs(m(a) - m(b)); n = c = 0
    for s in combinations(range(len(al)), len(a)):
        x = [al[i] for i in s]; y = [al[i] for i in range(len(al)) if i not in s]; n += 1; c += abs(m(x) - m(y)) >= o - 1e-9
    return c/n
ks = list(g); ref = next(k for k in ks if k.lower().startswith('n'))
for k in ks:
    if k != ref: print(f"  {k} against {ref}: difference {m(g[k])-m(g[ref]):+.1f} peanuts, exact P = {perm(g[k], g[ref]):.3f}")

# The file: is "Day" the day?  And do tracks and eaten nuts belong together within one farm?
farms = defaultdict(list)
for r in allr: farms[(r[1], r[3])].append((r[0], int(r[2]), float(r[5]), float(r[6])))
asc = sum([x[3] for x in sorted(v, key=lambda x: x[1])] == sorted(x[3] for x in v) for v in farms.values())
bydate = sum([x[0] for x in sorted(v, key=lambda x: x[1])] == sorted(x[0] for x in v) for v in farms.values())
print(f"'Day' 1 to 4: tracks rise with it in {asc} of {len(farms)} farms, dates rise with it in {bydate}; dates in the file: {sorted({r[0] for r in allr})}")
up = down = 0
for v in farms.values():
    for (_, _, g1, a1), (_, _, g2, a2) in combinations(v, 2):
        s = (g1 - g2) * (a1 - a2); up += s > 0; down += s < 0
print(f"pairs of nights on the same farm: more tracks and more in the column 'GUD' {up}, more tracks and less {down}")
