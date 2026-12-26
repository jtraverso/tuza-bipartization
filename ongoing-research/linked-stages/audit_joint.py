"""Audit of the joint and chain certificates of an order.

    audit_joint.py N ARCHIVE [PART PARTS]

1. On sampled histories the integer exclusion of verify_linked.py is compared
   with the inequality of FOUR-STAGES.md or STAGE-CHAIN.md written term by term
   in rational arithmetic. A history excluded in integers must violate the exact inequality.
2. A two-stage certificate written as a joint one with empty records for the
   thresholds 6 and 12 must exclude the same histories.
3. On random nested graphs with nine vertices the chain prices are averaged over
   the five-vertex tuples of the graphs of the chain. Their sum must not be positive.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil
import gzip
import json
import random
import sys

import numpy as np

import verify_linked as V

n, N = V.n, V.N


def prices_of(kind, link):
    if kind == "joint":
        return link, [-a for a in link], [0]*34, [0]*34
    # The signs are written out here and compared with the ones of the verifier.
    a, b, c, d, e = link[:5]
    rows = ([-x-y for x, y in zip(a, e)], [x-y for x, y in zip(a, b)], [x-y for x, y in zip(b, c)],
            [x+y for x, y in zip(c, d)], [x-y for x, y in zip(e, d)])
    if len(link) == 7:
        # The side leaves the packed color at 4 -> 5. A marked side is packed at stage 4 if it is at stage 0 or 5.
        f, h = link[5], [sum(x*y for x, y in zip(row, link[6])) for row in V.marked()]
        rows = ([x-y for x, y in zip(rows[0], h)], *rows[1:4], [x+y+z for x, y, z in zip(rows[4], f, h)],
                [-x-y for x, y in zip(f, h)])
    V.require(list(rows) == V.chain_prices(link, len(rows)), "chain signs")
    return rows


def nested(links, trials=6, size=9):
    """Largest and smallest sum of the averages of the chain prices over random nested graphs."""
    colored, orders = V.universe()
    index = {tuple(word[z] for z in order): i for i, word in enumerate(colored) for order in orders}
    pairs = list(combinations(range(size), 2))
    where = {p: i for i, p in enumerate(pairs)}
    fives = [[where[p] for p in combinations(five, 2)] for five in combinations(range(size), 5)]
    values = []
    for _ in range(trials):
        side = [random.random() < .5 for _ in range(size)]      # bipartite free graphs have no triangle
        time = {p: random.randrange(9) for p in pairs}
        # every pair starts packed and becomes free or absent at a random time, or never
        fate = {p: random.choice([0, 1, 2 if side[p[0]] != side[p[1]] else 0]) for p in pairs}
        graphs = [[fate[p] if time[p] <= limit else 1 for p in pairs] for limit in (6, 4, 2, 1)]
        plain = [0 if x == 0 else 1 for x in graphs[0]]
        graphs[1] = [y if x else 0 for x, y in zip(plain, graphs[1])]     # stages 1 and 0 have the same graph
        # graphs[0] is stage 0 (latest) and graphs[3] is stage 3. The fifth graph has the pairs of
        # stage 3 and the free color of stage 0.
        graphs.append([2 if y == 2 else x for x, y in zip(graphs[3], graphs[0])])
        # The sixth graph has the free pairs of stage 0 and the pairs that stage 0 lacks and the fifth graph has.
        graphs.append([2 if y == 2 else int(x == 1 and y == 0) for x, y in zip(graphs[4], graphs[0])])
        counts = [Counter(index[tuple(g[e] for e in five)] for five in fives) for g in graphs]
        for name in range(len(V.marked()[0])):
            kept, all_, reserved = (sum(V.marked()[T][name]*c for T, c in counts[j].items()) for j in (0, 4, 5))
            V.require(all_ == kept+reserved, "marked sides")
        for prices in links:
            values.append(F(sum(prices[j][T]*c for j in range(len(prices)) for T, c in counts[j].items()), len(fives)))
    return max(values), min(values)


def rows_of(record, cuts):
    kind, width, *data = record
    *parts, link, shares = data
    share = [(V.Cut(cuts[i]), w) for i, w in shares]
    extra = [-ceil(sum(w*c.prices[T] for c, w in share)/n**3) for T in range(567)]
    plain = prices_of(kind, link)
    rows = [V.evaluate(width, plain[j], parts[j], j, None if j else extra) for j in range(len(parts))]
    return rows, share


def exact(rows, share, r, m, t, v, u, W, g):
    """Left side minus right side of the joint inequality, multiplied by n^4."""
    # (before, through, witnesses besides W, lack)
    stages = ((u, u, 0, 0), (v, u, 0, 0), (t, v, 5*(u-v), g+u-v), (0, t, 5*(u-v)+11*(v-t), g+u-t),
              (u, t, 0, 0), None)
    total, units = F(0), 0
    for j, ((low, c, w, z, fee, swap), stage) in enumerate(zip(rows, stages)):
        if j == 5:      # the free sides and the u-t reserved ones, with no cut
            M = 2*(m-2*r+2*u)
            P = M+2*(u-t)
            V.require(low(0) == low(n) and not any([*c[6:], *w, *z, *fee]), "sixth row")
            total += F(low(0))*N**2-(c[0]*N**2+c[1]*P*N+c[2]*M*N+c[3]*P*P+c[4]*P*M+c[5]*M*M)
            continue
        y, k, more, G = stage
        P, M, B = 2*(m+r-k), 2*(m-2*r+2*y), m-3*r+k-2
        D = c[0]*N**2+c[1]*P*N+c[2]*M*N+c[3]*P*P+c[4]*P*M+c[5]*M*M+n*c[6]*more-2*n*G*c[8]
        D += B*(w[0]*(N-P-n)+w[1]*(P-M)+w[2]*M+2*z[0]*(r-k)+2*z[1]*(k-y))
        D += 2*(k-y)*(fee[0]*(N-P)+fee[1]*(P-M)+fee[2]*M)
        # The charge for the exchanges of SWAPS.md, with coefficients of 1, t and t^2+t.
        total += F(low(B))*N**2-D-sum(a*b for a, b in zip(swap, (1, t, t*t+t)))
        units += c[6] if j else 0
    moved = sum(w for _, w in share)
    V.require(0 <= moved <= units, "units")
    for cut, w in share:
        total -= n*w*(cut.h[0]+cut.h[1]*m+cut.h[2]*r+cut.h[3]*u)
    return total-n*(units-moved)*W


def main():
    random.seed(1)
    with gzip.open(sys.argv[2], "rt", encoding="utf-8") as stream:
        records, plan, *rest = json.load(stream)
    cuts = rest[0] if rest else []
    caps = {x[:2]: x[2:5] for x in V.window()}
    seen = Counter()
    joint = [i for i, record in enumerate(records) if record[0] in ("joint", "chain")]
    part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    joint = joint[part::parts]
    for i in joint:
        rows, share = rows_of(records[i], cuts)
        moved, width = sum(w for _, w in share), records[i][1]
        charge = [n*sum((w*c.h[j] for c, w in share), F(0)) for j in range(4)]
        made = V.Certificate(width, list(enumerate(rows)), moved, charge, min((c.width for c, _ in share), default=n))
        users = [(r, m) for r, m, used in plan if i in used]
        for r, m in random.sample(users, min(4, len(users))):
            grid = V.Grid(r, m, *caps[r, m])
            mask = made.excluded(grid)
            for h in random.sample(range(len(mask)), min(150, len(mask))):
                value = exact(rows, share, r, m, int(grid.t[h]), int(grid.v[h]), int(grid.u[h]), int(grid.W[h]), int(grid.g[h]))
                V.require(not mask[h] or value > 0, "false exclusion", i, r, m, h)
                seen["excluded" if mask[h] else "exact only" if value > 0 else "kept"] += 1
    same = tried = 0
    empty = [[0]*11, [0]*len(records[joint[0]][2][1]), [], []] if joint else None
    for record in [x for x in records if x[0] == "witness"][:3] if joint else []:
        kind, width, first, second, link, shares = record
        rows, share = rows_of(["joint", width, first, second, empty, empty, link, shares], cuts)
        charge = [n*sum((w*c.h[j] for c, w in share), F(0)) for j in range(4)]
        moved, common = sum(w for _, w in share), min(c.width for c, _ in share)
        two = V.Certificate(width, list(enumerate(rows))[:2], moved, charge, common)
        four = V.Certificate(width, list(enumerate(rows)), moved, charge, common)
        r, m = next((r, m) for r, m, used in plan if records.index(record) in used)
        a, b = (x.excluded(V.Grid(r, m, *caps[r, m])) for x in (two, four))
        # J_t may need more classes than J_u, so the joint form can only exclude fewer histories.
        V.require(not (b & ~a).any(), "joint form excludes more")
        same += int(np.array_equal(a, b))
        tried += 1
    chains = [prices_of("chain", record[-2]) for record in records if record[0] == "chain"][part::parts]
    if chains:
        high, low = nested(chains)
        V.require(high <= 0 and low < 0, "chain prices on nested graphs")
        print("chain certificates", len(chains), "nested graphs, sum of averages from", float(low), "to", float(high))
    print("joint certificates", len(joint), dict(seen), "two-stage certificates rewritten", tried, "identical", same)


if __name__ == "__main__":
    main()
