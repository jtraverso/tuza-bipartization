"""Recheck a cut bank against the full canonical window of an order from 56 to 72.

    verify_order.py N ROOT ARCHIVE      check one archive
    verify_order.py N ROOT ANY --scope  check that the replayed archives cover the window

The window is generated here from the block-pruning bound and the inherited
opening bounds; no list of surviving profiles is read. The comparisons are the
ones of verify_batch74.py, with the order guards widened as in verify_batch73.py.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import gzip
import json
import sys
import types

HERE = Path(__file__).resolve().parent


def widened(name, old, new, count):
    source = (HERE/f"{name}.py").read_text(encoding="utf-8")
    if source.count(old) != count:
        raise ArithmeticError(("unexpected order guard", name))
    module = types.ModuleType(name)
    module.__file__ = str(HERE/f"{name}.py")
    sys.modules[name] = module
    exec(compile(source.replace(old, new), module.__file__, "exec"), module.__dict__)
    return module


from verify_ambient_lower import ARCHIVE, BASE, QS, at_palette, context, n, project
from integer_movement import witness_factory
from opened_witness_prices import fits, requirements
from triple_price import deficiency_factory
from check_one_root_extension import check_at

classes = widened("mixed_palette74", "if n!=74:", f"if n not in ({n},74):", 1).classes
check_packed_at = widened("check_packed_link", "n==74", f"n in ({n},74)", 3).check_packed_at
project.__globals__["classes"] = classes


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return json.load(stream)


def profiles(histories):
    return {tuple(h[:2]) for h in histories}


def canonical():
    """Every profile of the density window above the block-pruning range."""
    if not 56 <= n <= 72:
        raise ArithmeticError("the block-pruning bound is used from order 56")
    low, high = n*(n-1)//4+1, n*(n+1)//4
    rows = {tuple(x) for x in context["state"] if x[0] > 106*n*n//10000}
    if not rows or not all(low <= x[1] <= high for x in rows):
        raise ArithmeticError("incorrect canonical window")
    return rows


def scope(window):
    done = set()
    for path in sorted(HERE.glob(f"order{n}-continued-*.json.gz")):
        state, records, *_ = load(path)
        if len(profiles(state)) != len(state) or not set(map(tuple, state)) <= window:
            raise ArithmeticError(("incorrect batch scope", path.name))
        summary = dict(sorted(Counter(h[1] for h in state).items()))
        replay = path.with_name(path.name.removesuffix(".json.gz")+"-replay.txt")
        if replay.read_text(encoding="utf-8").strip() != f"PASS {n} {len(state)} {len(records)} {summary}":
            raise ArithmeticError(("unmatched replay", path.name))
        done |= profiles(state)
    left = profiles(window)-done
    print("PASS" if not left else "OPEN", n, len(window), len(done), len(left))


def main():
    window = canonical()
    if "--scope" in sys.argv:
        return scope(window)
    state, raw, lo, hi = load(ARCHIVE)
    if not state or len(profiles(state)) != len(state) or not set(map(tuple, state)) <= window:
        raise ArithmeticError("incorrect input scope")
    if not 4 <= lo < hi <= n or lo % 2 or hi % 2:
        raise ArithmeticError("incorrect palette interval")

    banks = {k: [[] for _ in QS] for k in range(lo, hi+1, 2)}
    for stage, width, record in raw:
        if stage not in range(len(QS)) or width not in banks:
            raise ArithmeticError("incorrect record format")
        kinds = {flag[0] for flag in record[2]}
        evaluate = check_packed_at if 18 in kinds else check_at if 17 in kinds else at_palette
        row = evaluate(width)(record, n, QS[stage])
        # Pad any smaller proper coloring with empty classes.
        for smaller in banks:
            if smaller <= width:
                banks[smaller][stage].append(row)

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
