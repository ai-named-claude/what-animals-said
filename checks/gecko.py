"""Entry 14: a leopard gecko and a running wheel (DiGirolamo 2024, doi 10.15347/wjs/2024.005). Table 1 of the paper, typed in.  python3 -I gecko.py"""
from math import sqrt
import random
d = [560,503,47,43,0,111,325,29,112,0,0,0,0,0,41,74,147,258,383,311,0]        # metres in the night after day 1 ... 21
print("mean of days 1-14: %.1f (printed 124); of days 15-21: %.0f; all 21: %.0f; nights with some walking: %d" % (sum(d[:14])/14, sum(d[14:])/7, sum(d)/21, sum(x > 0 for x in d)))
print("first two nights: %d of %d m" % (d[0] + d[1], sum(d)))
print("time in the wheel: 1862 min = %.1f%% of the 8 active days, %.1f%% of all 14" % (1862/8/14.4, 1862/14/14.4))
r = .53; print("r(12) = .53 gives t = %.2f, so P = .051 and not .51 as printed" % (r*sqrt(12)/sqrt(1-r*r)))
def rank(a): s = sorted(a); return [s.index(x) + (s.count(x)-1)/2 for x in a]
def corr(a, b):
    a, b = rank(a), rank(b); n = len(a); m, k = sum(a)/n, sum(b)/n; return sum((x-m)*(y-k) for x, y in zip(a, b)) / sqrt(sum((x-m)**2 for x in a)*sum((y-k)**2 for y in b))
fed = [-2, 5, 14, 21]                                                       # at 15:00, before the night; day 12 (two pellets, shedding) left out
since = lambda k: k - max(f for f in fed if f <= k)
print("nights right after a full meal:", [d[k-1] for k in fed if k > 0])
random.seed(3)
for name, days in (("days 15-20", range(15, 21)), ("days 6-9 and 15-20", [*range(6, 10), *range(15, 21)]), ("the same with days 1-4", [*range(1, 5), *range(6, 10), *range(15, 21)])):
    S, D = [since(k) for k in days], [d[k-1] for k in days]; c = corr(S, D); h = 0
    for _ in range(20000): E = D[:]; random.shuffle(E); h += corr(S, E) >= c - 1e-9
    print("%-24s days since the meal against metres: rank correlation %.2f, by chance as high in %.3f" % (name, c, h/20000), list(zip(S, D)))
