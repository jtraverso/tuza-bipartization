"""Verify the path request for three exceptional double bases."""
from collections import Counter
from itertools import combinations, product

from check_two_witnesses import assign, choices, edges, pack, spokes
from three_reserves import pattern


def triangle_free(edge_set):
    neighbors = {}
    for x, y in edge_set:
        neighbors.setdefault(x, set()).add(y)
        neighbors.setdefault(y, set()).add(x)
    return not any(neighbors[x] & neighbors[y] for x, y in edge_set)


def concrete(bases, data, free, packed, weak):
    known = free.union(*(spokes(b, v) for b, (local, _, blocked) in zip(bases, data)
                         for v in local + blocked))
    if not triangle_free(known):
        return None
    all_vertices = set().union(*known, *packed)
    endpoints = set().union(*bases)

    def extra_witnesses(i, graph, vertices, selected):
        if i == len(weak):
            if pack(graph | packed, len(packed) // 3 + 1):
                return None
            return graph
        j = weak[i]
        witness_pair = selected[j]
        for w in sorted(vertices - set(witness_pair) - set(bases[j])) + [max(vertices) + 1]:
            new = spokes(witness_pair, w)
            if new & packed:
                continue
            free_graph = graph | new
            verts = vertices | {w}
            if not triangle_free(free_graph):
                continue
            if any(sum(spokes(bases[k], v) <= free_graph for v in verts - set(bases[k])) > 2
                   for k in weak):
                continue
            unresolved = extra_witnesses(i + 1, free_graph, verts, selected)
            if unresolved is not None:
                return unresolved
        return None

    def identify(i, graph, vertices, selected):
        if i == len(bases):
            # A concrete reassignment can also directly certify the placement.
            lists = [[spokes(b, w) for w in ws if not spokes(b, w) & free]
                     for b, ws in zip(bases, selected)]
            if any(len(set().union(*combo)) == 2 * len(bases) for combo in product(*lists)):
                return None
            return extra_witnesses(0, graph, vertices, selected)
        local, count, blocked = data[i]
        valid = [v for v in sorted(vertices - endpoints)
                 if not spokes(bases[i], v) & (free | packed)]
        for fresh in range(count + 1):
            new = tuple(range(max(vertices) + 1, max(vertices) + 1 + fresh))
            for subset in combinations(valid, count - fresh):
                ws = local + blocked + subset + new
                inherited = graph.union(*(spokes(bases[i], w) for w in ws))
                verts = vertices.union(new)
                if not triangle_free(inherited):
                    continue
                if any(sum(spokes(bases[k], v) <= inherited for v in verts - set(bases[k])) > 2
                       for k in weak):
                    continue
                unresolved = identify(i + 1, inherited, verts, selected + [ws])
                if unresolved is not None:
                    return unresolved
        return None

    return identify(0, known, all_vertices, [])


def run(path, protected, count):
    tally = Counter()
    for bases, free, packed in pattern(path, protected):
        if len(bases) != count:
            continue
        tally["placements"] += 1
        for weak_size in range(1, count + 1):
            for weak in combinations(range(count), weak_size):
                possibilities = [choices(b, set().union(*bases), free, packed, 2 if i in weak else 3)
                                 for i, b in enumerate(bases)]
                for data in product(*possibilities):
                    if assign(bases, data):
                        tally["assigned"] += 1
                        continue
                    tally["concrete"] += 1
                    failure = concrete(bases, data, free, packed, weak)
                    if failure:
                        print("OPEN", bases, free, packed, weak, data, sorted(failure), tally)
                        return 1
    assert tally == Counter(assigned=56429, concrete=1283, placements=152)
    print("PASS", count, tally)
    return 0


if __name__ == "__main__":
    path = [(0, 1), (1, 2), (2, 3), (3, 4)]
    raise SystemExit(run(path, edges([0, 2, 4]), 3))
