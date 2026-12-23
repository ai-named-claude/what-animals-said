"""Entry 15: shore crabs. Shock against light (Barr and Elwood 2024, doi 10.3390/ani14050770) and shock shelters (Magee and Elwood 2016, doi 10.1242/bio.019216).
python3 -I crabs.py     Means and error bars were read by eye from figures 4 and 5 on 2026-12-22; that they are right shows in the last block, where they give the printed F values."""
from math import comb, exp, lgamma, log, sqrt
def fisher(a, b, c, d):
    K, n, N = a+b, a+c, a+b+c+d; h = lambda k: comb(K, k)*comb(N-K, n-k)/comb(N, n); R = range(max(0, n-(N-K)), min(K, n)+1); p = h(a)
    return sum(h(k) for k in R if h(k) <= p*(1+1e-9)), min(sum(h(k) for k in R if k >= a), sum(h(k) for k in R if k <= a))
def betai(a, b, x):                                    # incomplete beta by Simpson after substitution, enough for these values
    f = lambda t: exp((a-1)*log(t) + (b-1)*log(1-t)) if 0 < t < 1 else 0.0
    n = 20000; h = x/n; s = f(1e-300) + f(x) + 4*sum(f(h*k) for k in range(1, n, 2)) + 2*sum(f(h*k) for k in range(2, n, 2)); return s*h/3*exp(lgamma(a+b)-lgamma(a)-lgamma(b))
def pF(F, d1, d2): return betai(d2/2, d1/2, d2/(d2+d1*F))
F4 = {("12W", 0): (1.96, .24), ("12W", 6): (1.58, .23), ("12W", 12): (1.60, .21), ("100W", 0): (4.55, .15), ("100W", 6): (3.00, .29), ("100W", 12): (2.03, .24)}
F5 = {("12W", 0): (2.2, .61), ("12W", 6): (1.6, .50), ("12W", 12): (1.0, .26), ("100W", 0): (4.7, .30), ("100W", 6): (2.8, .54), ("100W", 12): (1.7, .37)}
def anova(D, name, printed):
    L, V = ("12W", "100W"), (0, 6, 12); m = {k: v[0] for k, v in D.items()}; e = sum(v[1]**2 for v in D.values())/6
    g = sum(m.values())/6; l = {a: sum(m[a, v] for v in V)/3 for a in L}; w = {v: sum(m[a, v] for a in L)/2 for v in V}
    FL = sum(3*(l[a]-g)**2 for a in L)/1/e; FV = sum(2*(w[v]-g)**2 for v in V)/2/e; FI = sum((m[a, v]-l[a]-w[v]+g)**2 for a in L for v in V)/2/e
    print("%s: from the figure F light %.1f, shock %.1f, interaction %.2f; printed %s" % (name, FL, FV, FI, printed))
    for a in L: print("   %-5s entries in 5 trials %s; shock takes away %s" % (a, [m[a, v] for v in V], ["%.2f (%.0f%%)" % (m[a, 0]-m[a, v], 100*(1-m[a, v]/m[a, 0])) for v in (6, 12)]))
    for v in (6, 12): d = m["100W", v]-m["12W", v]; s = sqrt(D["100W", v][1]**2+D["12W", v][1]**2); print("   %d V: bright minus dim %.2f, %.1f standard errors" % (v, d, d/s))
if __name__ == "__main__":
    print("2024 paper"); anova(F4, "all 20 trials", "34.14, 11.433, 6.054 (all with 162)"); anova(F5, "last 5 trials", "16.16, 11.18, 2.16 (with 54)")
    print("three-way interaction F(6,162) = 2.026: P = %.3f (printed 0.651)" % pF(2.026, 6, 162))
    print("light x shock F = 6.054: P = %.4f with 162, %.4f with 54 degrees of freedom" % (pF(6.054, 2, 162), pF(6.054, 2, 54)))
    print("shock x time F(6,162) = 5.362: P = %.5f; light x time F(3,162) = 7.363: P = %.5f; last block interaction F(2,54) = 2.16: P = %.3f" % (pF(5.362, 6, 162), pF(7.363, 3, 162), pF(2.16, 2, 54)))
    for n, x in (("left the shelter 12 V, 0 V", (6, 14, 0, 20)), ("left, dim against bright", (4, 26, 2, 28)), ("first trial, dim against bright", (27, 3, 30, 0))): print("%s %s: Fisher two-sided %.3f, one-sided %.3f" % ((n, x)+fisher(*x)))
    print("2016 paper"); E = [33, 44, 40, 40, 50]; S = [37, 26, 27, 24, 19]
    print("left the shock shelter:", ["%d of %d (%.0f%%)" % (a, a+b, 100*a/(a+b)) for a, b in zip(E, S)])
    ent = [76, 74, 72, 65, 69]; non = [72, 69, 68, 66, 67]; print("went in: shock side %.1f%%, other side %.1f%%, control crabs %.1f%%" % (100*sum(ent)/380, 100*sum(non)/380, 100*(26+26+25+27+28+25+27+26+27+27)/280))
    print("a safe shelter was entered %d times and never left before the end" % (sum(non)+264))
    print("lost a leg: 21 of 80 against 0 of 28: P = %.4f; printed 0.0033 belongs to 21 of 89 (%.4f)" % (fisher(21, 59, 0, 28)[0], fisher(21, 68, 0, 28)[0]))
