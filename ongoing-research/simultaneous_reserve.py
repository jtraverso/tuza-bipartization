"""Simultaneous reservations at adjacent vertices. Python 3.10 or later."""
from functools import cache
from math import comb
from degree_barriers import possible, floor_edges, profiles
from complement_blocks import shapes
from ventana20 import cap


@cache
def forced(n, e, B, d, h, losses, minimum, edges):
    """Matching guaranteed on h vertices after deleting 'losses' matchings."""
    for k in range(h // 2):
        for t, sizes in shapes(h, k + 1):
            if min(sizes) + t - 1 < minimum:
                continue
            if comb(t, 2) + t * (h - t) + sum(comb(v, 2) for v in sizes) < edges:
                continue
            price = 0
            for z, add in enumerate(sorted(i for v in sizes for i in range(v)), 1):
                price += add
                if price + losses * (z // 2) < floor_edges(n, e, B, d, z):
                    break
            else:
                return k
    return h // 2


def local(n, e, s, B, d):
    K = e - B

    def induced(h):
        return forced(n, e, B, d, h, 0, max(0, h + d - n), B - comb(n - 1 - h, 2))

    def one(h):
        for j in range(h // 2 + 1):
            saving = int(h == 2 * j and j % 2 == 1)
            if not live(n - 1, e - h - j, s - j, B - h // 2 - j + saving,
                        max(0, d - 1 - int(j > 0))):
                return j - 1
        return h // 2

    upper = one(d)
    if upper < induced(d):
        return False
    if d < 2:
        return True

    # After xyz, two spokes per apex are unavailable. The earlier base
    # matching may also remove one edge at each remaining vertex.
    def reserve(h, losses):
        return forced(n, e, B, d, h - 2, losses, max(0, d + h - n - 2 - losses), 0)

    def pair(y):
        D = d + y

        def compatible(p, count):
            return all(live(n - 2, e - D + 1 - j, s - p - j,
                            B - D // 2 + 1 - j, max(0, d - 2 - min(j, 2)))
                       for j in range(count + 1))

        if D <= n:
            count = sum(forced(n, e, B, d, h - 1, 0, max(0, d + h - n),
                               B - comb(n - 1 - h, 2)) for h in (d, y))
            if compatible(0, count):
                return True
        count = max(reserve(d, 0) + reserve(y, 1), reserve(y, 0) + reserve(d, 1))
        return compatible(1, count)

    top = min(n - 1, 2 * e - (n - 1) * d)
    degrees = [y for y in range(d, top + 1) if y == d or one(y) >= induced(y)]
    sums = 1
    for _ in range(n - 1):
        new = 0
        for y in degrees:
            new |= sums << y
        sums = new
    if not (sums >> (2 * e - d)) & 1:
        return False
    g = next((y for y in degrees if pair(y)), n)
    if g == n:
        return False
    lower = max(B - comb(n - 1 - d, 2), (d * g - K + 1) // 2)
    if forced(n, e, B, d, d, 0, max(0, g + d - n), lower) > upper:
        return False
    if g == d:
        return True
    # In the complement of the neighborhood, count minimum-degree
    # vertices and vertices of degree at least g.
    m = n - d
    for a in range(1, m + 1):
        if floor_edges(n, e, B, d, a) > 0:
            continue
        for c in range(m - a + 1):
            mass = a*d + (m-a-c)*(d+1) + c*g
            if mass + d*g > 2*e:
                continue
            if mass - 2*(comb(m-a, 2) + (a-1)*c) <= K:
                return True
    return False


@cache
def live(n, e, s, B, low):
    if not possible(n, e, s, B, low):
        return False
    if n <= 14 or B <= 0:
        return True
    return any(local(n, e, s, B, d)
               for d in range(max(low, e - cap(n - 1, s)), 2*e // n + 1))


def main():
    for n, r in [(17, 17), (18, 22), (19, 28), (19, 27), (20, 33)]:
        layer = [e for u, e in profiles(n) if u == r and possible(n, e, r, 2*r+1, 0)]
        kept = [e for e in layer if live(n, e, r, 2*r+1, 0)]
        excluded = [e for e in layer if e not in kept]
        print("n", n, "r", r, "excluded", excluded, "retained", kept, flush=True)
        if (n, r) in [(17, 17), (19, 28)] and kept:
            raise ArithmeticError((n, r, kept))


if __name__ == "__main__":
    main()
