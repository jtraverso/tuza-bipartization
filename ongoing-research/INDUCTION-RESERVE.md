# Reserving triangles after deleting the pivots

Write \(e=e(J)\), \(r=\nu_3(J)\), \(b=b(J)\), \(m=e-r\),
and \(M(n)=\lfloor n(n-1)/4\rfloor+1\). A minimum-order
counterexample has \(m\ge M(n)\) and \(b\ge2r+1\). The lemmas
below apply at any order. A certified child order can also be used
directly, as at orders 15 and 16 when the parent has order 17.

## Removing a block while retaining its bases

Delete a nonempty set \(X\) of vertices. Let \(H=J-X\), let \(L\)
count the edges of \(J\) meeting \(X\), and fix a maximum triangle
packing in \(H\). Suppose that by exchanges of the same size this
packing can be made disjoint from the bases of \(k\) pairwise
edge-disjoint triangles of \(J\) meeting \(X\). A triangle meeting
\(X\) in at least two vertices needs no base in \(H\).

Let \(C\) be a cost sufficient to extend an optimum cut of \(H\)
to \(J\). For example
\[
 C=b(J[X])+\left\lfloor e_J(X,V(J)\setminus X)/2\right\rfloor
\]
works by taking the cheaper of the two orientations of a cut of \(J[X]\).
For \(X=\{v\}\) take \(C=\lfloor d_J(v)/2\rfloor\).
The following two conditions suffice for a reduction:
\[
 m-L+k\ge M(|V(H)|),\qquad 2k\ge C. \tag{1}
\]
The extended packing implies \(\nu_3(H)\le r-k\), and therefore
\(e(H)-\nu_3(H)\ge m-L+k\). Apply the child implication and
extend its cut to obtain \(b(J)\le2(r-k)+C\le2r\).
All the bases are kept in \(H\) when applying the child theorem.
They only have to be unused by the maximum packing chosen to
certify the decrease of \(\nu_3\).

If \(H\) has a matching \(D\) of missing pairs whose endpoints have
no common neighbor in \(H\), one can instead take \(H+D\) as the
child. A triangle cannot use two matching edges, and a triangle
using just one added edge would contradict the common-neighbor
condition. Thus the packing number is unchanged and \(b(H)\le
b(H+D)\). In (1) the first left side increases by \(|D|\).
The reserve bases and all exchanges still lie in \(H\).

## Obtaining bases from one opening round

