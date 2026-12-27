"""Search for short certificates: a linear program over the 1,044 densities with cuts added on demand. Floating point
proposes the multipliers and verify_short.excess decides with integers.

usage: search_short.py n seconds output.pkl r,m [r,m ...]     or @file with the list; SHOW=1 prints every round
"""
import ctypes
import os
import pickle
import subprocess
import sys
import tempfile
import time
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np
import scipy.linalg as sl

import verify_short as V

SHIFT = 100.0
START = float(os.environ.get("START", .01))


def interior(A, b, c, kind, gap, x=None, y=None, limit=60):
    """min c.x with A x + slack = b (kind 1) or A x = b (kind 0) and x >= 0; multipliers are returned too."""
    (m, size), I = A.shape, np.nonzero(kind)[0]

    def back(y):
        return np.concatenate([A.T@y, y[I]])

    def forward(x):
        out = A@x[:size]
        out[I] += x[size:]
        return out

    def factor(d):
        B = A*np.sqrt(d[:size])
        M = sl.blas.dsyrk(1.0, B.T, trans=1, lower=1)
        M[I, I] += d[size:]
        M[np.arange(m), np.arange(m)] += 1e-13+1e-12*M.diagonal()
        return sl.cho_factor(M, lower=True, overwrite_a=True, check_finite=False)

    def longest(v, dv):
        down = dv < 0
        return min(1.0, (-v[down]/dv[down]).min()) if down.any() else 1.0
    # Start near the previous solution. Rows it violates get a small slack, and every product x*z starts near mu.
    cost, mu = np.concatenate([c, np.zeros(len(I))]), START if x is not None else 1.0
    x = np.maximum(x, 1e-2) if x is not None else np.append(np.ones(size-1), SHIFT)
    slack = np.maximum((b-A@x)[I], .1*mu**.5)
    y = np.zeros(m) if y is None else y.copy()
    y[I] = np.minimum(y[I], -mu/slack)
    x = np.concatenate([x, slack])
    z = np.maximum(cost-back(y), mu/x)
    for _ in range(limit):
        rp, rd, mu = b-forward(x), cost-back(y)-z, x@z/len(x)
        if abs(cost@x-b@y) < gap and abs(rp).max() < 1e-5 and abs(rd).max() < 1e-3:
            break
        d = x/z
        try:
            F = factor(d)
        except sl.LinAlgError:
            break

        def step(target):
            dy = sl.cho_solve(F, rp+forward(d*rd-target/z), check_finite=False)
            dz = rd-back(dy)
            return dy, dz, (target-x*dz)/z
        dy, dz, dx = step(-x*z)
        s = ((x+longest(x, dx)*dx)@(z+longest(z, dz)*dz)/len(x)/mu)**3
        dy, dz, dx = step(s*mu-x*z-dx*dz)
        up, down = .995*longest(x, dx), .995*longest(z, dz)
        x, y, z = x+up*dx, y+down*dy, z+down*dz
        if max(up, down) < 1e-4:
            break
    if os.environ.get("ITER"):
        print("      iterations", _, "gap", abs(cost@x-b@y), "primal", abs(rp).max(), "dual", abs(rd).max())
    return x[:size], y


def library():
    here, name = Path(__file__).resolve().parent, Path(tempfile.gettempdir())/f"cut_search_{os.getpid()}.so"
    subprocess.run(["cc", "-O3", "-march=native", "-shared", "-fPIC", "-o", name, here/"cut_search.c", "-lm"], check=True)
    lib = ctypes.CDLL(str(name))
    name.unlink()
    lib.best.restype = ctypes.c_double
    return lib


LIB = library()
REAL = ctypes.POINTER(ctypes.c_double)
ROOTS = sorted({min(c for c in range(1024) if V.five_vertex_types()[c] == t) for t in range(34)})
EDGE = list(combinations(range(5), 2))
SIGNS = [(1,)+tuple(-1 if s >> i & 1 else 1 for i in range(4)) for s in range(16)]
INSIDE = {q: np.array([-sum(s[x]*s[y] for i, (x, y) in enumerate(EDGE) if q >> i & 1) for s in SIGNS], float)
          for q in ROOTS}
