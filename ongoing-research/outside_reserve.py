"""Final neighborhood reductions in SIMULTANEOUS.md."""
from math import comb
from simultaneous_reserve import local, live, forced
from complement_blocks import require, neighborhood
from degree_barriers import floor_edges
from ventana20 import cap


def check(n, r, e, expected):
    B = 2*r + 1
    minima = [d for d in range(max(0, e-cap(n-1, r)), 2*e//n+1)
              if local(n, e, r, B, d)]
    require(minima == expected)
    for d in minima:
        def one(h):
            return next((j-1 for j in range(h//2+1)
                         if not live(n-1, e-h-j, r-j, B-h//2-j+int(h == 2*j and j%2),
                                     d-1-int(j > 0))), h//2)

        k = one(d)
        require(0 <= k < d//2)
        tested = 0
        o = n-1-d
        A = B-comb(o, 2)
        groups = list(neighborhood(d, k+1, max(0, 2*d-n), A))
        for t, sizes, U in groups:
            if floor_edges(n, e, B, d, sizes.count(1)) > 0:
                continue
            missing = comb(o, 2) - (B-U)
            for i in range(max(0, 2*d-n), min(sizes)+t):
                for y in range(d, min(n, 2+i+o)):
                    if one(y) < forced(n, e, B, d, y, 0, max(0, d+y-n), B-comb(n-1-y, 2)):
                        continue
                    tested += 1
                    h = y-1-i
                    p = int(i > 0)
                    a = d-1-p
                    inside = A - (i+d-2 if p else 0)
                    first = forced(n, e, B, d, a, 0, 0, inside)
                    second = forced(n, e, B, d, h, 0, 0, comb(h, 2)-missing)
                    require(any(not live(n-2, e-d-y+1-j, r-p-j, B-(d+y)//2+1-j,
                                         max(0, d-2-min(2, j)))
                                for j in range(first+second+1)))
        print("PASS", n, r, e, "minimum", d, "matching cap", k,
              "pair tests", tested, flush=True)


if __name__ == "__main__":
    for e in (107, 109, 110):
        check(18, 22, e, [10] if e == 107 else [8])
    for e in (128, 129):
        check(19, 27, e, [8, 10] if e == 128 else [10])
