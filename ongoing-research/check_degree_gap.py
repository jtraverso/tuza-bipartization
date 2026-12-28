"""Local inputs for the degree gap lemmas. Run with the same BASE as check_degree_support.py."""
from check_order18_later import decision, Q, here


def conditions(r, e, d, k):
    g = Q.G2(18, e, k, d, e-2*r-1)
    def bad(j):
        E = e-k-j
        b = 2*r-k//2-j+int(k == 2*j and j%2 == 1)
        hi = d if k > d else 2*E//17
        return {u for u in range(d-1-(j > 0), hi+1)
                if not decision(17, E, r-j, b, u)}
    allowed = [bad(j) for j in range(g+1)]
    absent = not all(allowed)
    off_edge = absent or any(not any(u < d for u in S) for S in allowed)
    off_triangle = off_edge or any(d-2 not in S for S in allowed[1:])
    return absent, off_edge, off_triangle, bad


for d in (6, 7):
    for k in range(d, 14):
        absent, _, _, bad = conditions(17, 97, d, k)
        assert absent or (k <= 8 and not bad(1))
for e in (97, 98, 99):
    for k in range(8, 13):
        absent, _, off_triangle, bad = conditions(18, e, 8, k)
        if k == 8:
            assert not bad(2)
        elif k == 12:
            assert off_triangle
        else:
            assert absent
assert not conditions(20, 100, 6, 6)[3](1)
for k in range(6, 10):
    assert conditions(20, 100, 6, k)[1]
for e in (100, 101, 102):
    for k, limit in ((8, 2), (9, 3), (10, 3), (11, None), (12, None)):
        absent, _, off_triangle, bad = conditions(20, e, 8, k)
        if limit is not None:
            assert absent or any(not bad(j) for j in range(limit+2))
        elif k == 11:
            assert absent
        else:
            assert off_triangle
for e in (98, 99):
    for k in range(8, 13):
        absent, _, off_triangle, bad = conditions(19, e, 8, k)
        if k <= 9:
            assert absent or any(not bad(j) for j in range(4))
        elif k == 10:
            assert off_triangle and (absent or any(not bad(j) for j in range(5)))
        else:
            assert off_triangle
for e, d in ((97, 6), (98, 7)):
    for k in range(d, 13):
        absent, _, _, bad = conditions(18, e, d, k)
        assert absent or (k <= 9 and any(not bad(j) for j in range(3)))
assert conditions(18, 97, 6, 13)[1]
for e, d in ((94, 6), (95, 6), (95, 7), (96, 6), (96, 7)):
    assert not conditions(17, e, d, d)[3](1)
    for k in range(d, 19-d):
        absent, off_edge, _, bad = conditions(17, e, d, k)
        if (e, d, k) == (94, 6, 12):
            assert not any(u < d for u in bad(5))
        else:
            assert off_edge or not any(u < d for u in bad(1)), (e, d, k)
for k in (7, 8):
    assert not any(u < 7 for u in conditions(17, 94, 7, k)[3](1))
assert not conditions(17, 94, 7, 7)[3](1)
for k in (8, 9):
    _, _, off_triangle, bad = conditions(17, 94, 8, k)
    assert off_triangle and any(not bad(j) for j in range(k-5))
print("PASS degree gap inputs")

excluded = {(17, 94, 8), (18, 97, 6), (18, 98, 7), (17, 97, 6), (17, 97, 7), (20, 100, 6)}
excluded.update((17, e, d) for e in (94, 95, 96) for d in (6, 7))
excluded.update((18, e, 8) for e in (97, 98, 99))
excluded.update((19, e, 8) for e in (98, 99))
excluded.update((20, e, 8) for e in (100, 101, 102))
result = []
for line in (here/"order18-support.txt").read_text().splitlines():
    r, e, *degrees = map(int, line.split())
    left = [d for d in degrees if (r, e, d) not in excluded]
    if left:
        result.append([r, e, *left])
assert result == [list(map(int, line.split())) for line in (here/"order18-gap.txt").read_text().splitlines()]
assert (len(result), sum(len(row)-2 for row in result)) == (9, 25)
print("PASS 25 profiles in 9 pairs")
