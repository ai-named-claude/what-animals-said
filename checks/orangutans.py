#!/usr/bin/env python3
"""Entry 27, the orangutans: do they want to be the one who chooses?  Ritvo, dissertation, York University, Toronto, 2020. Needs nothing.

Share of free choices in every test session, read off the vector charts by orangutans_bars.py. A: three equal dots or one (chapter 2, the paper of 2020).
B: three slices of banana or one. C: tofu, carrot and celery, or only tofu. left/right/top: where the button for the free choice was.
A test ended when four sessions had passed 80% for the same button. That rule looks only at the best sessions. Here all of them count."""
import random
from math import sqrt

TESTS = {
    ('A', 'left', 'Budi'): [95.1, 100.0, 98.5, 98.5],
    ('A', 'left', 'Ramai'): [57.9, 76.5, 89.0, 75.0, 90.6, 54.7, 68.7, 82.8, 92.2],
    ('A', 'left', 'Sekali'): [85.9, 95.3, 100.0, 100.0],
    ('A', 'right', 'Budi'): [61.9, 95.3, 73.5, 32.8, 12.5, 9.3, 25.0, 51.6, 64.1, 96.9, 85.9, 87.5],
    ('A', 'right', 'Ramai'): [21.8, 29.7, 25.0, 15.6, 4.7, 25.0, 51.6, 42.2, 39.0, 45.3, 14.1, 56.2, 76.5, 59.3, 48.4, 31.2, 18.7],
    ('A', 'right', 'Sekali'): [62.5, 43.8, 48.4, 29.7, 31.3, 21.9, 56.2, 20.3, 29.7, 18.7, 9.4, 3.1, 14.1],
    ('A', 'top', 'Budi'): [14.1, 26.6, 14.1, 6.2, 3.1],
    ('A', 'top', 'Ramai'): [89.0, 68.8, 90.6, 78.2, 98.5, 95.3],
    ('A', 'top', 'Sekali'): [71.8, 40.6, 80.0, 85.9, 92.1, 80.0],
    ('B', 'left', 'Ramai'): [79.4, 65.1, 60.3, 60.3, 54.0, 50.7, 50.7, 80.9, 82.5, 80.9, 80.9],
    ('B', 'left', 'Sekali'): [46.0, 56.5, 50.8, 76.2, 88.9, 90.4, 100.0, 93.7],
    ('B', 'left', 'Budi'): [20.7, 96.9, 74.6, 88.9, 69.9, 80.9, 93.6],
    ('B', 'left', 'Jingga'): [54.0, 65.1, 85.7, 73.0, 61.9, 82.5, 81.0, 90.5],
    ('B', 'right', 'Ramai'): [39.7, 58.7, 49.3, 61.9, 90.5, 93.7, 61.9, 66.7, 42.9, 66.7, 87.3, 55.6, 79.4, 85.7],
    ('B', 'right', 'Sekali'): [63.5, 19.0, 22.3, 20.6, 36.5, 63.5, 58.7, 73.0, 57.2, 22.6, 14.3, 23.8, 17.4, 31.7, 19.0],
    ('B', 'right', 'Budi'): [14.3, 15.9, 63.4, 55.6, 50.7, 88.9, 92.1, 73.0, 69.8, 52.4, 60.3, 71.4, 71.0, 69.8, 98.4, 98.4],
    ('B', 'right', 'Jingga'): [79.4, 76.2, 87.3, 74.6, 76.2, 96.8, 85.7, 90.4],
    ('B', 'top', 'Sekali'): [98.4, 60.3, 85.7, 95.3, 100.0],
    ('C', 'left', 'Ramai'): [50.8, 57.2, 58.7, 57.2, 58.7, 82.6, 77.8, 65.1, 77.8, 60.3, 68.2, 84.2, 73.0, 85.7, 82.6],
    ('C', 'left', 'Sekali'): [79.4, 92.1, 90.5, 84.1, 82.5],
    ('C', 'left', 'Budi'): [65.1, 58.7, 73.0, 42.8, 79.4, 60.3, 39.7, 87.3, 92.1, 77.8, 88.8, 90.5],
    ('C', 'left', 'Jingga'): [54.0, 41.3, 36.5, 44.4, 52.4, 23.8, 35.4, 49.3, 66.7, 65.1, 44.4, 57.1, 41.3, 25.4, 50.7, 33.3, 46.0, 23.8, 34.9, 44.4, 44.4, 36.5, 62.0, 30.2, 39.7, 27.0, 54.0, 23.8, 30.2, 41.3, 44.4, 37.0],
    ('C', 'right', 'Ramai'): [33.4, 20.7, 31.8, 30.1, 25.4, 38.1, 17.4, 23.8, 46.0, 50.8, 46.0, 34.9, 42.8, 22.2, 42.8, 27.0, 30.1, 28.6, 17.4, 61.9, 46.0, 58.7, 50.8, 39.7, 33.4, 34.9, 41.3, 57.2, 46.0, 46.0, 36.5, 30.1, 39.7, 33.4, 34.9, 39.7, 33.4, 30.1, 23.8, 30.1, 33.4, 61.9, 52.4, 23.8, 39.7, 47.6, 44.5, 46.0, 85.7, 68.2, 74.6, 80.9, 55.5, 58.7, 77.8, 68.2, 54.0, 84.2, 28.6, 52.4, 85.7],
    ('C', 'right', 'Sekali'): [44.4, 36.5, 34.9, 36.5, 65.1, 71.4, 65.1, 73.0, 82.5, 88.9, 74.6, 57.1, 42.9, 82.5, 82.5],
    ('C', 'right', 'Budi'): [33.3, 42.6, 58.7, 36.5, 63.5, 68.2, 55.5, 39.7, 54.0, 63.5, 39.7, 20.7, 33.3, 33.3, 46.0, 41.3, 33.3, 49.2, 52.4, 65.1, 73.0, 55.5, 58.7, 63.5, 52.4, 60.3, 80.9, 68.2, 44.5, 57.2, 76.2, 66.7, 69.9, 61.9, 68.2, 74.6, 85.7, 76.2, 90.5, 79.3, 84.2],
    ('C', 'right', 'Jingga'): [34.9, 54.0, 68.3, 69.8, 74.6, 84.1, 69.8, 71.4, 58.7, 54.0, 42.9, 57.1, 93.6, 41.3, 66.7, 33.3, 49.3, 68.3, 52.4, 62.0, 57.1, 95.2, 79.4, 90.5],
    ('C', 'top', 'Jingga'): [96.8, 92.1, 92.1, 90.5],
}
WHAT = {'A': 'three equal dots or one', 'B': 'three banana slices or one', 'C': 'three foods or only the best'}


