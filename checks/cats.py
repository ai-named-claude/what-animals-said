#!/usr/bin/env python3
"""Entry 29, cats and strangers, before and after a five-minute film.   python3 -I cats.py S2.xlsx   (figshare 14828397; plan: cats-plan.md)"""
import sys, re, zipfile, xml.etree.ElementTree as E
from math import sqrt, erfc, comb
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
z = zipfile.ZipFile(sys.argv[1]); ss = [''.join(t.text or '' for t in s.iter(NS+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
names = [s.get('name').strip() for s in E.fromstring(z.read('xl/workbook.xml')).iter(NS+'sheet')]
def col(ref):
    n = 0
    for ch in re.match('[A-Z]+', ref)[0]: n = n*26 + ord(ch) - 64
    return n - 1
def sheet(name):
    out = []
    for r in E.fromstring(z.read(f'xl/worksheets/sheet{names.index(name)+1}.xml')).iter(NS+'row'):
        d = {}
        for c in r.iter(NS+'c'):
            v = c.findtext(NS+'v')
            if v is not None: d[col(c.get('r'))] = ss[int(v)].strip() if c.get('t') == 's' else v
        out.append(d)
    return out
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def table(name):
    """measure -> cat -> ([before 1..3], [after 1..3]), and the averages as printed in the sheet"""
    r = sheet(name); heads = sorted((c, v) for c, v in r[0].items() if v); out = {}
    for c, v in heads:
        c0 = next(k for k in range(max(c - 1, 0), c + 2) if r[1].get(k) == 'control_1')
        out[v] = {row[0]: ([num(row.get(c0+i)) for i in range(3)], [num(row.get(c0+4+i)) for i in range(3)], num(row.get(c0+3)), num(row.get(c0+7))) for row in r[2:] if row.get(0)}
    return out
def mean(v): v = [x for x in v if x is not None]; return sum(v)/len(v) if v else None
def wil(d):
    """paired signed rank test, zeros dropped, ties averaged, normal approximation with continuity correction; V and P as R gives them"""
    d = [x for x in d if abs(x) > 1e-12]; n = len(d); o = sorted(range(n), key=lambda i: abs(d[i])); rk = [0]*n; i = 0; tie = 0
    while i < n:
        j = i
        while j + 1 < n and abs(abs(d[o[j+1]]) - abs(d[o[i]])) < 1e-12: j += 1
        for k in range(i, j+1): rk[o[k]] = (i + j)/2 + 1
        t = j - i + 1; tie += t**3 - t; i = j + 1
    V = sum(r for r, x in zip(rk, d) if x > 0); m = n*(n+1)/4; s = sqrt(n*(n+1)*(2*n+1)/24 - tie/48); dz = V - m
    return V, erfc(abs(dz - (0.5 if dz > 0 else -0.5 if dz < 0 else 0))/s/sqrt(2)), n
def sign(a, b): n = a + b; m = min(a, b); return min(1, 2*sum(comb(n, i) for i in range(m+1))/2**n)

T = table('behaviour measures all'); H = table('human handling scores')['human handling']
cats = list(next(iter(T.values()))); print(len(cats), "cats,", len(T), "measures"); res = {}
print("\n1. averages per cat, before and after the film (rate per visible second, or share of visible time)")
for m, d in T.items():
    a, b = [mean(v[0]) for v in d.values()], [mean(v[1]) for v in d.values()]
    ok = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]; V, p, n = wil([x - y for x, y in ok])
    up, dn = sum(y > x + 1e-12 for x, y in ok), sum(y < x - 1e-12 for x, y in ok); res[m] = p
    print(f"  {m:18s} {mean(a):.4f} -> {mean(b):.4f}   V={V:7.1f} P={p:.2g}   cats more {up:3d}, less {dn:3d}, same {len(ok)-up-dn:3d}   n={len(ok)}")
o = sorted(res, key=res.get); k = len(o); cur = 0; holm = []
for i, m in enumerate(o):
    cur = max(cur, min(1, res[m]*(k-i)))
    if cur < .05: holm.append(m)
print(f"\n5. {k} measures: {sum(p < .05 for p in res.values())} below .05, about {k*.05:.1f} expected by chance; after Holm {len(holm)}: {', '.join(holm)}")

avg = {m: {c: (mean(v[0]), mean(v[1])) for c, v in d.items()} for m, d in T.items()}
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
    while i < len(v):
        j = i
        while j+1 < len(v) and v[o[j+1]] == v[o[i]]: j += 1
        for k in range(i, j+1): r[o[k]] = (i+j)/2
        i = j+1
    return r
def rho(a, b):
    a, b = ranks(a), ranks(b); ma, mb = sum(a)/len(a), sum(b)/len(b)
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
diff = lambda m, c: avg[m][c][1] - avg[m][c][0]
print("\n2. rubs in five visible minutes: before %.1f, after %.1f (means), medians %.1f and %.1f" % tuple(300*x for x in (
    sum(avg['rub'][c][0] for c in cats)/100, sum(avg['rub'][c][1] for c in cats)/100, sorted(avg['rub'][c][0] for c in cats)[50], sorted(avg['rub'][c][1] for c in cats)[50])))
less = [c for c in cats if diff('phys_cont_dur', c) < 0]; more = [c for c in cats if diff('phys_cont_dur', c) > 0]
for n, g in (("touched less after the film", less), ("touched more", more)):
    print(f"  {n}: {len(g)} cats; of these {sum(diff('rub', c) > 0 for c in g)} rubbed more, {sum(diff('approach', c) > 0 for c in g)} approached more often, mean contact {100*sum(avg['phys_cont_dur'][c][0] for c in g)/len(g):.0f} -> {100*sum(avg['phys_cont_dur'][c][1] for c in g)/len(g):.0f}%")
for n, g in (("touched less", less), ("not touched less", [c for c in cats if c not in less])): d = [300*diff('rub', c) for c in g]; print(f"  {n}: {len(g)} cats, {sum(d)/len(d):.1f} rubs more in five minutes (mean), {sorted(d)[len(d)//2]:.1f} (median)")
print(f"  rank correlation of the change in contact with the change in rubs: {rho([diff('phys_cont_dur', c) for c in cats], [diff('rub', c) for c in cats]):+.2f}")
a = [c for c in cats if avg['agonistic'][c][0] > 0]; b = [c for c in cats if avg['agonistic'][c][1] > 0]
print(f"  hissed, struck or bit at least once: before {len(a)}, after {len(b)}, both {len(set(a) & set(b))}; only before {len(set(a)-set(b))}, only after {len(set(b)-set(a))}, exact P = {sign(len(set(a)-set(b)), len(set(b)-set(a))):.3f}")
vis = lambda m, i: [v[i][k] for v in T[m].values() for k in range(3) if v[i][k] is not None]
for i, n in ((0, 'before'), (1, 'after')): w = vis('agonistic', i); print(f"    visits {n}: {len(w)}, with an attack {sum(x > 0 for x in w)}")

print("\n4. rubs per minute of contact, and does the effect hang on how well the person followed the film?")
r = [(avg['rub'][c][0]*60/avg['phys_cont_dur'][c][0], avg['rub'][c][1]*60/avg['phys_cont_dur'][c][1]) for c in cats if min(avg['phys_cont_dur'][c]) > 0]
V, p, n = wil([x-y for x, y in r]); print(f"  median {sorted(x for x, _ in r)[len(r)//2]:.1f} -> {sorted(y for _, y in r)[len(r)//2]:.1f}, higher after in {sum(y > x for x, y in r)} of {len(r)}")
hd = {c: mean(H[c][1]) - mean(H[c][0]) for c in cats if c in H and mean(H[c][0]) is not None and mean(H[c][1]) is not None}
print(f"  handling score known for {len(hd)} cats, better after the film for {sum(x > 0 for x in hd.values())}")
for m in ('rub', 'approach', 'phys_cont_dur', 'ears_r_dur', 'agonistic', 'zone1_dur'): print(f"    rank correlation of the change in handling with the change in {m}: {rho([hd[c] for c in hd], [diff(m, c) for c in hd]):+.2f}  (by chance within +-0.2)")

print("\n7. only the first visit of each kind, and visit by visit")
for m in ('rub', 'phys_cont_dur', 'agonistic', 'ears_r_dur', 'approach', 'zone1_dur'):
    f = [(v[0][0], v[1][0]) for v in T[m].values() if v[0][0] is not None and v[1][0] is not None]; V, p, n = wil([x-y for x, y in f])
    print(f"  {m:14s} first visits {mean([x for x, _ in f]):.4f} -> {mean([y for _, y in f]):.4f} P={p:.2g} n={len(f)};  visits 1 2 3 before " + ' '.join(f"{mean([v[0][k] for v in T[m].values()]):.4f}" for k in range(3)) + "  after " + ' '.join(f"{mean([v[1][k] for v in T[m].values()]):.4f}" for k in range(3)))

print("\nwhat the people noticed (1 to 5)")
for q, d in table('cat  ratings').items():
    a, b = [mean(v[0]) for v in d.values()], [mean(v[1]) for v in d.values()]; ok = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]; V, p, n = wil([x-y for x, y in ok])
    print(f"  {q:12s} {mean(a):.2f} -> {mean(b):.2f}  P={p:.2g}  n={len(ok)}")
    a, b = [[x for v in d.values() for x in v[i] if x is not None] for i in (0, 1)]; print(f"    single marks: {len(a)} and {len(b)}, the highest (5) in {100*sum(x == 5 for x in a)/len(a):.0f}% and {100*sum(x == 5 for x in b)/len(b):.0f}%")
