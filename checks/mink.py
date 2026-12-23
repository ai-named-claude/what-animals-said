#!/usr/bin/env python3
"""Mink and swimming water (entry 20): what the printed numbers say about each other. No raw data are public.   python3 -I mink.py
Mason, Cooper, Clarebrough, Nature 410, 2001, 35. Cooper and Mason, Behav Res Meth Instr Comp 33, 2001, 427."""
from math import gamma, sqrt, pi, hypot
def p(t, d, n=200000):                                   # Student t, both sides, by summing up the curve
    c = gamma((d + 1) / 2) / (sqrt(d * pi) * gamma(d / 2)); f = lambda x: c * (1 + x * x / d) ** (-(d + 1) / 2); h = t / n
    return 1 - 2 * h * (sum(f(i * h) for i in range(1, n)) + (f(0) + f(t)) / 2)
assert abs(p(2.160, 13) - .05) < 2e-4 and abs(p(3.012, 13) - .01) < 1e-4      # two values from the usual table
print("Hormone test, 14 mink, 13 degrees of freedom:")
for w, t, said in (("food locked", 2.77, "< 0.05"), ("pool locked", 2.75, "< 0.05"), ("food against pool", 2.47, "> 0.05"), ("activity, food locked", 2.45, "< 0.05")):
    print("   %-22s t = %.2f   P = %.3f   printed P %s" % (w, t, p(t, 13), said))
a, b, d = 16.1, 11.2, 50.0 - 33.8
print("   (50.0/16.1 = %.2f and 33.8/11.2 = %.2f, not 2.77 and 2.75: the tests were made on another scale than the printed percentages)" % (50/16.1, 33.8/11.2))
print("   on the percentages: difference %.1f points. Its standard error lies between %.1f and %.1f, whatever the pairs look like, so t between %.2f and %.2f" % (d, a - b, a + b, d / (a + b), d / (a - b)))
print("   t = 2.47 needs a correlation of %.2f between the two rises of one mink; with none it would be t = %.2f" % ((a * a + b * b - (d / 2.47) ** 2) / (2 * a * b), d / hypot(a, b)))
print("Heaviest door paid, first 16 mink, six doors 0 to 1.25 kg. 'Aggregate' = 0.25 kg x all (mink, door) pairs paid:")
for w, m, g in (("pool", 1.25, 24), ("hay box", 1.17, 22.75), ("new things", 1.16, 22.5), ("platform", 1.14, 22.25), ("toys", 1.06, 21), ("tunnel", 1.06, 20.75), ("empty cage", .84, 17)):
    miss = round((24 - g) / .25); print("   %-11s mean %.2f   doors not paid, of 96: %2d   so at least %2d of 16 paid for the heaviest" % (w, m, miss, 16 - miss) + ("" if miss < 16 else "  (says nothing)"))
print("Second 16 mink, doors up to 3 kg (mean, spread), standard error if the spread is that of the animals:")
for w, m, s in (("food", 2062, 602), ("pool", 2000, 605), ("neighbour", 1687, 544), ("new things", 1625, 500), ("bowl of water", 1594, 611), ("tunnel", 1312, 403), ("toys", 1281, 515)): print("   %-14s %4d  %3d   %3.0f" % (w, m, s, s / 4))