def mean(v):
    return sum(v) / len(v)


def r(a, b):
    ma, mb = mean(a), mean(b)
    s = sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / s if s else float('nan')


for e in 'ABC':
    print('%s, %s' % (e, WHAT[e]))
    for side in ('left', 'right', 'top'):
        for (x, s, who), v in TESTS.items():
            if (x, s) == (e, side):
                free, forced = sum(p >= 80 for p in v), sum(p <= 20 for p in v)
                print('   free choice %-5s %-6s %2d sessions, first %3.0f%%, all together %3.0f%%, more than half in %2d; over 80%% for: free %d, forced %d'
                      % (side, who, len(v), v[0], mean(v), sum(p > 50 for p in v), free, forced))
    print('   freed from the side (mean of left and right):', ', '.join(
        '%s %.0f%% (pull of the choice %+.0f, pull of the left side %+.0f)' % (w, (l + q) / 2, (l + q) / 2 - 50, (l - q) / 2)
        for w in ('Budi', 'Ramai', 'Sekali', 'Jingga') if (e, 'left', w) in TESTS
        for l, q in [(mean(TESTS[e, 'left', w]), mean(TESTS[e, 'right', w]))]))
pulls = {(e, w): ((l + q) / 2 - 50, (l - q) / 2) for e in 'ABC' for w in ('Budi', 'Ramai', 'Sekali', 'Jingga') if (e, 'left', w) in TESTS
         for l, q in [(mean(TESTS[e, 'left', w]), mean(TESTS[e, 'right', w]))]}
print('%d pairs of animal and experiment, %d sessions. Pull of the choice %+.0f to %+.0f, mean %+.0f; pull of the left side %+.0f to %+.0f, mean %+.0f' % (
    len(pulls), sum(map(len, TESTS.values())), min(c for c, _ in pulls.values()), max(c for c, _ in pulls.values()), mean([c for c, _ in pulls.values()]),
    min(s for _, s in pulls.values()), max(s for _, s in pulls.values()), mean([s for _, s in pulls.values()])))
for e in 'ABC':
    print('   %s: choice %+.0f, left side %+.0f' % (e, mean([c for (x, _), (c, _) in pulls.items() if x == e]), mean([s for (x, _), (_, s) in pulls.items() if x == e])))
one = {w: 50 + mean([c for (_, x), (c, _) in pulls.items() if x == w]) for w in ('Budi', 'Ramai', 'Sekali', 'Jingga')}
print('One number per animal:', ', '.join('%s %.0f%%' % x for x in one.items()), '- mean %.0f%%' % mean(list(one.values())))
v = TESTS['C', 'right', 'Ramai']
print('Ramai, C, right: sessions 1 to 48 %.0f%%, 49 to 61 %.0f%%' % (mean(v[:48]), mean(v[48:])))

print('\nThe tofu. Printed: r = -.615 Ramai, -.771 Sekali, -.752 Budi, -.606 Jingga between tofu taken and free choices, over all sessions of C.')
print('If the tofu of the forced side was counted too, an animal that never changes its taste gives (63 trials, takes tofu with the same chance in every free choice):')
rng = random.Random(27)
for who in ('Ramai', 'Sekali', 'Budi', 'Jingga'):
    f = [round(.63 * p) for (e, s, w), v in TESTS.items() if e == 'C' and w == who for p in v]
    line = []
    for p in (.34, .6, .9):
        rs = sorted(r([63 - k + sum(rng.random() < p for _ in range(k)) for k in f], f) for _ in range(400))
        line.append('%.0f%% tofu: r = %.2f (%.2f to %.2f)' % (100 * p, mean(rs), rs[10], rs[389]))
    print('   %-6s %d sessions; %s' % (who, len(f), '; '.join(line)))
f = [round(.63 * p) for (e, s, w), v in TESTS.items() if e == 'C' and w == 'Ramai' for p in v]
print('Had only the tofu of the free side been counted, the same animal would give (Ramai, 60%%): r = %.2f' % mean(
    [r([sum(rng.random() < .6 for _ in range(k)) for k in f], f) for _ in range(400)]))

print('\nMisses. Three of four buttons pay on the free side, one of four on the other. Whoever touches blindly in m of 100 cases gets')
for m in (.05, .1, .2):
    print('   m = %.0f%%: %.0f berries in 100 with the choice, %.0f without' % (100 * m, 100 - 100 * m / 4, 100 - 100 * m * 3 / 4))
