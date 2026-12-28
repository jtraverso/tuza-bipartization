# Restoring several vertices with a parity saving

Let $e,r,b$ denote size, maximum edge-disjoint triangle packing size and minimum internal cut cost of a simple graph $J$. Write $m=e-r$ and $T=\lfloor n(n-1)/4\rfloor$. As in the [one-vertex proof](COMMON-VERTEX.md), open any subset of a maximum packing by withholding one base per opened triangle and releasing the other two edges into the unused graph, so that the resulting graph $F$ is triangle-free.

## Joint deletion

Let $W$ be a set of $a$ vertices, $N=n-a\ge15$. Count the following quantities.

* $k$ is the number of edges of $J$ touching $W$, counting each edge only once.
* $L$ counts withheld bases touching $W$ plus unopened triangles having **at least two** vertices in $W$.
* $u$ counts unopened triangles wholly outside $W$.

Set $K=k-L$. In any chosen order for restoring $W$, let $o$ count the vertices with an odd number of neighbors already present when restored. Define $Q_i=\lfloor(N-i)^2/4\rfloor$ and use $C$ from the [pentagon estimate](COMMON-VERTEX.md#the-boundary-of-the-pentagon-estimate) on $N$ vertices.

**Lemma.** If $f=m-K-2u\ge Q_2+4$, then
$$
 b(J)\le r+\frac{K-L-o}{2}+2u+C(f). \tag{1}
$$

**Proof.** Outside $W$ the edges missing from $F$ but present in $J$ consist of one edge per opened triangle whose base avoids $W$, one per unopened triangle meeting $W$ just once and three per unopened triangle missing $W$. No edge survives from a triangle with two or three points in $W$. This gives $r-L+2u$ edges in total. Consequently $F-W$ has $e-k-(r-L+2u)=f$ edges. Take its cut of cost at most $C(f)$ and pay for all $r-L+2u$ missing edges.

Put each returning vertex on its cheaper side. Its contribution is at most half the number of its neighbors already present, rounded down. The sum of those neighbor counts is exactly $k$. The cost is at most $(k-o)/2$, proving (1). The pentagon estimate used here holds down to $N=15$. The same proof works since $2N-7+Q_7<Q_2+4$, the two-cycle remainder has at least five points, and the one-cycle deficit is less than $\lfloor(N-5)/2\rfloor$. $\square$

For two adjacent vertices and even $k$, both restoration counts can be made odd. Their full degrees have opposite parity since the degree sum is $k+1$. Restore the vertex of even degree first, while its neighbor is absent. For any $W$, ignoring this improvement still gives $(K-L-o)/2\le\lfloor K/2\rfloor$.

## Application to low degrees

Let $d_i$ be the increasing degrees of the unused graph of a square-sum maximizing packing. Assume $n\ge19$ and $e-3r>2n-7$. Use the [openings giving degree sum at most $n-3$](SINGLE-RESERVES.md#3-how-many-can-remain-unopened). Choose the first $a$ points for $W$. Then for $a+j+2\le n$,
$$
 d_{a+1}+d_{a+j+1}+d_{a+j+2}\ge n-2
 \quad\Longrightarrow\quad u\le\binom j2.
$$
Indeed each triangle counted by $u$ consumes a distinct pair from the next $j$ points. For $j=1$ this says all unopened triangles touch $W$. The test works for arbitrary $W$ by sorting the remaining degrees separately, always using the original unused graph.

At order 19 with $r=14$ and $m\ge86$, the following lines each suffice. The last column bounds the excess over $r$ in (1).

| $a$ | $j$ | $u$ at most | $K$ at most | Extra requirement | $f$ at least | $C(f)$ at most | Excess at most |
|---:|---:|---:|---:|:---|---:|---:|---:|
| 2 | 1 | 0 | 24 | none | 62 | 2 | 14 |
| 2 | 1 | 0 | 25 | $L+o\ge3$ | 61 | 3 | 14 |
| 2 | 2 | 1 | 21 | none | 63 | 2 | 14 |
| 2 | 2 | 1 | 22 | $L\ge1$ | 62 | 2 | 14 |
| 2 | 3 | 3 | 15 | none | 65 | 1 | 14 |
| 3 | 1 | 0 | 28 | none | 58 | 0 | 14 |
| 4 | 1 | 0 | 29 | none | 57 | 0 | 14 |

For instance, if $d_3+d_4+d_5\ge17$, the two lowest points must have **at least 25** edges of $J$ touching them after subtracting $L$ in any counterexample. With exactly 25, a packed triangle containing both points is impossible. Such a triangle gives $L\ge1$ whether opened or not. If $L=1$, $k=26$ is even, so adjacency gives $o=2$. If $L=2$ then $k$ is odd and $o\ge1$. In every case the second line applies. More generally $K=25$ requires $L+o<3$ for every restoration order.

There is also a uniform criterion for $19\le n\le49$. Whenever $u=0$, it suffices to have
$$
 K\le\min\{2r+1,\ T-\lfloor(n-a-1)^2/4\rfloor-1\},\qquad n-a\ge15.
$$
Then $f\ge Q_1+2$, so the exterior is bipartite, and $\lfloor K/2\rfloor\le r$. In particular one may take $a=3$ and $d_4+d_5+d_6\ge n-2$ throughout this range. The bound on $K$ remains a hypothesis. These statements do not require an enumeration of graphs or a search over possible leaves.
