#!/usr/bin/env python3
"""Entry 11, cats and dogs, free food or food to work for.  python3 -I freeloaders.py CATS.xlsx DOGS.xlsx   (the supplements of the two papers; plan: freeloaders-plan.md)"""
import sys, zipfile, xml.etree.ElementTree as E
from math import comb
from collections import defaultdict
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'

def book(path):
    z = zipfile.ZipFile(path); ss = [''.join(t.text or '' for t in s.iter(NS+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    out = {}
    for i, s in enumerate(E.fromstring(z.read('xl/workbook.xml')).iter(NS+'sheet'), 1):
        rows = []
        for r in E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).iter(NS+'row'):
            d = {}
            for c in r.iter(NS+'c'):
                v = c.findtext(NS+'v')
                if v is not None: d[''.join(x for x in c.get('r') if x.isalpha())] = ss[int(v)].strip() if c.get('t') == 's' else v
            rows.append(d)
        out[s.get('name')] = rows
    return out
num = lambda x: float(x) if x not in (None, '') and x.replace('.', '', 1).replace('E-', '', 1).isdigit() else None
def two(k, n):
    """exact two-sided test of k in n against one half"""
    m = min(k, n - k); return min(1, 2 * sum(comb(n, i) for i in range(m + 1)) / 2**n)
def sign(v): lo, hi = sum(x < .5 for x in v), sum(x > .5 for x in v); return f"{hi} above one half, {lo} below, {len(v)-lo-hi} on it, P = {two(hi, hi+lo):.2g}"

C, D = book(sys.argv[1]), book(sys.argv[2])
print("CATS")
def choices(sheet, hit):
    out = {}
    for r in sheet[1:18]:
        v = [r.get(c, '').lower() for c in 'BCDEFGHIJK']; v = [x for x in v if x in ('tray', hit)]
        if v: out[r['A']] = (sum(x == hit for x in v), len(v))
    return out
eat, nose = choices(C['First Choice - Eating'], 'puzzle'), choices(C['First Choice - Interaction'], 'puzzle')
for name, t in (("touched or sniffed first", nose), ("ate first", eat)):
    print(f"  {name}: puzzle {sum(k for k, n in t.values())} of {sum(n for k, n in t.values())} trials, {len(t)} cats;", sign([k/n for k, n in t.values()]))
    print("    single cats beyond chance:", {c: f"{k}/{n}" for c, (k, n) in t.items() if two(k, n) < .05 and k > n/2} or "none for the puzzle", "|", sum(two(k, n) < .05 and k < n/2 for k, n in t.values()), "for the tray")
food = {}
for nm in list(C)[4:]:
    for r in C[nm][1:]:
        if num(r.get('A')) and None not in (num(r.get('B')), num(r.get('C')), num(r.get('D'))): food[nm, int(num(r['A']))] = tuple(num(r[c]) for c in 'BCD')   # offered in each, eaten puzzle, eaten tray
print("  trials with food weights:", len(food), "of 170")
for nm in dict.fromkeys(k[0] for k in food):
    v = [food[k] for k in food if k[0] == nm]
    if max(t for o, p, t in v) < .75 * min(o for o, p, t in v): print("  !", nm, "never ate more than", max(t for o, p, t in v), "from a tray said to hold", v[0][0])
for half in (False, True):
    fd = {k: ((o/2 if half and k[0] == 'ORion' else o), p, t) for k, (o, p, t) in food.items()}
    e = lambda o, p, t: t >= .9 * o
    tab = [[sum(e(*x) == a and (x[1] > 0) == b for x in fd.values()) for b in (True, False)] for a in (True, False)]
    print("  Orion's tray read as", "7 g" if half else "14 g", "| tray emptied: ate from puzzle %d, did not %d | tray not emptied: ate from puzzle %d, did not %d" % (*tab[0], *tab[1]))
    w = [(k, x) for k, x in fd.items() if x[1] > 0 and not e(*x)]
    print("    puzzle eaten though more than 10%% was left in the tray: %d trials, %d cats;" % (len(w), len({k[0] for k, x in w})), "grams from puzzle there", sum(x[1] for k, x in w), "of", sum(x[1] for x in fd.values()))
    print("    more from the puzzle than from the tray:", [(k[0], k[1], x) for k, x in fd.items() if x[1] > x[2]])

print("\nDOGS")
dog = {}
for r in D['First Choice'][1:]:
    v = [r.get(c, '').lower() for c in 'BCDEFGHIJK']; v = [x for x in v if x in ('tray', 'snuffle')]
    if r.get('A') and v: dog[r['A']] = (sum(x == 'snuffle' for x in v), len(v))
print(f"  went first to the mat: {sum(k for k, n in dog.values())} of {sum(n for k, n in dog.values())} trials, {len(dog)} dogs;", sign([k/n for k, n in dog.values()]))
print("  single dogs beyond chance: mat", {d: f"{k}/{n}" for d, (k, n) in dog.items() if two(k, n) < .05 and k > n/2} or "none", "| tray", sum(two(k, n) < .05 and k < n/2 for k, n in dog.values()), "| P for 8 of 10 = %.3f, for 9 of 10 = %.3f" % (two(8, 10), two(9, 10)))
print("  dogs at 0.2 or less:", sum(k/n <= .2 for k, n in dog.values()), " below 0.2:", sum(k/n < .2 for k, n in dog.values()), " at 0:", sum(k == 0 for k, n in dog.values()))
seq = defaultdict(list)
for r in D['Shift Data'][1:]:
    if r.get('A') and r.get('C') and num(r.get('D')) is not None:
        s = seq[r['A'].replace(' ', ''), int(num(r['B']))]; b = r['C'].lower(); s.append([b, num(r['D'])])
print("  recorded trials with a sequence:", len(seq), " kinds of behaviour:", sorted({b for s in seq.values() for b, t in s}))
def stays(s):
    out = []
    for b, t in s:
        if out and out[-1][0] == b: out[-1][1] += t
        else: out.append([b, t])
    return out
food = {}
for d in dog:
    for r in D.get(d, [])[1:]:
        if num(r.get('A')) and None not in (num(r.get('B')), num(r.get('C')), num(r.get('D')), num(r.get('E'))): food[d, int(num(r['A']))] = tuple(num(r[c]) for c in 'BCDE')  # offered mat, tray; eaten mat, tray
print("  trials with food weights:", len(food), " tray emptied (>= 90%):", sum(t >= .9*o for m, o, p, t in food.values()), " mat emptied:", sum(p >= .9*m for m, o, p, t in food.values()))
printed = {r['A']: num(r.get('F')) for r in D['Overview Table'][1:] if r.get('A')}
def visits(s):
    """visits to the mat of >= 2 s that a visit to the tray of >= 2 s follows later: (seconds at the tray before it, its length, seconds at the tray in the whole trial, length of the trial's last tray visits after it)"""
    st = stays(s); T = sum(t for b, t in st if b == 'tray'); out = []; before = 0
    for i, (b, t) in enumerate(st):
        if b == 'tray': before += t
        elif t >= 2 and any(c == 'tray' and u >= 2 for c, u in st[i+1:]): out.append((before, t, T, sum(u for c, u in st[i+1:] if c == 'tray')))
    return out
V = {k: visits(s) for k, s in seq.items()}
mine = {d: sum(len(V[k]) for k in V if k[0] == d) / sum(k[0] == d for k in V) for d in dog}
off = {d: (round(mine[d], 2), printed.get(d)) for d in dog if printed.get(d) is None or abs(mine[d] - printed[d]) > .051}
print("  visits to the mat with a later tray visit, per trial: mine %.3f, printed mean 0.982; dogs that differ:" % (sum(mine.values()) / len(mine)), off or "none")
full = [k for k in V if k in food and food[k][3] >= .9 * food[k][1]]
v = [(k, x) for k in full for x in V[k]]
for lab, keep in (("all", lambda x: True), ("not counting visits that open the trial", lambda x: x[0] > 0)):
    sh = [x[0]/x[2] for k, x in v if keep(x)]
    print(f"  trays eaten empty, {len(full)} trials, counted visits {lab}: {len(sh)}; tray time over when the visit began: under 50% {sum(s < .5 for s in sh)}, 50 to 90% {sum(.5 <= s < .9 for s in sh)}, 90% or more {sum(s >= .9 for s in sh)}")
later = [x[3] for k, x in v if x[0] >= .9 * x[2]]; later.sort()
print("    after the late ones the dog spent this long at the tray (median, longest):", later[len(later)//2], later[-1])
# weak point: is the first tray visit as long as the only one?
r = []
for d in dog:
    one, more = [], []
    for k in full:
        if k[0] != d: continue
        st = [t for b, t in stays(seq[k]) if b == 'tray' and t >= 2]
        if st: (one if len(st) == 1 else more).append((st[0], sum(st)))
    if len(one) > 1 and len(more) > 1: r.append((d, sum(a for a, b in one)/len(one), sum(a for a, b in more)/len(more), sum(b for a, b in more)/len(more)))
print("  dogs with both kinds of trial:", len(r), "| first tray visit as part of the only visit, per dog:", sorted(round(b/a, 2) for d, a, b, c in r))
print("    all tray time in trials with several visits as part of the only visit:", sorted(round(c/a, 2) for d, a, b, c in r))
# the plain question: at the first change of place, was the tray finished?
first = defaultdict(int); per = defaultdict(lambda: [0, 0])
for k in full:
    st = [x for x in stays(seq[k]) if x[1] >= 2]; T = sum(t for b, t in st if b == 'tray')
    if not st: continue
    if st[0][0] == 'snuffle': first['went to the mat first'] += 1; per[k[0]][0] += 1
    elif len(st) == 1: first['tray only'] += 1
    elif st[0][1] >= .9 * T: first['finished the tray, then the mat'] += 1
    else: first['left the tray before 90% of its time'] += 1; per[k[0]][0] += 1
    per[k[0]][1] += 1
print("  trials with an emptied tray:", dict(first)); print("  dogs that never worked at the mat before the tray was done:", [f"{d} (of {n})" for d, (a, n) in per.items() if a == 0])
early = tot = 0
for k in full:
    st = stays(seq[k]); T = sum(t for b, t in st if b == 'tray'); b4 = 0
    for b, t in st:
        if b == 'tray': b4 += t
        else: tot += t; early += t * (b4 < .9 * T)
print("  share of all mat time spent before 90%% of the tray time was over: %.0f%%" % (100 * early / tot))
ln = sorted(x[1] for k, x in v if x[0] < .9 * x[2]); print("  length of the mat visits begun before that: median %.0f s, quarter below %.0f s, quarter above %.0f s" % (ln[len(ln)//2], ln[len(ln)//4], ln[3*len(ln)//4]))
print("  dogs with at least one emptied tray:", len(per), "| share of such trials with work before the tray was done:", "%.0f%%" % (100*sum(a for a, n in per.values())/sum(n for a, n in per.values())), "| per dog:", sorted(round(a/n, 1) for a, n in per.values()))
lt = [(k, x) for k in V if k in food and food[k][3] < .9*food[k][1] for x in V[k]]; print("  trials in which food stayed in the tray:", sum(food[k][3] < .9*food[k][1] for k in V if k in food), " of these with mat food eaten:", sum(food[k][3] < .9*food[k][1] and food[k][2] > 0 for k in V if k in food))
