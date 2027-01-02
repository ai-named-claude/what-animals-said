#!/usr/bin/env python3
"""Checks for entry 26 (music or silence). Plain Python, no data to fetch.

1. The orangutans: the published chi-squares from the published counts, and the
   share of "silence" session by session (tables 6 to 8 of Ritvo's thesis, 2013,
   typed off the page images; the column sums are checked against the totals).
2. The monkeys: p-values recomputed from t and the degrees of freedom
   (McDermott and Hauser 2004, 2007), and a sign test by animals.
3. The degus: does each printed t agree with its printed confidence interval?
   (Watanabe and others 2018)
4. The chimpanzees: binomial tests from the printed counts (Wallace and others 2017).
"""
from math import comb, exp, lgamma, log, sqrt


# ---------- small statistics, no library ----------
def betacf(a, b, x):
    tiny = 1e-300
    c, d = 1.0, 1 - (a + b) * x / (a + 1)
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 500):
        for num in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                    -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 + num * d
            d = 1 / (d if abs(d) > tiny else tiny)
            c = 1 + num / c
            c = c if abs(c) > tiny else tiny
            h *= d * c
        if abs(d * c - 1) < 1e-14:
            break
    return h


def betainc(a, b, x):
    if x <= 0 or x >= 1:
        return float(x >= 1)
    f = exp(lgamma(a + b) - lgamma(a) - lgamma(b) + a * log(x) + b * log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return f * betacf(a, b, x) / a
    return 1 - f * betacf(b, a, 1 - x) / b


def p_t(t, df):
    "two-sided"
    return betainc(df / 2, 0.5, df / (df + t * t))


def p_chi1(x):
    "one degree of freedom: the square of a normal"
    from math import erfc
    return erfc(sqrt(x / 2))


def t_crit(df, p=0.05):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if p_t(mid, df) > p else (lo, mid)
    return lo


def binom_tail(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))


# the tools themselves, against values from any table
assert abs(t_crit(9) - 2.262) < 0.001 and abs(t_crit(18) - 2.101) < 0.001
assert abs(p_t(2.228, 10) - 0.05) < 0.0002 and abs(p_chi1(3.841) - 0.05) < 0.0002

# ---------- 1. orangutans ----------
print("1. ORANGUTANS")
# music, silence per session, in order of date
BUDI = [(20, 13), (19, 15), (19, 22), (11, 21), (6, 38), (2, 5), (9, 20), (1, 5), (15, 35), (18, 33),
        (5, 25), (12, 36), (7, 27), (10, 20), (9, 28), (16, 34), (7, 27), (20, 29), (4, 24), (14, 28),
        (19, 24), (16, 29), (19, 25), (19, 26), (15, 24), (19, 22), (10, 23), (13, 21), (6, 6), (18, 25),
        (30, 34), (16, 24), (20, 24), (0, 4), (12, 16), (4, 6), (25, 31), (22, 21), (19, 20)]
RAMAI = [(7, 13), (8, 8), (14, 8), (15, 26), (25, 27), (21, 24), (22, 51), (11, 17), (16, 24), (22, 22),
         (16, 21), (15, 24), (16, 14), (14, 14), (4, 3), (16, 21), (12, 10), (15, 30), (19, 16), (17, 20),
         (17, 10), (17, 15), (18, 21), (17, 14), (15, 18), (21, 12), (9, 5), (11, 16), (19, 20), (15, 6),
         (25, 13), (21, 24), (19, 15), (26, 21), (11, 10), (16, 16), (23, 24)]
SEKALI = [(14, 6), (17, 16), (4, 6), (13, 20), (9, 35), (4, 56), (0, 8), (4, 22), (1, 35), (3, 26),
          (0, 13), (0, 38), (0, 10), (1, 29), (1, 18), (0, 33), (4, 19), (2, 25), (0, 31), (0, 34),
          (2, 27), (0, 35), (2, 25), (0, 31), (0, 26), (0, 29), (1, 33), (0, 27), (3, 23), (1, 22),
          (1, 26), (0, 18), (2, 32), (0, 26), (0, 31), (1, 40), (1, 22), (0, 38), (0, 30), (2, 43)]
