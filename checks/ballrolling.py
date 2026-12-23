"""Entry 13: bumblebees and wooden balls (Galpayage Dona and others 2022, doi 10.1016/j.anbehav.2022.08.013). Works from printed numbers only.
python3 -I ballrolling.py"""
from math import comb, log, sqrt, exp
import random
def hyper(k, K, n, N): return comb(K, k) * comb(N - K, n - k) / comb(N, n)
def fisher(a, b, c, d):
    K, n, N = a + b, a + c, a + b + c + d; p0 = hyper(a, K, n, N); L = [hyper(k, K, n, N) for k in range(max(0, n - (N - K)), min(K, n) + 1)]
    return sum(p for p in L if p <= p0 * (1 + 1e-9)), sum(hyper(k, K, n, N) for k in range(a, min(K, n) + 1))
print("Experiment 3. Printed: estimate 1.696, standard error 0.761, 21 bees in each group. Which counts give this?")
for a in range(1, 21):
    for b in range(1, 21):
        e = log(a / (21 - a)) - log(b / (21 - b)); s = sqrt(1 / a + 1 / (21 - a) + 1 / b + 1 / (21 - b))
        if round(e, 3) == 1.696 and round(s, 3) == .761: print("  %d of 21 against %d of 21" % (a, b))
print("  balls in blue: 10 blue, 11 yellow; balls in yellow: 18 yellow, 3 blue (figure 10)")
two, one = fisher(10, 11, 3, 18); print("  Fisher's exact test: two-sided %.3f, one-sided %.3f" % (two, one))
print("  chose the ball color: 28 of 42 = %.0f%%; chance of 28 or more by coin: %.3f, two-sided %.3f" % (2800 / 42, sum(comb(42, k) for k in range(28, 43)) / 2**42, 2 * sum(comb(42, k) for k in range(28, 43)) / 2**42))
print("  one bee fewer (27 of 42; 9:12 and 3:18): Fisher two-sided %.3f" % fisher(9, 12, 3, 18)[0])
print("Experiment 2. rolled at all: young 11 of 13, old 14 of 33: Fisher two-sided %.3f" % fisher(11, 2, 14, 19)[0])
print("Experiment 1. after the first roll: mobile %d, fixed %d entries: %.1f%% mobile; before: %d and %d: %.1f%%" % (1467, 952, 146700 / 2419, 118, 99, 11800 / 217))
print("  sum of the four numbers: %d (printed: 2636); balls rolled per entry to the mobile area after the first roll: at most %.2f" % (1467 + 952 + 118 + 99, 910 / 1467))
print("  biggest Z a signed-rank test with 45 bees can give: %.2f (printed 5.12)" % ((45 * 46 / 2 - 45 * 46 / 4) / sqrt(45 * 46 * 91 / 24)))
print("  if each young bee rolls with the 11/13 of experiment 2, chance that all 45 do: %.4f" % (11 / 13)**45)
print("  males: 330 rolls by 17 = %.1f each; females: %d by 28 = %.1f each; seconds rolled per bee, average times average: %.0f and %.0f" % (330 / 17, 580, 580 / 28, 330 / 17 * 4.8, 580 / 28 * 1.7))
random.seed(1)                 # what does 'before and after the first roll' do to a bee that likes the mobile side from the start?
def bee(p, q):                 # p: share of entries to the mobile side; q: chance to roll a ball during such an entry
    b = [0, 0]; 
    while True:
        m = random.random() < p; b[m] += 1
        if m and random.random() < q: return b
for p in (.5, .6): 
    B = [bee(p, .45) for _ in range(40000)]; f, m = sum(x[0] for x in B) / 40000, sum(x[1] for x in B) / 40000
    print("  a bee that goes to the mobile side in %.0f%% of its entries from the start shows before its first roll %.2f fixed and %.2f mobile (%.0f%%; without the entry with the roll %.2f)" % (100 * p, f, m, 100 * m / (f + m), m - 1))
