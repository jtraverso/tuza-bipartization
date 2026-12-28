"""Local witness assignments. This imports and rechecks the original lemma."""
from collections import Counter
from itertools import combinations, product
from three_reserves import edges, spokes, pattern


def choices(base, endpoints, free, packed, size):
    labels = (endpoints | set().union(*free)) - set(base)
    possible = [v for v in sorted(labels) if not spokes(base, v) & packed]
    blocked = [v for v in possible if spokes(base, v) & free]
    local = [v for v in possible if v in endpoints and v not in blocked]
    for i in range(size + 1):
        for lost in combinations(blocked, i):
            for j in range(size - i + 1):
                for near in combinations(local, j):
                    yield near, size - i - j, lost


def assign(bases, data):
    def local(rest, used):
        if not rest:
            return True
        i, *others = rest
        return any(local(others, used | spokes(bases[i], v))
                   for v in data[i][0] if not used & spokes(bases[i], v))

    def greedy(rest, chosen):
        for i in rest:
            conflicts = sum(bool(set(bases[i]) & set(bases[j])) for j in chosen)
            if data[i][1] > conflicts and greedy(rest - {i}, chosen | {i}):
                return True
        return local(sorted(rest), set())

    return greedy(set(range(len(bases))), set())


def pack(graph, count):
    if not count:
        return True
    if len(graph) < 3 * count:
        return False
    return any(pack(graph - edges(t), count - 1)
               for t in combinations(set().union(*graph), 3) if edges(t) <= graph)


def check(path, protected):
    tally = Counter()
    for bases, free, packed in pattern(path, protected):
        endpoints = set().union(*bases)
        for size in range(1, len(bases) + 1):
            for weak in combinations(range(len(bases)), size):
                if len(set().union(*(bases[i] for i in weak))) != 2 * size:
                    continue
                options = [choices(b, endpoints, free, packed, 2 if i in weak else 3)
                           for i, b in enumerate(bases)]
                for data in product(*options):
                    if assign(bases, data):
                        continue
                    known = free.copy()
                    for b, (near, _, lost) in zip(bases, data):
                        for v in near + lost:
                            known.update(spokes(b, v))
                    labels = set().union(*known)
                    graph = packed | known
                    if any(all(spokes(bases[i], v) <= known for v in bases[j])
                           for i, j in combinations(weak, 2)):
                        tally['rectangle'] += 1
                        continue
                    blocked = False
                    for i in weak:
                        partners = [v for v in labels if spokes(bases[i], v) <= known]
                        for u, v in edges(partners) & packed:
                            block = set(bases[i]) | {u, v}
                            if any(spokes(block, w) <= graph
                                   for w in set().union(*graph) - block):
                                blocked = True
                    if blocked:
                        tally['clique'] += 1
                        continue
                    if len(bases) == 4 and size == 2 and all(
                            not near and not lost for near, _, lost in data):
                        tally['lists'] += 1
                        continue
                    count = len(packed) // 3
                    if any(ext > len(labels - endpoints) and pack(graph - {b}, count)
                           for b, (_, ext, _) in zip(bases, data)) or pack(graph, count + 1):
                        tally['augmentation'] += 1
                        continue
                    raise AssertionError((bases, free, packed, weak, data))
    return tally

if __name__ == '__main__':
    triangle = check([(0, 1), (0, 2), (1, 2)], set())
    path = check([(0, 1), (1, 2), (2, 3), (3, 4)], edges([0, 2, 4]))
    print(triangle, path)
    assert triangle == Counter(rectangle=3)
    assert path == Counter(rectangle=8259, clique=914, augmentation=144, lists=2)
    print('PASS: simultaneous reservations with two witnesses')