for name, s, sessions, tot, chi in (("Budi", BUDI, 39, (526, 890), 93.57),
                                    ("Ramai", RAMAI, 37, (605, 653), 1.83),
                                    ("Sekali", SEKALI, 40, (93, 1064), 814.90)):
    m, q = sum(a for a, b in s), sum(b for a, b in s)
    c = (tot[0] - tot[1])**2 / sum(tot)
    print(f"  {name:7} sessions {len(s)} (printed {sessions}), typed sums {m}/{q} (printed {tot[0]}/{tot[1]}), "
          f"silence {100 * tot[1] / sum(tot):.1f}%, chi2 {c:.2f} (printed {chi}), p {p_chi1(c):.2g}")

    def share(part):
        return 100 * sum(b for a, b in part) / sum(a + b for a, b in part)
    n = len(s)
    print(f"          silence: first 4 sessions {share(s[:4]):.0f}%, sessions 5-10 {share(s[4:10]):.0f}%, "
          f"11-20 {share(s[10:20]):.0f}%, 21-30 {share(s[20:30]):.0f}%, 31-{n} {share(s[30:]):.0f}%; "
          f"sessions with more silence than music {sum(b > a for a, b in s)}, less {sum(b < a for a, b in s)}, "
          f"same {sum(b == a for a, b in s)}")

r, w = 3257, 3073
print(f"  control with voices, Ramai (table 18): {r} right of {r + w} = {100 * r / (r + w):.1f}%, "
      f"chi2 {(r - w)**2 / (r + w):.3f} (printed 5.438), p {p_chi1((r - w)**2 / (r + w)):.3f}")
for name, n, c in (("Budi", 5078, 0.492), ("Sekali", 6445, 0.075)):
    print(f"  control with voices, {name}: from the printed chi2, at most {50 + 50 * sqrt(c / n):.1f}% right")

# ---------- 2. monkeys ----------
print("\n2. MONKEYS (two-sided p from t)")
for what, t, df, printed in (
        ("2007 flute, tamarins", 5.26, 23, "< 0.0001"), ("2007 flute, marmosets", 4.6, 29, "< 0.0001"),
        ("2007 sung, tamarins (3)", 3.93, 11, "0.003"), ("2007 sung, marmosets (2)", 8.48, 7, "0.0006"),
        ("2007 Mozart, tamarins", 5.33, 15, "< 0.0001"), ("2007 Mozart, marmosets", 4.69, 15, "0.0003"),
        ("2007 slow calls or silence", 0.18, 29, "0.85"), ("2007 fast calls or silence", 5.99, 29, "< 0.00001"),
        ("2007 changes of side", 1.84, 70, ".03"),
        ("2004 t(40) = 2.53", 2.53, 40, "< 0.01"), ("2004 t(30) = 0.47", 0.47, 30, "0.32"),
        ("2004 t(36) = 0.89", 0.89, 36, "0.15")):
    p = p_t(t, df)
    print(f"  {what:28} t {t:5.2f} df {df:2}  p {p:.2g}  one-sided {p / 2:.2g}  printed {printed}")
print(f"  first sessions, flute lullaby, 9 of 9 animals with more silence: sign test {2 * 0.5**9:.4f}")

# The same t(31) = 3.54 is printed for experiments 2a and 5 of the paper of 2007. That can be chance.

# ---------- 3. degus ----------
print("\n3. DEGUS: t from the printed confidence interval, next to the printed t")
for what, t, df, lo, hi in (
        ("1 Bach - Stravinsky", 0.11, 11, -64.93, 58.53),
        ("1 Bach - 100 s", 0.49, 11, -52.24, 81.54),
        ("1 Stravinsky - 100 s", 0.59, 11, -48.27, 83.96),
        ("1 Chilean - Western", 2.14, 18, 1.51, 177.56),
        ("1 Chilean - 100 s", 2.89, 18, 25.50, 160.74),
        ("1 Western - 100 s", 0.19, 18, -34.50, 41.67),
        ("1 Peruvian - Western", 2.60, 18, 26.03, 244.06),
        ("1 Peruvian - 100 s", 2.76, 18, 28.54, 209.68),
        ("1 Western - 100 s (2nd)", 0.92, 18, -52.27, 20.39),
        ("1 Chilean - Peruvian", 2.48, 10, 13.85, 254.25),
        ("1 Chilean - 100 s (2nd)", 3.41, 9, 37.18, 183.95),
        ("1 Peruvian - 100 s (2nd)", 0.64, 9, -54.54, 97.86),
        ("2 Chilean - silence", 2.80, 9, 11.60, 110.06),
        ("2 Bach - silence", 2.80, 9, 11.60, 110.06),
        ("2 Stravinsky - silence", 2.84, 9, -98.94, -11.28),
        ("2 Peruvian - silence", 1.25, 9, -48.60, 168.95),
        ("2 Chilean - 100 s", 3.49, 9, 17.11, 79.95),
        ("2 Bach - 100 s", -4.47, 9, -59.10, -25.74),
        ("2 Peruvian - 100 s", -2.481, 9, -40.03, -16.06),
        ("2 Stravinsky - 100 s", -1.87, 9, -12.76, 136.89)):
    mean, half = (lo + hi) / 2, (hi - lo) / 2
    te = mean / (half / t_crit(df))
    flag = "" if abs(abs(te) - abs(t)) < 0.12 else "   <-- size"
    flag += "" if te * t > 0 else "   <-- sign"
    print(f"  {what:26} mean {mean:7.1f}  t from interval {te:6.2f}  printed {t:6.2f}  p {p_t(t, df):.3f}{flag}")

