"""Exact replay of an order with the two schemes of openings of ONE-ROUND.md.

    verify_round.py N ARCHIVE ROUND [PART PARTS [SHORT]]

ARCHIVE is read by ../linked-stages/verify_linked.py. For some profiles its certificates leave histories (t,v,u) of the
previous scheme open. ROUND has the certificates for one round of openings from the initial leave. Let x be the number of pieces
with exactly three or four witnesses in the initial leave. For each profile,

- the certificates exclude cases of the round at threshold six that are compatible with an open history, for any x,
- for the numbers (t,v) of the cases left, the certificates exclude the cases of the round at threshold five with x < X. The
  number X = X(t,v) is the largest one for which they do. Here only the certificates without prices for the pieces at stage 0 are used,
- they have to exclude every case of the round at threshold six for these (t,v) with x >= X.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"linked-stages"))
import verify_linked as V
from movement_lp import affine, constant

n = V.n


def limit(v):
    """X(t,v) is at most this."""
    return np.maximum(12, v-20)


OLD = V.evaluate, V.QS, V.STEPS
QS = (0, 3, 3, 12, 0, 0)
# The free graph is the same at stages 3 and 2.
STEPS = tuple((a, b, (0,)) if (a, b) == (3, 2) else (a, b, c) for a, b, c in V.STEPS)


def evaluate(width, link, record, stage, extra=None):
    """At stage 0, note whether the record has no price for the pieces: densities, squares and rooted cuts only."""
    if stage == 0:
        global plain
        plain = (not any(record[1]) and not record[3] and not any(record[0][6:])
                 and all(0 <= flag[0] < 8 or flag[0] == 17 for flag in record[2]))
    return OLD[0](width, link, record, stage, extra)


def scheme(new):
    V.evaluate, V.QS, V.STEPS = (evaluate, QS, STEPS) if new else OLD


class Refined(V.Grid):
    """The open histories of the previous scheme, each with all the smaller values x of the witnesses in F_0 of the opened
    pieces that keep their sides in J_t."""

    def __init__(self, before):
        self.r, self.m, self.width = before.r, before.m, before.width
        number = 5*(before.u-before.v)+11*(before.v-before.t)
        self.row = np.repeat(np.arange(len(number)), number)
        self.x = np.arange(len(self.row))-np.repeat(np.cumsum(number)-number, number)
        self.u, self.v, self.t, self.W, self.g = (a[self.row] for a in (before.u, before.v, before.t, before.W, before.g))

    def stage(self, j):
        y, k, L, G = V.Grid.stage(self, j)
        return (y, k, self.W+self.x, G) if j == 3 else (y, k, L, G)

    def drop(self, mask):
        V.Grid.drop(self, mask)
        self.row, self.x = self.row[~mask], self.x[~mask]


class Round(V.Grid):
    """The cases of the new scheme. There are t and v pieces with at least 12 and 3 witnesses in F_0, u opened pieces, and
    d pieces with three to five witnesses in F_0. The previous scheme opens in its second and third rounds at least the v-d
    pieces and the u pieces opened here, and x <= 2(u'-v)+11(v-t)-6d-few for its history (t,v',u'), when at least few[t,v] pieces have
    three or four witnesses. So a case needs an open history that is not excluded for this bound of x, with v' > v-d and u' >= u, or
    with v' = v-d and u' = u."""

    def __init__(self, before, still, few):
        U, T = int(before.u.max()), int(before.t.max())
        V.Grid.__init__(self, before.r, before.m, U, U, T)
        number = 5*(before.u-before.v)+11*(before.v-before.t)
        v, d, t = (a.ravel() for a in np.meshgrid(np.arange(U+1), np.arange(U+1), np.arange(T+1), indexing="ij"))
        some = (d <= v-t) & (d >= few[t, v])
        v, d, t = v[some], d[some], t[some]
        less = few[t, v]
        case = np.zeros((len(v), U+1), bool)            # the numbers u for each (t,v,d)
        for row, (t1, v1, u1) in enumerate(zip(before.t, before.v, before.u)):
            some = np.nonzero((t == t1) & (v-d <= v1) & (v <= u1))[0]
            x = np.minimum(2*(u1-v[some])+11*(v[some]-t1)-6*d[some]-less[some], number[row])
            some = some[still[row, x]]
            same = v[some]-d[some] == v1
            case[some[same], u1] = True
            case[some[~same]] |= np.arange(U+1) <= u1
        rows, u = np.nonzero(case & (np.arange(U+1) >= v[:, None]))
        place = np.full((U+1, U+1, T+1), -1, np.int64)
        place[self.u, self.v, self.t] = np.arange(len(self.u))
        self.d, self.few, rows = d[rows], less[rows], place[u, v[rows], t[rows]]
        self.u, self.v, self.t, self.W, self.g = (a[rows] for a in (self.u, self.v, self.t, self.W, self.g))

    def stage(self, j):
        u, v, t, d, W, g = self.u, self.v, self.t, self.d, self.W, self.g
        zero = np.zeros_like(u)
        return ((u, u, zero, zero), (v-d, u, W, zero), (zero, v, W+2*(u-v), g+u-v),
                (zero, t, W+2*(u-v)+11*(v-t)-6*d-self.few, g+u-t), (u, t, zero, zero), (u, 3*(self.r-u)+t, zero, zero))[j]

    def drop(self, mask):
        V.Grid.drop(self, mask)
        self.d, self.few = self.d[~mask], self.few[~mask]


def histories(before, used, certificate):
    """still[i, x] tells if the open history i of the previous scheme is not excluded when the opened pieces that keep their
    sides in J_t have at most x witnesses in F_0."""
    more = Refined(before)
    number = 5*(before.u-before.v)+11*(before.v-before.t)
    still = np.zeros((len(number), int(number.max())+1), bool)
    for i in used:
        if len(more.u):
            more.drop(certificate(i).excluded(more))
    still[more.row, more.x] = True
    still[np.arange(len(number)), number] = True
    return still


@lru_cache(None)
def movements():
    """For every certificate of MOVEMENT.md, the number of color classes, its bounds of the number of witnesses, and the bound of
    the number R of Lemma 3. They are linear in 1, m, r, -u."""
    out = []
    with open(V.MOVEMENT, encoding="utf-8") as stream:
        archive = V.json.load(stream)
    for item in archive:
        V.require(item["n"] == n, "order")
        cert, k = item["cert"], item["k"]
        a0 = constant(cert, n, k)
        a1, a2, _ = map(Fraction, cert["edges"])
        d = a2-a1
        price = 2*d-2*Fraction(cert["triangles"][0])
        budget = (-1-a0, 1-a1-d, -1-a1+2*d, 2*d)
        out.append((k, affine(cert, n, k), tuple(x/price for x in budget) if price > 0 else None))
    return out


def largest(bound, r, m, u):
    a, b, c, d = bound
    return a+b*m+c*r-d*u


def alike(r, m, width):
    """The bounds of R+3M in Lemma 3 for u = 0, 1, ... while the budgets are not negative."""
    use = [row for row in movements() if row[0] >= width]
    k = (n-6)//2
    part = Fraction(comb(k//2, 3)+comb(k-k//2, 3), comb(k, 3))
    out = []
    for u in range(r+1):
        if any(largest(bound, r, m, u) < 0 for _, bounds, _ in use for bound in bounds):
            break
        R = min([r-u]+[largest(bound, r, m, u)//1 for _, _, bound in use if bound])
        out.append(int(R+3*(part*R/(1-part)//1)))
    return np.array(out, np.int64)


class Five(V.Grid):
    """The cases with d < limit(v) pieces with three or four witnesses, for the round at threshold five. The numbers (t,v) are those of
    the cases in left, with the least number low of pieces with three to five witnesses. The d pieces wait for the last round."""

    def __init__(self, left):
        r, m = left.r, left.m
        more = alike(r, m, int(left.width[0]))
        top = len(more)-1
        rows = []
        for t, v in np.unique(np.stack([left.t, left.v], 1), axis=0):
            some = left.d[(left.t == t) & (left.v == v)]
            d = np.arange(min(int(limit(v))-1, int(some.max()))+1)
            u = np.arange(v, top+1)
            rows.append(np.stack([np.full(len(d)*len(u), t), np.full(len(d)*len(u), v), np.tile(u, len(d)),
                                  np.repeat(d, len(u)), np.repeat(6*int(some.min())+d, len(u))], 1))
        t, v, u, self.d, self.fewer = np.concatenate(rows).astype(np.int64).T
        V.Grid.__init__(self, r, m, top, 0, 0)          # the bounds W and g for every u
        self.W, self.g = self.W[u], self.g[u]
        self.t, self.v, self.u = t, v, u
        self.first = self.W+more[u]

    def stage(self, j):
        u, v, t, d, W, g = self.u, self.v, self.t, self.d, self.W, self.g
        zero = np.zeros_like(u)
        return ((u, u, zero, zero), (v-d, u, self.first, zero), (zero, v, W+2*(u-v), g+u-v),
                (zero, t, W+2*(u-v)+11*(v-t)-self.fewer, g+u-t), (u, t, zero, zero), (u, 3*(self.r-u)+t, zero, zero))[j]

    def drop(self, mask):
        V.Grid.drop(self, mask)
        self.d, self.fewer, self.first = self.d[~mask], self.fewer[~mask], self.first[~mask]


def noted(certificate):
    """The certificates of the new scheme, and whether they have no price for the pieces at stage 0."""
    @lru_cache(None)
    def pair(i):
        return certificate(i), plain
    return pair


def exclude(grid, certificate, used):
    for i in used:
        if not len(grid.u):
            break
        grid.drop(certificate(i).excluded(grid))
    return grid


def main():
    part, parts = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, 1)
    readers = [V.reader(path) for path in sys.argv[2:4]]
    rows = V.window()[part::parts]
    total, short = len(rows), set()
    if len(sys.argv) > 6:
        short = V.short_module().closed(n, sys.argv[6], [[x[0], x[1]] for x in rows])
        rows = [x for x in rows if x[:2] not in short]
    count, second, left = [0, 0, 0], 0, []
    (old, before), (new, after) = readers
    pair = noted(new)
    for r, m, *caps in rows:
        scheme(0)               # certificates are evaluated when they are first used
        grid = V.Grid(r, m, *caps[:3])
        count[0] += len(grid.u)
        exclude(grid, old, before.get((r, m), []))
        if not len(grid.u):
            continue
        second += 1
        still, used = histories(grid, before.get((r, m), []), old), after.get((r, m), [])
        scheme(1)
        few = np.zeros((int(grid.t.max())+1, int(grid.u.max())+1), np.int64)
        rest = Round(grid, still, few)
        count[1] += len(rest.u)
        if not len(exclude(rest, lambda i: pair(i)[0], used).u):
            continue
        few[:] = few.shape[1]           # no case has so many pieces
        few[rest.t, rest.v] = limit(rest.v)
        five = Five(rest)
        count[2] += len(five.u)
        exclude(five, lambda i: pair(i)[0], [i for i in used if pair(i)[1]])
        np.minimum.at(few, (five.t, five.v), five.d)
        number = len(exclude(Round(grid, still, few), lambda i: pair(i)[0], used).u)
        if number:
            left.append((r, m, number))
    print("PASS" if not left else "OPEN", n, f"part {part+1}/{parts}", "profiles", total, "short", len(short),
          "with the second scheme", second, "histories", count[0], "cases", *count[1:], "certificates",
          *(certificate.cache_info().currsize for certificate, _ in readers), "retained", len(left), left[:5], flush=True)
    return bool(left)


if __name__ == "__main__":
    sys.exit(main())
