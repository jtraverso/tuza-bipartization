# Saturation one edge-count below a proved slice

Write \(m=e(J)-\nu_3(J)\). Fix an order and suppose the residual
implication has been proved for \(m=m_0+1\). Let \(J\) be a
counterexample with \(m=m_0\). Then for every missing edge \(xy\),
\[
\nu_3(J+xy)=\nu_3(J)+1.
\]

Indeed, adding one edge can increase the packing number by at most
one, since deleting the triangle using that edge leaves a packing
of \(J\). If the packing number stays fixed, adding the edge raises
\(m\) to \(m_0+1\). The bipartization cost is nondecreasing under
edge addition, so the augmented graph would still be a
counterexample. This contradicts the proved slice.

An optimal packing in \(J+xy\) therefore contains a triangle \(xyz\).
Removing it gives a maximum packing in \(J\) whose leave contains
both \(xz\) and \(yz\). In particular, each nonadjacent pair in \(J\)
has distance two and its two-edge path is simultaneously available
in some maximum packing. The packing can depend on the pair.

The previously proved successor slices give examples at
\((n,m_0)=(73,1328),(74,1363),(75,1396),(76,1426)\).
The order-75 continuation now proves every \(m\ge1390\), so the same
saturation argument applies to any counterexample at \(n=75,\ m=1389\).

## Effect of reserved sides

Write \(K=J-R\), where \(R\) is the set of omitted reserved sides.
If a pair is missing in \(J\) and neither endpoint meets \(R\), its
common neighbor in \(J\) still witnesses it in \(K\). A missing
pair that loses every common neighbor can be assigned to a deleted
side on one of its former two-edge paths. The number of such pairs
is consequently at most
\[
\sum_{ab\in R}\bigl(d_J(a)+d_J(b)-2\bigr).
\]
This is an upper bound because each deleted side can occur as a leg
of at most the displayed number of old two-edge paths.

For an original nonedge, the saturation argument asks for the two
legs to coexist in a maximum leave. The ordinary cut comparisons
currently use witness data from a single chosen packing. To exploit
the stronger assertion one needs either a coupling of those
different leaves or sampled constraints valid for all their choices.

## Short paths after removing reserved sides

Suppose each \(ab\in R\) has at least \(q\ge 2\) common neighbors in
\(K=J-R\), as guaranteed when the reservation step locks its witness
spokes in the graph that remains. For distinct \(u,v\), let \(P_j(u,v)\)
count the simple \(u\)-to-\(v\) paths of length \(j\) in \(K\). Every
nonedge \(uv\) of \(K\) satisfies
\[
P_2(u,v)+\frac{P_3(u,v)}q+\frac{P_4(u,v)}{q(q-1)}\ge 1.
\]

If \(uv\in R\), its reserved witnesses give the two-edge paths. Otherwise
\(uv\) was already missing in \(J\). Take a two-edge path \(u,w,v\) in
\(J\) by saturation. With zero deleted legs it still lies in \(K\).
With one deleted leg, replacing that leg by each of its witness paths gives
at least \(q\) distinct simple three-edge paths. The other endpoint of
\(u,w,v\) cannot be a replacement vertex, because \(uv\) is missing in
\(J\). With two deleted legs, choose different replacement vertices
for the two legs. After the first choice there are at least \(q-1\)
choices left for the second, giving at least \(q(q-1)\) simple
four-edge paths.

In particular, a nonedge that violates \(P_2+P_3/q\ge 1\) is an
endpoint pair of a two-edge path in \(R\). There are at most
\[
\sum_{w\in V(J)}\binom{d_R(w)}2\le\binom{|R|}2
\]
such pairs. The last bound counts unordered pairs of distinct edges of
\(R\). When \(|R|\le1\), the inequality uses only two- and three-edge
paths and holds at every missing pair.

