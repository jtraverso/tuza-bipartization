from math import comb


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
print('PASS: no barrier; both cut inequalities verified')
