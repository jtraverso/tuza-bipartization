# Additional cut constraints at order 76

Write \(K=J-R\) for the graph used in a cut comparison, where \(R\)
is the set of deleted reserved sides. The reference graph \(S\) is
triangle-free. The following constraints can be imposed on these
comparisons without assuming that an uncolored local type determines
the original packing.

## Removing deterministic color classes

Take a proper coloring of \(K\) with at most \(k\) colors, padding
with empty classes to make \(k\) even. In a rooted cut test, every
vertex has a prescribed sign mean in \([-1,1]\). Suppose a root and
every vertex that is nonadjacent to it have deterministic prescribed
signs. The root's entire color class is deterministic, since vertices
in one color class are pairwise nonadjacent. Its class can be removed
from the random pairing. If two such roots are adjacent, their
classes are different and the remaining palette has an even allowance
of \(k-2\).

For an edge with endpoint means \(a,b\), the paired sign product is
\[
ab-\frac{1+ab-|a+b|}{k-3}
\]
under this smaller palette when neither endpoint is deterministic.
For a deterministic endpoint the correction vanishes. The smaller
palette therefore never weakens this individual cut test. In a
three-root test the hypothesis may be checked on all possible
extension types, omitting a type only if it already contains a
triangle of reference edges.

## One-root squares with two-vertex extensions

Fix a root \(a\), choose \(X,Y\) independently and uniformly from
\(V(K)\setminus\{a\}\), and let \(f(a,X,Y)\) be any real-valued
function of the three edge colors. Then
\[
 \mathbb E_a\bigl[\mathbb E[f(a,X,Y)\mid a]^2\bigr]\ge 0.
\]
Use independent extensions \((X,Y)\) and \((Z,W)\) over the same
root. For an equality partition of the four extension positions
with \(j\) classes, its exact coefficient in the distinct-site
expansion is \((n-1)_j/(n-1)^4\). All coincident pairs have color
zero. This permits a conditional covariance test on pairs of
extension vertices using five positions in total.

## Moments of the reserved sides

For a stage with reference graph \(S\), write \(c_S(u,v)\) for the
number of its common neighbors. If a deleted side already had
\(q\) witnesses at its opening, it keeps those witnesses in each
later reference graph. Once its two arms are also in \(S\), the
third vertex of the original packed triangle provides one additional
witness. That vertex was absent from the old witness list because
both arms were still packed.

For \(j=1,2,3\), choose distinct ordered positions
\(u,v,w_1,\ldots,w_j\). Let \(q_e\) be the certified lower bound on
\(c_S(u,v)\) for a deleted side \(e=uv\) at this stage. Then
\[
 \Pr\!\left(uv\notin E(K),\,
            uw_i,vw_i\in E(S)\text{ for every }i\right)
 \ge \frac{2}{(n)_{j+2}}\sum_{e\in R}(q_e)_j.
\]
Indeed, each deleted side supplies two ordered endpoint pairs and
at least \((q_e)_j\) ordered witness choices. Distinct sides give
disjoint endpoint events. For the terminal graph in the
twelve-six-three schedule the successive groups have certified
values \(13,7,4\).

These extra comparisons are separate from the rational archive
used for the latest exact exclusions.
