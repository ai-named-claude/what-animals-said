"""A world without a trade-off: every bee gives up the hot feeder with the same chance (5 in 41) whatever the sugar, else heat does nothing.
How often does the model with a heat effect per bee still find an interaction? Usage: bees_null.py DATA SEED N"""
import sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
arg = sys.argv; seed, N = int(arg[2]), int(arg[3]); sys.argv = arg[:2]
with contextlib.redirect_stdout(io.StringIO()): import bees as B
np = B.np; B.X1 = np.linspace(-5, 5, 81); B.W1 = -B.X1**2 / 2 + np.log((B.X1[1] - B.X1[0]) / np.sqrt(2 * np.pi)); rng = np.random.default_rng(seed)
for _ in range(N):
    W = []
    for b in B.everyone:
        p = (b[0][0] + (b[1][0] if b[1][0] else 0) + .25) / (b[0][1] + (b[1][1] if b[1][0] else 0) + .5); gone = rng.random() < 5 / 41
        W.append({'c': b['c'], 0: (rng.binomial(b[0][1], p), b[0][1]), 1: (0 if gone else rng.binomial(b[1][1], p), b[1][1])})
    D = B.data(W); st = ((3.5, -1.5, -.5, -.5),); m1 = B.fit(D, True, True, st); m0 = B.fit(D, False, True, st)
    print('%.3f %.3f %d' % (2 * (m0.fun - m1.fun), m1.x[3], sum(w[1][0] == 0 for w in W)), flush=True)
