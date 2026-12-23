"""Recheck a compact cut bank and its order-75 exclusions."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import gzip
import json

from verify_ambient_lower import ARCHIVE, BASE, QS, at_palette, classes, context, interpolate, n, project
from check_one_root_extension import check_at
from integer_movement import witness_factory
from opened_witness_prices import fits, requirements
from triple_price import deficiency_factory


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return json.load(stream)


def profiles(histories):
    return {tuple(h[:2]) for h in histories}


def main():
    state, raw, lo, hi = load(ARCHIVE)
    initial, retained = load(BASE / "window-75.json.gz")
    previous, after = load(BASE / "further75/window-75.json.gz")
    excluded, _, _, _ = load(BASE / "ambient/ambient-lower75.json.gz")
    remaining = ((profiles(retained) - profiles(previous)) | profiles(after)) - profiles(excluded)
    allowed = {tuple(h) for h in initial if tuple(h[:2]) in remaining}
    if n != 75 or not state or len(profiles(state)) != len(state) or not set(map(tuple, state)) <= allowed:
        raise ArithmeticError("incorrect input scope for the order-75 check")
    if not 4 <= lo < hi <= 74 or lo % 2 or hi % 2:
        raise ArithmeticError("incorrect palette interval")

    banks = {k: [[] for _ in QS] for k in range(lo, hi+1, 2)}
    for entry in raw:
        if len(entry) not in (2, 3):
            raise ArithmeticError("incorrect record format")
        stage, *width, record = entry
        if stage not in range(len(QS)):
            raise ArithmeticError("incorrect opening stage")
        if any(flag[0] == 18 for flag in record[2]):
            from check_packed_link import check_packed_at
            if not width:
                raise ArithmeticError("the matching comparison needs a fixed palette")
            evaluate = check_packed_at
        else:
            evaluate = check_at if any(flag[0] == 17 for flag in record[2]) else at_palette
        if width:
            k, = width
            if k not in banks:
                raise ArithmeticError("unverified palette width")
            row = evaluate(k)(record, n, QS[stage])
            # Pad any smaller proper coloring with empty classes.
            for smaller in banks:
                if smaller <= k:
                    banks[smaller][stage].append(row)
            continue
        a, b = (evaluate(k)(record, n, QS[stage]) for k in (lo, hi))
        for k in banks:
            row = a if k == lo else b if k == hi else interpolate(a, b, k, lo, hi)
            banks[k][stage].append(row)

    def at(k, r, m):
        return banks[max(lo, classes(n, r+m-k, r, r+m))]

    upper = lru_cache(None)(witness_factory(n))
    lack = lru_cache(None)(deficiency_factory(n))
    for r, m, t, v, U in project(n, context, state, banks):
        before6 = at(v, r, m)[2]
        before12 = at(t, r, m)[3]
        p6 = tuple(requirements(before6, n, r, m, t, v))
        p12 = tuple(requirements(before12, n, r, m, 0, t))
        for u in range(U, v-1, -1):
            w, g = upper(r, m)(u), lack(r, m)(u)
            L6 = w+5*(u-v)
            L12 = L6+11*(v-t)
            if any(A > C*L6-E*(g+u-v) for A, C, _, E in p6):
                continue
            if any(A > C*L12-E*(g+u-t) for A, C, _, E in p12):
                continue
            terminal, three, _, _ = at(u, r, m)
            if fits((r, m, t, v, u), [terminal, three, before6, before12], n, upper):
                raise ArithmeticError(("retained history", r, m, t, v, u))
    print("PASS", n, len(state), len(raw), dict(sorted(Counter(h[1] for h in state).items())), flush=True)


if __name__ == "__main__":
    main()
