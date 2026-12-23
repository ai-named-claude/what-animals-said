"""Chicks, Monckton and others 2020: what the printed means and errors imply.  Nothing but arithmetic on the text of section 3.1."""
from math import sqrt
m = {"feed": (30, .3), "FP": (23, 1.7), "TSP": (23, 1.5), "SP": (22, 1.7), "FA": (22, 1.7)}; t = {"FP": 3.65, "TSP": 4.32, "SP": 4.61, "FA": 4.58}
for k, v in t.items(): se = sqrt(m[k][1]**2 + .3**2); print(f"feed - {k}: printed difference {30-m[k][0]}, t*SE = {v*se:.2f}")
print("fresh pine - soiled pine: 95%% about %.1f to %.1f points" % tuple((4.61-3.65)*sqrt(1.7**2+.3**2) + s*1.96*sqrt(2)*1.7 for s in (-1, 1)))
for n in (36, 39, 40):                    # share of chicks whose heaviest door was 30%, from mean and spread on the four values 0,10,20,30
    for mean, se in ((22, 1.7), (23, 1.7), (23, 1.5)):
        ok = []; N = n; sd = se*sqrt(n)
        for a in range(N+1):
            for b in range(N+1-a):
                for c in range(N+1-a-b):
                    d = N-a-b-c; mu = (10*b+20*c+30*d)/N; s = sqrt((a*mu**2+b*(10-mu)**2+c*(20-mu)**2+d*(30-mu)**2)/(N-1))
                    if abs(mu-mean) <= .5 and abs(s/sqrt(N)-se) <= .05: ok.append(d/N)
        print(n, mean, se, "share at 30%%: %.0f%% to %.0f%%" % (100*min(ok), 100*max(ok)) if ok else "none")