For a general number \(k=|R|\) of deleted sides, fix distinct sample
positions \(u,v,z\) and any event \(E(u,v,z)\) determined by the edges
and vertex labels on those positions. Let \(x,y\) be drawn uniformly
without replacement from the remaining vertices. Conditional on
\(u,v,z\), the exact path count expansions are
\[
\begin{aligned}
P_2(u,v)&=\mathbf 1_{uz,zv}+(n-3)\mathbb E_x\mathbf 1_{ux,xv},\\
P_3(u,v)&=(n-3)\mathbb E_x\bigl(\mathbf 1_{uz,zx,xv}
                          +\mathbf 1_{ux,xz,zv}\bigr)
       +(n-3)(n-4)\mathbb E_{x,y}\mathbf 1_{ux,xy,yv}.
\end{aligned}
\]
An indicator with several listed edges requires all of them to be
present in \(K\). In the uniform distribution of ordered distinct
\(u,v,z\), this gives the five-position inequality
\[
\mathbb E\!\left[\mathbf1_{uv\notin E(K)}\mathbf1_{E(u,v,z)}
                \frac{P_2+P_3/q-1}{n}\right]
\ \ge\ -\frac{k(k-1)}{n^2(n-1)}.
\]
Only the exceptional pairs can contribute a negative value, each by
at most \(1/n\). This allows the short-path constraint to be tested
separately on different rooted color patterns. A proof of the next
density slice requires combining these constraints with the cut and
packing inequalities.

## Saturation across an interval

For a fixed order and a fixed packing number \(r\), if there is a
counterexample, choose a counterexample with as many edges as possible.
Any insertion that leaves \(r\) unchanged preserves both hypotheses of
a counterexample: it increases \(m=e-r\) by one and cannot decrease
\(b\). Consequently this chosen counterexample is saturated, even if
several successive values of \(m\) are unproved. In a finite verified
window one can therefore restrict attention to saturated comparisons
at every unsettled value of \(m\), provided the upper tail for the same
order is covered. The closure preserves \(r\), although the starting
edge count can change.

There is also a direct constraint on a graph at its original edge
count. Suppose the slice at \(m+d\) has been proved at the same order,
with \(d\ge1\), and let \(B\) be the graph of pairs that are missing in
\(J\) and have no common neighbor in \(J\). A matching of \(d\) edges
of \(B\) could be added without introducing any triangle. A triangle
could not use two matching edges, and a triangle using one added edge
would require a preexisting common neighbor. This would preserve \(r\)
and give a counterexample at \(m+d\). It follows that
\[
\nu_2(B)\le d-1.
\]
The endpoints of a maximum matching in \(B\) meet every edge of \(B\).
Thus after designating at most \(2(d-1)\) exceptional vertices, every
missing pair between other vertices has a common neighbor in \(J\).

When \(d=2\), there is a sharper description. Any two distinct edges of
\(B\) must share an endpoint, and their other endpoints must be adjacent
in \(J\). Otherwise adding those two pairs creates no triangle and
reaches the proved slice. A pairwise-intersecting set of two-element
edges is a star or the three edges of a triangle. The triangle is
excluded here because the endpoints other than the shared endpoint
would have to be adjacent in \(J\). Hence \(B\) is a star, and its
leaves form a clique in \(J\). This conclusion limits the exceptional
pairs to at most \(\omega(J)\), with one common endpoint.


## An extremal comparison with every edge avoidable

Fix the order and any lower bound on \(m\) satisfying the strict density
hypothesis. Among the remaining counterexamples, first minimize \(r\)
and then maximize \(m\). This choice is saturated by the argument above.
It has a second property: every edge can be omitted in some maximum
packing. Indeed, if an edge \(a\) belonged to every maximum packing,
then \(J-a\) would have packing number \(r-1\). The upper bound follows
from the assumption on \(a\), and the lower bound follows by removing
the triangle containing \(a\) from one maximum packing. In \(J-a\),
\(m\) is unchanged, and
\[
b(J-a)\ge b(J)-1\ge2r>2(r-1).
\]
This contradicts the first minimization. Thus one can impose both
conditions simultaneously when aiming to close an interval of densities
and packing numbers that contains all still possible counterexamples.
At a fixed \(m\) the same reduction uses the already covered larger
\(m\) values. The choices of maximum packing certifying avoidability
and saturation may depend on the prescribed edge or pair.

## Deleting a prescribed set of edges

