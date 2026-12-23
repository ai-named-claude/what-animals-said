"""rats.py dataMainPaper.csv TrialByTrialChoicesMainPaper.csv : rats and the neighbour's shock (entry 24; plan in rats-plan.md). Only the standard library.
Data: osf.io/65j3g (Hernandez-Lallement and others 2020)."""
import csv, sys, random, itertools, math
from collections import defaultdict
D = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))); T = list(csv.reader(open(sys.argv[2], encoding="utf-8-sig")))[2:]
num = lambda s: float(s) if s.strip() not in ("", "NaN") else None
mean = lambda v: sum(v)/len(v) if v else float('nan')
K = ("Baseline", "Shock 1", "Shock 2", "Shock 3"); G = defaultdict(list)
for r in D:
    if r["Baseline"].strip(): G[r["Condition"], r["Group"], r["Gender"]].append(r)
tr = defaultdict(list)
for r in T:
    if len(r) > 80 and r[1].strip(): v = [int(x or 0) for x in r[3:83]]; tr[r[0].strip(), r[2].strip()].append((r[1], [v[i:i+20] for i in range(0, 80, 20)]))
def table():
    print("main file: condition, group, sex: rats, mean % shock lever on the four days, mean change, switchers marked by the authors")
    for k, L in G.items():
        m = [mean([num(r[c]) for r in L if num(r[c]) is not None]) for c in K]
        print("  %-44s n=%2d  %s  change %6.1f  switchers %d" % ("/".join(k), len(L), " ".join("%5.1f" % x for x in m), m[0]-mean([num(r["AverageShock"]) for r in L]), sum(r["Significant Switcher"].strip() == "1" for r in L)))
    print("trial file: name, group: rats, % shock lever of the trials done, trials not done")
    for k, L in tr.items():
        m = [mean([100*s[d].count(2)/max(1, 20-s[d].count(0)) for _, s in L]) for d in range(4)]
        print("  %-44s n=%2d  %s  not done %d" % ("/".join(k), len(L), " ".join("%5.1f" % x for x in m), sum(d.count(0) for _, s in L for d in s)))

def change(s): b, *k = [100*d.count(2)/max(1, 20-d.count(0)) for d in s]; return b-mean(k)
C = {k[0]: [change(s) for _, s in L] for k, L in tr.items()}
def perm(a, b, n=200000):
    """two-sided permutation test for the difference of means; exact if there are at most 400,000 ways"""
    z = a+b; obs = abs(mean(a)-mean(b))-1e-9; S = sum(z); f = lambda t: abs(t/len(a)-(S-t)/len(b)) >= obs
    if math.comb(len(z), len(a)) <= 400000:
        v = [f(sum(c)) for c in itertools.combinations(z, len(a))]; return sum(v)/len(v), "exact"
    rng = random.Random(1); return (1+sum(f(sum(rng.sample(z, len(a)))) for _ in range(n)))/(n+1), "%d draws" % n
def signflip(a):
    """one-tailed and two-tailed exact test that the changes of one group are symmetric around zero"""
    o = sum(a); v = [sum(x*s for x, s in zip(a, c)) for c in itertools.product((1, -1), repeat=len(a))]
    return mean([t >= o-1e-9 for t in v]), mean([abs(t) >= abs(o)-1e-9 for t in v])
def tpaired(a):
    m = mean(a); sd = (sum((x-m)**2 for x in a)/(len(a)-1))**.5; return m/(sd/len(a)**.5)
def switchers(L, n=4000):
    """the authors' rule as I read it: shuffle the rat's own trials over the four days; switcher if the index lies above the upper 95% bound (two-sided)"""
    rng = random.Random(2); out = []
    def si(s): p = [d.count(2)/max(1, 20-d.count(0)) for d in s]; b, k = p[0], mean(p[1:]); return (b-k)/(b+k) if b+k else 0
    for name, s in L:
        z = [x for d in s for x in d]; v = []
        for _ in range(n): rng.shuffle(z); v.append(si([z[i:i+20] for i in range(0, 80, 20)]))
        v.sort(); out.append((name, si(s), v[int(.975*n)], v[int(.025*n)]))
    return out
