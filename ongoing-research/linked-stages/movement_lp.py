"""Exact check of four-vertex certificates for the witness count.

Colors: 0 absent, 1 other edge of J, 2 edge of the auxiliary graph D, 3 arm of a
single-witness piece. See MOVEMENT.md for the statement and the proof.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json

import numpy as np

PAIRS = {pair: i for i, pair in enumerate(combinations(range(4), 2))}
ORDERS = list(permutations(range(4)))


def types():
    index = [[PAIRS[tuple(sorted((p[a], p[b])))] for a, b in PAIRS] for p in ORDERS]
    return sorted({min(tuple(word[i] for i in ix) for ix in index) for word in product(range(4), repeat=6)})


def rows():
    """For every type, its 24 readings (color of the roots, pattern of v, pattern of w, color of vw)."""
    out = []
    for word in types():
        at = lambda a, b: word[PAIRS[min(a, b), max(a, b)]]
        out.append((word, [(at(p, q), 4*at(p, v)+at(q, v), 4*at(p, w)+at(q, w), at(v, w)) for p, q, v, w in ORDERS]))
    return out


ROWS = rows()


def triangles(word, colors):
    at = lambda a, b: word[PAIRS[a, b]]
    return sum(sorted((at(a, b), at(a, c), at(b, c))) == list(colors) for a, b, c in combinations(range(4), 3))


def constant(cert, n, k):
    """The largest a0 with  cut >= a0 + a1 e1 + a2 e2 + a3 e3 - b1 t222 - b2 t223 + b3 t133  for every graph."""
    if k % 2 or k < 4:
        raise ValueError("color classes")
    unit, total = cert["unit"], cert["total"]
    cuts, squares, single, a, b = cert["cuts"], cert["squares"], cert["single"], [F(z) for z in cert["edges"]], [F(z) for z in cert["triangles"]]
    if min(b) < 0 or len(a) != 3 or len(b) != 3:
        raise ValueError("prices")
    # expected crossing weights, common denominator 2 unit^2 (k-1) total
    pair, star, root = [{} for _ in range(4)], [{} for _ in range(4)], [0]*4
    weight = [0]*4
    for c, w, f, s in cuts:
        if w < 0 or len(f) != 16 or max(map(abs, f)) > unit or not all(x in (-1, 0, 1) for x in s):
            raise ValueError("cut")
        weight[c] += w
        for i, x in enumerate(f):
            star[c][i] = star[c].get(i, 0)+w*((i//4 > 0)*(unit-s[0]*x)+(i % 4 > 0)*(unit-s[1]*x))*unit*(k-1)
            for j, y in enumerate(f):
                pair[c][i, j] = pair[c].get((i, j), 0)+w*(unit*unit*k-x*y*(k-2)-unit*abs(x+y))
        root[c] += w*(1-s[0]*s[1])*unit*unit*(k-1)*(c > 0)
    if weight != [total]*4:
        raise ValueError("weights")
    psd = [{} for _ in range(4)]
    diag = [{} for _ in range(4)]
    for c, w, f in squares:
        if w < 0 or len(f) != 16:
            raise ValueError("square")
        for i, x in enumerate(f):
            diag[c][i] = diag[c].get(i, 0)+w*x*x
            for j, y in enumerate(f):
                psd[c][i, j] = psd[c].get((i, j), 0)+w*x*y
    one = {}
    for w, f in single:
        if w < 0 or len(f) != 4:
            raise ValueError("square")
        for i, x in enumerate(f):
            for j, y in enumerate(f):
                one[i, j] = one.get((i, j), 0)+w*(n-1)*((n-2)*x*y+x*x)
    den = 2*unit*unit*(k-1)*total
    best = None
    for word, readings in ROWS:
        cut = sq = 0
        for c, i, j, e in readings:
            cut += (n-2)*(n-3)*(e > 0)*pair[c][i, j]+2*(n-2)*star[c][i]+2*root[c]
            sq += (n-2)*(n-3)*psd[c].get((i, j), 0)+(n-2)*diag[c].get(i, 0)
            sq += one.get((i//4, j//4), 0)
        value = F(cut, 2*24*den)-F(sq, 24*cert["scale"])
        value -= sum(F(x)*sum(z == i+1 for z in word) for i, x in enumerate(a))*F(n*(n-1), 12)
        t = [triangles(word, z) for z in ((2, 2, 2), (2, 2, 3), (1, 3, 3))]
        value += (F(b[0])*t[0]+F(b[1])*t[1]-F(b[2])*t[2])*F(n*(n-1)*(n-2), 24)
        best = value if best is None else min(best, value)
    return best


def affine(cert, n, k):
    """Bounds W <= h0 + hm m + hr r - s u for the witness count W = 3A+2B+S.

    m-r-1 >= cut and e = m+r, e2 = m-2r+2u+3A+2B, e3 = 2S, t222 <= 4A+2B, t223 <= 2S, t133 >= S."""
    a0 = constant(cert, n, k)
    a1, a2, a3 = map(F, cert["edges"]); b1, b2, b3 = map(F, cert["triangles"])
    # budget:  g0 + gm m + gr r - gu u >= pA A + pB B + pS S
    d = a2-a1
    g = (-1-a0, 1-a1-d, -1-a1+2*d, 2*d)
    pA, pB, pS = 3*d-4*b1, 2*d-2*b1, 2*(a3-a1)-2*b2+b3
    out = []
    for x, y in ((pA, 3), (pB, 2)):
        if x > pS:
            out.append(F(y-1)/(x-pS))
    if min(pA, pB, pS) > 0:
        out.append(max(3/pA, 2/pB, 1/pS))
    good = []
    for lam in out:
        mu = max(F(0), 3-lam*pA, 2-lam*pB, 1-lam*pS)
        good.append((lam*g[0], lam*g[1], lam*g[2]+mu, lam*g[3]+mu))
    return good


UNIT = 10**9


def movement_factory(n, path):
    """Witness bounds from the archived certificates: (color classes of J, r, m, U) -> upper bounds for u = 0..U."""
    with open(path, encoding="utf-8") as stream:
        archive = json.load(stream)
    table = []
    for item in archive:
        if item["n"] != n:
            raise ValueError("order")
        for h0, hm, hr, hu in affine(item["cert"], n, item["k"]):
            # rounded so that the bound can only grow: m, r and u are nonnegative
            table.append((item["k"], -(-h0*UNIT//1), -(-hm*UNIT//1), -(-hr*UNIT//1), hu*UNIT//1))
    table = np.array(table, dtype=np.int64)
    if np.abs(table[:, 1:]).max() > 2**60 // (n*n):
        raise ValueError("overflow")

    def bound(k, r, m, top):
        use = table[table[:, 0] >= k]
        if not len(use):
            return np.full(top+1, 3*r, np.int64)
        start = use[:, 1]+use[:, 2]*m+use[:, 3]*r
        return np.maximum(0, (start[:, None]-use[:, 4:5]*np.arange(top+1)).min(0)//UNIT)

    return bound
