"""Gibbons et al. 2022 (bumblebees, heat against sugar): the disputed interaction, looked at bee by bee and by an own fit.
Usage: bees.py tradeoffdata.txt   (figshare article 28500590, md5 c061f08d50265df64945bb42b8f185a0)"""
import sys, csv, numpy as np
from scipy import stats
rows = list(csv.reader(open(sys.argv[1], encoding='latin-1'), delimiter='\t')); H = [h.strip() for h in rows[0]]
ix = {h: H.index(h) for h in ('colony', 'subject', 'excluded', 'Temperature', 'trial', 'Condition', 'propnormalaltupside', 'weightnormalaltupside', 'totalhotnormal', 'totalaltupsidehot')}
bee = {}
for r in rows[1:]:
    if len(r) > ix['weightnormalaltupside'] and r[ix['trial']].strip() == 'all':
        b = bee.setdefault(int(r[ix['subject']]), {}); w = float(r[ix['weightnormalaltupside']]); p = float(r[ix['propnormalaltupside']])
        b[int(r[ix['Temperature']])] = (round(p * w), int(round(w))); assert abs(p * w - round(p * w)) < 1e-6 * max(w, 1) + 1e-3, (r[ix['subject']], p, w)
        b['c'] = int(r[ix['Condition']]); b['ex'] = r[ix['excluded']].strip(); b['col'] = r[ix['colony']]
print('bees', len(bee), 'included', sum(b['ex'] == 'no' for b in bee.values()))
print('bee cond incl | 40%-feeder visits/all, unheated | heated'); 
for s, b in sorted(bee.items(), key=lambda z: (z[1]['c'], z[0])): print('%3d  %d  %-3s | %3d/%3d = %.2f | %3d/%3d = %.2f' % (s, b['c'], b['ex'], *b[0], b[0][0] / b[0][1], *b[1], b[1][0] / b[1][1]))

# 1. are the 'all' rows the sums of the bouts?
sums = {}
for r in rows[1:]:
    if len(r) > ix['weightnormalaltupside'] and r[ix['trial']].strip().isdigit():
        try: w = float(r[ix['weightnormalaltupside']]); p = float(r[ix['propnormalaltupside']])
        except ValueError: continue
        k = (int(r[ix['subject']]), int(r[ix['Temperature']])); a = sums.setdefault(k, [0, 0]); a[0] += p * w; a[1] += w
off = [(s, t, b[t], tuple(round(z) for z in sums.get((s, t), (0, 0)))) for s, b in bee.items() for t in (0, 1) if abs(sums.get((s, t), (0, 0))[0] - b[t][0]) > .5 or abs(sums.get((s, t), (0, 0))[1] - b[t][1]) > .5]
print('\nrows "all" that are not the sum of the bouts:', len(off), off[:8])

# 2. bees that gave up the hot feeder altogether
inc = [b for b in bee.values() if b['ex'] == 'no']; everyone = list(bee.values())
for name, B in (('included', inc), ('all', everyone)):
    print('\n%s: bees that never fed at the hot feeder, by sugar of the alternative:' % name, {c: '%d of %d' % (sum(b[1][0] == 0 for b in B if b['c'] == c), sum(b['c'] == c for b in B)) for c in (10, 20, 30, 40)})
    c = np.array([b['c'] for b in B]); z = np.array([b[1][0] == 0 for b in B]); T = (c * z).sum(); rng = np.random.default_rng(1)
    perm = np.array([(rng.permutation(c) * z).sum() for _ in range(200000)]); print('   trend with sugar, exact by shuffling, two-sided P = %.3f' % (np.mean(abs(perm - perm.mean()) >= abs(T - perm.mean()) - 1e-9)))
    rest = [b for b in B if b[1][0] > 0]; d = [b[1][0] / b[1][1] - b[0][0] / b[0][1] for b in rest]
    print('   the other %d bees: mean change in share at the hot feeder %+.3f, Wilcoxon P = %.2f; by sugar' % (len(rest), np.mean(d), stats.wilcoxon([x for x in d if x]).pvalue), {k: '%+.3f' % np.mean([x for x, b in zip(d, rest) if b['c'] == k]) for k in (10, 20, 30, 40)})

