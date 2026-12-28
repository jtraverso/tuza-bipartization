"""Numerical windows only. No graph generation. Run with Python 3."""
from pathlib import Path
from itertools import groupby
from transfer_reservations import possible
from math import comb
import sys

root = Path(__file__).resolve().parent


def first_good(n):
    T = n*(n-1)//4
    c = 27 if n == 22 else 29 if n < 25 else 31 if n < 30 else 33
    if n < 39:
        return T-c
    d = 3 if n < 42 else 4 if n < 44 else 5 if n < 46 else 6
    return min(T-c, (n-2)**2//4-d)


def transfer():
    old = [list(map(int, line.split())) for line in
           (root/'after-reservations.txt').read_text().splitlines()]
    previous, lines = {}, []
    for n in (19, 20, 21):
        current = {}
        for v, r, e, *degrees in old:
            if v != n or (v == 19 and e-3*r >= 60):
                continue
            keep = [d for d in degrees if possible(n, r, e, d, previous)]
            if keep:
                lines.append(' '.join(map(str, [n, r, e, *keep])))
                current.setdefault(e, []).extend((r, d) for d in keep)
        previous = current
    return '\n'.join(lines)+'\n'


def candidates(n):
    if n <= 21:
        for line in (root/'after-two-layers.txt').read_text().splitlines():
            v, r, e, *_ = map(int, line.split())
            if v == n:
                yield r, e
        return
    q = comb(n, 2)
    t = n*n//4
    for r in range(q//3+1):
        low = max(3*r, q//2+r+1, ((2*r+1)*q+q-t-1)//(q-t))
        high = min(q, first_good(n)+3*r-1)
        for e in range(low, high+1):
            yield r, e


def largest(n, r, e):
    a = n*(n+1)//4-e+r
    if a < 1:
        return False
    k, s = divmod(n, a)
    return e >= a*comb(k, 2)+s*k


def intervals(values):
    result = []
    for _, g in groupby(enumerate(values), lambda p: p[1]-p[0]):
        v = [e for _, e in g]
        result.append(str(v[0]) if len(v)==1 else f'{v[0]}-{v[-1]}')
    return ','.join(result) or '-'


def window():
    lines = ['n\tr\te_direct\te_largest']
    for n in range(19, 50):
        pairs = sorted(candidates(n))
        keep = [(r, e) for r, e in pairs if largest(n, r, e)]
        print(f'| {n} | {pairs[0][0]}-{pairs[-1][0]} | {len(pairs)} | {keep[0][0]}-{keep[-1][0]} | {len(keep)} |')
        for r, g in groupby(pairs, lambda p: p[0]):
            v = [e for _, e in g]
            w = [e for e in v if largest(n, r, e)]
            if n <= 21 or w:
                lines.append(f'{n}\t{r}\t{intervals(v)}\t{intervals(w)}')
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    degrees = root/'after-two-layers.txt'
    profiles = transfer()
    if sys.argv[1:] == ['--write']:
        degrees.write_bytes(profiles.encode())
    assert profiles == degrees.read_text()
    target = root/'finite-window.tsv'
    text = window()
    if sys.argv[1:] == ['--write']:
        target.write_bytes(text.encode())
    assert text == target.read_text()