Fix the order and a lower bound \(m_{\min}\) satisfying the strict density
hypothesis. Among counterexamples with \(m\ge m_{\min}\), choose one with
the smallest packing number \(r\). Let \(s=m-m_{\min}\) and
\(h=b(J)-2r\ge1\). For a prescribed set \(F\) of \(k\ge1\) edges, put
\(\delta=r-\nu_3(J-F)\). Then
\[
\delta<\max\left\{1,\ k-s,\ \left\lceil\frac{k-h+1}{2}\right\rceil\right\}.
\]
If \(\delta\) reached this maximum, \(J-F\) would have smaller packing
number and would still satisfy
\[
e(J-F)-\nu_3(J-F)=m-k+\delta\ge m_{\min},
\qquad
b(J-F)-2\nu_3(J-F)\ge h-k+2\delta\ge1.
\]
Restoring the deleted edges in an optimal cut of \(J-F\) proves the
second inequality. Thus \(J-F\) would contradict the choice of \(r\).

For \(1\le k\le2s+1\), this gives
\[
\nu_3(J-F)\ge r-\left\lfloor\frac{k-1}{2}\right\rfloor.
\]
In particular, if \(s\ge1\), every prescribed pair of edges can be
left unused by a single maximum packing. Each two-edge path between
nonadjacent vertices can serve as the legs of an augmentation when
its missing pair is inserted. The choice of packing can depend on the
path.

### Reserving a pair at the minimum density

Suppose \(m=m_{\min}\), and let \(F\) consist of two edges. If
\(R=J-F\) has a nonadjacent pair with no common neighbor, then
\(\nu_3(R)=r\).

Deleting \(F\) lowers the packing number by at most two. A drop of two
would give \(e(R)-\nu_3(R)=m_{\min}\) and
\(b(R)\ge2r-1>2(r-2)\), contrary to minimality of \(r\).
If the drop were one, insert the nonadjacent pair with no common
neighbor in \(R\). This creates no triangle, restores \(e-\nu_3\) to
\(m_{\min}\), and does not decrease \(b\). Since
\(b(R)\ge2r-1>2(r-1)\), the new graph would again give a counterexample
with smaller packing number.

For example, if a nonadjacent pair has exactly one common neighbor in
\(J\), the two edges through that neighbor can be reserved together in
some maximum packing at the minimum density.

### Edges that occur in only one triangle

If \(m>m_{\min}\), every edge of a triangle in the minimum-\(r\)
counterexample belongs to at least two triangles. To see this, take a
triangle \(T\) and an edge \(a\) of \(T\). Reserve the other two edges
of \(T\) in the leave of a maximum packing. The packing must use \(a\),
since otherwise it could add \(T\). Its triangle on \(a\) differs from
\(T\), whose other edges are unused.

At \(m=m_{\min}\), each triangle can have at most one edge that
belongs only to that triangle. Suppose distinct edges \(a,b\) of
\(T\) have that property, and let \(c\) be its third edge. Deleting
\(b,c\) leaves the endpoints of \(b\) nonadjacent with no common
neighbor. The endpoint reserve gives a maximum packing avoiding both
\(b\) and \(c\). It must use \(a\) in a triangle other than \(T\),
which is impossible.

### A four-vertex inequality after removing reserved sides

Let \(L=J-R\) be a comparison graph after deleting \(k\) reserved
sides. Write \(T(L)\) for its number of triangles and \(\ell_L(e)\)
for the number of triangles containing an edge \(e\) of \(L\).
Set \(\beta=1\) at \(m=m_{\min}\) and \(\beta=0\) above that density.
Then
\[
\sum_{e\in E(L)}\ell_L(e)(\ell_L(e)-1)
\ge(3-\beta)T(L)-2k(n-2).
\]

Call an edge a singleton if it belongs to exactly one triangle.
Every new singleton of \(L\) was in some triangle of \(J\) destroyed
by a deleted edge. There are at most \(k(n-2)\) destroyed triangles,
and each contains at most two edges surviving in \(L\). Thus there
are at most \(2k(n-2)\) new singletons. The number of singletons of
\(L\) that were already singletons in \(J\) is at most \(\beta T(L)\),
by the preceding property applied to the surviving triangles. The
inequality follows from \(\ell(2-\ell)\le\mathbf1_{\ell=1}\) for
nonnegative integers \(\ell\) and \(\sum_e\ell_L(e)=3T(L)\).

