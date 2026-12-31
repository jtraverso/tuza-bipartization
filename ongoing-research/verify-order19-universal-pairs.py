from math import comb
from itertools import combinations


def odd_parts(n, k, lo=1):
    if k == 1:
        if n >= lo and n % 2:
            yield (n,)
        return
    for p in range(lo, n // k + 1, 2):
        for tail in odd_parts(n - p, k - 1, p):
            yield (p, *tail)


def check(n, missing, extra, cap, group_bonus, separator_minimum):
    checked = 0
    for a in range((n - 3) // 2 + 1):
        for parts in odd_parts(n - a, a + 3):
            totals = {0}
            for p in parts:
                totals |= {t + p for t in totals}
            cross = max(t * (n - a - t) + group_bonus * max(t, n - a - t) for t in totals)
            if 2 * cross + separator_minimum * a - comb(a, 2) + extra > 2 * cap:
                continue
            checked += 1
            upper = min(8 * a + sum(p * min(8, p - 1) // 2 for p in parts),
                        (8 * a + sum(p * min(8, p + a - 1) for p in parts)) // 2)
            assert upper < missing, (n, missing, parts, upper)
    return checked


print('Two universal vertices:', check(17, 62, 0, 44, 0, 8), 'partitions pass the cut test')
for dz in range(10, 17):
    checked = check(15, 44 + dz, dz, 62, 3, 9)
    print('Three singletons, separator degree', dz, ':', checked, 'partitions pass the cut test')
for t in (1, 2):
    for d in range(17):
        assert 2 * (860 + 10 * t - 10 * d) > 21 * (82 - d)
triangles = [(0, 4, 7), (0, 5, 9), (0, 6, 8), (1, 2, 4), (1, 3, 9),
             (1, 5, 6), (1, 7, 8), (2, 3, 6), (2, 5, 8), (2, 7, 9),
             (3, 4, 8), (3, 5, 7), (4, 6, 9)]
used = [edge for triangle in triangles for edge in combinations(triangle, 2)]
leave = {(0, 1), (0, 2), (0, 3), (4, 5), (6, 7), (8, 9)}
assert len(used) == len(set(used)) == 39 and set(used) | leave == set(combinations(range(10), 2))
assert not set(used) & leave
print('PASS: no barrier; both cut inequalities verified')
