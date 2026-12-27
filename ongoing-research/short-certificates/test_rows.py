"""Compare every kind of row with a direct count on random graphs with 9 vertices."""
import random
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, perm

import numpy as np

import verify_short as V

n = 9
rng = random.Random(5)
IMAGE = {}
for i, mask in enumerate(V.GRAPHS):
    for p in permutations(range(V.Q)):
        image = 0
        for (a, b), j in V.BIT.items():
            if mask >> j & 1:
                image |= 1 << V.bit(p[a], p[b])
        IMAGE[image] = i

for trial in range(3):
    M = [[0]*n for _ in range(n)]
    for a, b in combinations(range(n), 2):
        M[a][b] = M[b][a] = int(rng.random() < (.4, .6, .8)[trial])
    density = [0]*V.SIZE
    for S in combinations(range(n), V.Q):
        density[IMAGE[sum(M[S[a]][S[b]] << i for (a, b), i in V.BIT.items())]] += 1
    mean = lambda row: Fraction(sum(int(x)*c for x, c in zip(row, density)), comb(n, V.Q))
    e = sum(map(sum, M))//2
    assert mean(V.EDGES) == Fraction(e*comb(V.Q, 2), comb(n, 2))
    rows, masses = V.edge_rows(n)
    assert all(mean(row) == 2*e*mean(mass) for row, mass in zip(rows, masses))
    best = lambda S: max(-sum(M[a][b]*x*y for (a, x), (b, y) in combinations(zip(S, (1, *z)), 2))
                         for z in product((-1, 1), repeat=len(S)-1)) if S else 0
    for size in (6, 7):
        parts = [(S, [v for v in range(n) if v not in S]) for S in combinations(range(n), size)]    # one block and the rest
        row, scale = V.block_cut_row(n, size)
        assert mean(row) == scale*Fraction(sum(best(S)+best(T) for S, T in parts), len(parts))
    rcode = lambda R: sum(M[x][y] << i for i, (x, y) in enumerate(combinations(R, 2)))
    for _ in range(3):
        R = rng.sample(range(n), 5)
        root, width = rcode(R), rng.choice((6, 8, 10))
        signs, sides = [rng.choice((-1, 1)) for _ in R], [rng.choice((-1, 0, 1)) for _ in range(32)]
        row, mass = V.cut_row(n, width, root, signs, sides)
        total = count = 0
        for R in permutations(range(n), 5):
            if rcode(R) != root:
                continue
            count += 1
            f = {v: sides[sum(M[v][x] << j for j, x in enumerate(R))] for v in range(n) if v not in R}
            sign = dict(zip(R, signs))
            total += sum(M[x][y]*sign[x]*sign[y] for x, y in combinations(R, 2))
            total += sum(M[x][v]*sign[x]*f[v] for x in R for v in f)
            total += sum(M[v][w]*(f[v]*f[w]-Fraction(1+f[v]*f[w]-abs(f[v]+f[w]), width-1)) for v, w in combinations(f, 2))
        ratio = Fraction(perm(V.Q, 5), perm(n, 5))
        assert mean(mass) == count*ratio and mean(row) == 2*(width-1)*total*ratio
    for shape, (k, s) in enumerate(V.SHAPES):
        table, size = V.flags(k, s)
        root, x = rcode(rng.sample(range(n), k)), [rng.randint(-9, 9) for _ in range(size)]
        total = 0
        for R in permutations(range(n), k):
            if rcode(R) != root:
                continue
            value = 0
            for S in combinations([v for v in range(n) if v not in R], s):
                code = sum(M[v][y] << (k*i+j) for i, v in enumerate(S) for j, y in enumerate(R))
                code += sum(M[a][b] << (k*s+i) for i, (a, b) in enumerate(combinations(S, 2)))
                value += x[table[code]]
            total += value**2
        scale = V.lcm(*(pairs for *_, pairs in V.square_slice(k, s, root)))
        assert mean(V.square_row(n, shape, root, x)) == Fraction(scale*total*perm(V.Q, k), perm(n, k)*comb(n-k, s))
print("rows agree with direct counts")
