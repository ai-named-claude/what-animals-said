"""Lubbock, Ants, Bees, and Wasps (1882), pages 188 to 198: ants (and their pupae) under coloured glass. Do the tables add up?   python3 ants.py"""
import math
G = 'GYRV VGYR RVGY YRVG'.split()*3
N = [(50,40,80,0),(0,20,40,100),(60,0,50,50),(50,70,1,40),(30,30,100,0),(0,14,5,140),(50,0,40,70),(40,50,1,70),(60,35,65,0),(1,50,40,70),(50,2,50,60),(35,55,0,70)]
S = {c: sum(n[g.index(c)] for g, n in zip(G, N)) for c in 'RGYV'}
print('p. 188: 12 counts, 170 ants:', S, '(printed 890, 544, 495, 5)', ' ants per count:', [sum(n) for n in N])
L = 'yyyyyyggryryyrggyyrryyyryrrrryrg' + 'ryryrryr'
print('p. 191: 40 choices for the pupae:', len(L), {c: L.count(c) for c in 'yrg'}, '(printed 19, 16, 5)')
gl, so = (0,0,0,2,0,2,0,2,3,0), (40,80,100,80,50,70,60,40,90,100)
print('p. 195: glass', sum(gl), 'solution', sum(so), '(printed 9, 710)')
A = [(0,18,2),(0,6,14),(6,3,11),(0,5,18),(6,4,10),(0,19,1),(0,0,20),(4,15,1),(2,4,14),(0,4,16),(0,3,17)]
print('p. 196: columns', [sum(x) for x in zip(*A)], '(printed 18, 81, 124); rows with 20 pupae:', [sum(r) for r in A])
def queen(T, name, printed):
    q = [t[0] for t in T]; a = sum(t[1] for t in T); b = sum(t[2] for t in T); print(name, 'glass', a, 'porcelain', b, printed, ' rows:', [t[1]+t[2] for t in T])
    w = [(t[1] if t[0] == 'g' else t[2], t[2] if t[0] == 'g' else t[1]) for t in T]; n = len(T); more = sum(x > y for x, y in w); less = sum(x < y for x, y in w)
    p = sum(math.comb(more+less, k) for k in range(more, more+less+1))/2**(more+less)
    print('   queen under glass', q.count('g'), 'times, porcelain', q.count('p'), '; pupae on her side', sum(x for x, _ in w), 'of', a+b, '; more pupae with her', more, 'fewer', less, 'equal', n-more-less, ' chance of that many by coin tossing %.4f' % p)
queen(list(zip('gpgggggggpgpgpgpggpp', (5,0,0,6,6,3,10,4,1,0,10,4,7,4,4,0,10,8,7,1), (2,7,7,2,2,7,0,6,0,10,0,6,3,6,6,10,0,2,3,9))), 'p. 197, red:', '(printed 90, 88)')
Q, g, p = 'pppgpgpppgppgpgggpp', [8,2,8,5,3,8,6,0,0,5,8,3,10,0,10,7,10,1,0], [2,8,2,5,8,3,5,7,10,5,2,7,0,10,0,3,0,9,10]
queen(list(zip(Q, g, p)), 'p. 198, yellow, as in the book:', '(printed 98, 92)')
g[9], p[9] = 9, 1   # the tenth row in the first printing, Journal of the Linnean Society, Zoology 14 (1878), p. 289
queen(list(zip(Q, g, p)), 'p. 198, yellow, tenth row as in the journal of 1878:', '(printed 98, 92)')
print('p. 197, ninth trial with red glass: one pupa under it with the queen, none under the porcelain, but most of them under a third roof of violet glass. Counted against everything outside her own roof, the decided trials with the 1878 row are 28 to 10, not 29 to 9.')
