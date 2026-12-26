"""Order 17 at packing size 19. Check degree restrictions and odd group sizes."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb
from degree_barriers import pivot
from ventana20 import L


def check(ok):
    if not ok:
        raise ArithmeticError("order 17 with nineteen triangles")


def groups(n, deficiency):
    # Starting with singletons, distribute the remaining vertices in pairs.
    for t in range((n - deficiency) // 2 + 1):
        k = deficiency + t
        for sizes in combinations_with_replacement(range(1, n - t - k + 2, 2), k):
            if sum(sizes) == n - t:
                yield t, sizes


def missing_cap(t, sizes, degree):
    return degree * t + sum(min(comb(v, 2), v * degree // 2) for v in sizes)


def exceptions(e, delta):
    for t, sizes in groups(17, 3):
        if missing_cap(t, sizes, 16 - delta) < 136 - e:
            continue
        if sum(v * max(0, 17 - t - v - delta) for v in sizes) > 2 * e - 17 * delta:
            continue
        sums = {0}
        for v in sizes:
            sums |= {x + v for x in sums}
        cut = max(x * (17 - t - x) for x in sums)
        if cut + (delta * t - comb(t, 2) + 1) // 2 <= e - 39:
            yield t, sizes


def check_pairs(e):
    for w in combinations_with_replacement((0, 1, 2), 8):
        d = sum(w)
        if d == 16 and e == 89:
            continue
        total = sum(max(sum(c), d - sum(c)) for c in combinations(w, 4))
        check(F(4 * (e - d), 7) + F(total, 70) > e - 39)


if __name__ == "__main__":
    for e, delta in ((88, 9), (89, 10)):
        check(all(not pivot(17, e, 19, 39, d, d, 16) for d in range(delta)))
        check_pairs(e)
        cases = list(exceptions(e, delta))
        check(cases == ([] if e == 89 else [
            (0, (1, 1, 15)), (1, (1, 1, 1, 13)), (7, (1,) * 10)]))
        print("PASS", e, "minimum degree", delta, "exceptional groups", cases)
    check(L[10] == 13 and L[7] == 7 and 3 * L[10] < comb(10, 2))
    check(7 * 7 - 48 == 1 and 9 - 6 >= 2 and L[10] + (L[7] - 1) + 1 == 20)
    for n, deficiency, bound in ((15, 3, 45), (14, 4, 38)):
        check(max(missing_cap(t, a, 7) for t, a in groups(n, deficiency)) == bound)
    check(F(5 * 30, 8) + F(15 * 57, 28) > 49)
    check(all(F(5 * (39 + a), 8) + F(15 * (46 - a), 28) > 49 for a in range(4)))
    for S in (36, 37, 38):
        check([w for w in range(5) if 18 <= S - 6 * w <= 23] == [3])
    print("PASS order 17, r = 19, both residual profiles")
