"""Alternate arithmetic for simultaneous_reserve.py. Same initial bounds and recurrence."""
from functools import cache
from math import comb
import simultaneous_reserve as sr
from audit_degree_barriers import groups, required, survives


@cache
def alternative(n, e, B, d, h, losses, minimum, edges):
    for k in range(h // 2):
        for t, sizes in groups(h, k):
            if any(v - 1 + t < minimum for v in sizes):
                continue
            # Minimize the internal edges of a selected subset by its occupancies.
            costs = [0]
            for v in sizes:
                costs = [min(costs[z-i] + comb(i, 2)
                             for i in range(max(0, z-len(costs)+1), min(v, z)+1))
                         for z in range(len(costs) + v)]
            if costs[-1] + comb(h, 2) - comb(h-t, 2) < edges:
                continue
            if all(x + losses*(z//2) >= required(n, e, B, d, z)
                   for z, x in enumerate(costs) if z):
                return k
    return h // 2


if __name__ == "__main__":
    sr.forced = alternative
    sr.possible = survives
    sr.floor_edges = required
    sr.main()
