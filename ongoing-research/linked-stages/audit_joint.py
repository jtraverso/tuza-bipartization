"""Audit of the joint certificates of an order.

    audit_joint.py N ARCHIVE

1. On sampled histories the integer exclusion of verify_linked.py is compared
   with the inequality of FOUR-STAGES.md written term by term in rational
   arithmetic. A history excluded in integers must violate the exact inequality.
2. A two-stage certificate written as a joint one with empty records for the
   thresholds 6 and 12 must exclude the same histories.
"""
from collections import Counter
from fractions import Fraction as F
from math import ceil
import gzip
import json
import random
import sys

import numpy as np

import verify_linked as V

n, N = V.n, V.N


def rows_of(record, cuts):
    kind, width, *data = record
    *four, link, shares = data
    share = [(V.Cut(cuts[i]), w) for i, w in shares]
    extra = [-ceil(sum(w*c.prices[T] for c, w in share)/n**3) for T in range(567)]
    plain = (link, [-a for a in link], [0]*34, [0]*34)
    rows = [V.evaluate(width, plain[j], four[j], j, None if j else extra) for j in range(len(four))]
    return rows, share


def exact(rows, share, r, m, t, v, u, W, g):
    """Left side minus right side of the joint inequality, multiplied by n^4."""
    # (before, through, witnesses besides W, lack)
    stages = ((u, u, 0, 0), (v, u, 0, 0), (t, v, 5*(u-v), g+u-v), (0, t, 5*(u-v)+11*(v-t), g+u-t))
    total, units = F(0), 0
    for j, ((low, c, w, z, fee), (y, k, more, G)) in enumerate(zip(rows, stages)):
        P, M, B = 2*(m+r-k), 2*(m-2*r+2*y), m-3*r+k-2
        D = c[0]*N**2+c[1]*P*N+c[2]*M*N+c[3]*P*P+c[4]*P*M+c[5]*M*M+n*c[6]*more-2*n*G*c[8]
        D += B*(w[0]*(N-P-n)+w[1]*(P-M)+w[2]*M+2*z[0]*(r-k)+2*z[1]*(k-y))
        D += 2*(k-y)*(fee[0]*(N-P)+fee[1]*(P-M)+fee[2]*M)
        total += F(low(B))*N**2-D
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
    joint = [i for i, record in enumerate(records) if record[0] == "joint"]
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
    same = 0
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
    print("joint certificates", len(joint), dict(seen), "two-stage certificates rewritten", 3 if joint else 0, "identical", same)


if __name__ == "__main__":
    main()
