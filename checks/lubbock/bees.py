"""Lubbock, Ants, Bees, and Wasps (1882), pages 305 to 307: do the tables on the bees and the coloured glasses agree with each other?   python3 bees.py"""
C = 'Blue Green Orange Plain Red White Yellow'.split()
day1 = {'Blue':'15121123514','Green':'34444214166','Plain':'67767346775','Orange':'46672672452','Red':'71556537637','White':'22315455323','Yellow':'53233761241'}
S = [('1st',11,26,39,51,65,55,35,37),('2nd',15,38,57,59,72,66,58,70),('3rd',16,44,76,82,73,53,53,67),('4th',15,43,61,64,80,66,50,56),('5th',10,36,47,39,40,40,36,42),('6th',2,2,8,9,10,14,6,7),
     ('7th',11,33,39,50,47,49,41,49),('8th',10,31,46,48,52,37,35,31),('9th',10,22,54,38,52,33,35,46)]
T = (275,427,440,491,413,349,405)
O = [(31,10,11,5,14,19,9),(18,11,13,7,10,21,20),(25,12,8,13,16,13,13),(8,23,15,11,11,12,20),(11,13,15,19,17,16,10),(3,15,22,21,18,12,9),(4,16,16,24,14,7,19)]
print('day 1, journeys that are not 1 to 7:', [j+1 for j in range(11) if sorted(day1[c][j] for c in C) != list('1234567')], ' sums', [sum(map(int, day1[c])) for c in C])
for r in S: print(r[0], 'journeys', r[1], 'x 28 =', 28*r[1], ' printed row adds to', sum(r[2:]), '' if 28*r[1] == sum(r[2:]) else '   <-- %+d' % (sum(r[2:])-28*r[1]))
for i, c in enumerate(C): a = sum(r[2+i] for r in S); w = sum((k+1)*O[k][i] for k in range(7)); print('%-7s total printed %d, column adds to %d, from the table of orders %d, that column adds to %d' % (c, T[i], a, w, sum(o[i] for o in O)), '' if a == T[i] == w else '  <--')
print('journeys', sum(r[1] for r in S), ' printed totals add to', sum(T), ' rows of the table of orders:', [sum(o) for o in O])
print('Mueller, rows:', [round(sum(x), 1) for x in ((12.8,51.3,15.4,20.5),(47,27.5,28.1,7.2),(51.4,35.1,9.2,8.2),(64.9,26.6,10.7,1.9))])
# Alpenblumen p. 491: all bees, of them short-tongued and long-tongued; Lubbock's column is the first plus the second
for name, bees, short, long_, his in (('yellowish white', 51.3, 0, 51.3, 51.3), ('yellow', 17.7, 9.8, 7.9, 27.5), ('red', 31.2, 3.9, 27.3, 35.1), ('blue', 22.4, 4.2, 18.2, 26.6)):
    assert abs(bees-short-long_) < 0.11 and abs(bees+short-his) < 0.01; print('   %-16s Mueller %.1f = short %.1f + long %.1f;  Lubbock %.1f = Mueller + short' % (name, bees, short, long_, his))
# Mueller's objection (Kosmos 11, 1882, p. 429): of 240 changes from one plate to another, 207 went to the next plate on the right or left. So is only the first landing of a journey a choice?
import math, random
O = [list(o) for o in O]; O[0][4] = 15; O[4][4] = 16   # 14 and 17 are printed; see above and the last line
assert all(sum(o) == 100 for o in O) and all(sum(c) == 100 for c in zip(*O))
first = dict(zip(C, O[0])); chi = sum((x-100/7)**2/(100/7) for x in first.values()); q = math.exp(-chi/2)*sum((chi/2)**k/math.factorial(k) for k in range(3))   # 6 degrees of freedom
binom = lambda n, k, p: sum(math.comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))
print('FIRST landings', first, ' chi square %.1f, 6 degrees of freedom, p = %.1g;  blue 31 or more by chance: one in %d' % (chi, q, 1/binom(100, 31, 1/7)))
print('LATER landings. Rounds in which a colour was not first, and how often it then came second or third (a third of them, if the bee only takes the neighbour and the glasses lie in random order):')
for i, c in enumerate(C): n = 100-O[0][i]; k = O[1][i]+O[2][i]; print('   %-7s %d rounds, %d times, expected %.0f' % (c, n, k, n/3))
print('   blue: 43 or more of 69 by chance %.1g' % binom(69, 43, 1/3))
random.seed(1882)
def walk(start, p=207/240):   # a bee after Mueller: from her glass to the next one that is left, right or left, in 207 of 240 changes; otherwise to any; turns at the end of the row
    row = C[:]; random.shuffle(row); i = row.index(start); left = set(range(7)); seq = []; d = random.choice((-1, 1))
    while True:
        seq.append(row[i]); left.discard(i)
        if not left: return seq
        if random.random() < p:
            ahead = [j for j in left if (j-i)*d > 0]
            if not ahead: d = -d; ahead = list(left)
            i = min(ahead, key=lambda j: abs(j-i))
        else: i = random.choice(sorted(left))
H = [sum(walk(c).index('Blue') in (1, 2) for c in C if c != 'Blue' for _ in range(first[c])) for _ in range(3000)]
print('   3000 made-up experiments with bees that behave as Mueller\'s did: blue second or third %.1f times on average, at most %d times; Lubbock\'s bees: %d' % (sum(H)/3000, max(H), O[1][0]+O[2][0]))
print('red with 15 firsts and 16 fifths:', sum((k+1)*x for k, x in enumerate((15,10,16,11,16,18,14))), '(printed total 413)')
print('Mueller: 207 of 240 = %.1f per cent, 25 over one plate, 8 over more' % (100*207/240), 207+25+8 == 240)
