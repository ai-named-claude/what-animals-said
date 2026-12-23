#!/usr/bin/env python3
"""Entry 22: blue foxes and a floor of sand (Koistinen, thesis, Kuopio 2009). Works from printed numbers."""
from math import pi, sqrt

print('foxes in table 1:', sum([32, 8, 8, 8, 8, 28, 10]), '(text: 102)')

print('\nAt eight times the price (FR 6 -> 48, study III) this share of the visits is left:')
for name, e in [('sand 30 cm', -.33), ('concrete', -.36), ('sand 3-4 cm', -.41), ('MESH (what they stood on)', -.46)]:
    print(f'  {name:26s} elasticity {e:5.2f}  -> {8**e:4.0%}')
print('food (FU, FR 5 -> 40): elasticity -0.38 to -0.44 ->', f'{8**-.38:.0%} to {8**-.44:.0%}')

sd = .12 * sqrt(7)
print(f'\nSpread between foxes: only study AU prints it, S.E. 0.12 with n = 7, so S.D. {sd:.2f}.')
print('Could study III have seen the difference of 0.13 between sand and mesh? t(6) must reach 2.45 for P = 0.05:')
for r in (0, .5, .8):
    se = sqrt(2 * sd * sd * (1 - r) / 7)
    print(f'  if a fox\'s two values correlate {r:.1f}: S.E. of the difference {se:.2f}, smallest visible difference {2.45*se:.2f}')

print('\ndigging, 7 min a day:', f'{7/1440:.2%} of the day (text: around 0.5 % of observations)')
m = 7000 / 63
d = (6 * m / 2.65 / pi) ** (1 / 3)
print(f'pebbles: more than 7 kg / 63 = more than {m:.0f} g each, a ball of stone {d:.1f} cm across')
print(f'  (the sand is described as "particle size up to 10 mm": such a grain weighs {pi/6*2.65:.1f} g)')
print(f'\nfood session, most presses: 7934 in two hours = {7934/120:.0f} a minute on average; p. 52 says "up to 60 times in a minute"')
print(f'  rewards then: {7934/40:.0f} at FR 40, and {1080/5:.0f} at FR 5 with the fewest presses')
