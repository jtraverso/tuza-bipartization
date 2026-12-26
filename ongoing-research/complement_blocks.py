"""Integer checks for COMPLEMENT-BLOCKS.md. Python 3.10+, standard library."""
import sys
from math import comb
from degree_barriers import partitions, pivot, possible, floor_edges, profiles
from ventana20 import L, cap


def require(ok):
    if not ok:
        raise ArithmeticError("failed profile comparison")


def shapes(n, k):
    """Odd groups when there is no matching of size k."""
    for t in range(k):
        for sizes in partitions(n - t, n - 2 * (k - 1) + t):
            yield t, sizes


def exceptions(n, e, B, d, k):
    D = n - 1 - d
    for t, sizes in shapes(n, k):
        if t * D + sum(min(comb(x, 2), x * D // 2) for x in sizes) < comb(n, 2) - e:
            continue
        if sum(x * max(0, n - t - x - d) for x in sizes) > 2 * e - n * d:
            continue
        sums = {0}
        for x in sizes:
            sums |= {y + x for y in sums}
        if 2 * max(y * (n - t - y) for y in sums) + t * d - comb(t, 2) <= 2 * (e - B):
            yield t, sizes


def neighborhood(h, k, minimum=0, edges=0):
    for t, sizes in shapes(h, k):
        upper = comb(t, 2) + t * (h - t) + sum(comb(v, 2) for v in sizes)
        if t + min(sizes) - 1 >= minimum and upper >= edges:
            yield t, sizes, upper


def check(n, e, r, degrees, k=None):
    B = 2 * r + 1
    K = e - B
    live = [d for d in range(2 * e // n + 1) if pivot(n, e, r, B, d, d, n - 1)]
    require(live and set(live) <= set(degrees))

    def block(d, t, D, m, C, p, j):
        require(not possible(n - t, e - D + m - j, r - p - j,
                             B - D // 2 + C - j, max(0, d - t - min(t, j))))

    def pair(d, D, p, j):
        block(d, 2, D, 1, 1, p, j)

    if k:
        for a in range(k, n // 2 + 1):
            h = n - a
            if (h * h // 4) * e > K * comb(h, 2):
                continue
            require((n, e, a) in ((19, 126, 7), (19, 126, 8)))
            l = n - 2 * a
            choices = [(3, 3), (2, 5)] if a == 7 else [(4, 1), (3, 3)]
            for w in range(e - comb(l, 2) + 1):
                require(any(2 * t * (a - t) * l * (e - comb(l, 2) - w)
                            + (t * (l - u) + (a - t) * u) * w * (a - 1)
                            > (K - u * (l - u)) * a * (a - 1) * l for t, u in choices))
        left = list(exceptions(n, e, B, min(degrees), k))
        if n == 19 and e in (125, 126):
            require(left == [(6, (1,) * 13)])
            require(L[13] == 26 and cap(6, r - L[13]) == 12)
            require(60 - (e - 78) >= 12)
            if e == 126:
                require(floor_edges(n, e, B, 10, 8) >= 10)
                pair(10, 20, 1, 3)
        else:
            require(not left)
    else:
        for d in live:
            def F(h):
                return floor_edges(n, e, B, d, h)

            if d == 6:
                block(d, 1, 6, 0, 0, 0, 1)
                require(not pivot(n, e, r, B, 6, 7, n - 1))
                require(10 * (n - 12) + comb(n - 12, 2) < 2 * B)
                m, t = n - 7, n - 10
                require(all((6 - K) * m * (m - 1) + t * (m - 1) * c
                            + 2 * t * (m - t) * (e - 6 - c) > 0
                            for c in range(42, e - 6 + 1)))
            elif n == 17 and d == 8:
                block(d, 1, 8, 0, 0, 0, 4 if e <= 88 else 3)
                for D in (16, 17):
                    pair(d, D, 0, 4)
                pair(d, 16, 1, 0)
                require(F(7) >= 3 and F(8) >= 6)
                pair(d, 17, 1, 1)
                if e <= 88:
                    require(F(6) >= 2 and F(7) >= 5 and F(8) >= 8)
                pair(d, 18, 1, 3 if e <= 88 else 2)
                require(not list(neighborhood(8, 4 if e <= 88 else 3, 2, (88 - K + 1) // 2)))
            elif n == 17 and d == 9:
                require(F(5) > 0 and 170 - 4 + 9 > 2 * e and F(6) >= 4 and F(7) >= 8)
                for D in (18, 19):
                    pair(d, D, 1, 4)
            elif n == 17 and d == 10:
                require(17 - (2 * e - 170) >= 11 and F(5) > 0 and 11 * 6 > K and F(6) >= 6)
                block(d, 3, 30, 3, 2, 3, 3)
            elif (n, e, d) == (18, 107, 8):
                block(d, 1, 8, 0, 0, 0, 4)
                require(not pivot(n, e, r, B, d, 9, n - 1))
                require(F(8) >= 6 and F(9) >= 9)
                for D, p, j in [(16, 1, 0), (16, 0, 2), (18, 1, 1), (18, 0, 5), (19, 1, 2)]:
                    pair(d, D, p, j)
                require(not list(neighborhood(9, 4, edges=26)))
                require(list(neighborhood(8, 4, 2, (96 - K + 1) // 2)) == [(3, (1,) * 5, 18)])
            elif (n, e, d) == (18, 108, 9):
                block(d, 1, 9, 0, 0, 0, 4)
                require(F(6) > 0 and list(neighborhood(9, 4, edges=19)) ==
                        [(0, (1, 1, 7), 21), (3, (1,) * 6, 21)])
                require(not list(neighborhood(8, 4, edges=26)))
            else:
                raise ArithmeticError((n, e, d))
    print("PASS", n, r, e, live, k or "-", flush=True)


if __name__ == "__main__" and sys.argv[1:] == ["--audit"]:
    from audit_degree_barriers import groups, payment, required, sparse, survives

    possible = survives
    floor_edges = required

    def shapes(n, k):
        for t, sizes in groups(n, k - 1):
            yield t, tuple(sorted(sizes))

    def pivot(n, e, r, B, delta, d, high):
        for j in range(d // 2 + 1):
            if not survives(n - 1, e - d - j, r - j, B - payment(d, j),
                            max(0, delta - 1 - int(j > 0))):
                return False
            if j == d // 2 or (j >= d + delta - n and sparse(n, e, B, delta, d, j, high)):
                return True
        return False


if __name__ == "__main__":
    print("status n r e candidate-minima complement-threshold")
    for n, r, start, rows in [
        (17, 18, 87, [(6, 8, 9, 10), (6, 8, 10), (6, 8), (8,), (8,), (6, 8)]),
        (18, 23, 101, [(8,), (9, 10), (10, 11), (11,), (6,), (6,), (6, 8), (9,)]),
        (19, 28, 123, [(10, 12), (11, 12), (10, 12), (10, 12)]),
        (20, 34, 147, [(12,), (13,)])]:
        top = [e for s, e in profiles(n) if s == r and possible(n, e, r, 2 * r + 1, 0)]
        require(top == list(range(start, start + len(rows))) + ([127, 128, 129] if n == 19 else []))
        for e, degrees in enumerate(rows, start):
            check(n, e, r, degrees, {101: 4, 102: 6, 103: 6, 104: 8, 123: 5, 124: 7,
                                     125: 7, 126: 7, 147: 4, 148: 6}.get(e))
