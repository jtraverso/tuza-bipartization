from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path


def odd_groups(n):
    for s in range((n - 3) // 2 + 1):
        size = n - s
        for parts in combinations_with_replacement(range(1, size - s - 1, 2), s + 3):
            if sum(parts) != size:
                continue
            sums = {0}
            for p in parts:
                sums |= {x + p for x in sums}
            yield s, parts, size, sums


def edge_bound(s, parts, cap):
    from_edges = cap * s + sum(p * min(cap, p - 1) // 2 for p in parts)
    from_degrees = (cap * s + sum(p * min(cap, p + s - 1) for p in parts)) // 2
    return min(from_edges, from_degrees)


def barriers(min_degree):
    for s, parts, size, sums in odd_groups(19):
        cut = max(x * (size - x) for x in sums)
        if 2 * cut + min_degree * s - comb(s, 2) <= 122 and edge_bound(s, parts, 18-min_degree) >= 61:
            yield s, parts


def verify_universal_cases():
    for s, parts, size, sums in odd_groups(17):
        cut = max(x * (size - x) for x in sums)
        assert 2 * cut + 8 * s - comb(s, 2) > 86 or edge_bound(s, parts, 8) < 61
    for s, parts, size, sums in odd_groups(15):
        cut = max(x * (size - x) + 3 * max(x, size - x) for x in sums)
        for degree in range(10, 17):
            assert 2 * cut + 9 * s - comb(s, 2) + degree > 122 or edge_bound(s, parts, 8) < 43+degree
    for degree in (9, 11, 13, 15):
        assert 15 * (75-degree) > 28 * (40-(degree+1)//2)
    assert 15 * 59 > 28 * 31
    mismatch = [
        sum(comb(t, j) * comb(8-t, 3-j) for j in (1, 3) if j <= t and 3-j <= 8-t)
        for t in (2, 4, 6)
    ]
    assert mismatch == [30, 28, 26] and min(min(v, 56-v) for v in mismatch) > 22
    for degree in (8, 10, 12, 14):
        k = 40 - degree // 2
        budget = 2 * (degree-5)
        bounds = [
            D for D in range(33)
            if D % 2 == k % 2 and 0 <= 21*k - 10*(75-degree) - 5*D <= budget
        ]
        if degree in (8, 14):
            assert 8*max(bounds) < 2*(75-degree)
        else:
            low, high = bounds
            assert (8*high-2*(75-degree))//(high-low) == (3 if degree == 10 else 1)
            assert 21*k - 10*(75-degree) - 5*low == budget
            assert (3*high-k) % 3 != 0
    assert all(10*(75+t)+5*24 > 21*40 for t in (1, 2))


def verify_degree_eight_reductions():
    retained = []
    for s, parts, size, sums in odd_groups(17):
        cut = max(x * (size - x) + max(18, 2 * max(x, size - x) + s) for x in sums)
        if 2 * cut + 6 * s - comb(s, 2) <= 122 and edge_bound(s, parts, 10) >= 61:
            retained.append((s, parts))
    assert retained == [(0, (1, 1, 15)), (6, (1,) * 8 + (3,)), (7, (1,) * 10)]
    assert 15 * (75 - 7) > 28 * (40 - 4)
    assert 56 * 37 - 30 * 69 == 2
    assert 21 * 37 - 10 * 69 - 5 * 18 < 0 and 8 * 17 < 138
    assert 14 - 8 >= 6 and 34 - 3 * 9 > 0
    assert 14 * 40 + 8 * 43 - 33 > 14 * 61
    assert 7 * 41 + 4 * (54 - 17) > 7 * 61
    assert 49 * (37 + 6) + 27 * 33 > 49 * 61
    assert 35 + 29 > 61 and 28 < 29 and 5 + 5 + 5 * 3 < 29
    assert 10 * 63 + 6 - 4 * 5 > 10 * 61
    assert 110 - (comb(13, 2) - 6) == 38 and 48 - 38 > 9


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
assert list(barriers(8)) == common + [
    (2, (1, 1, 1, 1, 13)), (6, (1,) * 8 + (5,)), (6, (1,) * 7 + (3, 3)),
    (7, (1,) * 9 + (3,)), (8, (1,) * 11),
]
assert [(value, row) for value, row in path_branches(11, 8, 11) if value >= 32] == [
    (32, (7, 1, 0, 18)), (32, (7, 1, 1, 18)), (34, (8, 1, 0, 18)),
]
assert [k + path_bound(11, 8 - k, 11) for k in range(9)] == [34, 32, 30, 28, 26, 25, 28, 18, 8]
assert [(value, row) for value, row in path_branches(11, 7, 11) if value >= 31] == [(31, (8, 1, 0, 15))]
assert 41 * 7 + 4 * (53 - 13) > 61 * 7
assert 45 * 10 + 5 * 25 + 6 * (32 - 25) == 617
verify_small_packings()
verify_universal_cases()
verify_degree_eight_reductions()
folder = Path(__file__).resolve().parent
previous = (folder / "order19-current.txt").read_text(encoding="utf-8")
target = "19 24 110 8 9 10\n"
assert previous.count(target) == 1
current = (folder / "order19-core8.txt").read_text(encoding="utf-8")
assert current == previous.replace(target, "19 24 110 8\n")
rows = current.splitlines()
assert len(rows) == 42 and sum(len(row.split()) - 3 for row in rows) == 190
closed = (folder / "order19-24-closed.txt").read_text(encoding="utf-8")
assert current.count("19 24 110 8\n") == 1
assert closed == current.replace("19 24 110 8\n", "")
remaining = closed.splitlines()
assert len(remaining) == 41 and sum(len(row.split()) - 3 for row in remaining) == 189
print("PASS: complement partitions, path bounds, explicit small packings, and inventory.")
