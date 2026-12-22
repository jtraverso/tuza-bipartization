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