For a maximum packing in \(H\), let \(F\) be its leave. Fix \(q\ge3\).
In each packed triangle with a side having at least \(q\) common
neighbors in \(F\), designate such a side and release the other two.
Let \(F^+\) be the union of \(F\) with the released sides.
Hicks's one-round lemma makes any set of at most \(q\) requested
edges of \(F^+\) available together in a maximum packing of \(H\).
In particular \(F^+\) is triangle-free, because the three sides
of any triangle in it could be freed and then packed. The same
lemma makes the four edges of a simple four-edge path available
at \(q=3\) in a triangle-free enlargement.
[Hicks, Lemma 4.2](https://hexagonmath.org/pdf/2612.03200v1#page=11).

At a single pivot \(v\) of degree \(d\) the needed reserve is
\[
 k=\max\left\{0,\ d-(m-M(n-1)),\
                         \left\lfloor\frac{d+2}{4}\right\rfloor\right\}.
 \tag{2}
\]
Take \(q=\max\{3,k\}\). A matching of size \(k\) in
\(F^+[N_J(v)]\) supplies the bases in (1). If \(k=0\) the
reduction requires no opening. If the child is augmented by a
safe matching \(D\), subtract \(|D|\) in the density term of (2).

There is a uniform bound on the density term for a minimum-degree
pivot at any order \(n\ge17\). The random cut gives
\(2r+1\le b\le (m+r)/2\), and consequently
\[
 d\le\left\lfloor \frac{2(m+\lfloor(m-2)/3\rfloor)}{n}\right\rfloor.
\]
The continuous bound \((8m-4)/(3n)\) increases more slowly than \(m\),
so its contribution to \(d-m+M(n-1)\) is largest at \(m=M(n)\).
At that value its floor is at most \(\lfloor 2(n-1)/3\rfloor\),
since \(M(n)\le n(n-1)/4+1\) and \(4/(3n)<1/3\).
Also \(M(n)-M(n-1)\ge\lfloor(n-1)/2\rfloor\). Thus the density
term in (2) never exceeds \(\lceil(n-1)/6\rceil\). On the first
density slice the cut term is at most that number as well, since
\(d\le\lfloor 2(n-1)/3\rfloor\). This gives a common request budget
across orders while allowing it to grow with the order.

## A restriction on the link at order 17

The [existing profile filters](VENTANA20.md) and the
[dense-leave bound](FIVE17.md) imply that a minimum-degree pivot in
an order-17 counterexample needs at most three requests. The
[integer replay](check_induction_reserve.py) gives the following
counts before applying the link test. A row counts admissible
\((r,e,d)\) triples under those preliminary filters, so a graph
of an already settled subcase can still contribute a triple.
The zero columns follow directly from (1).

| Order | \((r,e)\) profiles | \(k=0\) | \(k=1\) | \(k=2\) | \(k=3\) | \(k=4\) |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | 250 | 229 | 675 | 931 | 410 | 0 |
| 18 | 336 | 313 | 872 | 1,179 | 748 | 18 |
| 19 | 422 | 431 | 1,159 | 1,534 | 1,152 | 61 |
| 20 | 527 | 502 | 1,332 | 1,748 | 1,651 | 227 |

Set \(A=F^+[N_J(v)]\), with \(q=3\) when \(k\le3\). In a minimum
counterexample its matching number is at most \(k-1\). This holds
for every maximum packing chosen in \(H\) and every allowed
designation of the released pieces.

* At \(k=1\), \(A\) is edgeless.
* At \(k=2\), the edges of \(A\) lie in a single star. Two edges
  avoiding a common center would be disjoint or form a triangle.
* At \(k=3\), either a set of at most two vertices meets every edge
  of \(A\), or its only nonisolated component is a pentagon.

For the last assertion, any odd cycle of length at least seven
would supply three disjoint edges. If there is a pentagon, an edge
outside it, or an edge joining it to the exterior, also extends
two cycle edges to a matching of size three. In the second case
use the two edges of a matching on the path left by deleting the
cycle endpoint. Chords of the pentagon make a triangle. If there
is no odd cycle, the link is bipartite and Kőnig's theorem gives
the two-vertex cover.

## Using a stronger assertion about the child

Let \(B_h(E,s)\) bound the internal cut cost at edge count \(E\)
and packing capacity \(s\). The replay uses
[the earlier cut and packing bounds](VENTANA20.md), and also
\(B_h(E,s)\le2s\) when \(E-s\ge M(h)\) at a certified child order
or below the order of a minimum counterexample. The actual
reserve demand can then be as small as any \(k\ge0\) with
\[
 B_{n-1}(e-d,r-k)+\lfloor d/2\rfloor\le2r.
 \tag{4}
\]
This can improve (2) even when the child lies outside the ordinary
density range. At order 17 it lowers the demand on 171 of the
2,245 degree triples in the table. Of these, 46 are excluded
without a reserve, beyond the 229 with zero demand in (2).
There are 230, 327, and 445 decreases at 18, 19, and 20.

We also replay the [pre-deletion matching test](RESERVES16.md)
with the same child bounds. In that test \(k\) bases are deleted
from the child, and the cut pays to restore them. The inequality is
\[
 B_{n-1}(e-d-k,r-k)+k+\lfloor d/2\rfloor\le2r.
 \tag{5}
\]
The matching bound in that proof forces the necessary \(k\) edges
in the original neighborhood. The replay tests every admissible
minimum degree and settles \((r,e)=(22,111),(27,117)\) at order 17.
For example, for \((22,111)\) at degree 13 we may reserve six
bases. The 16-vertex child has 92 edges and capacity 16. Its cut
cost is at most 32, plus six to restore the bases and six for the
pivot, giving 44. At the four smaller admissible degrees the
child packing-capacity bound gives a contradiction. The same
test excludes 9, 1, and 24 profiles from minimum counterexamples
at orders 18, 19, and 20, respectively. It makes no assumption
that those three orders have been closed.

## Exact five-vertex constraints

Fix the pivot in the first position. Let \(f=e(A)\), let \(d=|N_J(v)|\),
and let \(p_2(A)\) count pairs of disjoint edges. At \(k=2\) this
count is zero. At \(k=3\), when \(d\ge4\), it satisfies
\[
 p_2(A)\le
 \max\left\{
   \left\lfloor\frac{f^2}{4}\right\rfloor-\max(0,f-d+2),
   \ 5\,{\bf1}_{\{d\ge5,\ f=5\}}
 \right\}. \tag{3}
\]
If the two covering vertices are nonadjacent with respective
degrees \(a,b\), then \(f=a+b\). A pair of edges is disjoint
unless it has the same outside endpoint, so its count is
\(ab-|N_A(x)\cap N_A(y)|\). The product is at most
\(\lfloor f^2/4\rfloor\), and the intersection is at least
\(\max(0,f-d+2)\). If the two centers are adjacent, their outside
neighbor sets are disjoint by triangle-freeness and \(f\le d-1\).
The edge between the centers appears in no disjoint pair, giving
at most \(\lfloor(f-1)^2/4\rfloor\) pairs. For \(f\ge2\) this
is bounded by the first term in (3), and \(f\le1\) has no pairs.
A pentagon has five pairs. For \(d<4\) the count is zero.

In particular \(p_2(A)\le(d-2)(d-3)\) for \(d\ge4\). Indeed in the
two-cover case \(f\le2(d-2)\), and the first expression is
nondecreasing on that interval. The pentagon has \(d\ge5\).
For four ordered distinct vertices of \(H\), the unnormalized
count of ordered choices with all four neighbors of \(v\) and
edges on positions \(12\) and \(34\) in \(F^+\) is \(8p_2(A)\).
This is a five-position statistic in the pivot comparison.
It must use a packing of \(J-v\) and the newly opened leave.
It cannot be imposed on the previous comparison of a single
packing of \(J\) with a uniformly chosen pivot.
The replay checks the sharp bound (3) on every triangle-free link
of matching number at most two on four, five, or six vertices.

## A two-pivot path reserve

Let \(X=\{x,y\}\), and open a maximum packing of \(H=J-X\)
at threshold three. Suppose a simple four-edge path in \(F^+\)
has its first and third edges inside \(N_J(x)\), and its second
and fourth edges inside \(N_J(y)\). The four bases become available
simultaneously by the path part of the opening lemma. The two
bases at each pivot have disjoint endpoints. Together they give
four compatible triangles. If \(xy\) is an edge with a common
neighbor outside the path, reserve that triangle too for a total
of five. Its spokes avoid those of the other four.

Write \(D=d_J(x)+d_J(y)\). At order 17 the child at order 15 is
certified. With the extra triangle, \(L=D-1\) and separating
\(x,y\) extends a cut at cost at most \(\lfloor(D-2)/2\rfloor\).
Thus \(D\le22\) suffices throughout \(m\ge69\):
\(m-(D-1)+5\ge53=M(15)\), and \(2\cdot5\ge\lfloor(D-2)/2\rfloor\).
The condition is checked in a single comparison of the
child packing, with the bases kept for the induction.

## Explicit examples and verification

For each of the orders \(17,\dots,73\), write \(n-1=4a+j\)
with \(0\le j\le3\). Take \(H=K_{a,a,2a+j}\). Match the pairs
between the two small parts by \(a\) cyclic matchings and use one
vertex of the large part for each. This is a maximum packing
of \(a^2\) triangles, since every triangle uses a pair between
the small parts. All other large-part vertices witness each
of these bases. For the order-\(n\) graph add a pivot adjacent to
\(f=M(n)-2a(2a+j)\) vertices in the small parts and
\(k=\lceil(f-1)/3\rceil\) anchor vertices. The initial pivot link
in the leave is empty. After opening, the available bases form a
matching of size \(k\). The graph has packing number exactly
\(a^2+k\), since every triangle not using an edge between the
small parts must use a distinct pivot spoke to an anchor.
The example lies on \(m=M(n)\) and satisfies (2).
It illustrates the gain from the exchanges for this choice of
maximum packing. The general existence of a usable pivot or
block in every counterexample remains open.

The replay also verifies a two-pivot witness at order 17 with
a \(K_{4,4,7}\) child. The two pivots have degree ten and are
adjacent. Four bases form an alternating path through two used
anchors, and a fifth triangle uses both pivots with a common
neighbor outside the path. The replay explicitly reassigns the
four touched child triangles to spare anchors and checks the
physical edges. The graph has \(r=21\), since the 16 pairs
between the small parts, the four pivot-to-anchor spokes, and
the edge joining the pivots together meet every triangle.
It has \(e=91\) and meets (1).

Run from the ongoing-research directory.

~~~console
python -B check_induction_reserve.py
~~~

[Exact replay output](induction-reserve-replay.txt).
