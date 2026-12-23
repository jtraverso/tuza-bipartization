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

This applies at the highest remaining canonical densities
\((n,m_0)=(73,1328),(74,1363),(75,1396),(76,1426)\).
The four proved successor slices suffice for this implication.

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

Fix the order and a lower bound (m_{min}) satisfying the strict density
hypothesis. Among counterexamples with (mge m_{min}), choose one with
the smallest packing number (r). Write (s=m-m_{min}) and
(h=b(J)-2rge1). For a prescribed set (F) of (kge1) edges, put
(delta=r-
u_3(J-F)). Then
[
delta < maxleft{1, k-s, leftlceilrac{k-h+1}{2}
ight
ceil
ight}.
]
Indeed, if (delta) reached the maximum on the right, the graph (J-F)
would have smaller packing number and would still satisfy
[
e(J-F)-
u_3(J-F)=m-k+deltage m_{min},qquad
b(J-F)-2
u_3(J-F)ge h-k+2deltage1.
]
The second inequality follows by restoring the deleted edges in an
optimal cut of (J-F). This would contradict the choice of (r).

In particular, for (1le kle 2s+1),
[

u_3(J-F)ge r-leftlfloorrac{k-1}{2}
ight
floor.
]
When (sge1), every prescribed pair of edges can therefore be left
unused by a single maximum packing. Each two-edge path between
nonadjacent vertices can serve as the two legs of an augmentation when
its missing pair is inserted. The choice of packing can depend on the
path. This restriction is available throughout the unresolved density
interval for a minimum-(r) counterexample. It is separate from the
certificates that exclude individual profiles.

### Reserving a pair at the minimum density

The two-edge conclusion also has an endpoint form when (m=m_{min}).
Let (F) consist of two edges and put (R=J-F). If (R) has a
nonadjacent pair with no common neighbor, then (
u_3(R)=r).

Deleting (F) lowers the packing number by at most two. A drop of two
would give (e(R)-
u_3(R)=m_{min}) and
(b(R)ge2r-1>2(r-2)), contradicting the choice of (r).
If the drop were one, insert the nonadjacent pair with no common neighbor
in (R). This insertion creates no triangle, restores (e-
u_3) to
(m_{min}), and does not decrease (b). Since (b(R)ge2r-1>2(r-1)),
the new graph would again have been a counterexample with smaller
packing number.

For example, if a nonadjacent pair has exactly one common neighbor in
(J), the two edges through that neighbor can be reserved together in
some maximum packing at the minimum density. The argument reserves
one prescribed pair at a time and does not enter the numerical replay.

### Edges that occur in only one triangle

If (m>m_{min}), any edge that occurs in a triangle of the
minimum-(r) counterexample must occur in at least two triangles.
Indeed, take a triangle (T) and an edge (a) of (T). Reserve the
other two edges of (T) in the leave of a maximum packing. The
packing must use (a), since otherwise it could add (T). Its
triangle on (a) differs from (T), whose other edges are unused.

At (m=m_{min}), each triangle can have at most one edge that
belongs only to that triangle. Suppose distinct edges (a,b) of
(T) have that property, and let (c) be its third edge. Deleting
(b,c) leaves the endpoints of (b) nonadjacent with no common
neighbor. The endpoint reserve therefore gives a maximum packing
avoiding (b,c). It must use (a) in a triangle other than (T),
which is impossible.

### A four-vertex inequality after removing reserved sides

Let (L=J-R) be a comparison graph after deleting (k) reserved
sides. Write (T(L)) for its number of triangles and (ell_L(e))
for the number of triangles containing an edge (e) of (L).
Set (eta=1) at (m=m_{min}) and (eta=0) above that
density. Then
[
sum_{ein E(L)}ell_L(e)(ell_L(e)-1)
     ge (3-eta)T(L)-2k(n-2).
]
To see this, call an edge a singleton when it belongs to exactly one
triangle. Every new singleton of (L) was in some triangle of (J)
destroyed by a deleted edge. There are at most (k(n-2)) destroyed
triangles, and each contains at most two edges surviving in (L).
Thus there are at most (2k(n-2)) new singletons. The number of
singletons of (L) that were already singletons in (J) is at most
(eta T(L)), by the preceding property applied to the surviving
triangles. The inequality follows from
(ell(2-ell)lemathbf{1}_{ell=1}) for nonnegative integral
(ell) and (sum_eell_L(e)=3T(L)).

The left side counts pairs of distinct triangles sharing an edge,
with the triangles ordered. The correction only involves the number
of sides deleted before the comparison. This gives a local inequality
that can be priced at early openings, where that number is small.
No numerical exclusions in the current archive use this inequality.

### Conditioning on a fourth vertex

A local version fits the five-position comparisons. Sample distinct
ordered vertices (u,v,w,z,x) of (L), with (nge5). Let
(mathbf{1}_{E}) specify any event depending on the induced
labeled graph on (u,v,w,z), and write (P=uvw) for the first
three positions and (mathbf{1}_P) for their triangle indicator.
For an edge (a b) of this triangle, let (C_y(a b)) indicate that
(y) is adjacent in (L) to both endpoints. Then
[
mathbb E!left[
mathbf{1}_Pmathbf{1}_{E}
left(sum_{ein E(P)}(C_z(e)+(n-4)C_x(e))-(3-eta)
ight)

ight]
 ge -rac{12k}{n(n-1)}.
]
Conditional on the first four vertices and their edges, the expected
sum is (sum_{ein E(P)}(ell_L(e)-1)). Each such sum is at
least (3-eta) minus the number of new singleton edges in (P).
Every new singleton occurs in one triangle of (L), and there are
six orders of its triangle. The left side is therefore bounded below
by (-6cdot2k(n-2)/(n(n-1)(n-2))), even after restricting to
the event (E).

Above the minimum density one can require a particular side of (P)
to extend. For (e=uv), replace the inner expression by
(C_z(e)+(n-4)C_x(e)-1) and the right side by
(-4k/(n(n-1))). A new singleton is then counted in just two of
the ordered copies of its triangle. Both inequalities use only
indicators of edges on the five sampled positions.
