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

## Completing the movement square before splitting the orientations

At vertex \(i\), let \(d_i\) be its normalized degree in the auxiliary
graph, \(w_i\) its arm degree, and \(q_i\) its incoming arm degree.
Put \(s=q_i/w_i\) when \(w_i>0\), and set
\[
I=1+p-2b-p^2,\qquad J=1+b-2p+\alpha.
\]
Sum the arm contributions incident to \(i\) before completing the
square. The coefficient of \(d_i w_i\) is \(J+(I-J)s\).
The quadratic in \(w_i\) has coefficient
\[
E(s)=b+(p-b^2-\alpha)s+(p-p^2-b)s^2.
\]
The auxiliary transfer coefficient cancels: its three summands at a
vertex are \(w_iq_i\), \(-q_i^2\), and \(-q_i(w_i-q_i)\).
Thus the movement proof only needs
\[
 E(s)-[J+(I-J)s]^2/4\ge0\quad(0\le s\le1).
\]
For \(p=30575/100000\), \(b=20874/100000\), and
\(\alpha=31652/100000\), both move probabilities belong to
\([0,1/2]\) and \(p^2\le\alpha\le2p\), as required for the
per-arm estimates. The [Certo certificate](certo_oriented76.cert.json)
checks the displayed quadratic.

The square at each vertex leaves
\(\mu w_i[J+(I-J)s]\). The total incoming and outgoing arm degrees
are equal, so the movement coefficient of the single-witness class
can be increased to
\[
R=\frac{27336751}{32000000}
  -\frac{8847307437}{10^{10}\mu n}.
\]
The finite term uses the same exclusive pairing of the two arms at a
center. The coefficients for the triple and double classes are
unchanged. This improvement is independent of the one-root square
certificates used in the latest history replay.
