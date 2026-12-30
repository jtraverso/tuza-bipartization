from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def verify_independence_bound():
    # Five independent vertices of degree at least ten, with 14 vertices outside.
    for degrees in combinations_with_replacement(range(10, 15), 5):
        cross = sum(degrees)
        if cross > 222 - 14 * 10:
            continue
        remaining = 111 - cross
        assert any(
            remaining * (binomial(12, t - 2) + binomial(12, t))
            + sum(
                binomial(k, j) * binomial(14 - k, t - j) * min(j, k - j)
                for k in degrees
                for j in range(k + 1)
            )
            < 49 * comb(14, t)
            for t in range(15)
        )


def verify_barriers():
    found = []
    for s in range(9):
        size = 19 - s
        for parts in combinations_with_replacement(range(1, size - s - 1, 2), s + 3):
            if sum(parts) != size:
                continue
            sums = {0}
            for p in parts:
                sums |= {x + p for x in sums}
            cut = max(x * (size - x) for x in sums)
            if 2 * cut + 10 * s - comb(s, 2) > 124:
                continue
            edge_bound = 8 * s + sum(p * min(8, p - 1) // 2 for p in parts)
            degree_bound = (8 * s + sum(p * min(8, p + s - 1) for p in parts)) // 2
            if min(edge_bound, degree_bound) >= 60:
                found.append((s, parts))
    assert found == [
        (0, (1, 1, 17)), (0, (1, 3, 15)), (1, (1, 1, 1, 15)),
        (2, (1, 1, 1, 1, 13)), (8, (1,) * 11),
    ]


def partitions(count, total, lower=0):
    if count == 0:
        if total == 0:
            yield ()
        return
    for x in range(lower, total // count + 1):
        for rest in partitions(count - 1, total - x, x):
            yield (x,) + rest


def cuts():
    for pairs in combinations(range(9), 4):
        side = set(pairs) | {9}
        yield side, [(i, j) for i in side for j in range(10) if j not in side]


def tight_class_cuts(weights, balanced_cuts):
    tight = []
    for side, edges in balanced_cuts:
        cost = sum(weights[i][j] for i, j in edges)
        if cost > 62:
            return None
        if cost == 62:
            tight.append(side)
    return tight


def split_first_class(weights, tight):
    bounds = []
    for j, weight in enumerate(weights[0]):
        size = 1 if j == 9 else 2
        bounds.append(range(max(0, weight - size), min(weight, size) + 1))
    for first in product(*bounds):
        second = tuple(weight - x for weight, x in zip(weights[0], first))
        if first > second or min(sum(first), sum(second)) < 10:
            continue
        if all(
            2 * sum(row[j] for j in range(10) if (j in side) != (0 in side)) >= sum(row)
            for side in tight
            for row in (first, second)
        ):
            return True
    return False


def class_weights(degrees, x):
    possible = {
        (i, j): tuple(w for w in (2, 3, 4) if 20 <= degrees[i] + degrees[j] - 8 * w <= 28)
        for i, j in combinations(range(9), 2)
    }
    if any(not options for options in possible.values()):
        return
    required = [D - w for D, w in zip(degrees, x)]
    weights = [[0] * 10 for _ in range(10)]
    for i, w in enumerate(x):
        weights[i][9] = weights[9][i] = w

    def fill(i):
        if i == 9:
            yield weights
            return
        js = list(range(i + 1, 9))
        domains = [tuple(w for w in possible[i, j] if required[j] >= w) for j in js]
        if any(not options for options in domains):
            return
        if not sum(map(min, domains)) <= required[i] <= sum(map(max, domains)):
            return
        for values in product(*domains):
            if sum(values) != required[i]:
                continue
            for j, w in zip(js, values):
                required[j] -= w
                weights[i][j] = weights[j][i] = w
            yield from fill(i + 1)
            for j, w in zip(js, values):
                required[j] += w

    yield from fill(0)


def verify_class_weights():
    balanced_cuts = list(cuts())
    survivors = []
    for d in range(10, 19, 2):
        for y in partitions(9, 21 - d // 2):
            degrees = [20 + 2 * t for t in reversed(y)]
            for doubles in combinations(range(9), d - 9):
                x = [1 + int(i in doubles) for i in range(9)]
                if any(degrees[i - 1] == degrees[i] and x[i - 1] < x[i] for i in range(1, 9)):
                    continue
                if any(not 20 <= d + D - 8 * w <= 28 for D, w in zip(degrees, x)):
                    continue
                for weights in class_weights(degrees, x):
                    tight = tight_class_cuts(weights, balanced_cuts)
                    if tight is not None:
                        survivors.append((d, tuple(degrees), len(tight)))
                        assert not split_first_class(weights, tight)
    assert sorted(survivors) == [
        (12, (28, 28, 28, 22, 22, 22, 20, 20, 20), 105),
        (12, (30, 28, 28, 22, 22, 20, 20, 20, 20), 105),
        (14, (28, 28, 28, 22, 22, 20, 20, 20, 20), 105),
    ]


def verify_clique_packings():
    packing7 = [tuple((x + i) % 7 for x in (0, 1, 3)) for i in range(7)]
    lines = [tuple(3 * x + y for y in range(3)) for x in range(3)]
    lines += [
        tuple(3 * x + (slope * x + shift) % 3 for x in range(3))
        for slope in range(3)
        for shift in range(3)
    ]
    packing8 = [tri for tri in lines if 8 not in tri]
    packing11 = [
        (0, 1, 3), (0, 2, 10), (0, 4, 5), (0, 6, 9), (0, 7, 8),
        (1, 2, 5), (1, 4, 6), (1, 7, 10), (1, 8, 9), (2, 3, 9),
        (2, 4, 7), (3, 4, 8), (3, 5, 10), (3, 6, 7), (4, 9, 10),
        (5, 6, 8), (5, 7, 9),
    ]
    for n, size, triangles in ((7, 7, packing7), (8, 8, packing8), (11, 17, packing11)):
        assert len(triangles) == size
        assert all(len(set(tri)) == 3 and 0 <= min(tri) and max(tri) < n for tri in triangles)
        edges = {tuple(sorted(pair)) for tri in triangles for pair in combinations(tri, 2)}
        assert len(edges) == size * 3


def verify_inventory():
    folder = Path(__file__).resolve().parent
    source = (folder / "order19-complement.txt").read_text(encoding="utf-8")
    remove = "19 24 111 10\n"
    assert source.count(remove) == 1
    current = (folder / "order19-current.txt").read_text(encoding="utf-8")
    assert current == source.replace(remove, "")
    rows = [line.split() for line in current.splitlines()]
    assert len(rows) == 42 and sum(len(row) - 3 for row in rows) == 192


verify_independence_bound()
verify_barriers()
verify_class_weights()
verify_clique_packings()
assert 111 - 48 - 10 == 53
assert 2 * 53 + 45 + 10 == 161 < 15 * 11
verify_inventory()
print("PASS: (24,111) is closed. 42 pairs and 192 minimum-degree profiles remain.")
