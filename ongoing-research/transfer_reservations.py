"""Transfer the new order-20 bounds. Inputs are necessary conditions only."""
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

root = Path(__file__).parent


def groups(left, count, least):
    if not count:
        if not left:
            yield ()
        return
    for i in range(least, left // count + 1, 2):
        for tail in groups(left-i, count-1, i):
            yield (i,) + tail


def generate_barriers(n, k, d):
    m = k // 2 - 1
    for a in range(m+1):
        least = max(1, (k+d-n+1-a) | 1)
        for parts in groups(k-a, k-2*m+a, least):
            increments = sorted(i for p in parts for i in range(p))
            increments.extend(range(k-a, k))
            yield parts, increments


@lru_cache(None)
def barriers(n, k, d):
    return tuple(generate_barriers(n, k, d))


def possible(n, r, e, d, previous):
    K = e-2*r-1

    def supports(k, H):
        j = k // 2
        if e-r-k <= comb(n-1, 2)//2:
            return True
        for s, u in previous.get(e-k-j, ()):
            if s <= r-j and u >= d-2 and (k == d or u <= d):
                return True
        for parts, increments in barriers(n, k, d):
            w = sum(parts)
            if k + (n-1-w)*H + sum(p*min(H, n-w+p-1) for p in parts) < 2*e:
                continue
            z = 0
            for t, cost in enumerate(increments, 1):
                z += cost
                R = n-t
                if t == k and e-k-z > (R-1)*H:
                    break
                x = max(0, t*d-2*z, 2*e-k-(R-1)*H-2*z)
                if x > K or e-z-comb(R, 2) > K:
                    break
                P = min(t, R-1+R%2)*(R//2)
                if z < e-r-comb(R, 2)-t*R+P:
                    break
                if any((R-i)*((R-1-2*i)*x+2*i*(e-z)) > K*R*(R-1)
                       for i in range(1, (R+1)//2)):
                    break
            else:
                return True
        return False

    return any((n-1)*H+d >= 2*e and supports(H, H) and supports(d, H)
               for H in range(n-1, d-1, -1))


def transfer():
    old = [list(map(int, line.split())) for line in
           (root/'open19-21.txt').read_text().splitlines()]
    result = []
    previous = {}
    for n in (19, 20, 21):
        current = {}
        for order, r, e, *ds in old:
            if order != n or (n == 20 and e-3*r >= 70):
                continue
            keep = [d for d in ds if possible(n, r, e, d, previous)]
            if keep:
                result.append([n, r, e, *keep])
                current.setdefault(e, []).extend((r, d) for d in keep)
        previous = current
        rows = [x for x in result if x[0] == n]
        print(n, len(rows), sum(len(x)-3 for x in rows))
    return ''.join(' '.join(map(str, row))+'\n' for row in result)


if __name__ == '__main__':
    target = root/'after-reservations.txt'
    content = transfer()
    if sys.argv[1:] == ['--write']:
        target.write_bytes(content.encode())
    assert content == target.read_text()
    print('PASS: remaining profiles')
