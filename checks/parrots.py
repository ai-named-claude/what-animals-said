#!/usr/bin/env python3
"""Entry 10, parrots on video calls: Tables 2 and 3 of Hirskyj-Douglas, Cunha and Kleinberger 2024 worked out again. No arguments."""
from itertools import product
from fractions import Fraction as F
# calls a bird made, birds P1..P9 across, sessions down (Table 2)
C = [[2,2,1,1,2,1,1,1,1],[2,2,1,0,2,2,0,0,2],[2,2,1,0,1,2,0,1,0],[2,2,2,2,0,2,0,0,1],[0,0,2,0,0,2,2,1,0],[1,2,2,2,2,2,1,1,2],
     [0,2,0,0,0,2,1,0,0],[1,1,0,1,2,2,1,0,0],[2,2,0,0,2,2,0,0,2],[0,1,0,0,2,2,1,0,0],[0,0,0,1,0,2,1,0,0],[0,2,0,1,0,2,1,0,1]]
# seconds of call time per session, one bird per line (Table 3): six live sessions, six with recordings
S = [[480,142,381,487,0,175, 0,300,600,0,0,0],[540,300,360,600,0,382, 468,18,48,92,0,108],[274,165,160,360,600,600, 0,0,0,0,0,0],
     [300,0,0,310,0,600, 0,300,0,0,300,300],[600,600,300,0,0,600, 0,600,600,600,0,0],[300,390,600,600,360,600, 600,210,563,600,515,600],
     [0,0,0,0,70,40, 150,185,0,136,81,186],[58,0,120,0,96,0, 0,0,0,0,0,0],[300,600,0,300,0,600, 0,0,600,0,0,190]]
PRINTED = dict(live=[278,364,360,202,350,475,18,46,300], rec=[150,122,0,150,300,515,123,0,132], pct=[-50,-17,-8,-17,-75,8,8,-33,-25])
N = 9; live = [sum(C[s][b] for s in range(6)) for b in range(N)]; rec = [sum(C[s][b] for s in range(6, 12)) for b in range(N)]
print("calls live", live, sum(live), " recorded", rec, sum(rec), " of", 6 * 2 * N)
print("sessions with 0, 1, 2 calls:", *[[sum(c == k for r in C[a:a+6] for c in r) for k in (0, 1, 2)] for a in (0, 6)])
print("calls per session, all birds:", [sum(r) for r in C])
SL = [sum(r[:6]) for r in S]; SR = [sum(r[6:]) for r in S]
print("seconds live", SL, sum(SL), "= %.0f min" % (sum(SL) / 60), " recorded", SR, sum(SR), "= %.0f min" % (sum(SR) / 60))
print("\nDo the tables fit each other?")
for b in range(N):
    m = [round(x / 6) for x in (SL[b], SR[b])]
    if abs(m[0] - PRINTED["live"][b]) > 1 or abs(m[1] - PRINTED["rec"][b]) > 1: print("  P%d means" % (b + 1), m, "printed", PRINTED["live"][b], PRINTED["rec"][b])
    d = round(100 * (rec[b] - live[b]) / 12)
    if abs(d - PRINTED["pct"][b]) > 1: print("  P%d change %d%%, printed %d%%" % (b + 1, d, PRINTED["pct"][b]))
    for s in range(12):
        c, t = C[s][b], S[b][s]
        if (c == 0) != (t == 0) or t > 300 * c: print("  P%d session %d: %d calls, %d seconds" % (b + 1, s + 1, c, t))

def flip(d):
    """exact two-sided sign-flip test: how often is the sum at least as far from 0 if every bird's difference could have either sign"""
    d = [F(x) for x in d]; t = abs(sum(d)); k = sum(abs(sum(a * x for a, x in zip(g, d))) >= t for g in product((1, -1), repeat=len(d))); return k / 2**len(d)
print("\nOne number per bird, two-sided:")
dc = [a - b for a, b in zip(live, rec)]; ds = [a - b for a, b in zip(SL, SR)]
print("  calls, live minus recorded", dc, "P = %.3f" % flip(dc)); print("  seconds", ds, "P = %.3f" % flip(ds))
for b in range(N):
    e = [x for i, x in enumerate(dc) if i != b]; f = [x for i, x in enumerate(ds) if i != b]; print("    without P%d: calls P = %.3f, seconds P = %.3f" % (b + 1, flip(e), flip(f)))
print("\nSeconds per call:  live %.0f  recorded %.0f" % (sum(SL) / sum(live), sum(SR) / sum(rec)))
both = [b for b in range(N) if live[b] and rec[b]]; pc = [(F(SL[b], live[b]), F(SR[b], rec[b])) for b in both]
for b, (x, y) in zip(both, pc): print("  P%d  %3d  %3d" % (b + 1, x, y))
print("  difference per bird, P = %.2f;  mean of birds: live %.0f, recorded %.0f" % (flip([x - y for x, y in pc]), sum(x for x, _ in pc) / len(pc), sum(y for _, y in pc) / len(pc)))
two = [(b, s) for b in range(N) for s in range(12)]
print("  share of the allowed 5 minutes used: live %.0f%%, recorded %.0f%%" % (100 * sum(SL) / (300 * sum(live)), 100 * sum(SR) / (300 * sum(rec))))
def full(a): z = [(S[b][s], C[s][b]) for b, s in two if s in a and C[s][b]]; return sum(t == 300 * c for t, c in z), len(z)
print("  sessions with calls in which every call ran the full 5 minutes: live %d of %d, recorded %d of %d" % (*full(range(6)), *full(range(6, 12))))

def mw(x, y):
    """Mann-Whitney, normal approximation with ties, one-sided for x > y: Z, P"""
    from math import sqrt, erf
    z = sorted(x + y); n, m = len(x), len(y); rank = {v: z.index(v) + (z.count(v) + 1) / 2 for v in set(z)}
    u = sum(rank[v] for v in x) - n * (n + 1) / 2; N_ = n + m
    var = n * m / 12 * (N_ + 1 - sum(z.count(v)**3 - z.count(v) for v in set(z)) / (N_ * (N_ - 1)))
    t = (u - n * m / 2) / sqrt(var); return t, (1 - erf(t / sqrt(2))) / 2
half = lambda T, a, by_bird: [T[b][s] if by_bird else T[s][b] for b in range(N) for s in range(a, a + 6)]
print("\nThe paper's own test, every session as if independent (printed: calls Z = 2.86, P = 0.004; seconds P = 0.028):")
print("  calls Z = %.2f, P = %.4f" % mw(half(C, 0, 0), half(C, 6, 0))); print("  seconds, sessions without a call as 0: Z = %.2f, P = %.4f" % mw(half(S, 0, 1), half(S, 6, 1)))
nz = lambda v: [t for t in v if t]
print("  seconds, only sessions with a call: Z = %.2f, P = %.4f" % mw(nz(half(S, 0, 1)), nz(half(S, 6, 1))))
