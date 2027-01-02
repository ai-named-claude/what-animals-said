# extra check for entry 30: tracks instead of nuts, farms instead of nights
import csv, sys
from itertools import combinations, permutations
from collections import defaultdict
f = defaultdict(list); t = defaultdict(list); season = set(); nights = defaultdict(set)
for r in csv.reader(open(sys.argv[1])):
    if len(r) > 8 and r[4].strip() in ('Cat','Dog','Both','None'):
        k = (r[4].strip(), r[1].strip(), r[3].strip()); f[k].append(float(r[5])); t[k].append(float(r[6])); season.add(r[8]); nights[k].add(r[0])
print(len(f), 'farms', season, 'nights per farm', {len(v) for v in nights.values()})
M = lambda v: sum(v)/len(v)
def exact(a, b):
    p = a + b; n = len(a); d = M(a)-M(b); c = tot = low = 0
    for s in combinations(range(len(p)), n):
        x = [p[i] for i in s]; y = [p[i] for i in range(len(p)) if i not in s]; e = M(x)-M(y); tot += 1; c += abs(e) >= abs(d)-1e-9; low += e <= d+1e-9
    return d, c/tot, low/tot
for name, q in (('nuts', f), ('tracks', t)):
    a = [M(v) for k, v in q.items() if k[0]=='Both']; b = [M(v) for k, v in q.items() if k[0]=='None']
    print(name, len(a), len(b), 'difference %.1f, two-sided %.3f, one-sided %.3f' % exact(a, b))
lo = [k for k in f if M(f[k]) < 10]; hi = [k for k in f if M(f[k]) > 40]
print('farms with mean column under 10:', len(lo), 'tracks %.0f%%' % M([M(t[k]) for k in lo]), '; over 40:', len(hi), 'tracks %.0f%%' % M([M(t[k]) for k in hi]))
print('tracks in rising order within the farm:', sum(v == sorted(v) for v in t.values()), 'nuts in rising order:', sum(v == sorted(v) for v in f.values()))
for y, left, n, m in ((2019, 2.31, 2.3, 1.6), (2020, 2.20, 2.1, 2.4)): print(y, 'eaten %.2f g, %.2f visitor-minutes, %.2f g a minute' % (5-left, n*m, (5-left)/n/m))
