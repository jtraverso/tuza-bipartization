"""Test of SWAPS.md on small random graphs.

    audit_swaps.py N [GRAPHS]

All maximum triangle packings of each graph are enumerated, and for each one
the potential S-3C. For a packing with the smallest potential:

1. For every replacement of a piece abc by abz the change of the potential is
   4s-3p, computed from the two packings, and it is not negative.
2. Some pieces are opened and one side of each is reserved. The average of the
   credit of the verifier over the other pieces is the sum of 4s-3p read in the
   graph without the reserved sides. It is at least -3 sum r(x)h(x).
3. The averages of h and h^2 over the five-vertex types are the true ones, and
   the charge of a random matrix covers the loss.

Other maximum packings are used as a control: some must violate 1.
"""
from fractions import Fraction
from itertools import combinations, product
import random
import sys

import verify_linked as V


def packings(edges, size):
    """Every maximum set of edge-disjoint triangles."""
    triangles = [t for t in combinations(range(size), 3) if all(p in edges for p in combinations(t, 2))]
    best, found = 0, []

    def grow(start, used, chosen):
        nonlocal best, found
        if len(chosen) > best:
            best, found = len(chosen), []
        if len(chosen) == best:
            found.append(tuple(chosen))
        for i in range(start, len(triangles)):
            if best > len(chosen)+len(triangles)-i:
                return
            sides = set(combinations(triangles[i], 2))
            if not sides & used:
                grow(i+1, used | sides, [*chosen, triangles[i]])

    grow(0, frozenset(), [])
    return best, found


def coloring(edges, packing, size):
    sides = {p for t in packing for p in combinations(t, 2)}
    color = [[0]*size for _ in range(size)]
    for a, b in edges:
        color[a][b] = color[b][a] = 1 if (a, b) in sides else 2
    return color


def potential(color, size):
    squares = sum(row.count(2)**2 for row in color)
    witnesses = sum(color[a][b] == 1 and color[a][z] == color[b][z] == 2
                    for a, b in combinations(range(size), 2) for z in range(size))
    return squares-3*witnesses


def replacements(color, pieces, size):
    for piece in pieces:
        for i, z in product(range(3), range(size)):
            a, b, c = (piece[(i+j) % 3] for j in range(3))
            if color[a][z] == color[b][z] == 2:
                yield piece, a, b, c, z


def change(color, a, b, c, z, size):
    """4s-3p, the formula of SWAPS.md for the change of the potential when abz replaces abc."""
    free = [x == 2 for x in color[c]], [x == 2 for x in color[z]]
    there = [x > 0 for x in color[c]], [x > 0 for x in color[z]]
    s = sum(free[0])-sum(free[1])+2
    p = 2-2*there[0][z]
    for w in range(size):
        p += sum(color[x][w] == 2 for x in (a, b))*(there[0][w]-there[1][w])
        p += (free[0][w]-free[1][w])*sum(color[x][w] > 0 for x in (a, b))
    return 4*s-3*p


def credits(color, pieces, size, credit):
    """The credits of the verifier, averaged so that every replacement counts once."""
    total = Fraction(sum(credit([(color[x][z], color[x][w]) for x in piece], color[z][w], size)
                         for piece in pieces for z, w in product(range(size), repeat=2)), 2*size)
    V.require(total == sum(change(color, a, b, c, z, size) for _, a, b, c, z in replacements(color, pieces, size)), "credit")
    return total


def main():
    random.seed(2)
    order = V.n
    # The credit function of the verifier itself, for price one.
    credit = V.with_swaps(V.packed.at_palette(36).__globals__, 36, 1)["check"].__globals__["swap_credit"]
    words, orders = V.universe()
    index = {tuple(word[z] for z in o): i for i, word in enumerate(words) for o in orders}
    chosen = control = tested = opened = losing = 0
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
        size = random.choice((7, 8, 9))
        edges = {p for p in combinations(range(size), 2) if random.random() < random.choice((.5, .6, .7))}
        best, found = packings(edges, size)
        if not best:
            continue
        found = random.sample(found, min(len(found), 400)) if size == 9 else found
        value = {p: potential(coloring(edges, p, size), size) for p in found}
        # The smallest potential among all the maximum packings, reached by single replacements from the best one found.
        packing = min(found, key=value.get)
        while True:
            color, now = coloring(edges, packing, size), None
            for piece, a, b, c, z in replacements(color, packing, size):
                other = tuple(t for t in packing if t != piece)+(tuple(sorted((a, b, z))),)
                step = potential(coloring(edges, other, size), size)-potential(color, size)
                V.require(step == change(color, a, b, c, z, size), "change of the potential", step)
                now = other if step < 0 else now
            if now is None:
                break
            packing = now
        chosen += 1
        V.require(credits(color, packing, size, credit) >= 0, "chosen packing")
        for other in random.sample(found, min(5, len(found))):
            col = coloring(edges, other, size)
            control += any(change(col, a, b, c, z, size) < 0 for _, a, b, c, z in replacements(col, other, size))
            tested += 1
        # The averages of h and h^2 over the types, with the counts of the order of this graph.
        V.n, V.N = size, size*size
        V.losses.cache_clear()
        table = V.losses()
        for t in range(min(4, best)):
            some = random.sample(packing, t)
            sides = {random.choice(list(combinations(p, 2))) for p in some}
            col = [row[:] for row in color]
            for a, b in sides:
                col[a][b] = col[b][a] = 0
            r = [sum(x in p for p in sides) for x in range(size)]
            h = [sum((col[x][a], col[x][b], col[a][b]) in ((2, 2, 1), (1, 2, 2)) for a, b in product(range(size), repeat=2))
                 for x in range(size)]
            left = credits(col, [p for p in packing if p not in some], size, credit)
            loss = sum(x*y for x, y in zip(r, h))
            V.require(left >= -3*loss, "loss", left, loss)
            opened, losing = opened+1, losing+(left < 0)
            types = [index[tuple(col[a][b] for a, b in combinations(five, 2))] for five in combinations(range(size), 5)]
            square, mean = (Fraction(sum(table[T][k] for T in types), 120*len(types)) for k in (0, 1))
            V.require(square*size == sum(x*x for x in h) and mean*size == (size-1)**2*sum(h), "averages of h")
            # A random matrix L L^T, with integer entries and the off-diagonal entry -q.
            while True:
                L = [[random.randint(-9, 9) for _ in range(3)] for _ in range(3)]
                P = [[sum(x*y for x, y in zip(a, b)) for b in L] for a in L]
                if P[0][2] <= 0:
                    break
            prices, charge = V.swap_terms([-P[0][2], P[0][0], P[0][1], P[1][1], P[1][2], P[2][2]])
            total = sum(Fraction(prices[T]) for T in types)/len(types)*size**4-sum(a*b for a, b in zip(charge, (1, t, t*t+t)))
            V.require(-P[0][2]*2*left >= total, "charge")
    V.require(control > 0 and losing > 0, "the controls never fail")
    print("PASS", order, "chosen packings", chosen, "other packings", tested, "violating", control,
          "openings", opened, "with loss", losing)


if __name__ == "__main__":
    main()