### Conditioning on a fourth vertex

Sample distinct ordered vertices \(u,v,w,z,x\) of \(L\), with
\(n\ge5\). Let \(E\) be any event depending on the labeled induced
graph on \(u,v,w,z\), put \(P=uvw\), and let \(\mathbf1_P\) indicate
that \(P\) is a triangle. For a pair \(ab\) in \(P\), let \(C_y(ab)\)
indicate adjacency in \(L\) from \(y\) to both endpoints. Then
\[
\mathbb E\!\left[\mathbf1_P\mathbf1_E
\left(\sum_{e\in E(P)}\bigl(C_z(e)+(n-4)C_x(e)\bigr)-(3-\beta)\right)
\right]\ge-\frac{12k}{n(n-1)}.
\]
Conditional on the first four vertices, the expected sum is
\(\sum_{e\in E(P)}(\ell_L(e)-1)\). It is at least \(3-\beta\) minus
the number of new singleton edges in \(P\). Every new singleton
occurs in just one triangle of \(L\), with six orders of that triangle.
There are at most \(2k(n-2)\) such edges. Dividing the count of orders
by \(n(n-1)(n-2)\) gives the bound, including after restriction to \(E\).

Above the minimum density one can require a particular side of \(P\)
to extend. For \(e=uv\), replace the inner expression by
\(C_z(e)+(n-4)C_x(e)-1\) and the right side by
\(-4k/(n(n-1))\). Only two orders of a triangle put a particular
singleton edge at \(uv\). These inequalities fit the five-position
comparisons. Their use in a certificate must respect whether the
density is at the endpoint of the chosen interval.

## Reserving several triangles together

Keep the choice of a minimum-\(r\) counterexample with
\(s=m-m_{\min}\). Let \(P_1,\ldots,P_p\) be pairwise edge-disjoint
triangles. Designate one edge \(a_i\) of each \(P_i\) and let \(F\)
consist of the other \(2p\) edges. If \(p\le s\), some \(a_i\) lies
in a triangle of \(J-F\). Indeed, if all \(a_i\) were in no triangle
of \(J-F\), one could add all \(P_i\) to a maximum packing of \(J-F\).
That would give
\[
r\ge \nu_3(J-F)+p\ge r-(p-1)+p,
\]
where the second inequality uses the prescribed deletion bound.

If \(p>s\), the same configuration is impossible whenever the
nonadjacent pairs of \(J-F\) with no common neighbor contain a
matching of size \(p-s\). To see this, suppose every \(a_i\) belongs
to no triangle of \(J-F\). Adding the \(P_i\) to a packing as above
shows \(\delta=r-\nu_3(J-F)\ge p\). Adding the \(p-s\) missing
matching edges creates no triangle. The graph that results has
\[
m'\ge m-2p+(p-s)+\delta\ge m_{\min},
\qquad
b'\ge b(J)-2p\ge2(r-\delta)+1.
\]
This again contradicts the choice of \(r\).

### A five-vertex inequality rooted at two triangles

Suppose \(s\ge2\). For \(a,c\in N_J(x)\), let
\(A=N_J(x)\cap N_J(a)\) and \(C=N_J(x)\cap N_J(c)\).
If \(a\ne c\) and \(A\cap C\ne\varnothing\), then
\[
|A\cup C|\ge3.
\]
Each of \(A,C\) has at least two elements by the two-edge reserve.
If their union consisted of two vertices \(b,d\), the edge-disjoint
triangles \(xab\) and \(xcd\) would contradict the two-triangle
reserve. Their designated edges \(xa,xc\) would both have no
triangle after deleting \(xb,ab,xd,cd\).

