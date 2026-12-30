"""Check coverage of the recorded multiple-opening crossing budgets."""

from pathlib import Path
import re

directory = Path(__file__).resolve().parent
catalogs = {
    'transfer60-arbitrary-52-57.txt': lambda x, u: 52 <= x <= 57,
    'transfer60-arbitrary-51-sizes-2-6.txt': lambda x, u: x == 51 and u in (2, 6),
    'transfer60-collections.txt': lambda x, u: x == 51 and u in (3, 5),
    'transfer60-collections-slack.txt': lambda x, u: x == 51 and 3 <= u <= 5,
    'transfer60-reserve-opening-pair.txt': lambda x, u: x == 51 and u == 4,
    'transfer60-reserve-cut-prefix.txt': lambda x, u: x == 51 and u == 4,
}
line_pattern = re.compile(
    r'ROW u=(\d+) l=(\d+) g=(\d+) d=(\d+) '
    r'columns=\d+ rectangles=\d+ matrices=\d+ complete=\d+ tests=\d+'
)
seen = set()
for name, allowed in catalogs.items():
    for line in (directory / name).read_text(encoding='utf-8').splitlines():
        match = line_pattern.fullmatch(line)
        if not match:
            raise ValueError(f'{name}: unexpected replay output {line!r}')
        u, ell, g, d = map(int, match.groups())
        crossing = 57 - (u - 4)**2 - ell - g - d
        item = crossing, u, ell, g, d
        if not allowed(crossing, u) or item in seen:
            raise ValueError(f'{name}: misplaced or duplicate budget {item}')
        seen.add(item)

expected = set()
for crossing in range(51, 58):
    for u in range(2, 7):
        budget = 57 - (u - 4)**2 - crossing
        for ell in range(budget + 1):
            for g in range(budget - ell + 1):
                expected.add((crossing, u, ell, g, budget - ell - g))
if seen != expected:
    raise ValueError(f'Missing {sorted(expected - seen)}; extra {sorted(seen - expected)}')

at_51 = sum(crossing == 51 for crossing, *_ in seen)
print(f'PASS: {at_51} budgets at 51 crossings and {len(seen)-at_51} at 52 through 57')
