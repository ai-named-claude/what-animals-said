#!/usr/bin/env python3
"""Ducks and sawdust (entry 21): Table 3 and Table 4 of Barrett and others 2023, from the PMC file.   python3 -I ducks.py PAPER.xml
PAPER.xml: eutils efetch db=pmc id=10936311. Places: 1 sawdust nest, 2 floor beside it, 3 plastic-grass nest, 4 floor beside it, 5 floor of the waiting room, X no egg (X1: sat in nest 1)."""
import sys, re, xml.etree.ElementTree as E
from math import comb
tx = lambda e: re.sub(r"\s+", " ", "".join(e.itertext())).strip()
T = {}
for w in E.parse(sys.argv[1]).iter("table-wrap"):
    T[tx(w.find("label")).rstrip(".")] = [[tx(c) for c in tr] for tr in w.iter("tr")]
# Table 3: David's score with and without the usual correction for chance
W = {("S", "H"): 57, ("S", "A"): 64, ("H", "S"): 43, ("H", "A"): 73, ("A", "S"): 6, ("A", "H"): 11}
assert [r for r in T["Table 3"] if "57" in r and "64" in r] and [r for r in T["Table 3"] if "43" in r and "73" in r]
for name, P in (("plain", lambda a, b: W[a, b] / (W[a, b] + W[b, a])), ("corrected", lambda a, b: (W[a, b] + .5) / (W[a, b] + W[b, a] + 1))):
    w = {a: sum(P(a, b) for b in "SHA" if b != a) for a in "SHA"}; l = {a: sum(P(b, a) for b in "SHA" if b != a) for a in "SHA"}
    print("David's score,", name, {a: round(w[a] + sum(P(a, b) * w[b] for b in "SHA" if b != a) - l[a] - sum(P(b, a) * l[b] for b in "SHA" if b != a), 2) for a in "SHA"})
print("sawdust 57, hemp 43: two-sided sign test over eggs P = %.2f (eggs of one duck are not independent, so rather more)" % min(1, 2 * sum(comb(100, k) for k in range(57, 101)) / 2 ** 100))
# Table 4
rows = []; door = None
for r in T["Table 4"][2:]:
    if len(r) != 14: print("row of", len(r), r); continue
    door = r[0] or door; rows.append((door, r[1], r[2:]))
assert len(rows) == 36, len(rows)
nights = {b: [(d, x[b - 1]) for d, n, x in rows] for b in range(1, 13)}
gave_up = {}
for b, L in nights.items():
    star = next((i for i, (d, x) in enumerate(L) if "*" in x), None)
    s = " ".join(x for d, x in L); eggs = lambda M: {k: sum(1 for d, x in M if x.strip("*") == str(k)) for k in range(1, 6)}
    print("duck %2d  %s" % (b, s))
    if star is not None:
        e = eggs(L[star:]); n = len(L) - star
        print("         both doors open again from night %d (%s) on: %d nights, eggs %s" % (star + 1, L[star][0], n, {k: v for k, v in e.items() if v}))
