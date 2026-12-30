from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb


def barriers(min_degree):
    cap = 18 - min_degree
    for s in range(9):
        size = 19 - s
        for parts in combinations_with_replacement(range(1, size - s - 1, 2), s + 3):
            if sum(parts) != size:
                continue
            sums = {0}
            for p in parts:
                sums |= {x + p for x in sums}
            cut = max(x * (size - x) for x in sums)
            if 2 * cut + min_degree * s - comb(s, 2) > 122:
                continue
            edge_bound = cap * s + sum(p * min(cap, p - 1) // 2 for p in parts)
            degree_bound = (cap * s + sum(p * min(cap, p + s - 1) for p in parts)) // 2
            if min(edge_bound, degree_bound) >= 61:
                yield s, parts


def path_branches(a, b, cap):
    yield min(a, cap, 3) * b, ()
    for d in range(4, min(a, cap) + 1):
        for j in range(b):
            m = b - 1 - j
            if not m:
                options = [(0, 0)]
            elif m == 1:
                options = [(d, r) for r in range(min(a - d, d - 1) + 1)]
            else:
                options = [(2 * m, 0)]
                options += [
                    (2 * m + r - 1, r)
                    for r in range(1, min(a - d, m * (d - 1)) + 1)
                ]
            for incident, r in options:
                rest = path_bound(a - d - r, j, d)
                yield d + incident + rest, (d, m, r, rest)


@lru_cache(None)
def path_bound(a, b, cap):
    if b == 0:
        return 0
    if min(a, cap) < 2:
        return -100
    return max(value for value, _ in path_branches(a, b, cap))


def verify_small_packings():
    witnesses = [
        (
            [(0, 1), (0, 2), (0, 3), (4, 5), (5, 6)],
            [(0, 4, 6), (1, 2, 4), (1, 3, 5), (2, 3, 6)],
        ),
        (
            [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6)],
            [(0, 2, 4), (0, 3, 6), (1, 3, 5), (1, 4, 6)],
        ),
        (
            [(0, 1), (1, 2), (2, 3), (0, 3), (4, 5)],
            [(0, 2, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6)],
        ),
        ([(0, 1), (2, 3), (4, 5)], [(0, 2, 4), (1, 3, 5), (0, 3, 6), (1, 4, 6), (2, 5, 6)]),
    ]
    for missing, triangles in witnesses:
        edges = {e for tri in triangles for e in combinations(tri, 2)}
        assert len(edges) == 3 * len(triangles) and edges.isdisjoint(missing)
    triples = [
        sorted((t + i) % 13 for t in base)
        for i in range(13)
        for base in ((0, 1, 4), (0, 2, 7))
    ]
    assert len({e for tri in triples for e in combinations(tri, 2)}) == comb(13, 2)
    assert sum(12 not in tri for tri in triples) == 20


common = [(0, (1, 1, 17)), (0, (1, 3, 15)), (1, (1, 1, 1, 15))]
assert list(barriers(10)) == common + [(8, (1,) * 11)]
assert list(barriers(9)) == common + [
    (2, (1, 1, 1, 1, 13)), (7, (1,) * 9 + (3,)), (8, (1,) * 11),
]
assert [(value, row) for value, row in path_branches(11, 8, 11) if value >= 32] == [
    (32, (7, 1, 0, 18)), (32, (7, 1, 1, 18)), (34, (8, 1, 0, 18)),
]
assert 41 * 7 + 4 * (53 - 13) > 61 * 7
assert 45 * 10 + 5 * 25 + 6 * (32 - 25) == 617
verify_small_packings()
print("PASS: complement partitions, path bounds, and explicit small packings.")
