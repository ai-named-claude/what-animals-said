#!/usr/bin/env python3
"""Entry 30, foxes and nails (Berger-Tal and others 2009, doi 10.1007/s00265-009-0809-3).

The paper fits food eaten (g) against time spent digging, y = b x - c x^2, for one filmed fox, and
says: "we take the derivatives ... and plug in the appropriate GUD. This yields quitting harvest rates".
The derivative wants the TIME at which the fox stopped. This script asks which x gives the printed
rates, and what the rates are when the time is worked out from the food eaten.
Food left (GUD) is read off Fig. 1 by pixel (about +-1 g); it is the mean of three foxes, the curves
belong to one. Nothing to download."""
from math import sqrt

START = 130.0                                    # g in each bucket
#        name              b      c       left(g)  printed rate g/s
ROWS = [('hungry, safe',       .051, 7.9e-6, 54.9, .0497),
        ('hungry, risky',      .045, 8.8e-6, 89.5, .0433),
        ('very hungry, safe',  .038, 4.1e-6, 34.3, .0374),
        ('very hungry, risky', .033, 3.4e-6, 81.3, .0324)]

print('unit of x: the hungry/safe curve is highest at x = %.0f; Fig. 2 shows the top at 50-57 min = 3000-3420 s'
      % (.051 / (2 * 7.9e-6)))
print('%-20s %9s %9s %10s | %9s %9s | %8s %9s' % ('', 'printed', 'start', 'needs x =', 'x = grams', '-> rate',
                                                 'time', 'rate then'))
for name, b, c, left, printed in ROWS:
    x = (b - printed) / (2 * c)                  # the x that gives the printed rate
    lo, hi = (x - .00055 / (2 * c), x + .00055 / (2 * c))   # b and the rate are rounded
    grams = b - 2 * c * left                     # grams left put in the place of seconds
    eaten = START - left
    disc = b * b - 4 * c * eaten
    if disc >= 0:
        t = (b - sqrt(disc)) / (2 * c); rate = sqrt(disc)
        tail = '%6.0f s %9.4f' % (t, rate)
    else:
        tail = 'top of the curve is %.0f g, eaten %.0f g: rate about 0' % (b * b / (4 * c), eaten)
    print('%-20s %9.4f %9.4f %4.0f (%.0f-%.0f) | %9.1f %9.4f | %s' % (name, printed, b, x, max(lo, 0), hi, left, grams, tail))
for name, b, c, left, printed in ROWS:
    print('%-20s eaten after the x of the printed rate: %.1f g' % (name, b * (b - printed) / (2 * c) - c * ((b - printed) / (2 * c)) ** 2))
print('how firm is that? food left +- one standard error (Fig. 1: 5, 6, 8, 6.5 g):')
for (name, b, c, left, _), se in zip(ROWS, (5, 6, 8, 6.5)):
    r = [sqrt(max(b * b - 4 * c * (START - left - d), 0)) for d in (-se, se)]
    print('  %-20s %.4f to %.4f' % (name, *r))
print('and at the end of the drawn curves (the longest visits of the filmed fox, read off Fig. 2, +-1 min):')
for (name, b, c, left, _), minutes in zip(ROWS, (57, 42, 80, 90)):
    print('  %-20s after %d min: %.4f g/s' % (name, minutes, b - 2 * c * 60 * minutes))
# F(1,2) = 14.07: P from the t distribution with 2 df, which has a closed form
t = sqrt(14.07); print('F(1,2) = 14.07: two-tailed P = %.3f, one-tailed %.3f' % (1 - t / sqrt(2 + t * t), (1 - t / sqrt(2 + t * t)) / 2))
