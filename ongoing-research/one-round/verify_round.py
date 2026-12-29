"""Exact replay of an order with the two schemes of openings of ONE-ROUND.md.

    verify_round.py N ARCHIVE ROUND [PART PARTS [SHORT]]

ARCHIVE is read by ../linked-stages/verify_linked.py. ROUND holds, for some profiles, a number T with certificates for one
round of openings from the initial leave at threshold six. For these profiles ARCHIVE only has to exclude the histories with t >= T, where t is
the number of pieces with at least twelve witnesses in the initial leave, and ROUND excludes those with t < T.
"""
from pathlib import Path
import gzip
import json
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"linked-stages"))
import verify_linked as V

n = V.n
OLD = V.evaluate, V.QS, V.STEPS
QS = (0, 3, 3, 12, 0, 0)
# The free graph is the same at stages 3 and 2.
STEPS = tuple((a, b, (0,)) if (a, b) == (3, 2) else (a, b, c) for a, b, c in V.STEPS)


def evaluate(width, link, record, stage, extra=None):
    """The record of stage 0 has no price for the pieces: densities, squares and rooted cuts only."""
    if stage == 0:
        V.require(not any(record[1]) and not record[3] and not any(record[0][6:])
                  and all(0 <= flag[0] < 8 or flag[0] == 17 for flag in record[2]), "terminal record")
    return OLD[0](width, link, record, stage, extra)


def scheme(new):
    V.evaluate, V.QS, V.STEPS = (evaluate, QS, STEPS) if new else OLD


def cap(r, m):
    """Largest final number u of open pieces: F_u has no triangle, and 2u is at most the movement bound."""
    from fractions import Fraction as F
    return min((n*n//4-m+2*r)//2,
               *(((m-r-1)/(4*mu)+mu*n*n/4-m+2*r)//2 for mu in (F(rate, 1000) for rate in range(400, 461, 5))))


class Round(V.Grid):
    """The numbers (t,v,u) with t < T of pieces with at least 12 and 3 witnesses in F_0 and of all opened pieces.
    The d pieces with three to five witnesses in F_0 are opened in the last round."""
    d = 0

    def stage(self, j):
        u, v, t, W, g = self.u, self.v, self.t, self.W, self.g
        zero = np.zeros_like(u)
        return ((u, u, zero, zero), (v-self.d, u, W, zero), (zero, v, W+2*(u-v), g+u-v),
                (zero, t, W+2*(u-v)+11*(v-t)-6*self.d, g+u-t), (u, t, zero, zero), (u, 3*(self.r-u)+t, zero, zero))[j]

    def part(self, keep, d):
        """The histories in the mask, with this value of d."""
        some = object.__new__(Round)
        some.r, some.m, some.width, some.d = self.r, self.m, self.width, d
        some.u, some.v, some.t, some.W, some.g = (a[keep] for a in (self.u, self.v, self.t, self.W, self.g))
        return some

    def excluded(self, certificate):
        """Mask of the histories excluded for every d from 0 to v-t."""
        good = np.ones(len(self.u), bool)
        d = 0
        while True:
            keep = good & (self.v-self.t >= d)
            if not keep.any():
                return good
            good[keep] = certificate.excluded(self.part(keep, d))
            d += 1


def main():
    part, parts = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, 1)
    before, plan = V.reader(sys.argv[2])
    after, new = V.reader(sys.argv[3])
    with gzip.open(sys.argv[3], "rt", encoding="utf-8") as stream:
        limits = {(r, m): T for r, m, T in json.load(stream)[-1]}
    V.require(set(limits) == set(new) and all(type(T) is int and T >= 1 for T in limits.values()), "limits")
    rows = V.window()[part::parts]
    total, short = len(rows), set()
    if len(sys.argv) > 6:
        short = V.short_module().closed(n, sys.argv[6], [[x[0], x[1]] for x in rows])
        rows = [x for x in rows if x[:2] not in short]
    count, left = [0, 0], []
    for kind in (0, 1):
        scheme(kind)            # certificates are evaluated when they are first used
        for r, m, U, W, T, *_ in rows:
            limit = limits.get((r, m), 0)
            if kind:
                if not limit:
                    continue
                U = int(cap(r, m))
                grid = Round(r, m, U, U, min(U, limit-1))
            else:
                grid = V.Grid(r, m, U, W, T)
                grid.drop(grid.t < limit)
            count[kind] += len(grid.u)
            for i in (new if kind else plan).get((r, m), []):
                if not len(grid.u):
                    break
                grid.drop(grid.excluded(after(i)) if kind else before(i).excluded(grid))
            if len(grid.u):
                left.append((r, m, kind, len(grid.u)))
    print("PASS" if not left else "OPEN", n, f"part {part+1}/{parts}", "profiles", total, "short", len(short),
          "with one round", sum(x[:2] in limits for x in rows), "histories", *count, "certificates",
          before.cache_info().currsize, after.cache_info().currsize, "retained", len(left), left[:5], flush=True)
    return bool(left)


if __name__ == "__main__":
    sys.exit(main())
