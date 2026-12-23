# Charging missing critical-core pairs together with reserved bases

Let \(X\) be a set of \(c\) vertices of a graph \(J\) with \(o\)
vertices outside \(X\). Let \(D\) be the pairs missing in \(J[X]\),
\(d=|D|\), and \(x=e(X,V(J)\setminus X)\). Choose a maximum family of
edge-disjoint triangles with two vertices in \(X\) and one outside
\(X\), with \(h\) triangles and core bases \(F\). Put \(B=F\cup D\).
For an outside vertex, any pair of its unused neighbors in \(X\)
belongs to \(B\): otherwise it is an available base for another
triangle. Thus the unused neighbors are a clique in \(B\).

Work temporarily in the complete graph on \(X\). Let \(p_c\) be
its packing number and \(\ell_c=\binom c2-3p_c\) its leave size.
If a maximum packing in the complete graph uses some edges of \(B\),
discard every triangle containing at least one such edge and add the
\(h\) chosen exterior triangles. This gives a packing in \(J\), using
no edges internal to the outside set.

Fix \(s\ge3\) with \(c\ge2s+1\), the existing subsystem embedding
range. If \(B\) contains a clique on \(s\) vertices, choose a maximum
packing of \(K_c\) containing a maximum packing of that clique.
The latter uses \(3p_s\) forbidden edges in \(p_s\) blocks, so the
total deletion charge is at most \(d+h-2p_s\). After adding the
exterior triangles the resulting packing has size at least
\(p_c-d+2p_s\).

Otherwise \(h\ge h_0=\max\{0,\lceil(x-o(s-1))/2\rceil\}\), since at
most \(s-1\) spokes per outside vertex are unused. In a uniformly
permuted maximum packing of \(K_c\), the saving relative to deleting
one block per forbidden edge is
\[
\frac{\ell_c |B|}{\binom c2}
+\frac{p_c}{\binom c3}\bigl(P(B)-T(B)\bigr).
\]
Here \(P(B)=\sum_v\binom{d_B(v)}2\) and \(T(B)\) counts triangles.
The first term counts forbidden edges in the leave. A block with
\(j>0\) forbidden edges contributes \(j-1\) to the other term, and
\(j-1=\binom j2-\mathbf1_{j=3}\). Each neighborhood in \(B\) is
\(K_{s-1}\)-free, so the same discrete-convex degree balancing used for
the complete-clique estimate bounds the ceiling of this gain below
by \(\operatorname{collision\_gain}(c,h_0+d,s)\).

The two branches together yield at least
\[
p_c-d+\max_s\min\{2p_s,\operatorname{collision\_gain}(c,h_0+d,s)\}
\]
triangles. A packing of the graph induced by the outside vertices can
be added. If the data give only an upper bound on \(d\), minimize over
the compatible integers \(d\), and independently minimize over the
possible number of outside edges. This keeps the physical edge
charge: \(F\) and \(D\) are disjoint, and every base in \(D\) is
discarded before passing to \(J\).

The simpler bound obtained by first adding all pairs of \(D\) to \(J\),
using the complete-core estimate, and deleting at most \(d\) triangles
is also valid. The combined bound above tests whether some of those
deletions can be paid for by the same triangles that already meet
reserved bases. No order cutoff follows from this calculation alone.

In the initial probe with critical-core defect two, the joint charge
left the available palette sizes unchanged at the 147 distinct
stage points from the remaining order-76 profiles. The calculation
does not contribute to the exclusions reported above.
