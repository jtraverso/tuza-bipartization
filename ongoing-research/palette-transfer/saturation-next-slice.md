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
\((n,m_0)=(73,1329),(74,1363),(75,1396),(76,1426)\).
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