# 3. own fit of the authors' model: logit p = a + b*C + t*heat + g*C*heat + u0 + u1*heat, (u0, u1) normal per bee.
# Given u0 the two counts are independent, so the integral is done in two steps on tables. C is (sugar - 25%) / 10 here:
# that changes a and t, not the interaction g.
from scipy.optimize import minimize
from scipy.special import gammaln, logsumexp
X0, W0 = np.polynomial.hermite_e.hermegauss(15); W0 = np.log(W0 / W0.sum()); X1 = np.linspace(-5, 5, 121); W1 = -X1**2 / 2 + np.log((X1[1] - X1[0]) / np.sqrt(2 * np.pi))
def data(B):
    k0, n0, k1, n1 = (np.array([b[t][j] for b in B], float) for t in (0, 1) for j in (0, 1)); return np.array([b['c'] for b in B]) / 10. - 2.5, k0, n0, k1, n1
def full(q, inter, slope):
    """a, b, t, g, log s0, log s1, z(rho) from the free parameters"""
    q = list(q); g = q.pop(3) if inter else 0.; return q[:3] + [g] + q[3:] + ([] if slope else [None, None])
def nll(q, D, inter=True, slope=True):
    c, k0, n0, k1, n1 = D; a, b, t, g, l0, l1, zr = full(q, inter, slope); s0 = np.exp(min(l0, 4)); u0 = s0 * X0
    f = lambda k, n, e: k * e - n * np.logaddexp(0, e) + gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)
    A = f(k0[:, None], n0[:, None], (a + b * c)[:, None] + u0); m = (a + b * c + t + g * c)[:, None] + u0
    if slope:
        s1 = np.exp(min(l1, 4)); r = np.tanh(zr); e = m[:, :, None] + s1 * (r * X0[:, None] + np.sqrt(1 - r * r) * X1)
        A = A + logsumexp(f(k1[:, None, None], n1[:, None, None], e) + W1, axis=2)
    else: A = A + f(k1[:, None], n1[:, None], m)
    return -logsumexp(A + W0, axis=1).sum() + .5e-4 * (l0 * l0 + (zr * zr if slope else 0))   # a whisper of a prior keeps s0 = 0 and rho = -1 finite
def fit(D, inter=True, slope=True, starts=((3.5, -1.5, -.5, -.5), (4, -1.5, 1, -1.2))):
    best = None
    for s in starts:
        m = minimize(nll, list(s[:3 + inter]) + ([-1., .9, 0.] if slope else [-.5]), args=(D, inter, slope), method='BFGS', options=dict(gtol=1e-3, maxiter=200))
        if best is None or m.fun < best.fun: best = m
    return best
def wald(D, m, slope=True):
    """z of g from the curvature in all free parameters (as a Wald test does)"""
    q = m.x; n = 4; h = 2e-3; E = np.eye(len(q))[:n] * h; f = lambda d: nll(q + d, D, True, slope); H = np.array([[(f(E[r] + E[s]) - f(E[r] - E[s]) - f(E[s] - E[r]) + f(-E[r] - E[s])) / 4 / h / h for s in range(n)] for r in range(n)])
    return q[3] / np.sqrt(np.linalg.inv(H)[3, 3])
SETS = {'included': inc, 'all': everyone, 'no40': [b for s, b in bee.items() if b['ex'] == 'no' and s != 40], 'all-no40': [b for s, b in bee.items() if s != 40]}
def report(name, B, slope=True):
    D = data(B); m1 = fit(D, True, slope); m0 = fit(D, False, slope); lr = max(0, 2 * (m0.fun - m1.fun)); z = wald(D, m1, slope)
    print('%-9s %2d bees, %s | logLik %.2f AIC %.2f | interaction per 10%% sugar %+.2f, z = %.2f, P = %.3f; likelihood ratio %.2f, P = %.3f | sd %s' % (name, len(B), 'heat effect varies by bee ' if slope else 'same heat effect for every bee', -m1.fun, 2 * m1.fun + 2 * len(m1.x), m1.x[3], z, 2 * stats.norm.sf(abs(z)), lr, stats.chi2.sf(lr, 1), np.round(np.exp(m1.x[4:6 if slope else 5]), 2)), flush=True)
if '--fit' in sys.argv:
    a = sys.argv[sys.argv.index('--fit') + 1].split(','); report(a[0], SETS[a[0]], a[1] == 'slope')