SMALL = []
for shape, (k, s) in enumerate(V.SHAPES):
    inner, seen = list(combinations(range(k), 2)), set()
    for root in range(1 << len(inner)):
        least = min(sum(1 << inner.index((min(p[a], p[b]), max(p[a], p[b]))) for i, (a, b) in enumerate(inner)
                        if root >> i & 1) for p in V.permutations(range(k)))
        if least not in seen:
            seen.add(least)
            SMALL.append((shape, least))


class Search:
    def __init__(self, n):
        self.n, self.cuts, self.squares, self.recent, self.seed = n, [], [], [], 0
        self.packed, self.scale = V.packing_row(n)
        self.edges, self.masses = V.edge_rows(n)
        self.base = lru_cache(None)(lambda i, width: V.cut_row(n, width, *self.cuts[i]))
        self.square = lru_cache(None)(lambda i: V.square_row(n, *self.squares[i]))
        self.exact = {"packing": (self.packed, self.scale), "cut": self.base, "square": self.square}

    def best_cut(self, root, p, width, B):
        first, second, joined, graph, count = V.cut_slice(root)
        w, others = count*p[graph]/2520, self.n-5
        mass = w.sum()
        if mass < 1e-6:
            return None
        M, L = np.zeros((32, 32)), np.zeros(32)
        np.add.at(M, (first, second), w*joined*others*(others-1)/2)
        np.add.at(L, first, w*others/2)
        np.add.at(L, second, w*others/2)
        M, con = np.ascontiguousarray((M+M.T)/2), INSIDE[root]*mass
        sides, s = np.zeros(32), ctypes.c_int(0)
        self.seed += 1
        value = LIB.best(32, 5, ctypes.c_double(width), M.ctypes.data_as(REAL), L.ctypes.data_as(REAL),
                         con.ctypes.data_as(REAL), 4, self.seed, sides.ctypes.data_as(REAL), ctypes.byref(s))
        return value/mass-B, mass, (root, SIGNS[s.value], tuple(int(x) for x in sides))

    def bad_squares(self, shape, root, p):
        k, s = V.SHAPES[shape]
        data, size = V.square_slice(k, s, root), V.flags(k, s)[1]
        M = np.zeros((size, size))
        for overlap, (first, second, graph, count, pairs) in enumerate(data):
            weight = comb(s, overlap)*comb(self.n-k-s, s-overlap)/comb(self.n-k, s)/pairs/V.perm(7, k)
            np.add.at(M, (first, second), weight*count*p[graph])
        values, vectors = np.linalg.eigh((M+M.T)/2)
        return [tuple(int(round(x)) for x in vectors[:, i]/abs(vectors[:, i]).max()*200)
                for i in range(min(2, size)) if values[i] < -1e-6*max(values[-1], 1e-9)]

    def solve(self, r, m, seconds, show=False):
        width, B, e = V.colors(self.n, r, m), m-3*r-2, m+r
        X, S, b, kind, unit, tag = [], [], [], [], [], []

        def put(row, slope, right, sort, name):
            top = abs(row).max()
            X.append(row/top)
            S.append(slope/top)
            b.append((right+slope*SHIFT)/top)
            kind.append(sort)
            unit.append(top)
            tag.append(name)

        def put_cut(i, mass):
            row, weight = self.base(i, width)
            put(-(row/(2*(width-1))+B*weight)/2520, -max(mass, 1e-3), 0, 1, ("cut", i, mass))

        def put_square(i):
            put(-self.square(i).astype(float), 0, 0, 1, ("square", i))
        put(np.ones(V.SIZE), 0, 1, 0, ("one",))
        put((V.EDGES*comb(self.n, 2)-e*21).astype(float), 0, 0, 0, ("density",))
        for t in range(34):
            put((self.edges[t]-2*e*self.masses[t]).astype(float), 0, 0, 0, ("edge", t))
        put(self.packed/self.scale, -1, r, 1, ("capacity",))
        for size in (6, 7):
            row, scale = V.block_cut_row(self.n, size)
            put(row/scale, -1, B, 1, ("block", size))
        fixed = len(X)
        for name in self.recent:
            put_cut(*name[1:]) if name[0] == "cut" else put_square(name[1])
        age, start, history, x, y = np.zeros(len(X), int), time.time(), [], None, None
        while time.time()-start < seconds:
            rows, slopes = np.array(X), np.array(S)
            x, y = interior(np.column_stack([rows/V.SIZE, slopes]), np.array(b), np.append(np.zeros(V.SIZE), 1.0),
                            np.array(kind), .3 if not history or history[-1] < -2 else .03, x, y)
            p, sigma = np.maximum(x[:-1], 0)/V.SIZE, x[-1]-SHIFT
            u = np.where(np.array(kind) == 1, np.minimum(y, 0), y)
            u /= max(1.0, u@slopes)
            u[0] = 0
            low = sum(u*(np.array(b)-slopes*SHIFT))-(u@rows).max()
            history.append(round(float(low), 3))
            if show:
                print("   ", len(history), "sigma", round(sigma, 2), "proved", history[-1], "rows", len(X),
                      round(time.time()-start, 1), flush=True)
            live = abs(y) > 1e-4*abs(y).max()
            if low > .02:
                record = self.record(u, unit, tag, r, m, width)
                if record:
                    self.recent = [t for t, keep in zip(tag, live) if keep and t[0] in ("cut", "square")]
                    return record, history
            age = np.where(live, 0, age+1)
            age[:fixed] = 0
            keep = np.nonzero(age < 2)[0]
            X, S, b, kind, unit, tag = ([z[i] for i in keep] for z in (X, S, b, kind, unit, tag))
            age, y = age[keep], y[keep]
            for shape, root in SMALL:
                for vector in self.bad_squares(shape, root, p):
                    self.squares.append((shape, root, vector))
                    put_square(len(self.squares)-1)
            for root in ROOTS:
                found = self.best_cut(root, p, width, B)
                if found and found[0] > sigma+.01:
                    self.cuts.append(found[2])
                    put_cut(len(self.cuts)-1, found[1])
            age, y = (np.append(z, np.zeros(len(X)-len(z), z.dtype)) for z in (age, y))
        self.recent = [t for t, a in zip(tag, age) if a == 0 and t[0] in ("cut", "square")]
        return None, history

    def record(self, u, unit, tag, r, m, width):
        """Multipliers with six significant digits, kept only if the integer check passes."""
        weights = {}
        for value, top, name in zip(u, unit, tag):
            weights[name[:2]] = (name, -value/top)
        size = max(abs(w) for _, w in weights.values() if w)
        grow = 1e20/size

        def integer(w):
            w *= grow
            return int(float(f"{w:.5e}")) if abs(w) >= 1 else 0
        record = [-integer(weights["density",][1]), integer(weights["capacity",][1]/self.scale),
                  [-integer(weights["edge", t][1]) for t in range(34)],
                  [[name[1], integer(w/2520/(2*(width-1)))] for name, w in weights.values() if name[0] == "cut"],
                  [[name[1], integer(w)] for name, w in weights.values() if name[0] == "square"],
                  [[size, integer(weights["block", size][1]/V.block_cut_row(self.n, size)[1])] for size in (6, 7)]]
        record[3:] = [[[i, w] for i, w in part if w] for part in record[3:]]
        return record if V.excess(self.n, r, m, width, self.exact, record) < 0 else None


def main():
    n, seconds, output = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    search, done, failed = Search(n), [], {}
    todo = open(sys.argv[4][1:]).read().split() if sys.argv[4][0] == "@" else sys.argv[4:]
    for text in todo:
        r, m = map(int, text.split(","))
        if m <= failed.get(r, 0):       # fewer edges with the same packing number is harder
            continue
        start, width = time.time(), V.colors(n, r, m)
        for _, _, record in done[-1:-4:-1]:         # a neighbor's multipliers often work unchanged
            if V.excess(n, r, m, width, search.exact, record) < 0:
                done.append((r, m, record))
                break
        else:
            record = None
        if record:
            print("REUSED", n, (r, m), round(time.time()-start, 1), flush=True)
            continue
        record, history = search.solve(r, m, seconds, bool(os.environ.get("SHOW")))
        print("CLOSED" if record else "open", n, (r, m), "proved", history[-1:], "rounds", len(history), "seconds",
              round(time.time()-start, 1), flush=True)
        if record:
            done.append((r, m, record))
            with open(output, "wb") as stream:
                pickle.dump((n, search.cuts, search.squares, done), stream)
        else:
            failed[r] = m


if __name__ == "__main__":
    main()
