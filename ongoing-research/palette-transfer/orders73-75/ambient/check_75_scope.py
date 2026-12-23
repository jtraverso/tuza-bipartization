"""Combine the independently replayed order-75 cuts by profile."""
import gzip
import json
from collections import Counter
from pathlib import Path


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        return json.load(source)


def profiles(histories):
    return {tuple(row[:2]) for row in histories}


here = Path(__file__).resolve().parent
initial, retained = load(here.parent / "window-75.json.gz")
previous, after = load(here.parent / "further75/window-75.json.gz")
earlier, _, _, _ = load(here / "ambient-lower75.json.gz")
if (not all(1388 <= m <= 1425 for r,m,*_ in initial)
        or not profiles(retained) <= profiles(initial)
        or not set(map(tuple,previous)) <= set(map(tuple,initial))
        or not profiles(previous) <= profiles(retained)
        or not profiles(after) <= profiles(previous)
        or not set(map(tuple,earlier)) <= set(map(tuple,initial))
        or not profiles(earlier) <= ((profiles(retained) - profiles(previous)) | profiles(after))):
    raise ArithmeticError("the predecessor windows do not join")
frontier = ((profiles(retained) - profiles(previous)) | profiles(after)) - profiles(earlier)
allowed = {tuple(row) for row in initial if tuple(row[:2]) in frontier}

covered = set()
for archive in sorted(here.glob("order75-continued-*.json.gz")):
    state, rows, _, _ = load(archive)
    scope = profiles(state)
    by_slice = dict(sorted(Counter(m for r, m in scope).items()))
    replay = archive.with_name(archive.name.removesuffix(".json.gz") + "-replay.txt")
    expected = f"PASS 75 {len(state)} {len(rows)} {by_slice}"
    if replay.read_text(encoding="utf-8").strip() != expected:
        raise ArithmeticError(("replay does not match certificate", archive.name))
    if len(scope) != len(state) or not set(map(tuple, state)) <= allowed:
        raise ArithmeticError(("invalid profile scope", archive.name))
    covered |= scope

remaining = frontier - covered
if not covered:
    raise ArithmeticError(("unexpected continuation scope", len(covered), len(remaining)))

print("PASS", len(frontier), len(covered), len(remaining))
print(dict(sorted(Counter(m for r, m in remaining).items())))
print("The continuation and earlier slices cover all m >=", max((m for r, m in remaining), default=1387) + 1)
