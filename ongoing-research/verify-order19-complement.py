from collections import defaultdict
from hashlib import sha256
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path


def complement_partitions():
    for s in range(9):
        w = 19 - s
        max_part = w - (s + 2)
        for sizes in combinations_with_replacement(range(1, max_part + 1, 2), s + 3):
            if sum(sizes) != w:
                continue
            totals = {0}
            for p in sizes:
                totals |= {x + p for x in totals}
            cut = max(x * (w - x) for x in totals)
            if 2 * cut + 11 * s - comb(s, 2) > 124:
                continue
            edge_bound = 7 * s + sum(p * min(7, p - 1) // 2 for p in sizes)
            degree_bound = (7 * s + sum(p * min(7, p + s - 1) for p in sizes)) // 2
            yield s, sizes, cut, min(edge_bound, degree_bound)


folder = Path(__file__).resolve().parent
source = (folder / "order19-anchored.txt").read_bytes()
assert sha256(source).hexdigest() == "f9fb5d47789c143d09147efa8dcf32137119d4fd2a982d250e64f4bdc874c821"
rows = list(complement_partitions())
assert rows == [
    (0, (1, 1, 17), 34, 59),
    (0, (1, 3, 15), 60, 55),
    (1, (1, 1, 1, 15), 45, 57),
    (8, (1,) * 11, 30, 56),
]
assert all(bound < 60 for _, _, _, bound in rows)
assert 110 * 5 > 61 * 9
assert 252 * (62 * 9 - 111 * 5) == 84 * 9
odd_cut_counts = [
    sum(comb(t, j) * comb(10 - t, 5 - j) for j in (1, 3, 5) if j <= t and 5 - j <= 10 - t)
    for t in (2, 4, 6, 8, 10)
]
assert odd_cut_counts == [140, 120, 132, 112, 252]
assert min(odd_cut_counts) > 84

# The two conditional cut means give 20 <= D + D' - 8w <= 28.
assert (444 * 2 - 62 * 14, (62 * 56 - 3330) // 5) == (20, 28)
assert [d for d in (12, 14, 16, 18) if d != 16] == [12, 14, 18]
# A degree sum 28 needs two other degree sums of at least 28.
assert 3 * (28 - 22) > 24 - 12
degree_patterns = []
for d in (12, 14, 18):
    increments = [D - 22 for D in range(26, 45 - d, 2) if D != 28]
    for count in range((24 - d) // 4 + 1):
        for pattern in combinations_with_replacement(increments, count):
            if sum(pattern) == 24 - d:
                degree_patterns.append((d, pattern))
assert degree_patterns == [(12, (4, 8)), (12, (4, 4, 4))]
assert 26 + 30 - 8 * 3 > 28
assert 8 + 36 + 2 * 2 * 4 + 4 == 64 > 62

excluded_profiles = [(19, 24, 110, 11), (19, 24, 111, 11)]
profiles = defaultdict(list)
removed = []
for line in source.decode().splitlines():
    n, r, e, *degrees = map(int, line.split())
    for d in degrees:
        if (n, r, e, d) in excluded_profiles:
            removed.append((n, r, e, d))
        else:
            profiles[n, r, e].append(d)
assert sorted(removed) == excluded_profiles
expected = "".join(
    " ".join(map(str, (n, r, e, *degrees))) + "\n"
    for (n, r, e), degrees in profiles.items()
)
assert (folder / "order19-complement.txt").read_text(encoding="utf-8") == expected
assert len(profiles) == 43 and sum(map(len, profiles.values())) == 193
print("PASS: excluded degree 11 at both 110 and 111 edges with packing number 24. 43 pairs and 193 profiles remain.")
