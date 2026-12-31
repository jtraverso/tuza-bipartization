"""Exact replay of single-stage and linked cut certificates over a whole order.

    verify_linked.py N ARCHIVE [PART PARTS]

The canonical window (r,m) and the opening caps are generated here from the
archived reductions. The archive holds the certificates and, for every profile,
the list of certificates to apply. A wrong or incomplete list can only make the
replay fail. A linked certificate is a pair of records for the terminal stage
and the threshold-three stage, together with one integer price per unlabeled
five-vertex graph, added to the first record and subtracted from the second.
A linked certificate may also replace part of the witness charge by bounds that
depend on the terminal stage. A joint certificate does the same with one record
for each of the four stages. A chain certificate adds a fifth graph, J_t with
the terminal free graph, and monotone prices along the recolorings between the
five graphs. It may add a sixth, the terminal free graph with the sides reserved
after the first round. The record of the first stage may have six more numbers,
a price for the exchanges that cannot improve an initial packing chosen as in
SWAPS.md and the matrix that bounds its charge. A last kind adds the seven-vertex
densities of J. See LINKED-STAGES.md, WITNESS-CUT.md, FOUR-STAGES.md, STAGE-CHAIN.md
and SEVEN.md for the proofs.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import ceil
from pathlib import Path
import gzip
import json
import re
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
QS = (0, 3, 6, 12, 0, 0)
# The recolorings S -> T of STAGE-CHAIN.md, as (earlier stage, later stage, new colors of a packed side).
STEPS = ((1, 0, (2,)), (2, 1, (0, 2)), (3, 2, (0, 2)), (3, 4, (2,)), (4, 0, (0,)), (4, 5, (0,)))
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


import hybrid
import three
from check_one_root_extension import extension_counts
from check_reserve75 import universe
from integer_movement import witness_factory
from triple_price import deficiency_factory
from movement_lp import movement_factory
import witness_cut

classes = module("mixed_palette74", ("if n!=74:", f"if n not in ({n},74):", 1)).classes
packed = module(
    "check_packed_link",
    ("n==74", f"n in ({n},74)", 3),
    ("    if not marked or any(", "    if any(", 1),
    ("            total-=Fraction(scale*amounts[index],n)\n",
     "            total-=Fraction(scale*amounts[index],n)\n"
     "            total+=120*scale*link[index]\n", 1),
    ("def check_packed_at(width):", "def check_packed_at(width,link,price=0):", 1),
    ("    env=at_palette(width).__globals__\n",
     "    env=at_palette(width).__globals__\n    env=with_swaps(env,width,price) if price else env\n", 1),
    ("contributions=contributions,", "contributions=contributions,link=link,", 1),
)


def with_swaps(env, width, price):
    """The evaluator with one more credit in the test of a piece and two vertices z, w. See SWAPS.md.

    If z is joined by free edges to the side ab of the piece abc, then 4s-3p >= 0 for the changes 4s of the sum of the
    squares of the free degrees and p of the number of witnesses when abz replaces abc, up to the loss of `losses`."""
    check = env["check"].__globals__
    source = Path(hybrid.__file__).read_text(encoding="utf-8")
    source = source[source.index("def audit("):source.index("def margin(")]
    old = "                    lhs=sum(fees)\n"
    require(source.count(old) == 1, "unexpected audit")
    source = source.replace(old, "                    credit+=swap_credit(abc,r,n)\n"+old)
    source = source.replace("146", str(2*(width-1))).replace("73*", f"{width-1}*")

    def swap_credit(abc, color, n):
        total = 0
        for z, w in ((0, 1), (1, 0)):
            for i in range(3):
                a, b, c = abc[i], abc[(i+1) % 3], abc[(i+2) % 3]
                if a[z] == b[z] == 2:
                    free = (c[w] == 2)-(color == 2)
                    present = (c[w] > 0)-(color > 0)
                    s = n*free+2
                    p = n*(((a[w] == 2)+(b[w] == 2))*present+free*((a[w] > 0)+(b[w] > 0)))+2-2*(c[z] > 0)
                    total += price*(4*s-3*p)
        return total

    changed = dict(check, swap_credit=swap_credit)
    exec(source, changed)
    return dict(env, check=changed["check"])


packed.with_swaps = with_swaps


@lru_cache(None)
def losses():
    """For each type, 120 times the averages of h^2 and of (n-1)^2 h at a vertex x of it, over the choices of two and of
    one ordered pair (a,b). Here h counts the pairs with xa, xb free and ab packed, and those with xa packed and xb, ab free."""
    chosen = {2+3*2+9*1: 1, 1+3*2+9*2: 1}
    rows = []
    for row in extension_counts(n):
        square = sum(value for (i, j), value in row if i in chosen and j in chosen)
        rows.append((square, sum(value for (i, j), value in row if i in chosen)))
    return rows


def swap_terms(prices):
    """The matrix of SWAPS.md, twice (a, b, -q/2; b, g, d; -q/2, d, u), must be positive semidefinite. It gives a price
    for every type and the coefficients of 1, t and t^2+t in the charge."""
    require(len(prices) == 6 and all(type(a) is int for a in prices) and prices[0] >= 0, "swap prices")
    q, a, b, g, d, u = prices
    minors = (a, g, u, a*g-b*b, a*u-q*q, g*u-d*d, a*(g*u-d*d)-b*(b*u+q*d)-q*(b*d+q*g))
    require(min(minors) >= 0, "swap matrix")
    types = [-ceil(Fraction(3*n*(a*square+2*b*Fraction(mean, (n-1)**2)), 120*N*N)) for square, mean in losses()]
    return types, [3*g*n, 12*d, 3*u]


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


@lru_cache(None)
def recolourings():
    """Pairs (S, T, target): T is S after one packed side (color 1) becomes the target, free (2) or absent (0)."""
    colored, orders = universe()
    index = {word: i for i, word in enumerate(colored)}
    require(all(min(tuple(word[z] for z in order) for order in orders) == word for word in colored), "canonical types")
    pairs = {pair: i for i, pair in enumerate(combinations(range(5), 2))}
    # The free color has no triangle in any type. The packed color does.
    triangles = [[pairs[a, b], pairs[a, c], pairs[b, c]] for a, b, c in combinations(range(5), 3)]
    alone = {color: any(all(word[e] == color for e in t) for word in colored for t in triangles) for color in (1, 2)}
    require(alone == {1: True, 2: False}, "color names")
    found = set()
    for i, word in enumerate(colored):
        for e in range(10):
            if word[e] == 1:
                for target in (0, 2):
                    small = word[:e]+(target,)+word[e+1:]
                    j = index.get(min(tuple(small[z] for z in order) for order in orders))
                    require(j is not None or target == 2, "closed under deletion")
                    if j is not None:
                        found.add((i, j, target))
    return sorted(found)


def monotone(prices, targets):
    """One integer price per colored type that does not decrease under the allowed recolourings."""
    require(len(prices) == 567 and all(type(a) is int for a in prices), "chain prices")
    require(all(prices[i] <= prices[j] for i, j, target in recolourings() if target in targets), "monotone prices")
    return prices


@lru_cache(None)
def marked():
    """For each colored type, how many of its packed sides leave each marked graph: the free graph with that pair marked."""
    colored, orders = universe()
    rows = []
    for word in colored:
        row = Counter()
        for e in range(10):
            if word[e] == 1:
                small = tuple(3 if z == e else 2*(a == 2) for z, a in enumerate(word))
                row[min(tuple(small[z] for z in order) for order in orders)] += 1
        rows.append(row)
    names = sorted(set().union(*rows))
    return [[row[name] for name in names] for row in rows]


def chain_prices(lists, stages):
    """Price of every type at each stage: a monotone list is added at the earlier stage and subtracted at the later.
    With six stages, a last list prices the marked graphs: added at stage 4, subtracted at stages 0 and 5."""
    require((stages, len(lists)) in ((5, 5), (6, 7)), "chain lists")
    result = [[0]*567 for _ in range(stages)]
    for prices, (early, late, targets) in zip(lists[:6], STEPS):
        monotone(prices, targets)
        for T, a in enumerate(prices):
            result[early][T] += a
            result[late][T] -= a
    if stages == 6:
        require(len(lists[6]) == len(marked()[0]) and all(type(a) is int for a in lists[6]), "marked prices")
        for T, row in enumerate(marked()):
            a = sum(x*y for x, y in zip(row, lists[6]))
            result[4][T] += a
            result[0][T] -= a
            result[5][T] -= a
    return result


@lru_cache(None)
def images():
    """For each five-vertex type, how many of its five four-vertex subgraphs are of each colored type."""
    names = {w: i for i, w in enumerate(witness_cut.types()[1])}
    pairs = {pair: i for i, pair in enumerate(combinations(range(5), 2))}
    result = []
    for word in universe()[0]:
        row = [0]*len(names)
        for four in combinations(range(5), 4):
            small = [word[pairs[four[a], four[b]]] for a, b in witness_cut.PAIRS]
            row[names[min(tuple(small[i] for i in order) for order in witness_cut.ORDERS)]] += 1
        result.append(row)
    return result


class Cut:
    """W <= (h0+hm m+hr r+hu u) + the average of the prices over the four-vertex sets of the terminal graph."""

    def __init__(self, cert):
        self.width = cert["k"]
        self.h, prices = witness_cut.affine(cert, n, self.width)
        self.prices = [sum(a*b for a, b in zip(row, prices))/5 for row in images()]


@lru_cache(None)
def deletions():
    """Pairs of unlabeled graphs on five vertices, in the order of shapes(), such that the second one is the first one
    without an edge."""
    colored, orders = universe()

    def least(word):
        return min(tuple(word[z] for z in order) for order in orders)
    names = sorted({least([int(a != 0) for a in word]) for word in colored})
    return names, sorted({(i, names.index(least(word[:e]+(0,)+word[e+1:])))
                          for i, word in enumerate(names) for e in range(10) if word[e]})


class Seven:
    """The densities of the seven-vertex subgraphs of J, tied to the stage J_t by one price per unlabeled graph on five
    vertices. See SEVEN.md."""

    def __init__(self, short, rows, width, record, prices, unit):
        require(len(prices) == 34 and all(type(a) is int for a in prices) and type(unit) is int and unit > 0, "seven")
        self.width, self.unit = width, unit      # number of color classes for J, which is even
        require(type(width) is int and width % 2 == 0, "seven width")
        names, pairs = deletions()
        place, orders = short.five_vertex_types(), universe()[1]
        index = {}
        for code in range(1024):
            word = tuple(code >> i & 1 for i in range(10))
            index[int(place[code])] = names.index(min(tuple(word[z] for z in order) for order in orders))
        require(sorted(index.values()) == list(range(34)), "five-vertex names")
        masses = short.edge_rows(n)[1]
        require((masses.sum(0) == 21).all(), "five-vertex subsets")
        self.price = [sum(prices[index[t]]*int(masses[t, H]) for t in range(34)) for H in range(short.SIZE)]
        self.drop = max(0, *(prices[a]-prices[b] for a, b in pairs))
        base, by_r, by_m = (short.combination(n, r, m, self.width, rows, record) for r, m in ((0, 0), (1, 0), (0, 1)))
        self.affine = [(z, x-z, y-z) for z, x, y in zip(base, by_r, by_m)]

    def low(self, r, m):
        """The least value over the 1,044 graphs of the price minus the combination of quantities with nonnegative mean."""
        return Fraction(min(p*self.unit-21*(z+x*r+y*m) for p, (z, x, y) in zip(self.price, self.affine)), 21*self.unit)


def evaluate(width, link, record, stage, extra=None):
    """The link has one price per unlabeled graph (34) or one per colored type (567)."""
    typed = link if len(link) == 567 else [link[j] for j in shapes()]
    prices = tuple(a+(extra[i] if extra else 0) for i, a in enumerate(typed))
    price, charge = 0, []
    if len(record[0]) > 11:
        # The packing is chosen for its own leave, which is the free graph of the first stage only.
        require(stage == 3, "swap stage")
        types, charge = swap_terms(record[0][11:])
        price = record[0][11]
        prices = tuple(a+b for a, b in zip(prices, types))
        record = [record[0][:11], *record[1:]]
    low, c, w, z, fees = packed.check_packed_at(width, prices, price)(record, n, QS[stage])
    require(all(type(x) is int for x in [*c, *w, *z, *fees]) and min([*c[6:], *w, *z, *fees]) >= 0, "record")
    if stage >= 4:
        # Only prices valid for every graph with a triangle-free color: densities, squares and rooted cuts.
        require(not any(record[1]) and not record[3] and all(0 <= flag[0] < 8 or flag[0] == 17 for flag in record[2]),
                "fifth record")
        require(not any([*c[6:], *z, *fees]), "fifth row")
        # The surplus of a cut is not known for the sixth graph: densities and squares only.
        require(stage == 4 or not any(w) and all(flag[0] in (3, 4, 5, 7, 17) for flag in record[2]), "sixth record")
    return low, c, w, z, fees, charge


def linear(row):
    c, w, z, fees = row[1:5]
    return [*c[:6], n*c[6], -2*n*c[8], *w, 2*z[0], 2*z[1], *(2*f for f in fees)]


def features(r, m, y, k, L, G):
    p, f, B = 2*(m+r-k), 2*(m-2*r+2*y), m-3*r+k-2
    one = np.ones_like(k)
    return [N*N*one, p*N, f*N, p*p, p*f, f*f, L, G, B*(N-p-n), B*(p-f), B*f, B*(r-k), B*(k-y),
            (k-y)*(N-p), (k-y)*(p-f), (k-y)*f]


class Certificate:
    """The rows (record, stage) are added. All arithmetic is in int64 after rounding against us."""

    def __init__(self, width, parts, moved=0, charge=None, common=None, seven=None):
        self.width, self.stages = width, [stage for stage, _ in parts]
        # The charge, linear in (1,m,r,u), replaces moved units of the common witness count.
        self.charge, self.common, self.seven = charge, common, seven
        self.lows = [row[0] for _, row in parts]
        coefficients = [linear(row) for _, row in parts]
        # Every stage after the terminal one charges the witness count W with coefficient n c_6.
        require(0 <= n*moved <= sum(row[6] for stage, row in zip(self.stages, coefficients) if stage), "witness charge")
        # The charge of the exchanges is linear in 1, t and t^2+t.
        self.swap = next((row[5] for _, row in parts if row[5]), [])
        total = max(1, n*moved+sum(abs(a) for row in [*coefficients, self.swap] for a in row))
        # Every feature is below 8 n^4 in absolute value.
        self.scale = max(1, -(-total*8*N*N//2**60))
        self.up = [[-(-a//self.scale) for a in row] for row in coefficients]
        self.down = [[a//self.scale for a in row] for row in coefficients]
        self.saved = n*moved//self.scale
        self.cache = {}

    def low(self, key):
        """Sum of the minima of the parts, the part j at the surplus bound key[j]."""
        if key not in self.cache:
            value = sum(Fraction(low(B)) for low, B in zip(self.lows, key))*N*N/self.scale
            value = value.numerator//value.denominator
            require(abs(value) < 2**62, "overflow")
            self.cache[key] = value
        return self.cache[key]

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
        for a, x in zip(self.swap, (np.ones_like(g.t), g.t, g.t*g.t+g.t)):
            require(int(x.max()) < 8*N*N, "feature bound")
            cost += -(-a//self.scale)*x
        cost -= self.saved*g.W
        allowed = True
        gain = 0
        if self.seven:
            value = self.seven.low(int(g.r), int(g.m))*N*N/self.scale
            gain = value.numerator//value.denominator
            # A set of five vertices contains 20 t/(n(n-1)) of the t deleted sides on average.
            each = Fraction(20*self.seven.drop*N*N, n*(n-1)*self.scale)
            each = -(-each.numerator//each.denominator)
            require(max(abs(gain), each*(n*n)) < 2**61, "seven bound")
            cost += each*g.t
            allowed = int(g.width[0]) <= self.seven.width
        if self.charge:
            values = [-(-a.numerator//(a.denominator*self.scale)) for a in self.charge]
            require(max(map(abs, values)) < 2**60//(4*N), "charge bound")
            # m, r and u are nonnegative, so rounding every coefficient upward is against us.
            cost += values[0]+values[1]*g.m+values[2]*g.r+values[3]*g.u
            allowed = allowed and int(g.width[0]) <= self.common
        # Linked stages without common prices may remove different numbers k of reserved sides.
        # The sixth graph has no cut, so its row does not depend on the surplus bound.
        ks = [g.stage(stage)[1] if stage < 5 else g.t for stage in self.stages]
        code = np.zeros(len(g.u), np.int64)
        for k in ks:
            code = code*(int(k.max())+1)+k      # below 2^63, because every k is at most 2r
        _, first, where = np.unique(code, return_index=True, return_inverse=True)
        low = np.array([self.low(tuple(int(g.m-3*g.r+k[i]-2) for k in ks)) for i in first], np.int64)[where]
        for k in ks:
            allowed = allowed & (g.width[k] <= self.width)
        return (low > cost-gain) & allowed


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
                (zero, t, W+5*(u-v)+11*(v-t), g+u-t), (u, t, zero, zero),
                # The sixth graph has the m-2r+2u free sides and u-t others.
                (u, 3*(self.r-u)+t, zero, zero))[j]

    def drop(self, mask):
        keep = ~mask
        self.u, self.v, self.t, self.W, self.g = (a[keep] for a in (self.u, self.v, self.t, self.W, self.g))


def window_module(n):
    """The archived window, as check_seed_windows.py loads it. It works with the denominator of its rate sig, which at
    order 56 is not a multiple of those of the other constants. The arithmetic is exact, so a larger common denominator
    gives the same bounds."""
    source = (ROOT/"window93.py").read_text(encoding="utf-8").split("if n<=87:", 1)[0]
    for old, new, count in (
            ("require(n in (", f"require(n in ({n},", 1),
            ("for r in range(start):prune(n,r)", "assert start-1<=106*N//10000", 1),
            ("    d=sig.denominator\n", "    d=common\n", 2),
            ("    s=sig.numerator\n", "    s=int(sig*common)\n", 1),
            ("sig=2*A+C\n", "sig=2*A+C\nfrom math import lcm\n"
             "common=lcm(*(x.denominator for x in (sig,A,C,A/(4*mu),A*mu*N/4)))\n", 1)):
        require(source.count(old) == count, "unexpected window", old)
        source = source.replace(old, new)
    arguments, sys.argv, scope = sys.argv, ["window93.py", str(n)], {"__name__": "__main__"}
    try:
        exec(source, scope)
    finally:
        sys.argv = arguments
    return scope


def window():
    """Every profile of the density window above the block-pruning range, with its opening caps."""
    require(LOWEST <= n <= 72, "order outside the checked range")
    low, high = n*(n-1)//4+1, n*(n+1)//4
    rows = [tuple(x) for x in window_module(n)["state"] if x[0] > RATE*N//10000]
    require(rows and all(low <= x[1] <= high for x in rows), "incorrect canonical window")
    require(len({x[:2] for x in rows}) == len(rows), "repeated profile")
    return sorted(rows)


def short_module():
    sys.path.insert(0, str(ROOT/"short-certificates"))
    sys.modules["verify_linked"] = sys.modules[__name__]
    import verify_short
    return verify_short


def unpack(path):
    """The function that decodes a record of an archive, and the other parts of the archive. The records stay as text."""
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        text = stream.read()
    decode, skip = json.JSONDecoder().raw_decode, re.compile(r"\s*").match
    require(text.startswith("[["), "archive")
    ends = [1]
    while text[ends[-1]] != "]":
        ends.append(skip(text, decode(text, skip(text, ends[-1]+1).end())[1]).end())
        require(text[ends[-1]] in ",]", "archive")
    return lambda i: json.loads(text[ends[i]+1:ends[i+1]]), json.loads("["+text[ends[-1]+1:].lstrip()[1:])


def reader(path):
    """The function that builds the certificates of an archive, and its plan."""
    record_at, (plan, *rest) = unpack(path)
    cuts = lru_cache(None)(lambda i: Cut(rest[0][i]))
    plan = {(r, m): used for r, m, used in plan}
    verify_short = short_module()
    sevens = verify_short.row_factory(n, *rest[1]) if len(rest) > 1 else None

    @lru_cache(None)
    def certificate(i):
        kind, width, *data = record_at(i)
        if kind == "linked":
            first, second, link = data
            require(len(link) == 34 and all(type(a) is int for a in link), "link")
            return Certificate(width, [(0, evaluate(width, link, first, 0)),
                                       (1, evaluate(width, [-a for a in link], second, 1))])
        if kind == "witness":
            first, second, link, shares = data
            require(len(link) == 34 and all(type(a) is int for a in link), "link")
            require(shares and all(type(w) is int and w > 0 for _, w in shares), "shares")
            moved = sum(w for _, w in shares)
            extra = [-ceil(sum(w*cuts(i).prices[T] for i, w in shares)/n**3) for T in range(567)]
            charge = [n*sum(w*cuts(i).h[j] for i, w in shares) for j in range(4)]
            rows = [(0, evaluate(width, link, first, 0, extra)), (1, evaluate(width, [-a for a in link], second, 1))]
            return Certificate(width, rows, moved, charge, min(cuts(i).width for i, _ in shares))
        if kind in ("joint", "chain", "seven"):
            seven = None
            if kind == "seven":
                *data, (record, prices, unit, colors) = data
                seven = Seven(verify_short, sevens, colors, record, prices, unit)
            *entries, link, shares = data
            if kind == "joint":
                require(len(entries) == 4 and len(link) == 34 and all(type(a) is int for a in link), "link")
                plain = (link, [-a for a in link], [0]*34, [0]*34)
            else:
                plain = chain_prices(link, len(entries))
            if seven:
                plain[3] = [a-prices[j] for a, j in zip(plain[3], shapes())]
            require(all(type(w) is int and w > 0 for _, w in shares), "shares")
            moved = sum(w for _, w in shares)
            extra = [-ceil(sum(w*cuts(i).prices[T] for i, w in shares)/n**3) for T in range(567)]
            charge = [Fraction(n*sum(w*cuts(i).h[j] for i, w in shares)) for j in range(4)]
            rows = [(j, evaluate(width, plain[j], record, j, None if j else extra)) for j, record in enumerate(entries)]
            return Certificate(width, rows, moved, charge, min((cuts(i).width for i, _ in shares), default=n), seven)
        require(kind in range(4), "stage")
        return Certificate(width, [(kind, evaluate(width, [0]*34, data[0], kind))])

    return certificate, plan


def main():
    part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    certificate, plan = reader(sys.argv[2])
    rows = window()[part::parts]
    total, short = len(rows), set()
    if len(sys.argv) > 5:       # profiles without histories, excluded by ../short-certificates/SHORT.md
        short = short_module().closed(n, sys.argv[5], [[x[0], x[1]] for x in rows])
        rows = [x for x in rows if x[:2] not in short]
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
    print("PASS" if not left else "OPEN", n, f"part {part+1}/{parts}", "profiles", total, *(("short", len(short)) if short else ()), "histories", histories,
          "certificates", certificate.cache_info().currsize, "retained", len(left), left[:5], flush=True)
    return bool(left)


if __name__ == "__main__":
    sys.exit(main())
