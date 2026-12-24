"""Replay the order and degree budgets for the post-deletion reserve."""
from collections import Counter
from itertools import combinations
from math import comb

from ventana20 import cap, cost


def threshold(n):
    return n * (n - 1) // 4 + 1


def reserve(n, e, r, d):
    return max(0, d - (e - r - threshold(n - 1)), (d + 2) // 4)


def child_cut(n, e, capacity):
    bound = cost(n, e, capacity)
    if e - capacity >= threshold(n):
        bound = min(bound, 2 * capacity)
    return bound


def original_matching(n, d, cut_cap):
    k = min(d // 2, max(0, 2 * d - n))
    while k < d // 2:
        edges = max(comb(2 * k + 1, 2), comb(k, 2) + k * (d - k))
        if d * d - 2 * edges <= cut_cap:
            break
        k += 1
    return k


def profiles(n):
    initial, adjusted = Counter(), Counter()
    pairs = 0
    excluded = []
    for r in range(5, comb(n, 2) // 3 + 1):
        for e in range(threshold(n) + r, cap(n, r) + 1):
            if e - 3 * r >= (n - 1) ** 2 // 4 - 5 or cost(n, e, r) <= 2 * r:
                continue
            pairs += 1
            all_degrees_excluded = True
            for d in range(max(0, e - cap(n - 1, r)), 2 * e // n + 1):
                k = reserve(n, e, r, d)
                initial[k] += 1
                small = next((j for j in range(min(k, d // 2) + 1)
                              if child_cut(n - 1, e - d, r - j) + d // 2 <= 2 * r), k)
                adjusted[k, small] += 1
                guarantee = original_matching(n, d, e - 2 * r - 1)
                all_degrees_excluded &= any(
                    child_cut(n - 1, e - d - j, r - j) + j + d // 2 <= 2 * r
                    for j in range(guarantee + 1))
            if all_degrees_excluded:
                excluded.append((r, e))
    return pairs, dict(sorted(initial.items())), adjusted, excluded


def two_matching_cap(d, edges):
    if d < 4:
        return 0
    bipartite = edges * edges // 4 - max(0, edges - d + 2)
    return max(bipartite, 5 if edges == 5 and d >= 5 else 0)


def check_moments():
    checked = 0
    for d in range(4, 7):
        edges = tuple(combinations(range(d), 2))
        edge_masks = [sum(1 << v for v in pair) for pair in edges]
        triangles = tuple(sum(1 << i for i, pair in enumerate(edges) if set(pair) <= set(t))
                          for t in combinations(range(d), 3))
        pairs = tuple((i, j) for i, j in combinations(range(len(edges)), 2)
                      if not edge_masks[i] & edge_masks[j])
        triples = tuple(sum(1 << i for i in triple)
                        for triple in combinations(range(len(edges)), 3)
                        if (edge_masks[triple[0]] | edge_masks[triple[1]] |
                            edge_masks[triple[2]]).bit_count() == 6)
        obstructions = (*triangles, *triples)
        moments = Counter()
        for mask in range(1 << len(edges)):
            if any(mask & t == t for t in obstructions):
                continue
            size = mask.bit_count()
            matches = sum(bool(mask & (1 << i)) and bool(mask & (1 << j))
                          for i, j in pairs)
            moments[size] = max(moments[size], matches)
            checked += 1
        expected = {f: two_matching_cap(d, f) for f in range(2 * (d - 2) + 1)}
        if dict(moments) != expected:
            raise ArithmeticError(("two-matching bound", d, dict(moments), expected))
    return checked


def check_order_budgets():
    expected = (
        (250, {0: 229, 1: 675, 2: 931, 3: 410}),
        (336, {0: 313, 1: 872, 2: 1179, 3: 748, 4: 18}),
        (422, {0: 431, 1: 1159, 2: 1534, 3: 1152, 4: 61}),
        (527, {0: 502, 1: 1332, 2: 1748, 3: 1651, 4: 227}),
    )
    improved_counts = (171, 230, 327, 445)
    excluded_counts = (2, 9, 1, 24)
    for n, want in enumerate(expected, 17):
        pairs, initial, adjusted, excluded = profiles(n)
        if (pairs, initial) != want:
            raise ArithmeticError((n, pairs, initial, want))
        improved = sum(count for (old, new), count in adjusted.items() if new < old)
        if improved != improved_counts[n - 17] or len(excluded) != excluded_counts[n - 17]:
            raise ArithmeticError(("adjusted reserves", n, improved, excluded))
        if n == 17 and excluded != [(22, 111), (27, 117)]:
            raise ArithmeticError(("incorrect order-17 profile exclusion", excluded))
        print(n, pairs, initial, improved, excluded, flush=True)
    for n in range(17, 74):
        # The degree bound's slope in m is below one. Its largest
        # density debit is therefore attained at the first m.
        m = threshold(n)
        r = (m - 2) // 3
        d = 2 * (m + r) // n
        if d - (m - threshold(n - 1)) > (n + 4) // 6:
            raise ArithmeticError(("uniform density debit", n))
        if reserve(n, m + r, r, d) > (n + 4) // 6:
            raise ArithmeticError(("first-slice reserve", n))
    print("PASS reserve budgets at orders 17 through 73", flush=True)


def check_explicit_examples():
    # A and B are the two small parts of the child tripartite graph.
    # A cyclic Latin square places all their pairs at different spokes.
    for n in range(17, 74):
        a = (n - 1) // 4
        b = n - 1 - 2 * a
        left, right = tuple(range(a)), tuple(range(a, 2 * a))
        wide = tuple(range(2 * a, n - 1))
        vertices = left + right
        fringe = threshold(n) - 2 * a * b
        size = (fringe + 1) // 3  # ceil((fringe-1)/3)
        if not 1 <= size <= min(a, fringe) or fringe > len(vertices):
            raise ArithmeticError(("test instance degrees", n, fringe, size))
        packing = tuple((left[i], right[j], wide[(i+j) % a])
                        for i in range(a) for j in range(a))
        child_edges = set(combinations(range(n - 1), 2))
        child_edges.difference_update(combinations(left, 2))
        child_edges.difference_update(combinations(right, 2))
        child_edges.difference_update(combinations(wide, 2))
        used = {edge for triangle in packing for edge in combinations(triangle, 2)}
        if len(used) != 3 * a * a or not used <= child_edges:
            raise ArithmeticError(("invalid packing", n))
        free = child_edges - used
        picked = set(vertices[:fringe] + wide[:size])
        if any(set(edge) <= picked for edge in free):
            raise ArithmeticError(("initial link should be empty", n))
        for x, y, anchor in packing:
            witnesses = sum((x, w) in free and (y, w) in free for w in wide)
            if witnesses < max(3, size):
                raise ArithmeticError(("too few reporters", n, x, y, witnesses))
        opened = free | {(x, z) for x, y, z in packing} | {(y, z) for x, y, z in packing}
        witness_matching = tuple(zip(vertices[:size], wide[:size]))
        matching_vertices = {v for edge in witness_matching for v in edge}
        if (len(matching_vertices) != 2 * size or not matching_vertices <= picked or
            not set(witness_matching) <= opened):
            raise ArithmeticError(("missing simultaneous reserve", n))
        e = len(child_edges) + len(picked)
        r = a * a + size
        if e - r != threshold(n) or size < reserve(n, e, r, len(picked)):
            raise ArithmeticError(("example misses induction budget", n))
    print("PASS explicit tripartite-child examples at 57 orders", flush=True)

    # Order 17 with an edge between two pivots. The retained child
    # is K_{4,4,7}, with four anchors and three unused reporters.
    pivots = (15, 16)
    anchor_edges = {(i, 8 + (i + j) % 4): (i, 4 + j)
                    for i in range(4) for j in range(4)}
    packing = {tuple(sorted((*base, anchor)))
               for (_, anchor), base in anchor_edges.items()}
    neighbors = tuple(set(range(7)) | {8, 9} for _ in pivots)
    request = ((0, 8), (1, 8), (1, 9), (2, 9))
    bases = tuple(anchor_edges[edge] for edge in request)
    if len(set(bases)) != 4:
        raise ArithmeticError("the test path must meet four distinct pieces")
    for edge, base in zip(request, bases):
        packing.remove(tuple(sorted((*base, edge[1]))))
    packing.update((*base, w) for base, w in zip(bases, (12, 12, 13, 13)))
    added = tuple((*base, pivots[i % 2]) for i, base in enumerate(request))
    for i, base in enumerate(request):
        if not set(base) <= neighbors[i % 2]:
            raise ArithmeticError(("incompatible path edge", i, base))
    if 3 not in neighbors[0] & neighbors[1] or any(3 in edge for edge in request):
        raise ArithmeticError("the extra triangle must avoid the path")
    packing.update((*added, (3, *pivots)))
    allowed = {(u, v) for u, v in combinations(range(15), 2)
               if (0 if u < 4 else 1 if u < 8 else 2) !=
                  (0 if v < 4 else 1 if v < 8 else 2)}
    allowed.update((v, z) for z, group in zip(pivots, neighbors) for v in group)
    allowed.add(pivots)
    used = {edge for triangle in packing for edge in combinations(triangle, 2)}
    if len(packing) != 21 or len(used) != 63 or not used <= allowed:
        raise ArithmeticError("invalid explicit two-pivot packing")
    L = sum(map(len, neighbors)) + 1
    if len(allowed) - 21 - L + 5 < threshold(15) or (L - 1) // 2 > 10:
        raise ArithmeticError("example misses two-pivot induction budget")
    print("PASS order-17 path reserve of five triangles", flush=True)


if __name__ == "__main__":
    check_order_budgets()
    print("PASS", check_moments(), "small triangle-free links", flush=True)
    check_explicit_examples()
