"""Second implementation of the degree test. Shares only the inherited input bounds."""
from functools import cache
from itertools import combinations_with_replacement
from math import comb
from degree_barriers import base
from ventana20 import cap, cost, T


@cache
def required(n, e, b, delta, h):
    m = n - h
    if m < 2:
        return next(i for i in range(h * delta + 1) if h * delta - 2 * i <= e - b)
    a = 0
    for t in range(m, (m + 2) // 2 - 1, -1):
        while True:
            cross = h * delta - 2 * a
            total = cross * t * (m - 1) + (e - a - cross) * 2 * t * (m - t)
            if total <= (e - b) * m * (m - 1):
                break
            a += 1
    return a


@cache
def groups(d, k):
    ans = []
    for t in range(k + 1):
        count = d - 2 * k + t
        for extra in combinations_with_replacement(range(count), k - t):
            sizes = tuple(1 + 2 * extra.count(i) for i in range(count))
            if tuple(sorted(sizes, reverse=True)) == sizes:
                ans.append((t, sizes))
    return ans


@cache
def geometry(n, d, k, upper):
    rows = []
    for t, sizes in groups(d, k):
        o = n - 1 - d
        limits = [d] + [upper] * t + [min(upper, n - 2)] * o
        prices = [0]
        for v in sizes:
            limits.extend([min(upper, o + t + v)] * v)
            prices = [min(prices[i - x] + comb(x, 2)
                          for x in range(max(0, i + 1 - len(prices)), min(i, v) + 1))
                      for i in range(len(prices) + v)]
        inside = comb(o, 2) + comb(d, 2) - comb(d - t, 2) + prices[-1]
        rows.append((min(limits), sum(limits), inside, prices))
    return rows


def sparse(n, e, b, delta, d, k, upper):
    for floor, total, inside, prices in geometry(n, d, k, upper):
        if floor < delta or total < 2 * e or inside < b:
            continue
        if all(a >= required(n, e, b, delta, h) for h, a in enumerate(prices) if h >= 2):
            return True
    return False


@cache
def payment(d, j):
    return max(min(x, d - x) + j - int(d == 2 * j and x % 2 == 1)
               for x in range(d + 1))


@cache
def survives(n, e, s, b, low):
    if n * low > 2 * e or not base(n, e, s, b):
        return False
    if b <= 0 or n == 13:
        return True
    for delta in range(max(low, e - cap(n - 1, s)), 2 * e // n + 1):
        q = comb(n, 2)
        missing = q - e
        need = sum(comb((2 * missing + i) // n, 2) for i in range(n))
        allowed = [n - 2, n - 2]
        for edge in (0, 1):
            for h in range(3, n + 1):
                if comb(h, 2) - required(n, e, b, delta, h) < 2 * (h - 2) + edge:
                    allowed[edge] = h - 3
                    break
        if e * allowed[0] + missing * allowed[1] < need:
            continue
        def ok(d, upper):
            for j in range(d // 2 + 1):
                if not survives(n - 1, e - d - j, s - j, b - payment(d, j), max(0, delta - (2 if j else 1))):
                    return False
                if j == d // 2 or (j >= d + delta - n and sparse(n, e, b, delta, d, j, upper)):
                    return True
        if not ok(delta, n - 1):
            continue
        for D in range(n - 1, delta - 1, -1):
            if delta + D * (n - 1) < 2 * e or D + delta * (n - 1) > 2 * e:
                continue
            if not ok(delta, D) or not ok(D, D):
                continue
            if D - delta <= 1:
                return True
            choices = [v for v in range(delta, D + 1) if ok(v, D)]
            sums = {delta + D}
            for _ in range(n - 2):
                sums = {x + y for x in sums for y in choices}
            if 2 * e in sums:
                return True
    return False


if __name__ == "__main__":
    for n in range(17, 21):
        rows = [(r, e) for r in range(6, comb(n, 2) // 3 + 1)
                for e in range(T(n) + r + 1, cap(n, r) + 1)
                if e - 3 * r < (n - 1) ** 2 // 4 - 5 and cost(n, e, r) > 2 * r]
        kept = [(r, e) for r, e in rows if survives(n, e, r, 2 * r + 1, 0)]
        from pathlib import Path
        lines = Path(__file__).with_name("degree-barriers-replay.txt").read_text().splitlines()
        section = [i for i, line in enumerate(lines) if line.startswith("order,")] + [len(lines)]
        start, stop = section[n - 17:n - 15]
        recorded = []
        for line in lines[start + 1:stop]:
            r, *values = map(int, line.split())
            recorded.extend((r, e) for e in values)
        totals = list(map(int, lines[start].split(":")[1].split()))
        if recorded != kept or totals != [n, len(rows), len(rows) - len(kept), len(kept), max(kept)[0]]:
            raise ValueError((n, set(recorded) ^ set(kept)))
        print("PASS", *totals, flush=True)
