#!/usr/bin/env python3
"""Entry 27, do they want to be the one who chooses?  Needs nothing: numbers typed from the papers.

Perdue and others 2014, Tables 2 to 5: how often each monkey took the icon that lets it choose the order of its four tasks.
Their test looks only upwards (is it more than half?). Here both directions are tested, and then each monkey counts once.
Catania and Sagvolden 1980, Figure 3, right-hand column: read off the picture, good to about 0.005."""
from math import comb, sqrt


def upper(k, n):
    return sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n


def both(k, n):
    return min(1, 2 * min(upper(k, n), 1 - upper(k + 1, n)))


T3 = {'Han': (183, 482, .999), 'Lou': (337, 481, .001), 'Obi': (294, 480, .001), 'Chewie': (228, 480, .873),
      'Luke': (224, 480, .934), 'Liam': (301, 480, .001), 'Nala': (251, 482, .193), 'Gabe': (250, 390, .168),
      'Gambit': (367, 480, .001), 'Logan': (365, 480, .001), 'Nkima': (273, 483, .002)}
RANDOM = {'Han': (38.96, 51.46, 99.38), 'Lou': (70, 88.13, 71.04), 'Obi': (60, 52.5, 71.67), 'Chewie': (47.92, 57.92, 81.88),
          'Luke': (46.88, 56.46, 75.83), 'Liam': (63.54, 58.33, 78.75), 'Nala': (50.63, 55.21, 80.21), 'Gabe': (64.58, 54.79, 87.5),
          'Gambit': (76.67, 86.04, 88.13), 'Logan': (76.04, 76.25, 76.25), 'Nkima': (56.46, 52.08, 66.67)}
YOKED = {'Han': (46.25, 54.79, 63.75), 'Lou': (52.08, 50.83, 60.42), 'Obi': (54.17, 48.54, 54.79), 'Chewie': (52.50, 62.92, 51.04),
         'Luke': (45.83, 43.54, 61.04), 'Liam': (53.13, 58.33, 46.88), 'Nala': (37.08, 55.63, 42.08), 'Gabe': (51.67,),
         'Gambit': (48.54, 48.54, 50.21), 'Logan': (23.33, 51.88, 46.88), 'Nkima': (53.54, 51.25, 52.71)}
MACAQUES = ('Han', 'Lou', 'Obi', 'Chewie', 'Luke')
E2A = {'macaques': (54.33, 59.30, 54.67, 54.67, 49.67), 'capuchins': (56.67, 51.33, 52.67, 53.00, 50.00, 51.33)}
T975 = {9: 2.262, 10: 2.228}


def mean(v):
    return sum(v) / len(v)


def ci(v):
    m = mean(v)
    s = sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    h = T975[len(v) - 1] * s / sqrt(len(v))
    return m, m - h, m + h


print('Table 3, last column worked out again')
for a, (k, n, p) in T3.items():
    q = upper(k, n)
    odd = not (q < .001 if p == .001 else abs(q - p) < .0015)
    print('  %-7s %d of %d = %.1f%%  P printed %s%s, worked out %.3g' % (a, k, n, 100 * k / n, '< ' if p == .001 else '', p, q)
          + ('   <-- does not fit' if odd else ''))
print('Experiment 2a averages:', {k: round(mean(v), 2) for k, v in E2A.items()}, '(the text gives 54.53 to the capuchins and 52.5 to the macaques)')

for name, T in (('against a random order (Table 4)', RANDOM), ('against a copy of the own order (Table 5)', YOKED)):
    up, down, sets = 0, [], 0
    for a, v in T.items():
        for i, x in enumerate(v):
            k = round(4.8 * x)
            assert abs(k / 4.8 - x) < .006
            sets += 1
            if both(k, 480) < .05:
                if x > 50:
                    up += 1
                else:
                    down.append('%s set %d: %d of 480 = %.0f%%, P = %.1g' % (a, i + 1, k, x, max(both(k, 480), 1e-30)))
    M = {a: mean(v) for a, v in T.items()}
    print('\nChoosing', name)
    print('  sets: %d, clearly more than half: %d, clearly less than half: %d' % (sets, up, len(down)))
    for d in down:
        print('     ', d)
    print('  one number per monkey:', ', '.join('%s %.0f' % x for x in M.items()))
    print('  above half: %d of %d, mean %.1f%% (95%% interval %.1f to %.1f)' % (sum(m > 50 for m in M.values()), len(M), *ci(list(M.values()))))
    third = {a: v[2] for a, v in T.items() if len(v) == 3}
    print('  third set only: macaques %.1f, capuchins %.1f, together %.1f (%.1f to %.1f)' % (
        mean([x for a, x in third.items() if a in MACAQUES]), mean([x for a, x in third.items() if a not in MACAQUES]), *ci(list(third.values()))))
    d = [abs(a - b) for v in T.values() for a in v for b in v if a > b]
    print('  the same monkey, the same question, other pictures: %.0f points apart on average, %.0f at most' % (mean(d), max(d)))

LEFT, RIGHT = (.60, .60, .61, .60, .56), (.44, .46, .46, .43, .43)
print('\nPigeons: share of pecks on the left key %.2f with the choice on the left, %.2f with it on the right: about %.0f%% for the choice'
      % (mean(LEFT), mean(RIGHT), 50 + 50 * (mean(LEFT) - mean(RIGHT))))
