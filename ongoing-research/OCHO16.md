# Reserving triangles before deletion

The [capacity-eight check](cap8.c) proves that a graph on 15 vertices with at least 61 edges and packing number at most eight has a cut of cost at most twelve. At order 16 delete a vertex of degree $d$ and a matching of $j$ edges in its neighborhood. Any child packing extends by the $j$ reserved triangles. If its capacity exceeds eight, remove enough triangles of a maximum packing to leave eight. For $0\le j\le r-8$ it suffices that
$$
 e-d-j-3(r-8-j)\ge61,\qquad
 12+j+3(r-8-j)+\lfloor d/2\rfloor\le2r .
$$
Restoring all removed edges and placing the vertex more cheaply proves the bound.

For $r=8$ use $69\le e\le76$, a minimum-degree vertex and $j=0$. For $r=9$ use $70\le e\le79$. If a vertex of degree at most $\min(9,e-62)$ lies in a triangle, take $j=1$. If the minimum degree is at most six, use $j=0$. Otherwise a minimum-degree vertex has independent neighborhood $A$. At degree at least eight the cut at $A$ crosses at least 64 edges. At seven, either all its neighbors have degree at least nine, giving 63 crossing edges, or one of them also has independent neighborhood. The two neighborhoods are disjoint, cover at least 14 vertices and leave at most two insertions costing at most seven each.

For $r=10$ and $74\le e\le82$ take $j=0$ at degree at most five. At minimum degree at least ten, its neighborhood has minimum degree at least four and contains two disjoint edges, so use $j=2$. A vertex of degree at most nine in a triangle permits $j=1$. Otherwise low-degree vertices have independent neighborhoods. Adjacent such vertices with degree sum at least 13 give two disjoint independent sets leaving $s\le3$ vertices. Randomly placing those costs at most $(s(14-s)+\binom s2)/2\le18$ since they miss both centers.

The remaining minimum degree is six. Its neighbors have degrees six or ten. If all have degree ten, a complete $K_{6,10}$ suffices through 80 edges. Above 80, partition the pairs of the ten vertices into nine perfect matchings by the cyclic construction with one fixed point. The six best contain at least 14 present edges. One distinct anchor per matching contradicts $r=10$.

Otherwise adjacent degree-six vertices give disjoint independent neighborhoods $A,B$ of size six. Some vertex there has degree ten, since otherwise all triangles are on the remaining four vertices. Say it lies in $A$. Every degree-six vertex of $B$ sees it, hence its independent neighborhood must be $A$. The other vertices of $B$ see all of $A$ too. Thus 36 edges cross. Random placement of the remaining vertices suffices through 77 edges by integrality. Above 77 at least nine of the twelve vertices have degree ten since $e\le36+4h+6$ for $h$ such vertices. Each side has at least four. Four disjoint perfect matchings between these groups, with the remaining four vertices as anchors, give sixteen triangles.

## Verification

Use the [same generation rule](EXTREMO15.md). Forecast the maximum edge count and bound each future insertion cost by half the degree rounded down. Exclude a branch only by an edge bound, a packing witness, or a sufficient cut. At the last level the packing search is complete. [The recorded run](cap8-record.txt) used 12,005,168 roots and tested 509,931,565 extensions. The next [capacity-ten test](TEN16.md) covers the three remaining edge counts.

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC cap8.c -o cap8.so
python -B -u cap8.py 10 15 9
~~~

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/OCHO16.md)
