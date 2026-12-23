"""McConnachie et al. 2018 (cows, brush): each cow compared with herself. Data: supplement S2, copied from figshare 7000526."""
import numpy as np
from itertools import product
cow = [2121, 2127, 1120, 1115, 2104, 1058, 2131, 3117, 3119, 2029]
b1 = np.array([50, 14, 32, 32, 14, 32, 23, 23, 23, 23]); feed = np.array([59, 23, 23, 14, 32, 23, 23, 32, 41, 32]); space = np.array([14, 14, 0, 7, 0, 7, 7, 0, 0, 23]); b2 = np.array([41, 23, 23, 41, 7, 23, 14, 14, 14, 23])
S = np.array(list(product((1, -1), repeat=10)))
def paired(a, b, n):
    d = a - b; p = np.mean(abs(S @ d) >= abs(d.sum())); boot = np.random.default_rng(0).choice(d, (20000, 10)).mean(1)
    print('%-22s mean difference %+5.1f kg (95%% about %+.0f to %+.0f), higher in %d, equal in %d, lower in %d cows; exact paired P = %.3f' % (n, d.mean(), *np.percentile(boot, [2.5, 97.5]), (d > 0).sum(), (d == 0).sum(), (d < 0).sum(), p))
print('medians: brush I %g, feed %g, space %g, brush II %g' % tuple(map(np.median, (b1, feed, space, b2))))
paired(b1, feed, 'brush I - feed'); paired(b1, space, 'brush I - space'); paired(b2, space, 'brush II - space (two cows cut short)'); paired(feed, space, 'feed - space'); paired(b1, b2, 'brush I - brush II')
