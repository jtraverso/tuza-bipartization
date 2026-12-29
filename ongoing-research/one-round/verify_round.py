"""Exact replay of an order with the two schemes of openings of ONE-ROUND.md.

    verify_round.py N ARCHIVE ROUND [PART PARTS [SHORT]]

ARCHIVE is read by ../linked-stages/verify_linked.py. For some profiles its certificates leave histories (t,v,u) of the
previous scheme open. ROUND has the certificates for the openings at six and three from the initial leave. They have to exclude
every case (t,v,u,d) of the new scheme that is compatible with an open history of the same profile.
"""
from pathlib import Path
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


class Round(V.Grid):
    """The cases of the new scheme. There are t and v pieces with at least 12 and 3 witnesses in F_0, u opened pieces, and
    d pieces with three to five witnesses in F_0. The previous scheme opens in its second and third rounds at least the v-d
    pieces and the u pieces opened here. So a case needs an open history (t,v',u') with v' >= v-d and u' >= u."""

    def __init__(self, before):
        U, T = int(before.u.max()), int(before.t.max())
        V.Grid.__init__(self, before.r, before.m, U, U, T)
        most = np.full((T+1, U+1), -1, np.int64)        # largest v' for t and u' >= u
        np.maximum.at(most, (before.t, before.u), before.v)
        most = np.maximum.accumulate(most[:, ::-1], 1)[:, ::-1][self.t, self.u]
        least = np.maximum(0, self.v-most)
        number = np.where(most < 0, 0, np.maximum(0, self.v-self.t-least+1))
        rows = np.repeat(np.arange(len(number)), number)
        self.d = least[rows]+np.arange(len(rows))-np.repeat(np.cumsum(number)-number, number)
        self.u, self.v, self.t, self.W, self.g = (a[rows] for a in (self.u, self.v, self.t, self.W, self.g))

    def stage(self, j):
        u, v, t, d, W, g = self.u, self.v, self.t, self.d, self.W, self.g
        zero = np.zeros_like(u)
        return ((u, u, zero, zero), (v-d, u, W, zero), (zero, v, W+2*(u-v), g+u-v),
                (zero, t, W+2*(u-v)+11*(v-t)-6*d, g+u-t), (u, t, zero, zero), (u, 3*(self.r-u)+t, zero, zero))[j]

    def drop(self, mask):
        V.Grid.drop(self, mask)
        self.d = self.d[~mask]


def main():
    part, parts = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, 1)
    readers = [V.reader(path) for path in sys.argv[2:4]]
    rows = V.window()[part::parts]
    total, short = len(rows), set()
    if len(sys.argv) > 6:
        short = V.short_module().closed(n, sys.argv[6], [[x[0], x[1]] for x in rows])
        rows = [x for x in rows if x[:2] not in short]
    count, second, left = [0, 0], 0, []
    for r, m, *caps in rows:
        for new, (certificate, plan) in enumerate(readers):
            grid = Round(grid) if new else V.Grid(r, m, *caps[:3])
            second += new
            count[new] += len(grid.u)
            scheme(new)         # certificates are evaluated when they are first used
            for i in plan.get((r, m), []):
                if not len(grid.u):
                    break
                grid.drop(certificate(i).excluded(grid))
            if not len(grid.u):
                break
        else:
            left.append((r, m, len(grid.u)))
    print("PASS" if not left else "OPEN", n, f"part {part+1}/{parts}", "profiles", total, "short", len(short),
          "with the second scheme", second, "histories", count[0], "cases", count[1], "certificates",
          *(certificate.cache_info().currsize for certificate, _ in readers), "retained", len(left), left[:5], flush=True)
    return bool(left)


if __name__ == "__main__":
    sys.exit(main())
