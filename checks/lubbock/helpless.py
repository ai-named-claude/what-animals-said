"""Lubbock, Ants, Bees, and Wasps (1882), pages 107 to 118: friends and strangers, chloroformed or drunk, laid down near the nest.   python3 helpless.py
Table of page 118: day, friends (to the nest, to the water, left lying), strangers (the same). Lists of pages 112 to 117: f friend, s stranger, n nest, w water."""
import math
CH = [('Sept 10',(0,0,4),(0,4,0)), ('14',(0,4,0),(2,2,0)), ('15',(1,1,0),(0,2,2)), ('29',(0,5,0),(0,4,0)), ('Oct 2',(0,5,0),(1,4,0)), ('6',(0,5,0),(0,4,0))]
IN = [('Nov 20',(3,2,0),(0,5,1)), ('22',(2,0,2),(0,8,0)), ('Dec 1',(7,2,0),(3,6,0)), ('8',(16,5,0),(3,15,0)), ('Jan 15',(0,0,4),(0,3,1)), ('17',(4,0,0),(3,6,0))]
LIST = {'Nov 20':'fn sw sw fw sw sw sw fn fw fn', '22':'sw sw sw sw sw sw sw fn sw fn', 'Dec 1':'sw sw fn sn sn sw sn sn fw sw sw fn fn fn sw fw fn', '8':'fn fn fn fn fw sw sw sn sn sn fw sw fn fn fn fn fn sw sw sn sw sw sw sw fn sw sw fw sw fw fw fn sw sw fn sw fn fn',
        'Jan 15':'sw sw sw', '17':'fn sw fn sw fn sn sw sw sn sn fn sw sw'}
def fisher(a, b, c, d):
    n = a+b+c+d; h = lambda x: math.comb(a+b, x)*math.comb(c+d, a+c-x)/math.comb(n, a+c); p = h(a); return sum(h(x) for x in range(max(0, a+c-c-d), min(a+b, a+c)+1) if h(x) <= p*(1+1e-9))
def total(T): return [tuple(sum(r[k][i] for r in T) for i in range(3)) for k in (1, 2)]
for name, T, said in (('chloroformed', CH, '(1, 20, 4) (3, 20, 2)'), ('drunk', IN, 'text p. 117: friends 32 nest, 9 water; strangers 9 nest, 43 water'), ('drunk, the last four days', IN[2:], '(27, 7, 4) (2, 30, 1)')):
    f, s = total(T); print('%-26s friends %s strangers %s   printed: %s   nest or water, chance (Fisher, two sides): %.2g' % (name, f, s, said, fisher(f[0], f[1], s[0], s[1])))
F = [0, 0]; S = [0, 0]
for d, f, s in IN:
    L = LIST[d].split(); a = [L.count(x) for x in ('fn', 'fw', 'sn', 'sw')]; F[0] += a[0]; F[1] += a[1]; S[0] += a[2]; S[1] += a[3]
    print('   %-7s list: friends %d nest %d water, strangers %d nest %d water' % (d, *a), '' if (a[0], a[1], a[2], a[3]) == (f[0], f[1], s[0], s[1]) else '   <-- table: %d %d, %d %d' % (f[0], f[1], s[0], s[1]))
print('from the lists: friends', F, 'strangers', S, ' chance %.2g' % fisher(F[0], F[1], S[0], S[1]))
