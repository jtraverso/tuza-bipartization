"""Check the four-triple patterns, cut arithmetic, replay coverage, and profile update.
Run both C++ programs separately to regenerate the enumerations.
"""
from itertools import combinations, permutations
from math import isqrt
from pathlib import Path

def lines(name):
    return Path(name).read_text(encoding="utf-8-sig").splitlines()

def patterns(n):
    multi = [s for s in range(1, 1 << n) if s.bit_count() >= 2]
    for bits in range(1 << len(multi)):
        shared = [m for j, m in enumerate(multi) if bits >> j & 1]
        if any((a & b).bit_count() > 1 for a, b in combinations(shared, 2)):
            continue
        left = [3 - sum(s >> i & 1 for s in shared) for i in range(n)]
        if any(k < 0 for k in left):
            continue
        def image(p):
            return sorted(sum((m >> i & 1) << p[i] for i in range(n)) for m in shared)
        if min(map(image, permutations(range(n)))) == shared:
            yield sorted(shared, key=lambda x: -x.bit_count()) + [
                1 << i for i, count in enumerate(left) for _ in range(count)]

pat = [list(patterns(i)) for i in range(5)]
assert list(map(len, pat)) == [1, 1, 2, 5, 16]
pairs = [(k, len(v), *v, 4-k, len(w), *w)
         for k in (4, 3, 2) for v in pat[k] for w in pat[4-k]]
assert pairs == [tuple(map(int, row.split())) for row in lines("four.txt")]

def results(name, label, width):
    for row in lines(name):
        tag, *values = row.split()
        if tag == "status" and label == "PASS":
            continue
        assert tag == label and len(values) == width
        assert all(x.isdigit() for x in values)
        yield tuple(map(int, values))

low = list(results("light-replay.txt", "ROW", 8))
assert [row[:2] for row in low] == [(n, i) for n in range(18, 22) for i in range(25)]
assert all(nodes >= matrices >= rich >= ok and complete >= tests
           for n, i, nodes, matrices, rich, ok, complete, tests in low)
assert [sum(row[i] for row in low if row[0] == 18) for i in (6, 7)] == [972, 604]
high = list(results("eleven-replay.txt", "PASS", 9))
expected = []
for n in range(18, 22):
    T = n*(n-1)//4
    stop = (n-1)**2//4-5
    for f in range(T-21, stop):
        j = (f-T+21)//2
        expected.append((n, f, 3+2*j, 11-j))
        for d in range((2*f+n-1)//n, n):
            assert n-1-d <= 11 or (n, f, d) == (21, 84, 8)
assert len(expected) == 46 and expected == [row[:4] for row in high]
assert all(shapes >= eligible and nodes >= leaves >= tested
           for n, f, cap, count, shapes, eligible, nodes, leaves, tested in high)
print("PASS 25 patterns, 100 light rows, 46 dense rows")

for n in range(22, 36):
    T = n*(n-1)//4
    def Q(i):
        return (n-i)**2//4
    if n < 26:
        C = 1+isqrt(Q(1)+1-Q(2)-5)
        assert 11 >= C+6 and T-21-C > Q(4)+9
        assert (Q(2)+5-T+21+1)//2 == [6, 5, 5, 4][n-22]
        continue
    for t in (0, 1, 2):
        A = 5*t*t+2*t*(n-5*t)
        assert A+Q(5*t) == Q(t)+t*t
        if t < 2:
            assert A+2*(n-5*t)-7+Q(5*t+7) < T-21
        else:
            assert A+Q(11)+1 <= T-21 and (n == 26 or A+Q(11)+1 < T-21)
    assert Q(1)+1-T+21 <= 16 and Q(2)+4-T+21 <= 7
    q = n-5
    for a in range(q+1):
        b = q-a
        U = 16-Q(5)+a*b
        if a <= U:
            assert U-a <= 6 and 2*min(a,b)-U >= 4
            if a <= U-2:
                assert b > 2*(U-2-a)
    assert max(Q(4)+6, Q(6)+n+3) < T-30
    if n >= 32:
        assert Q(3)+6 < T-30
        continue
    budget, amin, bmin, stop = [
        (6, 12, 9, 4), (5, 13, 10, 4), (3, 14, 11, 3), (2, 15, 12, 3),
        (1, 16, 13, 3), (0, 17, 14, 2)][n-26]
    assert (Q(2)+5-T+22)//2 == stop
    assert 1+isqrt(Q(1)-Q(2)-4) <= 4 and T-25 > Q(4)+9
    assert Q(3)+6-T+30 == budget
    for a in range(n+1):
        b = n-a
        if (a-3)*b < T-36:
            continue
        assert a >= amin and b >= bmin
        for p in range(stop):
            if n == 26:
                c = [9, 9, 8, 6][p]
                if (a-3)*b < 141-c-6:
                    continue
                assert a >= (12 if p < 2 else 13)
                M = c-3
                for w in range(M+1):
                    if w < [4, 4, 3, 2][p]:
                        assert min(a-5-w, b-w) >= 4 and 6+w < 11-p
                        continue
                    for d in range(M-w+1):
                        slack = M-d-w
                        if d == 2:
                            assert slack == 0 and w < 6 and 4+2*p <= a-5
                        else:
                            assert d <= 1 and (slack <= 1 or d == 0)
                            k = 3 if slack <= 1 else 2
                            assert a-5-w//k > min(2*d+2*p,c+d)
                continue
            c = [9, 8, 7, 4][p] if n == 27 else (9 if p == 0 else 7)
            for w in range(budget+c-9+1):
                if n == 27 and p <= 2 and w == 5-p:
                    assert w == budget+c-9 and a-5-w > 2*p
                else:
                    assert min(a-5-w, b-w) >= 4 and 6+w < 11-p
for r in range(8, 11):
    for p in range(r-4):
        h = 163-2*r
        f = h+2*p
        if f >= 149:
            continue
        c = {143: 8, 145: 7, 147: 6}[f]
        assert c <= r-2 and h-c >= 135
        for a in range(27):
            b = 26-a
            for w in range(4):
                if (a-3)*b+6-w < h-c:
                    continue
                assert min(a-5-w, b-w) >= 4
                if r-p <= 6+w:
                    assert (r,p,w) == (10,1,3) and a-5-w > 2*p
print("PASS heavy-triangle and pentagon bounds")

def profiles(name):
    return [tuple(map(int, row.split())) for row in lines(name)]

old = profiles("order18-ten.txt")
new = [row for row in old if row[1]-3*row[0] < 55]
assert new == profiles("order18-eleven.txt")
assert [row[:2] for row in old if row not in new] == [
    (r, 3*r+h) for r in range(11, 16) for h in (55, 56)]
assert (len(new), sum(len(row)-2 for row in new)) == (64, 308)
print("PASS order 18, 64 remaining pairs and 308 minimum-degree profiles")
