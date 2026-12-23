"""Mejdell and others 2019, Table 1: at what temperature is the horse undecided (p = 1/2), no wind?   python3 -I horses.py
Study 1: horse wears a blanket, p = keeps it on. Study 2: no blanket, p = stays without."""
S1 = dict(b0=-0.3239, cloudy=1.3510, wet=0.9594, sunny=0.0, t=-0.1710, v=0.2313)
S2 = dict(b0=1.2417, cloudy=-0.7685, wet=-3.0337, sunny=0.0, t=0.2070, v=-0.3183)
from math import exp
for wind in (0, 5):
    for sky in ('cloudy', 'wet', 'sunny'):
        T = [-(s['b0'] + s[sky] + s['v'] * wind) / s['t'] for s in (S1, S2)]
        print('wind %d m/s, %-6s  blanket kept on below %5.1f C;  blanket asked for below %5.1f C;  gap %5.1f' % (wind, sky, *T, T[0] - T[1]))
p = lambda s, sky, t, v=0: 1 / (1 + exp(-(s['b0'] + s[sky] + s['t'] * t + s['v'] * v)))
print('at -10 C, no wind, wants a blanket (cloudy, wet, sunny): with %s, without %s' % ([round(p(S1, k, -10), 2) for k in ('cloudy', 'wet', 'sunny')], [round(1 - p(S2, k, -10), 2) for k in ('cloudy', 'wet', 'sunny')]))
