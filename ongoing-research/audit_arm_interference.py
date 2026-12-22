"""Audit the local exchanges on three triangle owners."""

from collections import Counter
from itertools import combinations, product


def edge(x, y):
    return tuple(sorted((x, y)))


def sides(vertices):
    return {edge(*pair) for pair in combinations(vertices, 2)}


def spokes(base, witness):
    return sides((*base, witness)) - {base}


j, i, k, a, b, c = range(6)
owners = [(j, i, a), (j, k, b), (i, k, c)]
occupied = set().union(*(sides(t) for t in owners))
sites = tuple(range(11))


def eligible_reports(base):
    return [v for v in sites if v not in base and not spokes(base, v) & occupied]


def free_is_triangle_free(free):
    adjacent = [set() for _ in sites]
    for x, y in free:
        adjacent[x].add(y)
        adjacent[y].add(x)
    return all(not adjacent[x] & adjacent[y] for x, y in free)


def exact_report(base, report, free):
    return all((v == report) == (spokes(base, v) <= free)
               for v in eligible_reports(base))


def audit():
    classes = Counter()
    for direction in ("outgoing", "mixed"):
        first = edge(i, a)
        second = edge(k, b) if direction == "outgoing" else edge(j, b)
        for x, y in product(eligible_reports(first), eligible_reports(second)):
            wedge1, wedge2 = spokes(first, x), spokes(second, y)
            reciprocal = bool(wedge1 & wedge2)
            if direction == "mixed":
                assert not reciprocal
            for center in (i, k):
                tip = k if center == i else i
                third = edge(tip, c)
                reports = eligible_reports(third)
                for count in (1, 2, 3):
                    for chosen in combinations(reports, count):
                        free = wedge1 | wedge2 | set().union(*(spokes(third, v) for v in chosen))
                        if not free_is_triangle_free(free):
                            continue
                        if not exact_report(first, x, free) or not exact_report(second, y, free):
                            continue
                        if set(chosen) != {v for v in reports if spokes(third, v) <= free}:
                            continue
                        if not reciprocal and any(
                                not spokes(third, v) & (wedge1 | wedge2) for v in chosen):
                            classes["exchange"] += 1
                            continue
                        if direction == "outgoing":
                            assert reciprocal or (count == 1 and center == i and chosen[0] == y) or (
                                count == 1 and center == k and chosen[0] == x)
                        elif center == i:
                            raise AssertionError("A directed triangle always admits the exchange")
                        else:
                            assert (count == 1 and (chosen[0] == x or y == c)) or (count == 2 and y == c)
                        classes[direction, count] += 1
            for w in sites:
                if w in owners[2]:
                    continue
                star = {edge(v, w) for v in owners[2]}
                free = wedge1 | wedge2 | star
                if star & occupied or not free_is_triangle_free(free):
                    continue
                if not exact_report(first, x, free) or not exact_report(second, y, free):
                    continue
                if not reciprocal and any(
                        not spokes(base, w) & (wedge1 | wedge2)
                        for base in (edge(i, c), edge(k, c))):
                    classes["exchange"] += 1
                    continue
                assert direction == "outgoing" and (reciprocal or x == y == w)
                classes["triple"] += 1
    return classes


if __name__ == "__main__":
    result = audit()
    for label, total in sorted(result.items(), key=lambda item: str(item[0])):
        print(label, total)
    print("PASS")
