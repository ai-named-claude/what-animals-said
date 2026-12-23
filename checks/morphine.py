#!/usr/bin/env python3
"""Entry 12, injured honeybees and morphine (Groening, Venini and Srinivasan 2017): what the printed W values say. No arguments."""
from math import sqrt, erf
def p2(z): return 1 - erf(abs(z) / sqrt(2))
# label, cages control, cages injured, W (counts pairs in which the CONTROL cage is higher), printed P, mean control, mean injured  (Tables S1 and S2)
T = [("clip, morphine g", 51, 49, 1265, .918, .225, .227), ("clip, plain g", 51, 49, 1412, .264, .468, .434), ("clip, total g", 51, 49, 1345, .512, .693, .661), ("clip, morphine share", 51, 49, 1177, .620, .321, .340),
     ("cut, morphine g", 54, 52, 1000, .011, .196, .246), ("cut, plain g", 54, 52, 1145, .102, .454, .501), ("cut, total g", 54, 52, 1051, .026, .649, .748), ("cut, morphine share", 54, 52, 1192, .181, .299, .319)]
print("In how many of 100 pairs (one injured, one sound cage) is the injured cage higher? 50 = no difference. The range is a 95% interval (normal approximation).")
for n, a, b, w, p, x, y in T:
    sd = sqrt(a * b * (a + b + 1) / 12); z = (w - a * b / 2) / sd; s = 1 - w / (a * b)
    # interval with the standard error of Hanley and McNeil
    q1, q2 = s / (2 - s), 2 * s * s / (1 + s); se = sqrt((s * (1 - s) + (b - 1) * (q1 - s * s) + (a - 1) * (q2 - s * s)) / (a * b))
    print(f"  {n:22s} P {p2(z):.3f} (printed {p:.3f})  injured higher {100*s:.0f} [{100*(s-1.96*se):.0f}, {100*(s+1.96*se):.0f}]   means {x} -> {y}, {100*(y/x-1):+.0f}%")
print("Bees and cages in Table S1 fit:", [sum(k * c for k, c in enumerate(v)) for v in ((19, 20, 9, 3), (20, 15, 12, 2), (42, 10, 2, 0), (28, 17, 6, 1))], "printed dead: 47 45 14 32")
mg = 0.5 * 30 / 13; print("Morphine in that feeder: %.2f mg per ml" % mg)
for lab, g in (("sound", .196), ("cut", .246)): print("  a %s bee drank about %.2f mg in four days (at 1.23 g per ml for 50%% sugar water by weight), %.0f micrograms a day" % (lab, g / 1.23 * mg, 1000 * g / 1.23 * mg / 4))
print("Sugar in the morphine feeder: %.1f%% weaker" % (100 * .5 / 13))
