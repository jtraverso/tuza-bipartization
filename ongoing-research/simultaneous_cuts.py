"""Complement cuts for the six additional profiles in SIMULTANEOUS.md."""
from math import comb
from simultaneous_reserve import local
from degree_barriers import pivot
from complement_blocks import exceptions, require
from ventana20 import L, cap


def interval(n, e, K, a):
    l = n - 2*a
    if (n-a)**2//4 * e > K * comb(n-a, 2):
        return []
    require(a >= 2 and l > 0)
    return [w for w in range(e - comb(l, 2) + 1)
            if all(2*t*(a-t)*l*(e-comb(l, 2)-w) + (t*(l-u)+(a-t)*u)*w*(a-1)
                   <= (K-u*(l-u))*a*(a-1)*l
                   for t in range(a+1) for u in range(l+1))]


def check(n, r, e, d, k):
    B = 2*r + 1
    for v in range(d):
        if pivot(n, e, r, B, v, v, n-1):
            require(not local(n, e, r, B, v))
    above = [(a, ws) for a in range(k, n//2+1) if (ws := interval(n, e, e-B, a))]
    below = list(exceptions(n, e, B, d, k))
    if e == 100:
        require(below == [(6, (1,)*12)])
        require(6*d - (e - comb(12, 2)) > cap(6, r-L[12]))
    elif e == 101:
        require(below == [(0, (1, 1, 1, 15))] and not list(exceptions(n, e, B, d, 7)))
        require(45*6*7 + 53*24 > (e-B)*56)
    else:
        require(not below)
    if e == 147:
        require(above == [(7, [72])] and L[16] == 37)
        for t, u in [(3, 4), (2, 6)]:
            require(2*t*(7-t)*6*60 + (t*(6-u)+(7-t)*u)*72*6
                    == (80-u*(6-u))*7*6*6)
    else:
        require(not above)
    print("PASS", n, r, e, "minimum degree at least", d, "threshold", k, flush=True)


if __name__ == "__main__":
    for row in [(18, 22, 99, 8, 6), (18, 22, 100, 8, 7), (18, 22, 101, 10, 8),
                (19, 27, 119, 6, 5), (20, 33, 146, 12, 7), (20, 33, 147, 12, 7)]:
        check(*row)
