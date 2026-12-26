"""Lubbock, Ants, Bees, and Wasps (1882), pages 164 to 171, 382, 388 to 396: do ants that come after a finder know the way, or do they smell it?   python3 bridges.py
(to the larvae, over the paper that smells of the finder to the empty glass, straight on)"""
B = [('Nov 7, first ant', 21, (1, 15, 5)), ('second ant', 19, (2, 8, 9)), ('third ant', 13, (0, 7, 6)), ('Jan 2 to 24, journal 1876', 39, (8, 21, 10)), ('figure 4', 17, (0, 17, 0)), ('figure 5', 41, (14, 27, 0))]
assert all(n == sum(x) for _, n, x in B); t = [sum(x[i] for _, _, x in B) for i in range(3)]
print('all:', sum(n for _, n, _ in B), 'ants (printed 150); larvae %d (printed 21), empty glass %d (printed 95), straight on %d' % tuple(t))
print('first four:', sum(n for _, n, _ in B[:4]), [sum(x[i] for _, _, x in B[:4]) for i in range(3)], '(book: 92; 11, 51, 30, with the words "thus altogether" put before January; the book then gives January 56 ants: 10, 26, 20 =', 10+26+20, ')')
# Appendix F, every ant with its time; '?' = the page can be read in two ways
F = 'm ? m l m | m | l l l m m m m m l l l l m l l m m | l m m | m m m l | l l m m l m | m m m m | m m m l m m m'.replace('|', '').split()
print('Appendix F, counted: larvae', F.count('l'), 'empty glass', F.count('m'), 'unclear', F.count('?'), '(text: 14, 27; one of the ants to the larvae is the later No. 3)')
A = [4,4,0,0,5,2,2,5,1,0,3,4,6,0,5,6,8,2,0,4, 0,3,2,0,0,2,0,3,3,5,0,3,7,5,0,3,1,2,0]; print('page 170: friends that came out with her', 10+8+sum(A), '(printed: more than 120); of them 5 found the larvae, 3 more by accident')
J = [(27,19,8), (29,17,12), (30,16,14), (26,23,3), (45,29,16)]; assert all(a == b+c for a, b, c in J); print('page 382:', [sum(x) for x in zip(*J)], '(printed 156, 103, 53)')
