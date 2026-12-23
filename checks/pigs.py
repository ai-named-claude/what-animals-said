#!/usr/bin/env python3
"""pigs.py: Raj and Gregory 1995 from their printed tables. Kruskal-Wallis values from the mean ranks; how many pig-days the ranks fit."""
import itertools
A = dict(t1_withdraw=([40,30,44,16,35,43,18,12,10], 6, 36.34), t1_total=([39,34,42,15,38,43,17,10,10], 6, 38.49),
         t2_withdraw=([66,53,52,47,57,50,19,56,10,58], 10, 40.37), t2_total=([61,49,57,45,58,51,27,47,15,53], 10, 26.66))
def H(r, N):
    n = N / len(r); return 12 / (N * (N + 1)) * sum(n * x * x for x in r) - 3 * (N + 1)
for k, (r, n, printed) in A.items():
    full = n * len(r); m = sum(r) / len(r)
    print('%-12s pig-days by design %d; the mean of all ranks is %.1f, so the ranks fit about %.0f; H printed %.2f, from the ranks %.1f (with %d), %.1f (with %d)' % (
        k, full, m, 2 * m - 1, printed, H(r, full), full, H(r, round(2 * m - 1)), round(2 * m - 1)))
print('pulled out early at 90%% CO2: 14 of 16 = %.0f%%; hesitated on the next day, with plain air: 3 of 6 and 3 of 10 = %.0f%%' % (100 * 14 / 16, 100 * 6 / 16))
print('hesitated on the day after: 6 pigs only after 90%% CO2, none only after argon; same pigs, sign test P = %.3f' % (2 * .5 ** 6))
print('seconds with the head in the box (median, of 180): air 165 to 180, argon 171 and 169, 90% CO2 14, 5, 19 (six pigs) and 120, 93 (ten pigs)')
