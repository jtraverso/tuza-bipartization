"""Compare movement_lp.constant with a direct evaluation on random colored graphs.

For a graph on n vertices the average over its four-element sets of the number
computed for each type must equal the expected cut minus the squares minus the
priced counts, all computed here from the definitions.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import json
import random
import sys

import movement_lp as M


def direct(cert, n, k, color):
    unit, total = cert["unit"], cert["total"]
    c = lambda a, b: color[min(a, b), max(a, b)]
    cut = square = F(0)
    for p, q in permutations(range(n), 2):
        rest = [v for v in range(n) if v not in (p, q)]
        pattern = {v: 4*c(p, v)+c(q, v) for v in rest}
        for root, w, f, s in cert["cuts"]:
            if root != c(p, q):
                continue
            mean = {v: F(f[pattern[v]], unit) for v in rest}
            value = F(1-s[0]*s[1], 2) if root else F(0)
            for v in rest:
                value += (c(p, v) > 0)*(1-s[0]*mean[v])/2+(c(q, v) > 0)*(1-s[1]*mean[v])/2
            for v, w2 in combinations(rest, 2):
                if c(v, w2):
                    a, b = mean[v], mean[w2]
                    value += (1-(a*b-(1+a*b-abs(a+b))/(k-1)))/2
            cut += F(w, total)*value
        for root, w, f in cert["squares"]:
            if root == c(p, q):
                square += F(w, cert["scale"])*sum(f[pattern[v]] for v in rest)**2
    cut, square = cut/(n*(n-1)), square/(n*(n-1))
    for w, f in cert["single"]:
        square += F(w, cert["scale"])*F(sum(sum(f[c(p, v)] for v in range(n) if v != p)**2 for p in range(n)), n)
    value = cut-square-sum(F(a)*sum(x == i+1 for x in color.values()) for i, a in enumerate(cert["edges"]))
    count = lambda z: sum(tuple(sorted((c(a, b), c(a, d), c(b, d)))) == z for a, b, d in combinations(range(n), 3))
    b1, b2, b3 = map(F, cert["triangles"])
    return value+b1*count((2, 2, 2))+b2*count((2, 2, 3))-b3*count((1, 3, 3))


def averaged(cert, n, k, color):
    rows, total, seen = M.ROWS, F(0), {}
    index = {word: (word, readings) for word, readings in rows}
    try:
        for four in combinations(range(n), 4):
            word = min(tuple(color[min(x, y), max(x, y)] for x, y in ((o[a], o[b]) for a, b in M.PAIRS))
                       for o in permutations(four))
            if word not in seen:
                M.ROWS = [index[word]]
                seen[word] = M.constant(cert, n, k)
            total += seen[word]
    finally:
        M.ROWS = rows
    return total/len(list(combinations(range(n), 4)))


if __name__ == "__main__":
    rng = random.Random(7)
    archive = json.load(open(sys.argv[1], encoding="utf-8"))
    checks = 0
    for item in archive[::6]:
        for n in (5, 7):
            color = {pair: rng.choice((0, 1, 2, 3)) for pair in combinations(range(n), 2)}
            left, right = direct(item["cert"], n, item["k"], color), averaged(item["cert"], n, item["k"], color)
            if left != right:
                raise SystemExit(f"FAIL {n} {left} {right}")
            if right < M.constant(item["cert"], n, item["k"]):
                raise SystemExit("FAIL minimum")
            checks += 1
    print("PASS", checks, "types", len(M.ROWS))
