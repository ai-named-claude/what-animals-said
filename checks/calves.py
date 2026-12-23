"""Calves, a noise and a bottle: Adcock and Tucker 2021, values read by eye from the dots of Figure 2 (about +-0.002).
Exact permutation tests on the difference of means. The raw table is on Dryad (10.25338/B8XW63), which refuses programs."""
from collections import defaultdict
from math import comb
sham = [.278, .157, .153, .153, .119, .115, .110, .110, .036, 0, 0, 0]; d0 = [.336, .300, .282, .227, .222, .205, .192, .132, 0, 0, 0, 0]
d21 = [.326, .262, .257, .252, .246, .224, .185, .179, .175, .168, .168, .123]
def test(a, b):
    A, B = [round(1000*x) for x in a], [round(1000*x) for x in b]; al = A+B; n, N = len(A), len(al); ways = defaultdict(int); ways[0, 0] = 1
    for x in al:
        for (k, s), c in list(ways.items()): ways[k+1, s+x] += c if k < n else 0
    T = sum(al); obs = abs(sum(A)/n - sum(B)/(N-n)); hit = sum(c for (k, s), c in ways.items() if k == n and abs(s/n - (T-s)/(N-n)) >= obs-1e-9); return hit/comb(N, n)
m = lambda v: sum(v)/len(v); back = lambda v: [x for x in v if x > 0]
for nm, v in (("sham", sham), ("day 0", d0), ("day 21", d21)): print(f"{nm:7} all calves: mean {m(v):.3f} ({600*m(v):.0f} s of 600)   those that came back: {len(back(v))}, mean {m(back(v)):.3f} ({600*m(back(v)):.0f} s)")
for nm, v in (("day 0", d0), ("day 21", d21), ("both", d0+d21)): print(f"sham against {nm:7}: all calves P = {test(sham, v):.4f}; only those that came back P = {test(back(sham), back(v)):.4f}")
print("without the one calf of day 0 that never heard the noise: P = %.4f" % test(sham, d0[:-1]))
# sum over the ways is checked: number of ways of size n must be the binomial coefficient
A = [round(1000*x) for x in sham+d0]; w = defaultdict(int); w[0, 0] = 1
for x in A:
    for (k, s), c in list(w.items()): w[k+1, s+x] += c
assert sum(c for (k, s), c in w.items() if k == 12) == comb(24, 12)
q = {"sham": (.18, .13), "day 0": (.17, .24), "day 21": (.24, .22)}
for k, (h, t) in q.items(): print(f"{k:7} printed shares: quiet day {h} of 15 min = {900*h:.0f} s, noise day {t} of 10 min = {600*t:.0f} s")
