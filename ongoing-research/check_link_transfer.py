"""Propagate degree and neighborhood matching intervals. No graph generation."""
from functools import lru_cache
from math import comb
from check_degree_support import support, Q, max_edges as U, rows


@lru_cache(None)
def intervals(n, e, s, B, d):
    D = support(n, e, s, B, d)
    if not D or n == 15:
        return {k: (0, k//2) for k in D}
    K = e-B-1
    children = {}
    types = set()
    for k in sorted(D):
        steps = children[k] = []
        g = Q.G2(n, e, k, d, K)
        for j in range(min(s, k//2)+1):
            E = e-k-j
            b = B-k//2-j+int(k == 2*j and j%2 == 1)
            hi = min(d if k > d else n, 2*E//(n-1))
            options = [intervals(n-1, E, s-j, b, u)
                       for u in range(max(0, d-1-(j > 0)), hi+1)]
            options = [c for c in options if c]
            if not options:
                break
            steps.append(options)
            if j >= g and U(k, j)+comb(n-1-k, 2) > B:
                types.add((k, j))
        if k == d and not types:
            return {}

    def fits(c, l, M, loss):
        return l in c and c[l][0] <= M <= c[l][1]+loss

    # Role 0 outside, 1 isolated neighbor, 2 exposed nonisolated, 3 covered.
    def allows(v, w, role):
        k, m = v
        l, M = w
        for j in range(m+1):
            options = children[k][j]
            if role == 3 and j and not any(fits(c, l-2, M, j+1) for c in options):
                return False
            if role != 3 or j < m:
                loss = 0 if role == 1 else j+(role >= 2)
                if not any(fits(c, l-(role > 0), M, loss) for c in options):
                    return False
        return True

    def missing(k, m, l, M, i):
        t = l-1-i
        return comb(t, 2)-U(t, M-(i > 0)) > comb(n-1-k, 2)+U(k, m)-B-1

    @lru_cache(None)
    def roles(v, w):
        k, m = v
        l, M = w
        ans = set()
        if max(k, l) < n-1 and allows(v, w, 0):
            ans.add(0)
        if k > 2*m and k+l <= n and not missing(k, m, l, M, 0) and allows(v, w, 1):
            ans.add(1)
        i = min(k-1, l-1, U(k, m)-m+1, U(l, M)-M+1)
        if m and M and i >= max(1, k+l-n) and not missing(k, m, l, M, i):
            if allows(v, w, 3):
                ans.add(3)
                if k > 2*m and allows(v, w, 2):
                    ans.add(2)
        return ans

    def possible(v):
        k, m = v
        pools = [[], [], [], []]
        for w in types:
            for role in roles(v, w):
                if (3 if role >= 2 else role) in roles(w, v):
                    pools[role].append(w)

        def test(j, c):
            total_lo = total_hi = near = far = 0
            minimum = k == d
            groups = ((n-1-k, 0, 0, j), (k-2*m, 1, 2, j+1),
                      (2*(m-j), 1, 3, j+1), (2*j, 2, 3, j+1))
            for count, drop, role, loss in groups:
                if not count:
                    continue
                L = [l for l, M in pools[role] if fits(c, l-drop, M, loss)]
                if role == 2:
                    L.extend(l for l, M in pools[1] if fits(c, l-1, M, 0))
                if not L:
                    return False
                lo, hi = min(L), max(L)
                minimum |= lo == d
                total_lo += count*lo
                total_hi += count*hi
                if drop:
                    near += count*lo
                else:
                    far += count*hi
            return (minimum and total_lo <= 2*e-k <= total_hi
                    and max(near, 2*e-k-far) <= K+2*U(k, m))

        return all(any(test(j, c) for c in children[k][j]) for j in range(m, -1, -1))

    while any(k == d for k, m in types):
        old = types.copy()
        for v in sorted(old):
            if not possible(v):
                types.remove(v)
        if old == types:
            break
    roles.cache_clear()
    if not any(k == d for k, m in types):
        return {}
    return {k: (min(L), max(L)) for k in D if (L := [m for l, m in types if l == k])}


left = {}
for r, e, *degrees in reversed(rows("order18-gap.txt")):
    for d in degrees:
        data = intervals(18, e, r, 2*r, d)
        print(r, e, d, data, flush=True)
        if data:
            left[r,e,d] = data

assert set(left) == {(19,96,10), (20,97,8), (20,97,9), (20,97,10)}
for (r,e,d), data in left.items():
    assert data[d][1] == d-6
    if d == 8:
        assert 9 not in data and data[8][0] == 2
        # At v of degree 8 a two-edge reservation leaves minimum at least 8.
        assert not any(intervals(17, 87, 18, 34, u) for u in (6, 7))
    if d == 9:
        assert data[10][1] <= 4
print("PASS: 21 exclusions and the hypotheses of the four written proofs")
