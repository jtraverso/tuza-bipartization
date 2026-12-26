"""Test of SWAPS.md on small random graphs.

    audit_swaps.py N [GRAPHS]

All maximum triangle packings of each graph are enumerated. For those with the
smallest sum of the squares of the free degrees, every piece abc and every
common free neighbor z of a and b must satisfy d(c)-d(z)+2 >= 0. The credit
that the verifier adds, averaged over two vertices, must be the same number.
Other maximum packings are used as a control: some must violate the inequality.
"""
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


def violations(edges, packing, size, credit):
    """Number of pairs (piece side, witness) that violate the inequality, after comparing the credit with it."""
    sides = {p for t in packing for p in combinations(t, 2)}
    color = [[0]*size for _ in range(size)]
    for a, b in edges:
        color[a][b] = color[b][a] = 1 if (a, b) in sides else 2
    degree = [row.count(2) for row in color]
    bad = 0
    for piece in packing:
        expected = [0, 0, 0]
        for i, z in product(range(3), range(size)):
            a, b, c = (piece[(i+j) % 3] for j in range(3))
            if color[a][z] == color[b][z] == 2:
                value = degree[c]-degree[z]+2
                expected[color[c][z]] += 2*size*value
                bad += value < 0
        for j in range(3):
            total = sum(credit[j]([(color[x][z], color[x][w]) for x in piece], color[z][w], size)
                        for z, w in product(range(size), repeat=2))
            V.require(total == expected[j], "credit", total, expected[j])
    return bad


def main():
    random.seed(2)
    # The credit function of the verifier itself, for one unit price at each color.
    env = V.packed.at_palette(36).__globals__
    credit = [V.with_swaps(env, 36, [int(i == j) for i in range(3)])["check"].__globals__["swap_credit"] for j in range(3)]
    chosen = control = tested = 0
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
        size = random.choice((7, 8))
        edges = {p for p in combinations(range(size), 2) if random.random() < .55}
        best, found = packings(edges, size)
        if not best:
            continue

        def spread(packing):
            sides = {p for t in packing for p in combinations(t, 2)}
            free = [sum(x in p for p in edges-sides) for x in range(size)]
            return sum(d*d for d in free)

        least = min(map(spread, found))
        good = [p for p in found if spread(p) == least]
        for packing in random.sample(good, min(5, len(good))):
            count = violations(edges, packing, size, credit)
            V.require(count == 0, "swap inequality", sorted(edges), packing)
            chosen += 1
        for packing in random.sample(found, min(5, len(found))):
            control += violations(edges, packing, size, credit) > 0
            tested += 1
    V.require(control > 0, "the control never fails")
    print("PASS chosen packings", chosen, "violations 0; other packings", tested, "with violations", control)


if __name__ == "__main__":
    main()
