"""One degree-sum pivot shape of an order-19 no-double leave."""
from itertools import combinations
from pathlib import Path
from typing import NamedTuple
import argparse
import ctypes
import os

from pysat.card import CardEnc, EncType, ITotalizer
from pysat.formula import CNF, IDPool
from pysat.solvers import Glucose4


class Shape(NamedTuple):
    a: int
    b: int
    rest: tuple[tuple[int, int], ...]
    h: int


def encode(shape, cyclic_tightening=False):
    a, b, rest, size = shape
    q = a + b
    A, B, R = set(range(a)), set(range(a, q)), set(range(q, 19))
    n = 19
    pairs = list(combinations(range(n), 2))
    pool = IDPool()
    cnf = CNF()
    truth = pool.id()
    cnf.append([truth])

    def add(lits):
        lits = set(lits)
        if truth in lits or any(-x in lits for x in lits):
            return
        cnf.append(sorted(lits - {-truth}, key=abs))

    def count(lits, bound, exact=False):
        values = [x for x in lits if abs(x) != truth]
        bound -= sum(x == truth for x in lits)
        if (bound < 0 and exact) or bound > len(values):
            add([])
        elif exact:
            cnf.extend(CardEnc.equals(values, bound, vpool=pool, encoding=EncType.seqcounter).clauses)
        elif bound > 0:
            cnf.extend(CardEnc.atleast(values, bound, vpool=pool, encoding=EncType.seqcounter).clauses)

    H = {}
    for u, v in pairs:
        if u in A and v in B and (u == 0 or v == a):
            edge = truth
        elif u in A and v in B or v in R and u < q and u not in (0, a):
            edge = pool.id()
        elif u in R and (u - q, v - q) in rest:
            edge = truth
        else:
            edge = -truth
        H[u, v] = H[v, u] = edge

    count([H[u, v] for u, v in pairs], size, exact=True)
    if q == 14 and a == 5 and rest == ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4)):
        # A pentagon allows at most two contacts per nonpivot vertex of A.
        # The edge-degree sum bound makes every degree on B at most five.
        # Thus 58 edges saturate 8 contacts, 45 incidences, and 5 cycle edges.
        count([H[u, v] for u in A for v in R], 8, exact=True)
        for v in B:
            count([H[u, v] for u in range(n) if u != v], 5, exact=True)
    triple_list = list(combinations(range(n), 3))
    for u, v, w in triple_list:
        add([-H[u, v], -H[u, w], -H[v, w]])

    # Every present edge has degree sum at most q.
    degree = {}
    for v in range(n):
        incident = [H[v, w] for w in range(n) if w != v]
        fixed = incident.count(truth)
        live = [x for x in incident if abs(x) != truth]
        if len(live) > 1:
            total = ITotalizer(live, ubound=len(live), top_id=pool.top)
            cnf.extend(total.cnf.clauses)
            pool.occupy(pool.top + 1, total.top_id)
            pool.top = max(pool.top, total.top_id)
            rhs = list(total.rhs)
            total.delete()
        else:
            rhs = live
        degree[v] = [truth] * (fixed + 1) + rhs
    for u, v in pairs:
        if H[u, v] == -truth:
            continue
        for d, lit in enumerate(degree[u]):
            e = max(0, q + 1 - d)
            if e < len(degree[v]):
                add([-H[u, v], -lit, -degree[v][e]])

    # Sort contacts into the labelled remainder within each open pivot part.
    for side in (range(1, a), range(a + 1, q)):
        for u, v in zip(side, list(side)[1:]):
            prefix = truth
            for w in range(18, q - 1, -1):
                x, y = H[u, w], H[v, w]
                add([-prefix, -x, y])
                same = pool.id()
                add([-prefix, -x, -y, same])
                add([-prefix, x, y, same])
                prefix = same

    packing = {}
    uses = {e: [] for e in pairs}
    for tri in triple_list:
        edges = list(combinations(tri, 2))
        if any(H[e] == truth for e in edges):
            continue
        witnesses = {}
        for w in range(n):
            if w in tri:
                continue
            contacts = [(H[u, w], H[v, w]) for u, v in edges
                        if H[u, w] != -truth and H[v, w] != -truth]
            if contacts:
                witnesses[w] = contacts
        certain = [w for w, contacts in witnesses.items() if (truth, truth) in contacts]
        if len(certain) > 1:
            continue
        selected = pool.id()
        packing[tri] = selected
        for e in edges:
            uses[e].append(selected)
            add([-selected, -H[e]])
        if certain:
            for w, contacts in witnesses.items():
                if w != certain[0]:
                    for x, y in contacts:
                        add([-selected, -x, -y])
        else:
            alternatives = []
            for contacts in witnesses.values():
                marked = pool.id()
                alternatives.append(marked)
                for x, y in contacts:
                    add([-selected, -x, -y, marked])
            if len(alternatives) > 1:
                cnf.extend(CardEnc.atmost(alternatives, 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    count(list(packing.values()), 14, exact=True)
    for options in uses.values():
        if len(options) > 1:
            cnf.extend(CardEnc.atmost(options, 1, vpool=pool, encoding=EncType.seqcounter).clauses)

    for mask in range(1 << len(R)):
        side = A | {q + i for i in range(len(R)) if mask >> i & 1}
        for move in range(-1, q):
            side2 = side ^ {move} if move >= 0 else side
            count([H[u, v] for u, v in pairs if (u in side2) == (v in side2)], 8)
    if cyclic_tightening:
        assert q == 15 and rest == ((0, 1), (1, 2), (2, 3), (0, 3))
        sparse = {u: pool.id() for u in range(q) if u not in (0, a)}
        for u, marker in sparse.items():
            for v, w in combinations(sorted(R), 2):
                add([-marker, -H[u, v], -H[u, w]])
        count(sparse.values(), 4)
        for triangle, lit in packing.items():
            if 0 not in triangle and a not in triangle:
                add([-lit, *(sparse[u] for u in triangle if u in sparse)])

        nondegree = {}
        for v in range(n):
            missing = [-H[v, w] for w in range(n) if w != v]
            fixed = missing.count(truth)
            live = [x for x in missing if abs(x) != truth]
            if len(live) > 1:
                total = ITotalizer(live, ubound=len(live), top_id=pool.top)
                cnf.extend(total.cnf.clauses)
                pool.occupy(pool.top + 1, total.top_id)
                pool.top = max(pool.top, total.top_id)
                rhs = list(total.rhs)
                total.delete()
            else:
                rhs = live
            nondegree[v] = [truth] * (fixed + 1) + rhs
        for triangle, lit in packing.items():
            for u, v in combinations(triangle, 2):
                apex, = set(triangle) - {u, v}
                for w in range(n):
                    if w in triangle or H[u, w] == -truth or H[v, w] == -truth:
                        continue
                    for d in range(3, len(degree[w])):
                        # Both comparison literals are forced when the witness has
                        # degree at least d and the apex has degree at most d-3.
                        deficit = 21 - d
                        if deficit < len(nondegree[apex]):
                            add([-lit, -H[u, w], -H[v, w], -degree[w][d], -nondegree[apex][deficit]])
    return cnf, pool, H, packing


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("a", type=int, choices=(5, 6, 7))
    parser.add_argument("h", type=int, choices=(58, 59))
    parser.add_argument("--budget", type=int, default=200000)
    parser.add_argument("--remainder", choices=("cycle4", "cycle5", "bipartite23"), default="cycle4")
    parser.add_argument("--certificate", type=Path)
    parser.add_argument("--cnf-only", type=Path)
    parser.add_argument("--cyclic-tightening", action="store_true")
    options = parser.parse_args()
    if options.cyclic_tightening and options.remainder != "cycle4":
        parser.error("--cyclic-tightening requires a four-cycle remainder")
    if options.remainder == "cycle4":
        q, edges = 15, ((0, 1), (1, 2), (2, 3), (0, 3))
    elif options.remainder == "cycle5":
        q, edges = 14, ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4))
    else:
        q, edges = 14, tuple((i, j) for i in range(2) for j in range(2, 5))
    shape = Shape(options.a, q - options.a, edges, options.h)
    formula, pool, H, packing = encode(shape, options.cyclic_tightening)
    print(shape, pool.top, len(formula.clauses), len(packing), flush=True)
    if options.cnf_only:
        formula.to_file(str(options.cnf_only))
        return
    with Glucose4(bootstrap_with=formula.clauses, with_proof=bool(options.certificate)) as solver:
        if options.budget:
            solver.conf_budget(options.budget)
            result = solver.solve_limited()
        else:
            result = solver.solve()
        print(result, solver.accum_stats(), flush=True)
        if result:
            model = set(solver.get_model())
            print([e for e in combinations(range(19), 2) if H[e] in model])
        elif result is False and options.certificate:
            formula.to_file(str(options.certificate.with_suffix(".cnf")))
            runtime = ctypes.CDLL("ucrtbase.dll" if os.name == "nt" else None)
            assert runtime.fflush(None) == 0
            proof = solver.get_proof()
            assert proof and proof[-1].strip() == "0"
            print("Proof clauses:", len(proof), flush=True)
            options.certificate.with_suffix(".drat").write_text(
                "\n".join(proof) + "\n", encoding="ascii", newline="\n"
            )


if __name__ == "__main__":
    main()
