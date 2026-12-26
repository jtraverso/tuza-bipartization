"""Exact degree and neighborhood obstructions. Run from ongoing-research."""
from functools import cache
from math import comb
from reserve16 import boundary
from ventana20 import cap, cost, T

BASE = boundary()


@cache
def floor_edges(n, e, b, delta, h):
    """Lower bound for the edges induced by every h-set."""
    m = n - h
    if m <= 1:
        return max(0, (h * delta - (e - b) + 1) // 2)
    best = 0
    for t in range((m + 2) // 2, m + 1):
        u = t * (2 * t - m - 1)
        w = 2 * t * (m - t)
        num = h * delta * u + e * w - (e - b) * m * (m - 1)
        best = max(best, -(-num // (2 * u + w)))
    return best


@cache
def complement_test(n, e, b, delta):
    missing = comb(n, 2) - e
    a, rem = divmod(2 * missing, n)
    wedges = n * comb(a, 2) + rem * a
    upper = 0
    for adjacent, pairs in ((1, missing), (0, e)):
        c = 0
        while c < n - 2:
            h = c + 3
            if floor_edges(n, e, b, delta, h) > comb(h, 2) - 2 * (c + 1) - adjacent:
                break
            c += 1
        upper += c * pairs
    return wedges <= upper


@cache
def partitions(total, count, start=1):
    if not count:
        return ((),) if total == 0 else ()
    return tuple((s,) + tail for s in range(start, total // count + 1, 2)
                 for tail in partitions(total - s, count - 1, s))


@cache
def barriers(n, d, k, delta, high):
    """Tutte-Berge at a neighborhood with matching number exactly k."""
    records = []
    outside = n - 1 - d
    for t in range(k + 1):
        for sizes in partitions(d - t, d - 2 * k + t):
            if n - d + t + min(sizes) - 1 < delta:
                continue
            mass = d + t * high + outside * min(high, n - 2)
            mass += sum(v * min(high, n - d + t + v - 1) for v in sizes)
            inside = comb(outside, 2) + comb(t, 2) + t * (d - t)
            inside += sum(comb(v, 2) for v in sizes)
            prefix = [0]
            for price in sorted(i for v in sizes for i in range(v)):
                prefix.append(prefix[-1] + price)
            records.append((inside, mass, tuple(prefix)))
    return records


@cache
def base(n, e, s, b):
    if s < 0 or e < 0 or e > cap(n, s) or cost(n, e, s) < b:
        return False
    if n <= 16 and e - s > T(n) and b > 2 * s:
        return False
    if n == 13:
        return not any(f + 3 * max(0, s - p) <= e and B + e - f < b
                       for f, p, B in BASE)
    if n == 15:
        for p, threshold in ((5, 58), (6, 59), (7, 60), (8, 61), (10, 62)):
            j = max(s - p, 0)
            if e >= threshold + 3 * j and b > 2 * p - 4 + 3 * j:
                return False
    return True


@cache
def possible(n, e, s, b, low):
    if 2 * e < n * low or not base(n, e, s, b):
        return False
    if n == 13 or b <= 0:
        return True
    for delta in range(max(low, e - cap(n - 1, s)), 2 * e // n + 1):
        if not complement_test(n, e, b, delta):
            continue
        if not pivot(n, e, s, b, delta, delta, n - 1):
            continue
        top = min(n - 1, 2 * e - (n - 1) * delta)
        for high in range(top, (2 * e - delta - 1) // (n - 1), -1):
            if not pivot(n, e, s, b, delta, high, high):
                continue
            if not pivot(n, e, s, b, delta, delta, high):
                continue
            if high <= delta + 1:
                return True
            degrees = [d for d in range(delta, high + 1)
                       if pivot(n, e, s, b, delta, d, high)]
            sums = 1
            for _ in range(n - 2):
                new = 0
                for d in degrees:
                    new |= sums << d
                sums = new
            if (sums >> (2 * e - delta - high)) & 1:
                return True
    return False


def pivot(n, e, s, b, delta, d, high):
    for k in range(d // 2 + 1):
        loss = k + d // 2 - int(d == 2 * k and k % 2 == 1)
        if not possible(n - 1, e - d - k, s - k, b - loss, max(0, delta - 1 - int(k > 0))):
            return False
        if k == d // 2:
            return True
        if k < delta + d - n:
            continue
        for inside, mass, prefix in barriers(n, d, k, delta, high):
            if inside < b or mass < 2 * e:
                continue
            if all(floor_edges(n, e, b, delta, h) <= a
                   for h, a in enumerate(prefix) if h >= 2):
                return True
    return False


def profiles(n):
    for r in range(6, comb(n, 2) // 3 + 1):
        for e in range(T(n) + 1 + r, cap(n, r) + 1):
            if e - 3 * r < (n - 1) ** 2 // 4 - 5 and cost(n, e, r) > 2 * r:
                yield r, e


if __name__ == "__main__":
    for n in range(17, 21):
        initial = list(profiles(n))
        left = [(r, e) for r, e in initial if possible(n, e, r, 2 * r + 1, 0)]
        print("order, baseline, excluded, retained, largest retained r:",
              n, len(initial), len(initial) - len(left), len(left), max(left)[0], flush=True)
        for r in sorted(set(r for r, _ in left)):
            print(r, " ".join(str(e) for p, e in left if p == r), flush=True)