For a comparison graph \(L=J-R\), let \(|R|=k\). Sample distinct
ordered vertices \(x,a,c,b,z\). Let \(D\) be the event that the
first four induce the diamond with missing edge \(ac\), and let
\(Z\) be the event that \(xz\) and at least one of \(az,cz\) are
edges of \(L\). Thus \(D\) requires \(xa,xc,xb,ab,cb\) in \(L\).
For any event \(E\) determined by the first four labeled vertices,
\[
\mathbb E\bigl[\mathbf1_D\mathbf1_E((n-4)\mathbf1_Z-2)\bigr]
\ge-\frac{(6n-20)k}{n(n-1)}.
\]
Conditional on the first four vertices, the expected number of
additional witnesses in \(L\) is \((n-4)\Pr(Z\mid x,a,c,b)\).
In \(J\) there are at least two additional witnesses besides \(b\).
An omitted witness outside the first four must have lost one of
\(xz,az,cz\). For each deleted edge there are at most
\(6(n-2)(n-3)(n-4)\) ordered choices realizing one of these
three losses. If \(ac\) itself was deleted, the two vertices
\(a,c\) can also have been lost as witnesses. This contributes at
most \(4(n-2)(n-3)\) more ordered choices per deleted edge.
Divide by \(n(n-1)(n-2)(n-3)\). Restricting to \(E\) only reduces
this count. The inequality is exact with zero correction at \(k=0\).

The hypothesis \(s\ge2\) concerns the minimum-\(r\) comparison
over the full interval under consideration. A certificate using
this inequality at an interior density only excludes that profile
from this extremal selection.

## Matchings in the links of the intact packing

At the terminal comparison, color 1 consists of exactly the sides
of the intact packed triangles. Let \(P\) be the graph of these
edges. For every vertex \(x\), the triangles containing \(x\)
pair the vertices of \(N_P(x)\) in a perfect matching of
\(P[N_P(x)]\). This uses the intact packing and applies without
an extremal choice of packing number. At comparisons made before
the terminal one, newly opened paths can also have color 1.

Fix distinct \(x,a,b,c\), and choose \(X=\{a\}\), \(\{a,b\}\), or
\(\{a,b,c\}\), with \(X\subseteq N_P(x)\). Write
\(d=\nu_2(P[X])\). The fixed perfect matching sends at least
\(|X|-2d\) distinct partners of \(X\) outside \(X\). Say that \(z\)
is a partner candidate if \(xz\) and at least one edge from \(z\)
to \(X\) have color 1. The first four positions specify the number
\(j\) of such candidates in \(\{a,b,c\}\setminus X\). For \(z\)
uniformly chosen outside the first four positions,
\[
j+(n-4)\Pr(z\text{ is a partner candidate}\mid x,a,b,c)
\ \ge\ |X|-2d.
\]
The inequality can be multiplied by the indicator of any labeled
color pattern on the first four positions. The terminal verifier
uses the singleton, the pair with \(ab\) of color other than 1,
and all three choices of \(X\). There is no deletion penalty
because only intact pieces supply color 1 at this comparison.

The same comparison has a deletion charge before the terminal
stage. At an opening with counts \(y\le k\), the color-1 graph
consists of intact triangles and \(k-y\) newly opened paths.
If a chosen spoke lies in one of those paths, allow one fewer
partner. The remaining spokes still have distinct partners in
the intact packing, except for at most \(2d\) partners inside
\(X\). For a fixed spoke position, the path probability is
\(4(k-y)/(n(n-1))\), before any conditioning on the other
positions. Thus the expected right side is charged by
\(4|X|(k-y)/(n(n-1))\). The comparison uses the same five
positions and the same left side.

The checker divides each matching flag by \(n\) in its
normalization. If their multipliers are \(w_i\) and the
corresponding spoke counts are \(p_i\), it adds the integer
\(\lceil 2\sum_i p_iw_i/(n-1)\rceil\) to each of the three path
prices. Since the ordered-pair masses in the price formula sum
to \(n^2\), this pays the entire loss for \(k-y\) paths. All
three increases vanish from the terminal comparison because
\(k=y\).

## Expansion in the links of a minimum-packing counterexample

