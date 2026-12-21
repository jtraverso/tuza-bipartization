# Order 16 with twelve edge-disjoint triangles and 73 edges

**Result.** If a simple graph on 16 vertices has 73 edges and triangle packing number 12, then some cut crosses at least 49 edges. Together with [the earlier degree argument](REGULAR16.md), this settles every case at twelve under the density hypothesis. We do not assume a split partition.

## A reusable extension of the capacity-ten lemma

Every simple graph on 15 vertices with at least **62** edges and triangle packing number at most ten has a cut of cost at most 16. The [earlier computation](TEN16.md) covers at least 63 edges. The new computation checks just the layer with exactly 62 edges, without any degree restrictions.

The [search](extend62.c) uses the same minimum-degree deletion order, tie rules, and [bounds for successive insertions](BLOQUES.md) as the earlier proof. Its two changes relative to the 63-edge search are the equality test at the end of the forecast and the initialization of the last level at 62 alone. Every completion with 62 edges still has a corresponding degree sequence. A packing witness at an earlier level is extended only with edges that are available. A failed bounded search never rules out a graph. At the last level the alternatives are a cut of cost at most 16 or an eleven-triangle packing. The [driver](extend62.py) checks the hash, width, and count of McKay's order-ten catalog, distributes the records by index modulo 432, and requires every batch to pass.

The [run record](extend62-record.txt) covers 432 batches and all 12,005,168 catalog entries. The search considered 2,127,153,487 extensions after the tie tests. The numbers of visited nodes at orders 10 through 15 were 12,005,168, 21,099,935, 89,191,246, 221,549,227, 2,943,850, and 16. Different histories can lead to isomorphic graphs.

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC extend62.c -o extend62.so
python -B -u extend62.py 10 15 9
python -B degrees62.py
certo verify certo62.cert.json --spec certo62.py --expect sign --complete
~~~

Use the filename `extend62.dll` on Windows. The final argument is the worker count. Batch completion order affects the intermediate totals. The [Certo check](certo62.cert.json) concerns the polynomial formed from the integer reserves in [the arithmetic check](degrees62.py). The latter checks each reserve individually. The graph search is a separate computational proof with the catalog as an external input.

## Why one edge matters

Suppose every cut crosses at most 48 edges. At a vertex of degree $d$ reserve $j$ disjoint edges of its neighborhood, with $j=0,1,2$. Delete the vertex and those edges. A packing of the remaining graph extends by $j$ triangles. If necessary, remove at most $2-j$ triangles of a maximum packing to reduce its size to ten. Each removal lowers the packing number by one, since one can put the triangle back into any packing of what remains.

The number of surviving edges is at least $73-d-j-3(2-j)$. If it is at least 62, the lemma gives a cut. Restoring the removed edges and placing the vertex on its cheaper side costs at most
$$
16+j+3(2-j)+\lfloor d/2\rfloor.
$$
For $j=0,1,2$ this is at most 24 throughout $d\le5,7,9$, respectively. Thus the minimum degree is six or more. A **low** vertex, of degree six or seven, has independent neighborhood. A **heavy** vertex, whose neighborhood contains two disjoint edges, has degree at least ten.

## Forcing a large cut

At least four vertices are heavy. Indeed, if there are $t$ of them, counting the 36 incidences of the packing gives $36\le 7t+(16-t)$. A nonheavy vertex of degree at least eight sees at most one heavy vertex. Otherwise two neighbors each have at least $8+10-16=2$ neighbors in that neighborhood. A graph with matching number at most one and two vertices of degree at least two is a triangle and isolated vertices. To see this, take two edges with a common endpoint. Any edge missing that endpoint must join the other two ends, and every further edge would miss a triangle edge. The cut at the neighborhood therefore crosses at least $6\cdot8+2(10-6)-6=50$ edges.

Some low vertex sees two heavy vertices. Otherwise counting the edges from heavy to nonheavy vertices gives $t(11-t)\le16-t$, impossible for $4\le t\le10$. For $t\ge11$ a low vertex could have at most four other nonheavy neighbors and one heavy neighbor, also impossible. With no low vertex the sum of degrees is at least $110+40>146$.

Take the independent neighborhood $A$ of such a low vertex. It has size six because a heavy vertex in it needs ten neighbors outside. All $a\ge2$ heavy vertices in $A$ see the whole complement $B$. Thus every vertex of $B$ is heavy or low. Each low vertex there has neighborhood $A$, since its independent neighborhood contains a heavy vertex of $A$. If their number is $l$, then $l\le4$ because at least $73-60=13$ edges of $B$ must lie among its heavy vertices.

Every nonheavy vertex of $A$ is low, since otherwise it would see at least $8-l\ge4$ heavy neighbors. If all are heavy the cut crosses 60 edges. Otherwise let $P$ be the neighborhood of a low vertex of $A$. It contains the $l$ low vertices of $B$ and a heavy vertex, so $|P|=6$. Its $6-l$ heavy vertices see the entire complement of $P$. Hence every vertex of $A$ sees all of $P$, and each low vertex of $A$ has precisely this neighborhood. With $C=B\setminus P$ we obtain
$$
73=36+4a+4(6-l)+e(C)\le66+4a-4l.
$$
The cut at $A$ crosses $36+4a$ edges. If $a\le3$, the inequality forces $l\le1$, so the cut at $P$ crosses at least $36+4(6-l)\ge56$ edges. In all cases we have a contradiction.

The [profile count](degrees62.py) now leaves 126 pairs at order 16, starting with $(r,e)=(13,74)$. The remaining pairs satisfy necessary conditions only.
