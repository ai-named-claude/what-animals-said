"""How well do the 32 included bees pin down the interaction? Profile of the exact likelihood, on a coarse and a fine grid."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
arg = sys.argv; which, nodes = arg[2], int(arg[3]); sys.argv = arg[:2]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import bees as B
np = B.np; B.X1 = np.linspace(-5, 5, nodes); B.W1 = -B.X1**2 / 2 + np.log((B.X1[1] - B.X1[0]) / np.sqrt(2 * np.pi)); D = B.data(B.SETS[which]); out = []
q = None
for s1 in (tuple(map(float, arg[4].split(","))) if len(arg) > 4 else (1, 2, 4, 8, 14, 20)):
    f = lambda r: B.nll([r[0], r[1], r[2], r[3], r[4], np.log(s1), r[5]], D)
    m = min((B.minimize(f, z, method='BFGS', options=dict(gtol=2e-3, maxiter=120)) for z in ([q] if q is not None else []) + [[3.5, -1.5, -.5, -.5, -1., 0.]]), key=lambda m: m.fun); q = m.x
    out.append('sd %.2f: logLik %.2f, interaction %+.2f, heat at 25%% %+.2f' % (s1, -m.fun, m.x[3], m.x[2]))
print(which, nodes, 'nodes\n   ' + '\n   '.join(out))
