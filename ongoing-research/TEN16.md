# A capacity-ten cut bound and three extensions at order 16

**Computational lemma.** A simple graph on 15 vertices with at least 63 edges and at most ten edge-disjoint triangles in a maximum packing has a cut with at most 16 internal edges. The bound applies even if the packing number is strictly smaller. The computation uses the order-ten catalog directly and is independent of H15.

## Extension principle

Suppose every graph on $n-1$ vertices with at least $L$ edges and packing number at most $s$ has a cut of cost at most $B$. Delete a vertex of degree $d$ and a matching of $j$ edges in its neighborhood. The packing number drops by at least $j$, since the reserved triangles extend any packing of the child. If necessary delete up to $k=\max(0,r-j-s)$ entire triangles of a maximum child packing. This lowers the packing number by one per triangle. Thus
$$
e-d-j-3k\ge L\quad\Longrightarrow\quad
b\le B+j+3k+\lfloor d/2\rfloor.
$$
Restore the deleted edges first, then place the vertex on its cheaper side.

At order 16 with $r=10$ the [previous argument](OCHO16.md) left precisely the following cases. Choose a minimum-degree vertex and use $j=k=0$.

| Edges | Maximum possible minimum degree | Remaining edges, at least | Internal cost, at most |
|---:|---:|---:|---:|
| 71 | 8 | 63 | 20 |
| 72 | 9 | 63 | 20 |
| 73 | 9 | 64 | 20 |

Thus all three satisfy $b\le2r$. Combining [the initial filter](VENTANA20.md), [four](CUATRO.md), [five through seven](CINCO16.md), and [eight and nine](OCHO16.md) covers every $r\le10$.

## A consequence at eleven

For $r=11$ we can take $72\le e\le85$ by the dense-leave lemma. A vertex in a triangle of degree $d\le\min(11,e-64)$ permits $j=1,k=0$ and gives cost at most 22. A vertex of degree at most six permits $j=0,k=1$. Otherwise choose a vertex of minimum degree $\delta\ge7$. Since $\delta\le\lfloor e/8\rfloor$, it satisfies the first degree limit except at $e=72,\delta=9$, which forces regularity.

Outside that exception its neighborhood $A$ must be independent if neither test applies. For $\delta\ge8$ at least 64 edges cross at $A$. At $\delta=7$, if all neighbors have degree at least nine then 63 cross, still enough. A neighbor of degree at most eight must also have independent neighborhood. The two disjoint neighborhoods cover at least fourteen vertices and the other two cost at most fourteen in total. Thus only **9-regular graphs with 72 edges** remain for $r=11$. This is a necessary condition, not an existence assertion.

## Verification of the lemma

Use [McKay's order-ten catalog](https://users.cecs.anu.edu.au/~bdm/data/graphs.html), whose completeness up to isomorphism is an external input. [The driver](diez.py) checks the [digest](catalogue.json), record lengths, and batch totals. [The checker](diez.c) reverses minimum-degree deletion, breaking ties first by the fewest minimum-degree neighbors and then by the fewest incident triangles. As in [the order-15 proof](EXTREMO15.md), with $i$ existing vertices and $E$ edges, enumerate every inserted degree $d\le\min(\delta+1,\lfloor2E/(i-1)\rfloor)$ and all neighborhoods containing every old vertex of degree below $d$. The old ties are exactly these mandatory vertices and the unchosen vertices of degree $d$. Checking tie scores on the enlarged graph preserves at least one history per graph.

For each possible future degree sequence ending with at least 63 edges, let $p$ be the [guaranteed additional packing](BLOQUES.md) on runs of successive increases by one and let $L'$ sum the insertion costs $\lfloor d/2\rfloor$. The forecast takes the maximum of $0,11-p$ and separately the largest $L'$ over continuations. A current packing reaching the first threshold, or a cut costing at most $16-\max L'$, suffices for all of them. Greedy and bounded searches at intermediate stages supply witnesses only. Matching unused neighborhood edges extends an existing witness without reusing an edge. At the last stage test a cut of cost at most 16 or a packing of eleven without a search budget.

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC diez.c -o diez.so
python -B -u diez.py 10 15 7
python -B profiles16.py
~~~

On Windows use `diez.dll`. The [record](diez-record.txt) covers 432 batches and 1,414,022,290 extensions after tie checks. Node counts at levels 10 through 15 were 12,005,168, 13,622,294, 27,762,172, 51,509,560, 5,365,107, and 0. The zero means all branches were resolved earlier. These counts include repeated isomorphism types.

[The arithmetic check](profiles16.py) leaves 140 parameter pairs, or 139 with [H15](SEIS16.md). It does not replace the exhaustive computation. Neither calculation is a Lean proof.
