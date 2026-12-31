"""Exact integer checks for the complement partitions at packing number 23."""
from itertools import combinations, combinations_with_replacement
from math import comb


def partitions(edges, degree):
    cap = 18 - degree
    for separator in range(9):
        size = 19 - separator
        for groups in combinations_with_replacement(range(1, size + 1, 2), separator + 3):
            if sum(groups) != size:
                continue
            sums = {0}
            for order in groups:
                sums |= {x + order for x in sums}
            cut = max(x * (size - x) for x in sums)
            if 2 * cut + separator * degree - comb(separator, 2) > 2 * (edges - 47):
                continue
            edge_bound = cap * separator + sum(p * min(cap, p - 1) // 2 for p in groups)
            degree_bound = (cap * separator + sum(p * min(cap, p + separator - 1) for p in groups)) // 2
            if min(edge_bound, degree_bound) >= 171 - edges:
                yield separator, groups


COMMON = [(0, (1, 1, 17)), (0, (1, 3, 15)), (1, (1, 1, 1, 15)), (2, (1, 1, 1, 1, 13))]
SIX = (6, (1,) * 8 + (5,))
SEVEN = (7, (1,) * 9 + (3,))
EIGHT = (8, (1,) * 11)
assert list(partitions(109, 8)) == COMMON + [SIX, (6, (1,) * 7 + (3, 3)), SEVEN, EIGHT]
assert list(partitions(109, 9)) == COMMON + [SIX, SEVEN, EIGHT]
assert list(partitions(109, 10)) == COMMON + [EIGHT]
assert not list(partitions(109, 11))
assert not list(partitions(110, 11))

parities = [
    sum(comb(odd, j) * comb(8 - odd, 4 - j)
        for j in range(0, 5, 2) if j <= odd and 4 - j <= 8 - odd)
    for odd in range(0, 9, 2)
]
assert parities == [70, 30, 38, 30, 70]
assert 4 * 109 > 7 * 62 and 70 * 63 - 40 * 110 == 10

# An 11-edge graph on six vertices has two edge-disjoint triangles.
pairs = tuple(combinations(range(6), 2))
mask = {pair: 1 << i for i, pair in enumerate(pairs)}
triangles = [sum(mask[pair] for pair in combinations(triple, 2)) for triple in combinations(range(6), 3)]
two = [x | y for x, y in combinations(triangles, 2) if not x & y]
checked = 0
for omitted in combinations(pairs, 4):
    graph = (1 << len(pairs)) - 1 - sum(mask[pair] for pair in omitted)
    assert any(graph & packing == packing for packing in two)
    checked += 1
assert checked == comb(15, 11)

assert 18 * 28 + 10 * 65 - 34 > 18 * 62
assert 18 * 29 + 10 * 64 - 34 > 18 * 62
assert 7 * 41 + 4 * (52 - 13) > 7 * 62
assert 10 * 45 + 6 * (52 - 19) - 26 > 10 * 62
assert 14 * 67 - 3 * 21 > 14 * 62
assert 18 * 35 + 10 * 53 - 42 > 18 * 62
assert 9 * 36 + 5 * (53 - 5) > 9 * 62
assert 14 * 40 + 8 * (53 - 10) - 34 > 14 * 62
assert 56 * 41 + 30 * 42 - 9 * 16 + 5 * 15 == 3487 > 56 * 62
print("PASS: odd-group tables, eight-color parity, and the six-vertex packing bound")
