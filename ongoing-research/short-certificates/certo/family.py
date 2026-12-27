"""One short certificate as a parametric linear program for certo: the total density of a counterexample is at most 0
for every REAL (r,m) of a box, with fixed multipliers. Usage: certo parametric family.py --cert family.cert.json"""
import collections
import gzip
import json
import os
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = int(os.environ.get("ORDER", 49))
sys.argv = ["family", str(N)]
sys.path.insert(0, str(HERE.parent))
import verify_short as V
from certo import ParametricSpec
from certo.polynomials import Poly


def box(points):
    """Largest rectangle of integer profiles contained in the set."""
    points, best = set(points), (0,)
    for r0, m0 in points:
        for r1 in range(r0, max(r for r, _ in points)+1):
            m1 = m0
            while all((r, m1+1) in points for r in range(r0, r1+1)):
                m1 += 1
            if all((r, m) in points for r in range(r0, r1+1) for m in range(m0, m1+1)):
                best = max(best, ((r1-r0+1)*(m1-m0+1), r0, r1, m0, m1))
    return best


def load():
    with gzip.open(HERE.parent/f"order{N}-short.json.gz", "rt", encoding="utf-8") as stream:
        _, cuts, squares, records, profiles = json.load(stream)
    groups = collections.defaultdict(list)
    for r, m, i in profiles:
        groups[i, V.colors(N, r, m)].append((r, m))
    (size, r0, r1, m0, m1), (i, width) = max((box(p), key) for key, p in groups.items())
    return cuts, squares, records[i], width, (r0, r1, m0, m1)


def spec():
    cuts, squares, (density, capacity, edges, by_cut, by_square, *blocks), width, (r0, r1, m0, m1) = load()
    assert not any(w for part in blocks for _, w in part), "this specification has no block cuts"
    print("profiles", (r0, r1), (m0, m1), "width", width, "cuts", len(by_cut), "squares", len(by_square), file=sys.stderr)
    ring = ("r", "m")
    r, m = Poly.var(ring, "r"), Poly.var(ring, "m")
    K = lambda c: Poly.const(ring, Fraction(int(c)))
    packed, scale = V.packing_row(N)
    exact, masses = V.edge_rows(N)
    rows, dual = [], {}

    def fact(name, weight, coefficients, sense="<="):
        """mean of the coefficients >= 0 (or = 0), written as -mean <= 0"""
        top = max(abs(int(x)) for x in coefficients(0, 0)) or 1
        rows.append((name, coefficients, sense, top))
        dual[name] = Fraction(weight*top)
    fact("density", density, lambda a, b: V.EDGES*V.comb(N, 2)-(a+b)*21, "==")
    fact("packing", capacity, lambda a, b: a*scale-packed)
    for t in range(34):
        fact(f"edge{t}", edges[t], lambda a, b, t=t: exact[t]-2*(a+b)*masses[t], "==")
    for i, w in by_cut:
        row, mass = V.cut_row(N, width, *cuts[i])
        fact(f"cut{i}", w, lambda a, b, row=row, mass=mass: row+2*(width-1)*(b-3*a-2)*mass)
    for i, w in by_square:
        row = V.square_row(N, *squares[i])
        fact(f"square{i}", w, lambda a, b, row=row: row)
    constraints = []
    for name, f, sense, top in rows:
        at, dr, dm = f(0, 0), f(1, 0)-f(0, 0), f(0, 1)-f(0, 0)
        constraints.append((name, {f"p{h}": Poly.const(ring, Fraction(-int(at[h]), top))+K(-int(dr[h]))*r*Poly.const(ring, Fraction(1, top))
                                   + K(-int(dm[h]))*m*Poly.const(ring, Fraction(1, top)) for h in range(V.SIZE)}, sense, K(0)))
    total = [sum(int(f(a, b)[h])*dual[name]/top for name, f, _, top in rows) for a in (r0, r1) for b in (m0, m1) for h in range(V.SIZE)]
    least = -max(total)
    return ParametricSpec(parameters={"r": r0, "m": m0}, box={"r": (r0, r1), "m": (m0, m1)}, sense="max",
                          objective={f"p{h}": K(1) for h in range(V.SIZE)}, constraints=constraints,
                          dual={name: w/least for name, w in dual.items()}, title="no counterexample in a box of profiles")


if __name__ == "__main__":
    spec()