There is a complementary strengthening in \(J\) itself. Keep the
minimum-\(r\) choice and put \(s=m-m_{\min}\).
In the link \(H=J[N_J(x)]\), every independent set \(X\) of
nonisolated vertices with \(1\le |X|\le s\) satisfies
\[
|N_H(X)|\ge |X|+1 .
\]
Otherwise choose a smallest nonempty subset \(Y\subseteq X\)
with \(|N_H(Y)|\le |Y|\). Nonisolation gives equality if
\(|Y|=1\). When \(|Y|>1\), each deletion of one vertex leaves
a set with at least \(|Y|\) neighbors, again giving equality.
The proper subsets satisfy Hall's condition by minimality, so
there is a matching from \(Y\) onto \(N_H(Y)\). The corresponding
triangles through \(x\) are edge-disjoint. Designate the sides
\(xy\) for \(y\in Y\). Deleting the other two sides of every
chosen triangle deletes every edge from \(x\) to \(N_H(Y)\).
None of the designated sides belongs to a remaining triangle.
This contradicts the simultaneous reserve for \(|Y|\le s\).

For three independent nonisolated neighbors of \(x\), this gives
at least four distinct partner candidates in \(J\) when \(s\ge3\).
If the three spokes lie in the original packing, the packing
already guarantees three candidates. The expansion supplies the
fourth. This yields another five-position comparison at an early
opening. Let \(L=J-R\) and \(k=|R|\). Use the rooted claw \(D\)
on \(x,a,b,c\) with all spokes of color 1 and outer pairs absent
in \(L\), and let \(Z\) be the event that \(xz\) and some edge
from \(z\) to \(\{a,b,c\}\) belong to \(L\). For \(s\ge3\),
and any event \(E\) on the first four colored positions,
\[
\mathbb E[\mathbf1_D\mathbf1_E((n-4)\mathbf1_Z-4)]
\ \ge\ -8k/n.
\]
A deleted outer pair can spoil independence on at most
\(6(n-2)(n-3)\) ordered roots, with deficit at most four on
each root. On all other roots the required candidates in \(J\)
lie outside the first four vertices. Each lost candidate uses
a deleted edge in one of four roles, \(xz,az,bz,cz\).
These account for at most \(8(n-2)(n-3)(n-4)\) ordered
root-candidate incidences per deleted edge. Dividing the sum of
both errors by \(n(n-1)(n-2)(n-3)\) gives the stated correction.
At the first comparison with no reserved sides, the correction
vanishes. The expansion hypothesis pertains to a minimum-\(r\)
counterexample over the selected interval.

## Excluding partners by a simultaneous triangle exchange

At any opening comparison, use color 2 for the current free graph.
Color 1 consists of the intact pieces and the \(k-y\) newly opened paths.
The [opening request property](../DESCENSO128.md#1-requests) preserves the
intact pieces and can free the four edges of a simple four-edge path
together. The first comparison starts with the original leave. The
intermediate comparisons allow at least six arbitrary requests, and the
terminal comparison allows the four-edge path.
Fix distinct positions \(x,a,z,w\)
with \(xa\) of color 1, \(xz,xw\) of color 2, and at least one of
\(az,aw\) of color 2.

If \(xa\) belongs to an intact triangle \(xab\), its partner \(b\) is
outside these four positions. Neither \(z\) nor \(w\) can be the partner,
since \(xz,xw\) have color 2. If \(az\) and \(bw\) have color 2, the four edges
form the simple path \(a,z,x,w,b\). Request those four edges together
while retaining \(xab\), then replace \(xab\) by \(xaz\) and \(xbw\).
The two triangles are edge-disjoint, so this increases the packing.
The same argument rules out \(aw\) and \(bz\) both of color 2.

Call an outside position \(b\) eligible if \(xb,ab\) have color 1 and
both forbidden pairs of color-2 edges are absent. Write \(D\) for the
root condition above. For any event \(E\) on the first four positions,
\[
\mathbb E\!\left[\mathbf1_D\mathbf1_E
             \big((n-4)\mathbf1_{\{b\text{ eligible}\}}-1\big)\right]
\ \ge\ -\frac{4(k-y)}{n(n-1)}.
\]
Indeed, the conditional count is at least one whenever \(xa\) is
intact. If \(xa\) is in a newly opened path, the deficit is at most one.
Those paths contribute \(4(k-y)\) ordered spokes. The normalization and
charge are the same as for a singleton matching comparison. At the
terminal comparison, \(k=y\), so the correction vanishes.
