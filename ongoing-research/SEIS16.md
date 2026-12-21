# A historical capacity-six catalog

The optional hypothesis H15 asserts that every 15-vertex graph of packing number at most six has at most 62 edges and, if it has at least 59, occurs up to isomorphism in [the supplied catalog](CORES.g6). Inclusion suffices. The ordinary bipartization result through 15 does not establish H15.

[The cut computation](ocho15.cpp) gives cost at most eight on all 85,577 entries. At order 16 with at least 67 edges and capacity six, deleting a minimum-degree vertex leaves at least 59 edges. Under H15 the original has at most 70. [Generate](extend.c) every inverse neighborhood for which the inserted vertex has minimum degree. [A separate check](verify_domain.c) reconstructs the domain and tests each seven-triangle packing or cut. The retained extensions have cuts of cost at most six. This is a statement conditional on H15.

For capacity $r\ge6$ one may delete $r-6$ triangles of a maximum packing, losing three edges per triangle and reducing the optimum by exactly one each time. Restoring the triangles costs at most three each. Thus $e\ge67+3(r-6)$ suffices for $6\le r\le12$, since $6+3(r-6)\le2r$. For the other early cases see [the unconditional joint check](CINCO16.md).

Run `python -B replay16.py` with GCC, G++, and about 2 GB of temporary space. [The original count](perfiles16.py) predates the later unconditional improvements. The historical capacity-six windows at orders 17–20 are 75–78, 83–87, 92–96, and 102–106 edges. Those catalogs are not assumed in the current unconditional count.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/SEIS16.md)
