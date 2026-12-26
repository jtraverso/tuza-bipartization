"""Exact replay of single-stage and linked cut certificates over a whole order.

    verify_linked.py N ARCHIVE [PART PARTS]

The canonical window (r,m) and the opening caps are generated here from the
archived reductions. The archive holds the certificates and, for every profile,
the list of certificates to apply. A wrong or incomplete list can only make the
replay fail. A linked certificate is a pair of records for the terminal stage
and the threshold-three stage, together with one integer price per unlabeled
five-vertex graph, added to the first record and subtracted from the second.
See LINKED-STAGES.md for the proof.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import gzip
import json
import sys
import types

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT/"palette-transfer/orders73-75"
AMBIENT = BASE/"ambient"
sys.path[:0] = [str(AMBIENT), str(BASE), str(ROOT/"palette-transfer"), str(ROOT/"order77"), str(ROOT)]
n = int(sys.argv[1])
# Block pruning covers r <= RATE*n^2/10000. The movement signs are certified from order 37.
LOWEST = 37
RATE = 106 if n >= 56 else 100
QS = (0, 3, 6, 12)
N = n*n


def require(ok, *what):
    if not ok:
        raise ArithmeticError(what)


def module(name, *changes):
    """Load an archived module after replacing its literal order guards."""
    source = (AMBIENT/f"{name}.py").read_text(encoding="utf-8")
    for old, new, count in changes:
        require(source.count(old) == count, "unexpected source", name, old)
        source = source.replace(old, new)
    made = types.ModuleType(name)
    made.__file__ = str(AMBIENT/f"{name}.py")
    sys.modules[name] = made
    exec(compile(source, made.__file__, "exec"), made.__dict__)
    return made


import three
from check_seed_windows import module as window_module
from check_reserve75 import universe
from integer_movement import witness_factory
from triple_price import deficiency_factory
from movement_lp import movement_factory

classes = module("mixed_palette74", ("if n!=74:", f"if n not in ({n},74):", 1)).classes
packed = module(
    "check_packed_link",
    ("n==74", f"n in ({n},74)", 3),
    ("    if not marked or any(", "    if any(", 1),
    ("            total-=Fraction(scale*amounts[index],n)\n",
     "            total-=Fraction(scale*amounts[index],n)\n"
     "            total+=120*scale*link[index]\n", 1),
    ("def check_packed_at(width):", "def check_packed_at(width,link):", 1),
    ("contributions=contributions,", "contributions=contributions,link=link,", 1),
)


@lru_cache(None)
def shapes():
    """Index of the unlabeled graph obtained by forgetting the two edge colors."""
    colored, orders = universe()
    plain = [min(tuple(int(word[z] != 0) for z in order) for order in orders) for word in colored]
    names = sorted(set(plain))
    require(len(names) == 34 and len(colored) == 567, "five-vertex types")
    # The evaluator lists the types through their four-vertex subgraphs. Check that
    # both lists run through the colored graphs in the same order.
    pairs = {pair: i for i, pair in enumerate(combinations(range(5), 2))}
    group = {word: name for name, words in three.groups.items() for word in words}
    for word, (labels, _) in zip(colored, three.patterns()):
        found = Counter()
        for four in permutations(range(5), 4):
            edges = [pairs[tuple(sorted((four[i], four[j])))] for i, j in combinations(range(4), 2)]
            found[group[tuple(word[e] for e in edges)]] += 1
        require(found == Counter(labels), "type order")
    return tuple(names.index(a) for a in plain)


def evaluate(width, link, record, stage):
    prices = tuple(link[j] for j in shapes())
    low, c, w, z, fees = packed.check_packed_at(width, prices)(record, n, QS[stage])
    require(all(type(x) is int for x in [*c, *w, *z, *fees]) and min([*c[6:], *w, *z, *fees]) >= 0, "record")
    return low, c, w, z, fees


def linear(row):
    c, w, z, fees = row[1:]
    return [*c[:6], n*c[6], -2*n*c[8], *w, 2*z[0], 2*z[1], *(2*f for f in fees)]


def features(r, m, y, k, L, G):
    p, f, B = 2*(m+r-k), 2*(m-2*r+2*y), m-3*r+k-2
    one = np.ones_like(k)
    return [N*N*one, p*N, f*N, p*p, p*f, f*f, L, G, B*(N-p-n), B*(p-f), B*f, B*(r-k), B*(k-y),
            (k-y)*(N-p), (k-y)*(p-f), (k-y)*f]


class Certificate:
    """The rows (record, stage) are added. All arithmetic is in int64 after rounding against us."""

    def __init__(self, width, parts):
        self.width, self.stages = width, [stage for stage, _ in parts]
        self.lows = [row[0] for _, row in parts]
        coefficients = [linear(row) for _, row in parts]
        total = max(1, sum(abs(a) for row in coefficients for a in row))
        # Every feature is below 8 n^4 in absolute value.
        self.scale = max(1, -(-total*8*N*N//2**60))
        self.up = [[-(-a//self.scale) for a in row] for row in coefficients]
        self.down = [[a//self.scale for a in row] for row in coefficients]
        self.cache = {}

    def low(self, B):
        if B not in self.cache:
            value = sum(Fraction(low(B)) for low in self.lows)*N*N/self.scale
            value = value.numerator//value.denominator
            require(abs(value) < 2**62, "overflow")
            self.cache[B] = value
        return self.cache[B]

    def excluded(self, g):
        """Mask of the histories in the grid g that contradict the certificate."""
        cost = np.zeros(len(g.u), np.int64)
        for stage, up, down in zip(self.stages, self.up, self.down):
            y, k, L, G = g.stage(stage)
            for a, b, x in zip(up, down, features(g.r, g.m, y, k, L, G)):
                if a or b:
                    low, high = int(x.min()), int(x.max())
                    require(max(-low, high) < 8*N*N, "feature bound")
                    cost += a*x if low >= 0 else b*x if high <= 0 else np.where(x >= 0, a*x, b*x)
        k = g.stage(self.stages[0])[1]
        values, where = np.unique(g.m-3*g.r+k-2, return_inverse=True)
        low = np.array([self.low(int(B)) for B in values], np.int64)[where]
        return (low > cost) & (g.width[k] <= self.width)


witnesses, lack = witness_factory(n), deficiency_factory(n)
# From order 62 the witness bound also uses the four-vertex certificates of MOVEMENT.md.
MOVEMENT = HERE/f"movement{n}.json"
sharper = movement_factory(n, MOVEMENT) if MOVEMENT.exists() else None


class Grid:
    def __init__(self, r, m, U, V, T):
        self.r, self.m = r, m
        u, v, t = np.meshgrid(np.arange(U+1), np.arange(V+1), np.arange(T+1), indexing="ij")
        keep = (t <= v) & (v <= u)
        self.u, self.v, self.t = (a[keep].astype(np.int64) for a in (u, v, t))
        W, g = witnesses(r, m), lack(r, m)
        self.width = np.array([classes(n, r+m-i, r, r+m) for i in range(U+1)])
        bound = np.array([W(i) for i in range(U+1)], np.int64)
        if sharper:
            bound = np.minimum(bound, sharper(int(self.width[0]), r, m, U))
        self.W = bound[self.u]
        self.g = np.array([g(i) for i in range(U+1)], np.int64)[self.u]

    def stage(self, j):
        u, v, t, W, g = self.u, self.v, self.t, self.W, self.g
        zero = np.zeros_like(u)
        return ((u, u, zero, zero), (v, u, W, zero), (t, v, W+5*(u-v), g+u-v),
                (zero, t, W+5*(u-v)+11*(v-t), g+u-t))[j]

    def drop(self, mask):
        keep = ~mask
        self.u, self.v, self.t, self.W, self.g = (a[keep] for a in (self.u, self.v, self.t, self.W, self.g))


def window():
    """Every profile of the density window above the block-pruning range, with its opening caps."""
    require(LOWEST <= n <= 72, "order outside the checked range")
    low, high = n*(n-1)//4+1, n*(n+1)//4
    rows = [tuple(x) for x in window_module(n)["state"] if x[0] > RATE*N//10000]
    require(rows and all(low <= x[1] <= high for x in rows), "incorrect canonical window")
    require(len({x[:2] for x in rows}) == len(rows), "repeated profile")
    return sorted(rows)


def main():
    part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    with gzip.open(sys.argv[2], "rt", encoding="utf-8") as stream:
        records, plan = json.load(stream)
    plan = {(r, m): used for r, m, used in plan}
    rows = window()[part::parts]

    @lru_cache(None)
    def certificate(i):
        kind, width, *data = records[i]
        if kind == "linked":
            first, second, link = data
            require(len(link) == 34 and all(type(a) is int for a in link), "link")
            return Certificate(width, [(0, evaluate(width, link, first, 0)),
                                       (1, evaluate(width, [-a for a in link], second, 1))])
        require(kind in range(4), "stage")
        return Certificate(width, [(kind, evaluate(width, [0]*34, data[0], kind))])

    histories = 0
    left = []
    for r, m, U, V, T, *_ in rows:
        grid = Grid(r, m, U, V, T)
        histories += len(grid.u)
        for i in plan.get((r, m), []):
            if not len(grid.u):
                break
            grid.drop(certificate(i).excluded(grid))
        if len(grid.u):
            left.append((r, m, len(grid.u)))
    print("PASS" if not left else "OPEN", n, f"part {part+1}/{parts}", "profiles", len(rows), "histories", histories,
          "certificates", certificate.cache_info().currsize, "retained", len(left), left[:5], flush=True)
    return bool(left)


if __name__ == "__main__":
    sys.exit(main())
