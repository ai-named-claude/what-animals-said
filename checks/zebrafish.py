#!/usr/bin/env python3
"""zebrafish.py: Rey et al. 2015, from the printed table 1 (Poisson model) and the printed design. Nothing to download."""
import math, itertools
T = [17.92, 24.83, 26.92, 28.75, 32.0, 35.0]
def eta(x, t, conf):
    y = 0.55854 * x - 0.01088 * x * x + t * (-0.07855 + 0.00563 * x - 0.0001 * x * x)
    if conf: y += -21.4824 + 1.40936 * x - 0.02275 * x * x + t * (0.14533 - 0.01039 * x + 0.00018 * x * x)
    return y
def share(t, conf):
    w = [math.exp(eta(x, t, conf)) for x in T]; s = sum(w); return [a / s for a in w], s
if __name__ == '__main__':
    print('model of table 1: share of the fish in each chamber (%), mean temperature chosen. t = number of the half-hour recording')
    for t in (1, 4, 8, 12, 16):
        for conf in (0, 1):
            p, s = share(t, conf)
            print('t=%2d %s ' % (t, 'confined' if conf else 'control '), ' '.join('%5.1f' % (100 * a) for a in p), '  mean %.2f C' % sum(a * x for a, x in zip(p, T)), '  above 28: %.0f%%' % (100 * sum(p[3:])), '  sum of rates %.3g' % s)
    print('\nthe temperature squared terms are printed with 5 decimals; how much does the last digit of the time terms matter?')
    lo = hi = None
    for a, b, c, d in itertools.product((-1, 1), repeat=4):
        def e(x, t, conf):
            y = eta(x, t, conf) + t * a * 5e-6 * x * x + b * 5e-6 * x * x
            if conf: y += t * c * 5e-6 * x * x + d * 5e-6 * x * x
            return y
        m = []
        for conf in (0, 1):
            w = [math.exp(e(x, 8, conf)) for x in T]; m.append(sum(q * x for q, x in zip(w, T)) / sum(w))
        z = m[1] - m[0]; lo = z if lo is None else min(lo, z); hi = z if hi is None else max(hi, z)
    print('difference in mean temperature at t=8 lies between %.2f and %.2f C' % (lo, hi))
    n = 3; k = math.comb(2 * n, n)
    print('\nthree groups against three: smallest possible Mann-Whitney P, one-sided %.3f, two-sided %.3f; six against six %.4f' % (1 / k, 2 / k, 2 / math.comb(12, 6)))
    print('tank 210 x 30 x 30 cm = %.3f cubic metres (the paper: 180)' % (2.1 * .3 * .3))
    print('usual approximation for complete separation of 3 and 3: two-sided P = %.4f; one swap less: %.3f' % (math.erfc(4.5 / math.sqrt(5.25) / math.sqrt(2)), math.erfc(3.5 / math.sqrt(5.25) / math.sqrt(2))))
    for t in (1, 8, 16):
        r = []
        for conf in (0, 1):
            p, _ = share(t, conf); q = p[1:]
            r.append((sum(a * x for a, x in zip(p, T)), sum(a * x for a, x in zip(q, T[1:])) / sum(q), 100 * sum(p[4:]), 100 * p[0]))
        print('t=%2d mean %.2f and %.2f, difference %.2f; without the coldest chamber %.2f; hottest two %.0f%% and %.0f%%; coldest %.1f%% and %.1f%%' % (
            t, r[0][0], r[1][0], r[1][0] - r[0][0], r[1][1] - r[0][1], r[0][2], r[1][2], r[0][3], r[1][3]))
    w, k = 53800, 310
    print('repetition: W = %d fits %d counts against %d (share %.2f, P without ties %.3f); ten against ten could give at most W = 100' % (w, k, k, w / k**2, math.erfc((w - k * k / 2) / math.sqrt(k * k * (2 * k + 1) / 12) / math.sqrt(2))))
