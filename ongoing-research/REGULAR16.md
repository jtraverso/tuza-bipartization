# Order 16 through eleven triangles and a degree test at twelve

Assume $2(e-r)>120$. The [capacity-ten argument](TEN16.md) leaves just the case $r=11$, $e=72$ with all degrees nine. Here $r$ counts a maximum family of edge-disjoint triangles.

## Reserving one triangle

Fix a vertex $x$. Each of its nine neighbors sees at least two others in $N(x)$, since only seven vertices lie outside this neighborhood. Choose an edge $ab$ there and put $H=J-x-ab$. This has 62 edges. Its two endpoints $a,b$ have degree seven, seven vertices have degree eight and six have degree nine. Every packing in $H$ extends by $xab$, hence $\nu_3(H)\le10$.

**Computational lemma.** Every graph on 15 vertices with this degree sequence and packing number at most ten has a cut of cost at most 17.

Apply the lemma, restore $ab$, and put $x$ on the cheaper side. The cost is at most $17+1+4=22$. This proves the implication at order 16 for $r\le11$.

## Coverage of the computation

We use [McKay's catalog](https://users.cecs.anu.edu.au/~bdm/data/graphs.html) as an external input, with [digest and counts](catalogue.json). The [driver](regular.py) and [checker](regular.c) follow the [capacity-ten search](TEN16.md), including its minimum-degree tie rule, forecasts, packing extensions, and cut test. The following changes specialize that proof.

* The final graph has exactly 62 edges. At order $i$ every current degree $d$ must satisfy $d\le9$ and $d+15-i\ge7$. At order 15 there must be exactly two vertices of minimum degree seven. The sum of degrees then forces all the other multiplicities.
* In reverse deletion order the last vertex has degree seven and every earlier insertion has degree at most nine. At $i<15$ discard a graph with $E+7+9(14-i)<62$.
* For each possible continuation to 62 edges, the cut budget is now 17. A packing of eleven still suffices. The intermediate bounded search discards a branch only on finding a witness, and the last search has no time or node budget.

The [run record](regular-record.txt) gives the cumulative batch counts and the final totals. All 432 batches passed, covering 12,005,168 catalog records and 1,696,331,693 extensions after tie checks. The search visited 151,278 nodes at order 14 and resolved all branches before reaching order 15. To reproduce it, fetch the catalog with `python small_orders.py --fetch --hashes`, compile with `gcc -O3 -march=native -shared -fPIC regular.c -o regular.so` (use `regular.dll` on Windows), then run `python -B -u regular.py 10 15 7`. Timing and intermediate totals depend on batch completion order.

## A degree test without a graph search

For $r=12$ the earlier filters allow $73\le e\le85$. Suppose $e\ge75$ and $b>24$. Call a vertex heavy if its neighborhood has two disjoint edges. The [extension principle](TEN16.md) with $s=10$, $L=63$, $B=16$ forces the following bounds.

| Available reservation $j$ | Extra triangles removed | Degrees that already give $b\le24$ |
|---:|---:|---|
| 0 | 2 | $d\le5$ |
| 1 | 1 | $d\le8$ |
| 2 | 0 | $d\le\min(13,e-65)$ |

Thus the minimum degree is at least six. Every vertex on a triangle has degree at least nine, and every heavy vertex has degree at least $D=\min(14,e-64)\ge11$.

Let $t$ count heavy vertices. A nonheavy vertex occurs at most once in a packing, and a heavy vertex at most seven times, so $36\le16+6t$ and $t\ge4$. Any neighbor $y$ of a heavy vertex $x$ shares at least $6+11-16=1$ common neighbor with it. Hence $y$ lies on a triangle, has degree at least nine, and in fact shares at least four common neighbors with $x$. If $y$ saw two heavy vertices, one could choose two disjoint edges in $N(y)$, one at each of them. Indeed choose the first other endpoint avoiding the second heavy vertex, then choose the second other endpoint avoiding both ends of the first edge. Consequently every nonheavy vertex sees at most one heavy vertex.

Counting edges between the two sets gives $t(D+1-t)\le16-t$. For $4\le t\le D$ this is impossible since the concave quadratic $t(D+2-t)$ exceeds 16 at both ends. Thus $t\ge D+1$. But then
$$
 2e\ge D(D+1)+6(15-D).
$$
At $e=75,76,77$ the right side is respectively 156, 174, 194. From 78 onward it is 216, greater than $2\cdot85$. This settles the range from 75 through 85.

## The boundary at 74 edges

Suppose $e=74$, $r=12$ and $b>24$. The three reservation tests now exclude degrees through 5, 7, and 9, respectively. Keep the definition of heavy. Call vertices of degree six or seven low. Their neighborhoods are independent. It suffices to exhibit a cut with at least 50 crossing edges.

First, a nonheavy vertex $y$ of degree at least eight sees at most one heavy vertex. Otherwise two neighbors have at least $8+10-16=2$ contacts each in $N(y)$. A graph of matching number at most one with two vertices of degree at least two consists of a triangle and isolated vertices. Indeed, two incident edges force any edge missing their common endpoint to join their other ends. Once that triangle exists, every other edge misses one of its edges. Thus at least $8-3=5$ neighbors of $y$ have no contact in $N(y)$. The cut at $N(y)$ crosses at least $6d(y)-6$ edges. More precisely, the two heavy vertices alone improve this lower bound by at least eight, giving $6\cdot8-6+8=50$.

Some low vertex must see two heavy vertices. Otherwise $t(11-t)\le16-t$ as before, so $t\ge11$. A low vertex could then have at most four other nonheavy neighbors and one heavy neighbor, impossible. With no low vertices the sum of degrees is at least $10t+8(16-t)\ge150$, again impossible.

Choose such a low vertex $x$. Its independent neighborhood $A$ has size six, since a heavy neighbor has degree at least ten and can only see $B=V\setminus A$. Every heavy vertex in $A$ therefore sees all ten vertices of $B$. Write $a$ for their number. Every vertex of $B$ sees at least two heavy vertices, so is low or heavy. Each low vertex in $B$ has neighborhood exactly $A$, since it sees a heavy vertex of $A$ and its neighborhood is independent. Write $l$ for the number of low vertices in $B$. There are at least $74-60=14$ edges inside $B$, all among its heavy vertices, so $l\le4$.

A nonheavy vertex in $A$ must be low, since degree at least eight would give at least $8-l\ge4$ heavy neighbors. If $a=6$ the cut already crosses 60 edges. Otherwise choose a low vertex $y$ of $A$. It sees the $l$ low vertices of $B$ and at least one heavy vertex, hence has degree six. Put $P=N(y)$ and $C=B\setminus P$. All $6-l$ heavy vertices of $P$ see every vertex outside the independent set $P$. Thus every vertex of $A$ sees all of $P$, and every low vertex of $A$ has exactly this neighborhood since it sees a heavy vertex.

The cut at $A$ now crosses $36+4a$ edges, enough for $a\ge4$. If $a\le3$, counting also the edges of $B$ gives
$$
 74=36+4a+4(6-l)+e(C)\le66+4a-4l.
$$
Hence $l\le1$, and the cut at $P$ crosses $36+4(6-l)\ge56$ edges. This settles 74 and leaves **only 73 edges** at twelve.

The [arithmetic check](degrees16.py) counts the remaining profiles. The proof uses neither the historical H15 input nor a formalization in Lean.
