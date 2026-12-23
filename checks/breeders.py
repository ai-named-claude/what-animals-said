"""Hungry hens and the water runway: Dixon and others 2014, file S1.   python3 -I breeders.py s1.xlsx"""
import sys, os, itertools
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx import rows
W = rows(sys.argv[1])["watertests"]; H = W[0]; D = [dict(zip(H, r)) for r in W[1:] if r and r[0] is not None]
T = ("1R", "2R", "3R"); yes = [c for c in H if c and any(d.get(c) in ("Y", "N") for d in D)][0]; print("rows", len(D), "reached column:", yes, "last columns", H[-12:])
bird = defaultdict(dict); info = {}
for d in D: bird[d["birdid!"]][int(d["testno"])] = d; info[d["birdid!"]] = (d["feedtrt!"], d["pen!"], d["block!"])
print("birds", len(bird), "tests per bird", sorted({len(b) for b in bird.values()}))
ok = lambda d: d.get(yes) == "Y"
print("depth and length by test:", [(sorted({d["depthwater"] for d in D if d["testno"] == t})[:3], sorted({d["distspramptofpramp"] for d in D if d["testno"] == t})) for t in range(1, 9)])
print("reached the shavings, of 20:"); 
for t in T: print("  ", t, [sum(ok(b[k]) for i, b in bird.items() if info[i][0] == t and k in b) for k in range(1, 9)])
print("walked into the water at all, of 20:")
for t in T: print("  ", t, [sum((b[k]["durtimetotalrunway"] or 0) > 0 or ok(b[k]) for i, b in bird.items() if info[i][0] == t) for k in range(1, 9)])
print("never left the start platform, of 20:")
for t in T: print("  ", t, [sum(not (b[k]["frqsr"] or 0) for i, b in bird.items() if info[i][0] == t) for k in range(1, 9)])
last = {i: max([k for k in b if ok(b[k])], default=0) for i, b in bird.items()}; n = {i: sum(ok(x) for x in b.values()) for i, b in bird.items()}
for name, v in (("last test reached", last), ("number of tests reached", n)):
    print(name, {t: round(sum(v[i] for i in bird if info[i][0] == t)/20, 2) for t in T}, "never:", {t: sum(v[i] == 0 for i in bird if info[i][0] == t) for t in T}, "in the last test:", {t: sum(last[i] == 8 for i in bird if info[i][0] == t) for t in T})
    print("   sorted", {t: sorted(v[i] for i in bird if info[i][0] == t) for t in T})
def perm(v, a, b):
    """exact test within the 7 blocks: swap the treatments a and b in every block (2^7 ways); statistic: difference of the pen means"""
    P = defaultdict(list)
    for i in bird: P[info[i][2], info[i][0]].append(v[i])
    m = {k: sum(x)/len(x) for k, x in P.items()}; bl = sorted({k[0] for k in m}); d = [m[q, a]-m[q, b] for q in bl]; s = sum(d); z = [sum(x*y for x, y in zip(d, e)) for e in itertools.product((1, -1), repeat=len(d))]
    return round(s/len(d), 2), sum(abs(x) >= abs(s)-1e-9 for x in z), len(z)
for a, b in (("1R", "2R"), ("1R", "3R"), ("2R", "3R")): print(a, b, "last test: difference, as extreme, of:", perm(last, a, b), " number reached:", perm(n, a, b))
print("birds that reached it in test 1: how many of them in test k")
for t in T: g = [i for i in bird if info[i][0] == t and ok(bird[i][1])]; print("  ", t, len(g), [sum(ok(bird[i][k]) for i in g) for k in range(1, 9)])
P = defaultdict(list)
for i in bird: P[info[i][2], info[i][0]].append(n[i])
bl = sorted({k[0] for k in P}); pen = [[sum(P[q, t])/len(P[q, t]) for t in T] for q in bl]; obs = sum(p[0]-(p[1]+p[2])/2 for p in pen); tot = {0.0: 1}
for p in pen:                                   # the restricted ration can fall on each of the three pens of a block: 3^7 ways
    new = defaultdict(int)
    for s, c in tot.items():
        for k in range(3): new[round(s + p[k] - (sum(p)-p[k])/2, 9)] += c
    tot = new
print("tests reached, pen means by block (1R, 2R, 3R):", [[round(x, 1) for x in p] for p in pen])
print("restricted against the other two, exact: ", sum(c for s, c in tot.items() if s >= obs-1e-7), "of", sum(tot.values()), "at least as large")
print("on the shavings, share of the time spent foraging, mean over birds of each bird's mean; seconds there; birds")
for t in T:
    f = []; sec = []
    for i, b in bird.items():
        g = [((d["durtimestandforage"] or 0)+(d["durtimesitforage"] or 0), d["durtimefp"]) for d in b.values() if info[i][0] == t and ok(d) and d["durtimefp"]]
        if g: f.append(sum(x/y for x, y in g)/len(g)); sec.append(sum(y for x, y in g)/len(g))
    print("  ", t, round(sum(f)/len(f), 2), round(sum(sec)/len(sec)), len(f))
last_w = {}
W2 = rows(sys.argv[1])["weights"]; h = W2[0]
for t in T:
    v = [r[h.index("weightg")] for r in W2[1:] if r[h.index("feedtrt!")] == t and r[h.index("date:D")] == max(x[h.index("date:D")] for x in W2[1:]) and r[h.index("weightg")]]; print("weight at the end", t, round(sum(v)/len(v)), len(v))
