"""Exact bounds W <= h0 + hm m + hr r + hu u + sum_j price_j D_j on the witness count.

D_j is the proportion of four-vertex sets of the terminal graph J_u that induce
the j-th colored graph (0 absent, 1 present and not free, 2 free). The proof is
in WITNESS-CUT.md. The numbers of each cut are small int64 values and the sums
are Python integers.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import ceil

import numpy as np

PAIRS = list(combinations(range(4), 2))
INDEX = {p: i for i, p in enumerate(PAIRS)} | {(b, a): i for i, (a, b) in enumerate(PAIRS)}
ORDERS = [tuple(INDEX[p[a], p[b]] for a, b in PAIRS) for p in permutations(range(4))]
TRIPLES = [(INDEX[a, b], INDEX[a, c], INDEX[b, c]) for a, b, c in combinations(range(4), 3)]
# 0 absent, 1 other edge, 2 free edge after the last round, 3 arm of a one-witness piece,
# 4 reserved side of an opened piece, 5 side of D of a retained piece
STAGE = (0, 1, 2, 1, 0, 1)
UNIT = 10


@lru_cache(None)
def types():
    """Color words of the types, their images at the terminal stage, and the 24 readings (type,c,pv qv,pw qw,vw)."""
    words = np.array(list(product(range(6), repeat=6)), np.int64)
    place = 6**np.arange(5, -1, -1)
    code = words@place
    best = np.min([words[:, order]@place for order in ORDERS], axis=0)
    words = words[code == best]
    free = np.zeros(len(words), bool)
    for t in TRIPLES:
        free |= (words[:, t] == 2).all(1)
    words = words[~free]
    small = [tuple(w) for w in np.array(STAGE)[words]]
    names = sorted({min(tuple(w[i] for i in order) for order in ORDERS) for w in small})
    image = np.array([names.index(min(tuple(w[i] for i in order) for order in ORDERS)) for w in small])
    rows = []
    for p, q, v, w in permutations(range(4)):
        at = lambda a, b: words[:, INDEX[a, b]]
        rows.append(np.stack([np.arange(len(words)), at(p, q), 6*at(p, v)+at(q, v), 6*at(p, w)+at(q, w), at(v, w)]))
    return words, names, image, np.concatenate(rows, axis=1)


def triangles(words, test):
    return sum(np.array([test(sorted(t)) for t in words[:, list(z)].tolist()], np.int64) for z in TRIPLES)


@lru_cache(None)
def counts():
    words = types()[0]
    marked = {2, 5}
    return ([(words == c).sum(1) for c in range(6)],
            [triangles(words, lambda z: set(z) <= marked),
             triangles(words, lambda z: 3 in z and sum(c in marked for c in z) == 2),
             triangles(words, lambda z: z == [1, 3, 3])])


def values(cert, n, k):
    """The certified combination at every type, multiplied by the denominator returned next, and the weight theta."""
    words, _, image, (T, C, I, J, E) = types()
    den, size = cert["den"], cert["size"]
    if k % 2 or k < 4 or den <= 0:
        raise ValueError("certificate")
    # Everything is multiplied by 48 (k-1) UNIT^2 size^2 den.
    common = 48*(k-1)*UNIT**2*size**2
    total = np.zeros(len(words), object)
    here = [np.nonzero(C == c)[0] for c in range(6)]
    theta = [0]*6
    for c, weight, f, s in cert["cuts"]:
        if type(weight) is not int or weight < 0 or len(f) != 36 or max(map(abs, f)) > UNIT or any(x not in (-1, 0, 1) for x in s):
            raise ValueError("cut")
        theta[c] += weight
        M, f = here[c], np.array(f, np.int64)
        a, b = f[I[M]], f[J[M]]
        phi = (k-1)*a*b-(UNIT**2+a*b-UNIT*abs(a+b))
        full = (k-1)*UNIT**2
        value = (n-2)*(n-3)//2*(E[M] > 0)*(full-phi)
        value = value+(n-2)*(k-1)*UNIT*((I[M]//6 > 0)*(UNIT-s[0]*a)+(I[M] % 6 > 0)*(UNIT-s[1]*a))
        value = value+(c > 0)*full*(1-s[0]*s[1])
        part = np.zeros(len(words), np.int64)
        np.add.at(part, T[M], value)
        total += weight*size**2*part.astype(object)
    if len(set(theta)) != 1:
        raise ValueError("each root color needs the same total weight")
    scale = 2*(k-1)*UNIT**2
    for c, weight, g in cert["squares"]:
        if type(weight) is not int or weight < 0 or len(g) != 36 or max(map(abs, g)) > size:
            raise ValueError("square")
        M, g = here[c], np.array(g, np.int64)
        part = np.zeros(len(words), np.int64)
        np.add.at(part, T[M], (n-2)*((n-3)*g[I[M]]*g[J[M]]+g[I[M]]**2))
        total -= weight*scale*part.astype(object)
    for weight, g in cert["single"]:
        if type(weight) is not int or weight < 0 or len(g) != 6 or max(map(abs, g)) > size:
            raise ValueError("single square")
        g = np.array(g, np.int64)
        part = np.zeros(len(words), np.int64)
        np.add.at(part, T, (n-1)*((n-2)*g[I//6]*g[J//6]+g[I//6]**2))
        total -= weight*scale*part.astype(object)
    # Prices of the counts. C(n,2)/6 and C(n,3)/4 have denominators 12 and 24.
    eps, tau = counts()
    for color, a in zip((3, 4, 5), cert["edges"]):
        total -= a*(common//12)*n*(n-1)*eps[color].astype(object)
    for t, b, sign in zip(tau, cert["triangles"], (1, 1, -1)):
        if type(b) is not int or b < 0:
            raise ValueError("triangle price")
        total += sign*b*(common//24)*n*(n-1)*(n-2)*t.astype(object)
    price = np.array(cert["prices"], object)
    if len(price) != len(types()[1]):
        raise ValueError("prices")
    total += common*price[image]
    return total, common*den, theta[0]


def constant(cert, n, k):
    """Minimum over the types of the certified combination, as a fraction."""
    total, denominator, theta = values(cert, n, k)
    return F(min(total), denominator), theta


def affine(cert, n, k):
    """Coefficients (h0, hm, hr, hu) and the prices of W <= h0+hm m+hr r+hu u+sum price D."""
    a0, theta = constant(cert, n, k)
    den = cert["den"]
    a3, a4, a5 = (F(x, den) for x in cert["edges"])
    b1, b2, b3 = (F(x, den) for x in cert["triangles"])
    theta = F(theta, den)
    nu = max(0, 3-(3*a5-4*b1), 2-(2*a5-2*b1), 1-(2*a3-2*b2+b3))
    return (-theta-a0, theta, nu-theta, -a4-nu), [F(x, den) for x in cert["prices"]]
