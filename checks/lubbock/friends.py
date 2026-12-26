"""Lubbock 1875: does an ant bring more friends to a glass with many larvae than to one with two or three?   python3 friends.py
The table on page 174 of Ants, Bees, and Wasps (1882; rows 1 to 32 already in the Linnean Society's journal, 1876, "Part III") against the 25 experiments described one by one in
Appendix G (pages 397 to 400, the same in the journal). A row of the table is an ant, an experiment is a pair of ants; every result is (hours, journeys, friends)."""
from collections import Counter
T = '''1 1 7 11 - - -|2 - - - 1 6 0|3 - - - 2 13 8|4 - - - 3 24 5|5 3 38 22 1 10 3|6 2.5 32 19 - - -|7 1 5 16 - - -|8 1.5 11 21 3 23 2|9 - - - 1.5 7 3|10 1 15 13 2 21 1|11 2 32 20 1 11 1|12 5 26 10 - - -
13 - - - 5 19 1|14 - - - 3 20 4|15 2.5 41 3 2 5 0|16 1 10 16 2.5 10 2|17 4.5 53 2 4.5 40 10|18 - - - 2 20 1|19 1 11 12 - - -|20 - - - 1 6 0|21 1.5 20 15 4.5 74 27|22 - - - 1.5 25 4|23 4.5 71 7 - - -|24 - - - 2 35 4
25 2 34 3 - - -|26 1.5 35 21 2 18 0|27 2 37 9 1.5 15 0|28 1.5 9 10 2 14 0|29 2 37 5 1.5 25 3|30 1.5 9 10 2 14 0|31 2 37 5 1.5 25 3|32 2 24 7 1 7 0|33 3.5 43 17 3.5 26 1|34 1 27 28 1 18 12|35 1 14 2 1 15 9'''
R = {}
for r in T.replace('\n', '|').split('|'):
    k, *v = r.split(); v = [float(x) if x != '-' else None for x in v]; R[int(k)] = (tuple(v[:3]) if v[0] else None, tuple(v[3:]) if v[3] else None)
assert sorted(R) == list(range(1, 36))
add = lambda L: tuple(sum(x[i] for x in L) for i in range(3))
print('TABLE, printed totals (52, 678, 304) and (59.5, 545, 104); the columns add to', add([a for a, _ in R.values() if a]), add([b for _, b in R.values() if b]))
print('rows with the same six numbers:', [(a, b) for a in R for b in R if a < b and R[a] == R[b] and None not in R[a]])
# the experiments as described: hours, few (journeys, friends), many (journeys, friends); None: did not come back or not mentioned
E = {1:(1,(6,0),(7,11)), 2:(2,(13,8),None), 3:(3,(24,5),(38,22)), 4:(2.5,None,(32,19)), 5:(1,(10,3),(5,16)), 6:(1.5,(15,0),(11,21)), 7:(3,(23,4),None), 8:(1.5,(7,3),(19,6)), 9:(1,(11,1),(15,13)), 10:(2,(21,1),(32,20)),
     11:(5,(19,1),(26,10)), 12:(3,(20,4),(17,0)), 13:(1,(5,0),(10,16)), 14:(2.5,(10,2),(41,3)), 15:(4.5,(40,10),(47,1)), 16:(4.5,(20,1),(53,2)), 17:(1,(6,0),(11,12)), 18:(1.5,(25,4),(20,15)), 19:(4.5,(74,27),(71,7)), 20:(2,(35,4),(34,3)),
     21:(1.5,(15,0),(35,21)), 22:(2,(18,0),(37,9)), 23:(1.5,(25,3),(9,10)), 24:(2,(14,0),(37,5)), 25:(None,(7,0),(24,7))}
few = [((1 if n == 25 else 2 if n == 16 else h), *f) for n, (h, f, m) in E.items() if f]; many = [((2 if n == 25 else h), *m) for n, (h, f, m) in E.items() if m]   # 16: "did not return after the first 2 hours"; 25: one hour few, two hours many
first = [R[k] for k in range(1, 33)]
for name, exp, tab in (('MANY larvae', many, [a for a, _ in first if a]), ('FEW larvae', few, [b for _, b in first if b])):
    a, b = Counter(map(lambda x: tuple(map(float, x)), exp)), Counter(tab); print(name, len(exp), 'results described,', len(tab), 'in rows 1 to 32'); print('   in the table only  ', sorted((b-a).elements())); print('   described only     ', sorted((a-b).elements()))
new = [R[k] for k in (33, 34, 35)]; M, F = add(many+[a for a, _ in new]), add(few+[b for _, b in new])
print('from the descriptions, and rows 33 to 35: many', M, ' few', F)
for name, m, f in (('printed', (52, 678, 304), (59.5, 545, 104)), ('counted again', M, F)): print('%-14s friends per hour: many %.2f, few %.2f;  per 100 journeys: many %.0f, few %.0f' % (name, m[2]/m[0], f[2]/f[0], 100*m[2]/m[1], 100*f[2]/f[1]))
pairs = [(h, f, m) for h, f, m in E.values() if f and m and h]; print('experiments with both ants:', len(pairs), '; the ant with many brought more friends in', sum(m[1] > f[1] for h, f, m in pairs), ', fewer in', sum(m[1] < f[1] for h, f, m in pairs))
