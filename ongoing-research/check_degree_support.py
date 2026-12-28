"""Degree support under simultaneous triangle reservations. No graph search."""
from functools import lru_cache
from math import comb
from check_order18_later import Q, decision, here, after, prior


def max_edges(k, j):
    return min(comb(k, 2), max(comb(2*j+1, 2), comb(j, 2)+j*(k-j)))


@lru_cache(None)
def support(n, e, s, B, d):
    """Possible degrees in a counterexample, with the empty set proving the bound."""
    if decision(n, e, s, B, d):
        return frozenset()
    D = set(range(d, n))
    if n == 14:
        return frozenset(D)

    @lru_cache(None)
    def children(k, j):
        E = e-k-j
        b = B-k//2-j+int(2*j == k and j%2 == 1)
        hi = min(d if k > d else n, 2*E//(n-1))
        return {u: support(n-1, E, s-j, b, u)
                for u in range(max(0, d-1-(j > 0)), hi+1)}

    K = e-B-1
    g = {k: min(s, Q.G2(n, e, k, d, K)) for k in D}
    # Degrees opposite a fixed minimum vertex on an edge or a triangle.
    edge = {k for k in D if all(any(C for u, C in children(k, j).items() if u < d)
                                for j in range(g[k]+1))}
    tri = {k for k in edge if all(children(k, j).get(d-2) for j in range(1, g[k]+1))}

    def possible(k, j, maximum=False):
        for C in children(k, j).values():
            if not C:
                continue
            pools = [D, D & edge, D & tri] if k == d else [D]*3
            sizes = (n-1-k, k-2*j, 2*j)
            groups = [(i, count, pools[i] & {w+i for w in C})
                      for i, count in enumerate(sizes) if count]
            if not all(V for i, c, V in groups):
                continue
            if k > d and not any(d in V for i, c, V in groups):
                continue
            low = sum(c*min(V) for i, c, V in groups)
            high = sum(c*max(V) for i, c, V in groups)
            if not low <= 2*e-k <= high:
                continue
            if maximum:
                neighbor_sum = sum(c*min(V) for i, c, V in groups if i)
                if neighbor_sum > K+2*max_edges(k, j):
                    continue
            return True
        return False

    while d in D:
        old = D.copy()
        for k in sorted(old):
            if (not prior.feasible(D, n-1-(k > d), 2*e-k-d*(k > d))
                    or not all(possible(k, j) for j in range(g[k]+1))
                    or not any(possible(k, j, True) for j in range(g[k], min(k//2, s)+1))):
                D.remove(k)
        if old == D:
            return frozenset(D)
    return frozenset()


def rows(name):
    return [list(map(int, line.split())) for line in (here/name).read_text().splitlines()]


before = rows("order18-twenty-one.txt")
assert before == [row for row in after if row[0] < 21]
result = []
for r, e, *degrees in before:
    left = [d for d in degrees if support(18, e, r, 2*r, d)]
    print(r, e, left, flush=True)
    if left:
        result.append([r, e, *left])
print("Pairs", len(result), "profiles", sum(len(row)-2 for row in result))
assert result == rows("order18-support.txt")
