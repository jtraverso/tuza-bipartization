# A degree-two replacement and the 113-edge case at packing number 19

Write $b(G)$ for the minimum number of internal edges of a cut and
$\nu(G)$ for the maximum number of edge-disjoint triangles.

**Proposition.** If $J$ has 19 vertices, 113 edges, minimum degree ten
and $\nu(J)=19$, then $b(J)\le38$.

The [preceding list](order19-24-closed.txt) leaves only minimum degree
ten at this pair. We use the [order-18 theorem](ORDER18.md) and the
earlier exclusion of
[$(r,e,\delta)=(15,101,2)$](ORDER19-CLOSURE.md#four-more-exclusions-at-packing-numbers-15-and-16).
Those inputs belong to the existing chain of results. The reduction below
requires no new graph enumeration.

## Replacing a pivot by two spokes

Let a vertex $v$ have degree $2m+2$ with $m$ even. Suppose a maximum
matching $M$ in the graph on $X=N(v)$ has size $m$. Write $a,b$ for
its two exposed vertices. They are nonadjacent. Set $H=J-v-M$.
If $r=\nu(J)$, then $\nu(H)\le r-m$, since the $m$ triangles through
$v$ on the bases of $M$ extend every packing of $H$.

Suppose $b(J)\ge2r+1$ and $b(H)\le2\nu(H)$. Restoring the bases costs
at most $m$ internal edges. Placing $v$ on the cheaper side costs at
most $m+1$. Therefore
$$
2r+1\le b(J)\le b(H)+2m+1\le2\nu(H)+2m+1\le2r+1.
$$
All inequalities are equalities. **Every** minimum-cost cut of $H$
leaves every matched pair together and splits $X$ into equal halves.
Each half has odd size $m+1$, so $a,b$ must lie on opposite sides.

Restore $v$ with just the two edges $va,vb$, leaving the bases deleted.
The resulting $J'$ has
$$
\nu(J')=r-m,\qquad e(J')=e(J)-3m,\qquad b(J')=2(r-m)+1.
$$
Indeed the two spokes create no triangle. Every optimal cut of $H$
pays one additional edge, while every other cut already costs at least
$b(H)+1$. Thus the replacement preserves a strict violation whenever
the new graph is still in the required density range. The loss in
$e-\nu$ is exactly $2m$.

For the proposition assume $b(J)\ge39$. At **any** degree-ten pivot,
a five-edge matching would leave an 18-vertex graph with 98 edges and
packing number at most 14. The order-18 theorem applies since
$98-14\ge77$. Restoring the bases and vertex gives $b(J)\le28+10$.
With matching number four, the child has 99 edges and packing number
at most 15, so the same theorem applies. The replacement gives precisely
the excluded profile $(15,101,2)$. The old vertices retain degree at
least eight. Consequently every degree-ten vertex has neighborhood
matching number at most three.

## How a small matching forces seven independent neighbors

We prove a more general assertion. Suppose a graph on 19 vertices has
minimum degree ten, at most 113 edges, $b(J)\ge39$, and neighborhood
matching number at most three at every degree-ten vertex. Then every
degree-ten vertex has seven independent neighbors.

Fix such a vertex $v$ and let $Y$ be the eight vertices outside its
closed neighborhood. The cut at $X=N(v)$ gives
$$
e(J[X])+e(J[Y])\ge39.
$$
Each vertex of $X$ sees at least one other vertex in $X$. By the
Tutte–Berge formula, deleting a set $S$ of size $s$ from $J[X]$ leaves
at least $s+4$ odd components. Thus $s\le3$. Absorb any even components
into an odd group and merge triples of odd groups to leave exactly
$s+4$ odd groups with no edges between groups. At $s=0$ the original
odd components would each have at least three vertices, impossible.

* If $s=1$, the nine vertices in five groups include a singleton $u$.
  There are at most $9+\binom52=19$ edges in $X$, since the four
  vertices beyond the first in each group maximize the count when
  concentrated in one group. Thus $e(J[Y])\ge20$. The vertex $u$ has
  degree ten and sees $v$, the separator vertex, and all of $Y$.
  Three disjoint edges in $Y$ together with the edge from $v$ to the
  separator contradict the matching bound at $u$.
* If $s=2$, the eight vertices in six groups span at most three edges.
  Their cut therefore crosses at least $80-6=74$ edges. No cut crosses
  more than $113-39=74$. Equality forces all eight degrees to be ten.
  Now $e(J[X])\le1+16+3=20$, so $e(J[Y])\ge19$. A singleton $u$
  sees at least one separator vertex and at least seven vertices of
  $Y$. The latter neighbors span at least $19-7=12$ edges. Three
  disjoint edges there again extend by an edge from $v$ to the separator.
* If $s=3$, the seven groups are singletons, as required.

For the matching counts above, on eight vertices with 20 edges one can
restrict to seven vertices and retain at least 13 edges. On seven vertices
with at least 12 edges, a matching of size three follows directly.
Otherwise a maximum matching has size at most two, its uncovered vertices
are independent, and each matched pair sends at most three edges to the
three uncovered vertices when there are two pairs. Indeed if both ends
have neighbors there, they can only have the same single neighbor.
At 12 edges equality requires the four matched vertices to span a clique
and each pair to have one endpoint seeing all three uncovered vertices.
Match those endpoints to different uncovered vertices and the other
endpoints to each other. With at most one matched pair there are at most
six edges.

## Two independent sets cannot coexist

Let $I$ be an independent seven-set obtained above. Write $e=e(J)$
and $K=e-39\le74$. The sum of degrees in $I$ is at most $K$, so at
least three vertices in $I$ have degree ten. Taking seven independent
neighbors of one of them gives another independent seven-set $I'$,
disjoint from $I$. Let $R$ be the other five vertices and put
$$
D_I=70+i,\quad D_{I'}=70+j,\quad w=e_J(I,I'),\quad f=e(J[R]),
$$
where $D$ denotes a sum of degrees. Counting edges gives
$w=140+i+j+f-e$.

In the cut isolating $I$, move one vertex of $R$ to the side of $I$.
The five possible gains sum to $2f+j-i$, and each is at most $K-70-i$.
Repeat with $I'$ and add. Then
$$
4f\le10(K-70)-5(i+j),\qquad
w\le140-e+\tfrac52(e-109)-\tfrac14(i+j)\le37.
$$
It follows that at least 33 of the 35 pairs from $I$ to $R$ are edges,
and likewise for $I'$ to $R$. The only independent seven-set in
$I'\cup R$ is $I'$ itself. A set using $t$ vertices of $R$, with
$1\le t\le5$, would require $t(7-t)\ge6$ missing pairs.

Thus every degree-ten vertex in $I$ sees all of $I'$ and misses two
vertices of $R$. Three such vertices require six distinct missing pairs
from $I$ to $R$, where at most two exist. This contradiction completes
the proof.

## Replacing a pivot by an independent transversal

The equality argument works for odd $m$ too, up to the assertion about
the exposed vertices. More generally let $Z\subseteq X$ be independent
in $H$ and meet both sides of every minimum-cost cut of $H$. Restore
the pivot with just the neighbors $Z$. The packing number is $r-m$,
the new edge count is $e(J)-3m-2+|Z|$, and the internal cost is at
least $2(r-m)+1$. In the following applications $|Z|$ is two or three,
so the cost is exactly $2(r-m)+1$. All old vertices lose at most two
in degree. The order-18 hypothesis holds whenever $e(J)-r-d(v)\ge77$.

The following consequences use the [earlier profile list](order19-24-closed.txt).
They apply at any pivot of the stated degree provided the original
minimum degree is at least four in the first two rows and at least
five in the last row. In each row a full matching in the link would
give the desired cut by the order-18 theorem.

| Pivot degree | Original $(r,e)$ | Necessary condition on the link |
|---:|---|---|
| 4 | $(15,104),(16,104),(16,105)$ | Edgeless |
| 6 | $(16,107),(17,107\text{--}110),(18,108\text{--}109),(19,111)$ | Matching number at most one |
| 8 | $(18,110\text{--}112),(19,111\text{--}113)$ | Matching number at most two or one of the three graphs below |

At degree four a one-edge maximum matching stays on one side of every
optimal child cut, with the two exposed vertices on the other. Some
matched vertex and some exposed vertex are nonadjacent, since otherwise
there would be a two-edge matching. Take those two as $Z$. The new
profile has parameters $(r-1,e-3,2)$, absent from the earlier list
for the stated pairs. At degree six use the two exposed vertices for
$m=2$. The resulting profile $(r-2,e-6,2)$ is again absent in every
indicated interval.

At degree eight suppose the matching number is three. Every optimal
child cut splits $X$ four against four. All three matched pairs are
internal, so the two exposed vertices are together as well. Any
independent triple in the original link meeting three of these four
pairs must meet both sides. It would give the absent profile
$(r-3,e-8,3)$. This observation applies to **every** maximum matching.

We claim the link is one of
$$
K_1\sqcup K_7,\qquad K_3\sqcup K_5,\qquad 2K_1\sqcup K_6.
$$
If the independence number is at most two, the Tutte–Berge separator
has size zero since its odd components give at least $s+2$ independent
vertices. There must be exactly two components, both odd cliques.

Otherwise take an independent triple. It must contain both exposed
vertices $a,b$ and a matched vertex $x$, since an independent set
contains at most one end of each actual matching edge. If either
exposed vertex has a neighbor on a matched edge other than the one
at $x$, replace that edge by the edge to the exposed vertex. The
triple now meets three pairs. Hence both exposed vertices have possible
neighbors only at the mate of $x$. If one has such a neighbor, match
it to that mate instead of $x$. The original $a,b$ and any endpoint
of another matched edge now form an independent triple meeting three
pairs. Thus both exposed vertices are isolated. Any missing pair among
the six remaining vertices would give a forbidden triple with one
isolate. This proves the claim.

The subsequent [four-triangle reservation and mixed cuts](ORDER19-THREE-PAIRS.md) exclude all three displayed graphs in the degree-eight row and also at $(17,110)$, under the stated minimum-degree hypothesis.

These link restrictions do not assume that the pivot has minimum
degree. They leave open graphs satisfying the stated alternatives.