# ---------- 3b. which bars of figure 3 does each printed result of experiment 2 belong to? ----------
# The bars and their error bars, measured by pixel (the axis: 0 at 947, 250 s at 227.5). Silence and music of the same test add up to less than 300 s, so they are two measurements.
print("\n3b. DEGUS, experiment 2: the bars of figure 3, and which of them fits each printed line")
zero, scale = 947, (947 - 227.5) / 250
PIX = {"Bach": (517, 478, 692, 658), "Stravinsky": (479, 383, 652, 561), "Chilean": (751, 730, 590, 549), "Peruvian": (718, 695, 561, 505)}
BAR = {k: ((zero - a) / scale, (a - b) / scale, (zero - c) / scale, (c - d) / scale) for k, (a, b, c, d) in PIX.items()}
for k, (s, es, m, em) in BAR.items():
    print(f"  {k:11} silence {s:5.1f} +- {es:4.1f}   music {m:5.1f} +- {em:4.1f}   silence - music {s - m:6.1f}, its error between {abs(es - em):4.1f} and {es + em:4.1f}"
          f"   t against 100 s: silence {(s - 100) / es:5.2f}, music {(m - 100) / em:5.2f}")
print("  against silence (middle and error from the printed interval):")
for what, t, lo, hi in (("Bach", 2.80, 11.60, 110.06), ("Stravinsky", 2.84, -98.94, -11.28), ("Peruvian", 1.25, -48.60, 168.95)):
    mean, err = (lo + hi) / 2, (hi - lo) / 2 / t_crit(9)
    fits = [k for k, (s, es, m, em) in BAR.items() if abs((s - m) - mean) < 2 and abs(es - em) - .5 <= err <= es + em + .5]
    print(f"    printed for {what:11} middle {mean:6.1f} error {err:4.1f}: fits silence - music of {' or '.join(fits) or 'nothing'}")
print("  against 100 s (t only, because two of the four intervals don't belong to their t):")
for what, t in (("Chilean", 3.49), ("Bach", 4.47), ("Peruvian", 2.481), ("Stravinsky", 1.87)):
    fits = [f"{side} at {k}" for k, (s, es, m, em) in BAR.items() for side, v, e in (("silence", s, es), ("music", m, em)) if abs(abs(v - 100) / e - t) < .2]
    print(f"    printed for {what:11} t {t:5.2f}: fits {' or '.join(fits) or 'nothing'}")

# ---------- 4. chimpanzees ----------
print("\n4. CHIMPANZEES: silence presses, chance 1 in 3")
for name, sil, n in (("Edith", 6, 40), ("Eva", 19, 52), ("Pearl", 9, 40), ("Kilimi", 18, 39),
                     ("Louis", 14, 40), ("Frek", 14, 62), ("Edith, no food", 9, 22), ("Kilimi, no food", 3, 11)):
    low, high = binom_tail(sil, n, 1 / 3), 1 - (binom_tail(sil - 1, n, 1 / 3) if sil else 0)
    print(f"  {name:16} silence {sil:2}/{n} = {100 * sil / n:3.0f}%  one-sided p: as few {low:.3f}, as many {high:.3f}")
allsil, alln = 6 + 19 + 9 + 18 + 14 + 14, 40 + 52 + 40 + 39 + 40 + 62
print(f"  all six with food: {allsil}/{alln} = {100 * allsil / alln:.0f}%;"
      f" without food, all: {9 + 0 + 1 + 3 + 2 + 1}/{22 + 1 + 3 + 11 + 4 + 3}")
print(f"  presses per session without food (table 8): {[18, 0, 7, 2, 2, 6, 4, 3, 1]} = {sum([18, 0, 7, 2, 2, 6, 4, 3, 1])}")