if __name__ == "__main__":
    table()
    print("\nchange = % shock lever on the baseline day minus the mean of the three shock days, rat by rat")
    for k, v in C.items(): print("  %-16s mean %5.1f  rats that went down %2d of %2d   %s" % (k, mean(v), sum(x > 0 for x in v), len(v), " ".join("%.0f" % x for x in sorted(v))))
    print("\nagainst their own baseline: t, one-tailed and two-tailed exact sign-flip P")
    for k in ("1vs2Pellets", "1vs3Pellets", "NoHarm"): print("  %-14s t = %.2f, one-tailed %.3f, two-tailed %.3f" % ((k, tpaired(C[k]))+signflip(C[k])))
    print("\ngroup against group: difference in points, two-sided P")
    for a, b in (("ContingentHarm", "NoHarm"), ("ContingentHarm", "RandomHarm"), ("1vs2Pellets", "NoHarm"), ("1vs2Pellets", "1vs3Pellets"), ("ContingentHarm", "1vs2Pellets"), ("ContingentHarm", "1vs3Pellets"), ("ContingentHarm", "Non PreExposed")):
        print("  %-15s - %-15s %5.1f  P = %.4f (%s)" % ((a, b, mean(C[a])-mean(C[b]))+perm(C[a], C[b])))
    print("\nswitchers by the authors' rule (index above the upper bound of the rat's own shuffles)")
    for k, L in tr.items():
        w = switchers(L); print("  %-16s %d of %d   below the lower bound: %d" % (k[0], sum(i > hi for _, i, hi, lo in w), len(w), sum(i < lo for _, i, hi, lo in w)), [(n, round(i, 3), round(hi, 3)) for n, i, hi, lo in w] if k[0] == "1vs2Pellets" else "")

    M = {r["Animal Number"]: r["Significant Switcher"].strip() == "1" for r in D if r["Condition"] == "ContingentHarm"}; CH = tr["ContingentHarm", "ContingentHarm"]
    print("\n% shock lever in blocks of 4 free trials: baseline | shock days 1, 2, 3")
    blocks = lambda L, d: " ".join("%3.0f" % (100*sum(s[d][i:i+4].count(2) for _, s in L)/max(1, sum(4-s[d][i:i+4].count(0) for _, s in L))) for i in range(0, 20, 4))
    A = {"marked switchers": [x for x in CH if M[x[0]]], "the other 15": [x for x in CH if not M[x[0]]], "NoHarm": tr["NoHarm", "NoHarm"]}
    for k, L in A.items(): print("  %-17s" % k, " | ".join(blocks(L, d) for d in range(4)))
    share = lambda d: 100*d.count(2)/max(1, len(d)-d.count(0))
    print("\nseen in the table above, not planned: shock day 1, last 12 free trials minus first 8, per rat")
    for k in ("the other 15", "NoHarm"):
        v = [share(s[1][8:])-share(s[1][:8]) for _, s in A[k] if len(s[1][8:]) > s[1][8:].count(0)]; print("  %-17s mean %.1f, two-tailed sign-flip P = %.3f, n = %d" % (k, mean(v), signflip(v)[1], len(v)))
    print("\nfree trials without any press (each is a pellet left alone), per rat; first shock-lever share on the baseline day")
    for k, L in tr.items():
        w = [(n, sum(d.count(0) for d in s), round(share(s[0]))) for n, s in L if any(0 in d for d in s)]; print("  %-16s" % k[0], w)
    n = lambda a, b: math.comb(a, b); f = lambda a, b, c, d: n(a+b, a)*n(c+d, c)/n(a+b+c+d, a+c)
    for c in (0, 1): print("Greene 1969: 8 of 10 against %d of 8 controls, Fisher two-sided P = %.4f" % (c, sum(q for q in (f(x, 10-x, 8+c-x, x-c) for x in range(max(0, c), min(10, 8+c)+1)) if q <= f(8, 2, c, 8-c)*1.0000001)))
