"""Check the witness rule when a first opening creates a three-witness side."""

from itertools import combinations

Z, A, B, Y, X, W, U = range(7)


def edge(x, y):
    return tuple(sorted((x, y)))


def triangle(vertices):
    return frozenset(edge(x, y) for x, y in combinations(vertices, 2))


first = triangle((Z, A, B))
second = triangle((Z, Y, X))
first_spokes = first - {edge(A, B)}
second_spokes = second - {edge(Z, Y)}
occupied = first | second
known_leave = frozenset(
    edge(x, y) for x, y in [(A, Y), (B, Y), (A, U), (B, U), (Z, W), (Y, W)]
)
forbidden_leave = {edge(A, X), edge(B, X), edge(W, X)}


def common(edges, u, v):
    return {
        x for pair in edges for x in pair
        if x not in (u, v) and edge(u, x) in edges and edge(v, x) in edges
    }


def witness_rule(edges, protected):
    sets = [common(edges, *pair) for pair in protected]
    nonempty = [witnesses for witnesses in sets if witnesses]
    return len(nonempty) < 2 or len(set.union(*nonempty)) == 1


def has_four(edges):
    labels = sorted(set().union(*edges))
    triples = [triangle(vertices) for vertices in combinations(labels, 3)
               if triangle(vertices) <= edges]

    def find(remaining, size):
        if not size:
            return True
        for i in range(len(remaining) - size + 1):
            selected = remaining[i]
            if find([t for t in remaining[i + 1:] if not t & selected], size - 1):
                return True
        return False

    return find(triples, 4)


def paths():
    seen = set()

    def fill(position, prefix, fresh, slot, left, right):
        if position == 5:
            yield tuple(prefix)
            return
        if position == slot:
            choices = (left,)
        elif position == slot + 1:
            choices = (right,)
        else:
            choices = (*range(7), fresh)
        for x in choices:
            if x in prefix or (position not in (slot, slot + 1) and x in (left, right)):
                continue
            yield from fill(position + 1, (*prefix, x), fresh + (x == fresh),
                            slot, left, right)

    for slot in range(4):
        for u, v in second_spokes:
            for left, right in ((u, v), (v, u)):
                for path in fill(0, (), 7, slot, left, right):
                    if path not in seen:
                        seen.add(path)
                        yield path


checked = 0
for path in paths():
    protected = triangle(path[::2])
    if protected & (occupied | known_leave):
        continue
    requests = {edge(x, y) for x, y in zip(path, path[1:])}
    if requests & {edge(A, B), edge(Z, Y)}:
        continue
    leave = known_leave | (requests - first_spokes - second_spokes)
    if leave & (protected | occupied | forbidden_leave):
        continue
    if any(common(leave, *pair) for pair in leave):
        continue
    if common(leave, Z, Y) != {W} or common(leave, Z, X) or common(leave, X, Y):
        continue
    if not witness_rule(leave | first_spokes, protected):
        continue
    checked += 1
    if not has_four(leave | occupied | protected):
        raise ValueError(f'Unresolved request {path} with leave {sorted(leave)}')

if checked != 264:
    raise ValueError(f'Unexpected path count {checked}')
print(f'PASS: all {checked} possible requests admit four replacement triangles')
