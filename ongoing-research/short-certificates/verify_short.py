"""Exact verifier of the short certificates of SHORT.md: no graph J on n vertices has packing number r, m+r edges and
bipartization number at least 2r+1. Only seven-vertex densities of J are used, with no opening histories.

usage: verify_short.py n orderNN-short.json.gz [part parts]
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, lcm, perm
from pathlib import Path
import gzip
import json
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"linked-stages"))

Q = 7
PAIRS = list(combinations(range(Q), 2))
BIT = {pair: i for i, pair in enumerate(PAIRS)}


def require(ok, *what):
    if not ok:
        raise ArithmeticError(what)


def bit(a, b):
    return BIT[(a, b) if a < b else (b, a)]


def seven_vertex_graphs():
    """One edge mask for each of the 1,044 isomorphism classes."""
    images = np.array([[bit(p[a], p[b]) for a, b in PAIRS] for p in permutations(range(Q))])
    seen, masks = np.zeros(1 << len(PAIRS), bool), []
    for mask in range(1 << len(PAIRS)):
        if not seen[mask]:
            masks.append(mask)
            edges = [i for i in range(len(PAIRS)) if mask >> i & 1]
            seen[(1 << images[:, edges]).sum(1) if edges else [0]] = True
    require(len(masks) == 1044, "graph count")
    return masks


GRAPHS = seven_vertex_graphs()
SIZE = len(GRAPHS)
EDGES = np.array([mask.bit_count() for mask in GRAPHS], np.int64)
A = np.zeros((SIZE, Q, Q), np.int64)
for (a, b), i in BIT.items():
    A[:, a, b] = A[:, b, a] = [mask >> i & 1 for mask in GRAPHS]
TRIANGLES = [1 << bit(a, b) | 1 << bit(a, c) | 1 << bit(b, c) for a, b, c in combinations(range(Q), 3)]


@lru_cache(None)
def packing(mask):
    """Maximum number of edge-disjoint triangles."""
    for triangle in TRIANGLES:
        if triangle & mask == triangle:
            edge = triangle & -triangle
            return max([packing(mask & ~edge)] + [1+packing(mask & ~other) for other in TRIANGLES
                                                  if other & edge and other & mask == other])
    return 0


# Each row lists a plane of PG(3,2) by its seven points, with an element of Z_3 on each incidence. Two planes meet in
# three points, where the differences of the labels are 0, 1, 2. Lifting to 45 points gives lines meeting at most once.
SEMIPLANE = """
.0.0.0.0.0.0.0. 0..00..10..20.. ..02..21..10..0 000....2210.... .0..1.11.2..2.1
0....1201....21 ..0.12.0..2.01. 0122100........ .0.2.1..0.2.1.2 0..12....22..00
..01..0.00..22. 021........0212 .0..2.0.1.12.1. 0....21..0111.. ..0.00..12.1..2
""".split()


def spaces():
    """Point sets with lines that cover each pair exactly once."""
    affine = [frozenset(7*x+(a*x+b) % 7 for x in range(7)) for a in range(7) for b in range(7)]
    affine += [frozenset(7*x+y for y in range(7)) for x in range(7)]
    lifted = [frozenset(3*c+(int(v)+s) % 3 for c, v in enumerate(row) if v != ".") for row in SEMIPLANE for s in range(3)]
    lifted += [frozenset((3*c, 3*c+1, 3*c+2, 45)) for c in range(15)]      # one more point on every missing triple
    normals = [(1, a, b) for a in range(5) for b in range(5)]+[(0, 1, a) for a in range(5)]+[(0, 0, 1)]
    plane = [frozenset(i for i, x in enumerate(normals) if sum(u*v for u, v in zip(x, y)) % 5 == 0) for y in normals]
    return (49, affine), (46, lifted), (31, plane)


# Rough worth of a pair inside a block of each size. It only guides the choice of the points to delete.
WORTH = (0, 0, 0, 115, 118, 126, 138, 151)


@lru_cache(None)
def block_sizes(n):
    """Number of blocks of each size of a family that covers every pair of n points once: one of the spaces above after
    deleting points one at a time."""
    best = None
    for size, lines in spaces():
        if size < n:
            continue
        points, value = set(range(size)), lambda some: sum(comb(len(x), 2)*WORTH[len(x)] for x in some)
        while len(points) > n:
            gone = max(sorted(points), key=lambda p: value([x-{p} for x in lines]))
            points, lines = points-{gone}, [x-{gone} for x in lines]
        if best is None or value(lines) > best[0]:
            best = value(lines), points, lines
    require(best is not None, "no design for this order")
    _, points, lines = best
    pairs = [frozenset(x) for line in lines for x in combinations(line, 2)]
    require(len(points) == n and len(pairs) == len(set(pairs)) == comb(n, 2), "pairs")
    require(set().union(*pairs) <= points and max(map(len, lines)) <= Q, "blocks")
    return {k: sum(len(x) == k for x in lines) for k in range(3, Q+1) if any(len(x) == k for x in lines)}


def packing_row(n):
    """(row, scale): the mean of row over the seven-vertex subsets of J is at most scale times its packing number."""
    scale = lcm(*(comb(Q, k) for k in range(3, Q+1)))
    row = np.zeros(SIZE, np.int64)
    for k, count in block_sizes(n).items():
        for part in combinations(range(Q), k):
            inside = sum(1 << bit(a, b) for a, b in combinations(part, 2))
            row += count*(scale//comb(Q, k))*np.array([packing(mask & inside) for mask in GRAPHS], np.int64)
    return row, scale


# ---------------------------------------------------------------- cuts by blocks
@lru_cache(None)
def surplus(part):
    """Greatest number of cut edges minus uncut edges inside the listed vertices of each graph."""
    best = np.full(SIZE, -comb(Q, 2))
    for signs in product((-1, 1), repeat=len(part)-1):
        x = dict(zip(part, (1, *signs)))
        best = np.maximum(best, -sum((A[:, a, b]*x[a]*x[b] for a, b in combinations(part, 2)), np.zeros(SIZE, np.int64)))
    return best


@lru_cache(None)
def block_cut_row(n, size):
    """(row, scale): split V at random into blocks of the given size and one smaller rest, cut each block in the best
    way and flip the blocks independently. The expected surplus of the cut is the mean of row over scale."""
    scale = comb(Q, size)*comb(Q, n % size)
    row = sum(n//size*comb(Q, n % size)*surplus(part) for part in combinations(range(Q), size))
    return row+sum(comb(Q, size)*surplus(part) for part in combinations(range(Q), n % size) if len(part) > 1), scale


def codes(vertices, roots):
    """Adjacency code of each listed vertex to the ordered roots, and the edges among the listed vertices."""
    value = np.zeros(SIZE, np.int64)
    for i, v in enumerate(vertices):
        for j, x in enumerate(roots):
            value += A[:, v, x] << (len(roots)*i+j)
    for i, (x, y) in enumerate(combinations(vertices, 2)):
        value += A[:, x, y] << (len(roots)*len(vertices)+i)
    return value


def root_code(roots):
    return sum((A[:, x, y] << i for i, (x, y) in enumerate(combinations(roots, 2))), np.zeros(SIZE, np.int64))


def gather(keys):
    values, counts = np.unique(np.concatenate(keys), return_counts=True)
    return values, counts.astype(np.int64)


# ---------------------------------------------------------------- rooted cuts
@lru_cache(None)
def cut_data():
    """Counts of (labelled root graph, codes of the two other vertices, their edge, graph) over ordered root 5-tuples."""
    keys = []
    for roots in permutations(range(Q), 5):
        v, w = (x for x in range(Q) if x not in roots)
        keys.append((((root_code(roots)*32+codes((v,), roots))*32+codes((w,), roots))*2+A[:, v, w])*SIZE
                    + np.arange(SIZE))
    key, count = gather(keys)
    key, graph = key//SIZE, key % SIZE
    key, joined = key//2, key % 2
    return key >> 10, key >> 5 & 31, key & 31, joined, graph, count


@lru_cache(None)
def cut_slice(root):
    data = cut_data()
    low, high = np.searchsorted(data[0], [root, root+1])
    return tuple(x[low:high] for x in data[1:])


def cut_row(n, width, root, signs, sides):
    """(row, mass): the mean of row+2*(width-1)*B*mass over the seven-vertex subsets of J is nonnegative. The roots get
    the given signs and the others the mean side of their code; paired color classes do the rounding."""
    require(width % 2 == 0 and width >= 2 and 0 <= root < 1024 and len(signs) == 5 and len(sides) == 32, "cut")
    require(all(s in (-1, 1) for s in signs) and all(f in (-1, 0, 1) for f in sides), "sides")
    first, second, joined, graph, count = cut_slice(root)
    side, others = np.array(sides, np.int64), n-5
    toward = np.array([sum(s for i, s in enumerate(signs) if code >> i & 1) for code in range(32)], np.int64)
    a, b = side[first], side[second]
    product = (width-1)*a*b-(1+a*b-np.abs(a+b))
    inside = sum(signs[x]*signs[y] for i, (x, y) in enumerate(combinations(range(5), 2)) if root >> i & 1)
    term = (others*(others-1)*joined*product + others*(width-1)*(toward[first]*a+toward[second]*b)
            + 2*(width-1)*inside)
    row, mass = np.zeros(SIZE, np.int64), np.zeros(SIZE, np.int64)
    np.add.at(row, graph, count*term)
    np.add.at(mass, graph, count)
    return row, mass


# ------------------------------------------------- squares, exact for order n
SHAPES = ((5, 1), (3, 2), (1, 3))


@lru_cache(None)
def flags(k, s):
    """Class of each code of s vertices over k ordered roots, up to the order of the s vertices."""
    inner = list(combinations(range(s), 2))
    table, names = [], {}
    for code in range(1 << (k*s+len(inner))):
        images = []
        for p in permutations(range(s)):
            image = 0
            for i in range(s):
                image |= (code >> (k*p[i]) & (1 << k)-1) << (k*i)
            for i, (x, y) in enumerate(inner):
                image |= (code >> (k*s+inner.index((min(p[x], p[y]), max(p[x], p[y])))) & 1) << (k*s+i)
            images.append(image)
        table.append(names.setdefault(min(images), len(names)))
    return np.array(table), len(names)


@lru_cache(None)
def square_data(k, s):
    table, size = flags(k, s)
    out = []
    for overlap in range(s+1):
        keys, pairs = [], 0
        for roots in permutations(range(Q), k):
            rest = [v for v in range(Q) if v not in roots]
            root, flag = root_code(roots), {S: table[codes(S, roots)] for S in combinations(rest, s)}
            chosen = [(S, T) for S in flag for T in flag if len(set(S) & set(T)) == overlap]
            pairs = len(chosen)
            keys += [((root*size+flag[S])*size+flag[T])*SIZE+np.arange(SIZE) for S, T in chosen]
        key, count = gather(keys)
        key, graph = key//SIZE, key % SIZE
        out.append((key//size**2, key//size % size, key % size, graph, count, pairs))
    return out


@lru_cache(None)
def square_slice(k, s, root):
    out = []
    for data in square_data(k, s):
        low, high = np.searchsorted(data[0], [root, root+1])
        out.append(tuple(x[low:high] for x in data[1:5])+(data[5],))
    return out


def square_row(n, shape, root, vector):
    """Row with nonnegative mean: for each ordered root tuple with this labelled graph, the square of the sum of the
    vector over all s-subsets of the other vertices of J, expanded by the overlap of two subsets."""
    k, s = SHAPES[shape]
    require(0 <= root < 1 << k*(k-1)//2 and len(vector) == flags(k, s)[1], "square")
    require(all(type(x) is int and abs(x) <= 1000 for x in vector), "vector")
    x, row, data = np.array(vector, np.int64), np.zeros(SIZE, np.int64), square_slice(k, s, root)
    scale = lcm(*(pairs for *_, pairs in data))
    for overlap, (first, second, graph, count, pairs) in enumerate(data):
        weight = comb(s, overlap)*comb(n-k-s, s-overlap)*(scale//pairs)
        require((s+1)*weight*max(map(abs, vector))**2*perm(Q, k)*pairs < 2**62, "size")
        np.add.at(row, graph, weight*count*x[first]*x[second])
    return row


# ------------------------------------------------------- exact number of edges
@lru_cache(None)
def five_vertex_types():
    pairs, table = list(combinations(range(5), 2)), {}
    names = np.zeros(1024, np.int64)
    for code in range(1024):
        least = min(sum(1 << pairs.index((min(p[a], p[b]), max(p[a], p[b]))) for i, (a, b) in enumerate(pairs)
                        if code >> i & 1) for p in permutations(range(5)))
        names[code] = table.setdefault(least, len(table))
    require(len(table) == 34, "five-vertex graphs")
    return names


@lru_cache(None)
def edge_rows(n):
    """(rows, masses): for each five-vertex type, mean(row) equals 2*(edges of J) times mean(mass)."""
    names, others = five_vertex_types(), n-5
    rows, masses = np.zeros((34, SIZE), np.int64), np.zeros((34, SIZE), np.int64)
    for five in combinations(range(Q), 5):
        v, w = (x for x in range(Q) if x not in five)
        kind = names[root_code(five)]
        inside = sum(A[:, a, b] for a, b in combinations(five, 2))
        crossing = sum(A[:, v, x]+A[:, w, x] for x in five)
        np.add.at(rows, (kind, np.arange(SIZE)), 2*inside+others*crossing+others*(others-1)*A[:, v, w])
        np.add.at(masses, (kind, np.arange(SIZE)), 1)
    return rows, masses


# ---------------------------------------------------------------- certificate
@lru_cache(None)
def colors(n, r, m):
    from verify_linked import classes      # chromatic bound of the archived orders, for a graph with these parameters
    width = int(classes(n, r+m, r, r+m))
    return width+width % 2


def combination(n, r, m, width, rows, record):
    """Integer combination of quantities with nonnegative mean over the seven-vertex subsets of J, for each graph on
    seven vertices. For a fixed width it is affine in (r,m)."""
    density, capacity, edges, cuts, squares, *blocks = record
    total = [0]*SIZE

    def add(weight, row):
        for i, x in enumerate(row.tolist()):
            total[i] += weight*x
    require(all(type(x) is int for x in [density, capacity, *edges]) and len(edges) == 34 and capacity >= 0, "weights")
    add(density, EDGES*comb(n, 2)-(r+m)*comb(Q, 2))
    packed, scale = rows["packing"]
    add(capacity, r*scale-packed)
    exact, masses = edge_rows(n)
    for weight, row, mass in zip(edges, exact, masses):
        add(weight, row-2*(r+m)*mass)
    for i, weight in cuts:
        require(type(weight) is int and weight >= 0, "cut weight")
        row, mass = rows["cut"](i, width)
        add(weight, row+2*(width-1)*(m-3*r-2)*mass)
    for i, weight in squares:
        require(type(weight) is int and weight >= 0, "square weight")
        add(weight, rows["square"](i))
    for size, weight in blocks[0] if blocks else ():
        require(type(weight) is int and weight >= 0 and size in (6, 7), "block weight")
        row, scale = block_cut_row(n, size)
        add(weight, scale*(m-3*r-2)-row)
    return total


def excess(n, r, m, width, rows, record):
    return max(combination(n, r, m, width, rows, record))


def row_factory(n, cuts, squares):
    return {"packing": packing_row(n),
            "cut": lru_cache(None)(lambda i, width: cut_row(n, width, *cuts[i])),
            "square": lru_cache(None)(lambda i: square_row(n, *squares[i]))}


def closed(n, path, wanted=None, part=0, parts=1):
    """Profiles (r,m) of the archive whose certificate holds, among the wanted ones if a list is given."""
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        order, cuts, squares, records, profiles = json.load(stream)
    require(order == n and len({(r, m) for r, m, _ in profiles}) == len(profiles), "archive")
    rows = row_factory(n, cuts, squares)
    chosen = [x for x in profiles if wanted is None or x[:2] in wanted][part::parts]
    good = {(r, m) for r, m, i in chosen if excess(n, r, m, colors(n, r, m), rows, records[i]) < 0}
    require(len(good) == len(chosen), "certificate", sorted({(r, m) for r, m, _ in chosen}-good)[:5])
    return good


def main():
    n, (part, parts) = int(sys.argv[1]), map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    print("PASS", n, f"part {part+1}/{parts}", "short certificates", len(closed(n, sys.argv[2], None, part, parts)), flush=True)


if __name__ == "__main__":
    main()
