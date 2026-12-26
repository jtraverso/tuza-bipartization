"""Compare witness_cut.values with a direct evaluation on random six-colored graphs.

The average over the four-element sets of the numbers of their types must equal
the expected cuts minus the squares plus the priced counts, computed here from
the definitions. The argument is the archive of an order that uses these bounds.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import gzip
import json
import random
import sys

import witness_cut as M


def direct(cert, n, k, color, names):
    c = lambda a, b: color[min(a, b), max(a, b)]
    den, size, value = cert["den"], cert["size"], F(0)
    for p, q in permutations(range(n), 2):
        rest = [v for v in range(n) if v not in (p, q)]
        pattern = {v: 6*c(p, v)+c(q, v) for v in rest}
        for root, w, f, s in cert["cuts"]:
            if root != c(p, q):
                continue
            mean = {v: F(f[pattern[v]], M.UNIT) for v in rest}
            cut = F(1-s[0]*s[1], 2) if root else F(0)
            for v in rest:
                cut += (c(p, v) > 0)*(1-s[0]*mean[v])/2+(c(q, v) > 0)*(1-s[1]*mean[v])/2
            for v, x in combinations(rest, 2):
                if c(v, x):
                    a, b = mean[v], mean[x]
                    cut += (1-(a*b-(1+a*b-abs(a+b))/(k-1)))/2
            value += F(w, den)*cut/(n*(n-1))
        for root, w, g in cert["squares"]:
            if root == c(p, q):
                value -= F(w, den*size**2)*sum(g[pattern[v]] for v in rest)**2/(n*(n-1))
    for w, g in cert["single"]:
        value -= F(w, den*size**2)*F(sum(sum(g[c(p, v)] for v in range(n) if v != p)**2 for p in range(n)), n)
    for i, a in zip((3, 4, 5), cert["edges"]):
        value -= F(a, den)*sum(x == i for x in color.values())
    triples = [sorted((c(a, b), c(a, d), c(b, d))) for a, b, d in combinations(range(n), 3)]
    marked = [sum(x in (2, 5) for x in t) for t in triples]
    b1, b2, b3 = (F(b, den) for b in cert["triangles"])
    value += b1*sum(x == 3 for x in marked)
    value += b2*sum(x == 2 and 3 in t for x, t in zip(marked, triples))
    value -= b3*sum(t == [1, 3, 3] for t in triples)
    fours = list(combinations(range(n), 4))
    for four in fours:
        word = [M.STAGE[c(four[a], four[b])] for a, b in M.PAIRS]
        value += F(cert["prices"][names.index(min(tuple(word[i] for i in o) for o in M.ORDERS))], den*len(fours))
    return value


def averaged(cert, n, k, color):
    total, denominator, _ = M.values(cert, n, k)
    place = {tuple(w): i for i, w in enumerate(M.types()[0].tolist())}
    fours = list(combinations(range(n), 4))
    found = 0
    for four in fours:
        word = [color[four[a], four[b]] for a, b in M.PAIRS]
        found += total[next(place[w] for w in (tuple(word[i] for i in o) for o in M.ORDERS) if w in place)]
    return F(found, denominator*len(fours))


if __name__ == "__main__":
    rng = random.Random(11)
    archive = json.load(gzip.open(sys.argv[1], "rt", encoding="utf-8"))[2]
    names, checks = M.types()[1], 0
    for cert in archive[:4]:
        for n in (5, 6):
            color = {}
            for a, b in combinations(range(n), 2):
                free = any(color[x, a] == 2 == color[x, b] for x in range(a)) if a else False
                free = free or any(color.get((a, x)) == 2 == color.get((x, b)) for x in range(a+1, b))
                color[a, b] = rng.choice((0, 1, 3, 4, 5) if free else range(6))
            # Remove the remaining triangles of color 2.
            for a, b, d in combinations(range(n), 3):
                if color[a, b] == color[a, d] == color[b, d] == 2:
                    color[a, b] = 1
            if direct(cert, n, cert["k"], color, names) != averaged(cert, n, cert["k"], color):
                raise SystemExit("FAIL")
            checks += 1
    print("PASS", checks, "types", len(M.types()[0]))
