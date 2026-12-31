from itertools import combinations


left = {0, 1, 2, 5, 6}
right = {3, 4, 7, 8}
edges = {tuple(sorted((x, y))) for x in left for y in right} | {(5, 6), (7, 8)}
edges |= {(v, u) for v in range(9) for u in (9, 10)} | {(9, 10)}
packings = {
    (0, 3): [(3, 5, 6), (1, 3, 10), (2, 3, 9), (2, 4, 10), (1, 4, 9), (1, 7, 8),
             (0, 7, 9), (0, 8, 10), (6, 8, 9), (5, 9, 10), (6, 7, 10)],
    (0, 7): [(0, 3, 9), (0, 4, 10), (1, 4, 9), (1, 3, 10), (3, 5, 6), (1, 7, 8),
             (6, 8, 9), (6, 7, 10), (2, 8, 10), (5, 9, 10), (2, 7, 9)],
    (3, 5): [(4, 5, 6), (2, 4, 9), (1, 4, 10), (2, 3, 10), (1, 3, 9), (1, 7, 8),
             (6, 7, 10), (5, 7, 9), (5, 8, 10), (6, 8, 9), (0, 9, 10)],
    (5, 7): [(3, 5, 6), (4, 5, 10), (4, 6, 9), (5, 8, 9), (0, 3, 9), (2, 3, 10),
             (2, 7, 9), (1, 9, 10), (1, 7, 8), (0, 7, 10), (6, 8, 10)],
}
for reserved_base, triangles in packings.items():
    used = [edge for triangle in triangles for edge in combinations(triangle, 2)]
    assert len(used) == len(set(used)) == 33
    assert set(used) <= edges - {reserved_base}
print('PASS four crossing-base reservations of eleven triangles')
