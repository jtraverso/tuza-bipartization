# Bipartization from order 76

Let \(J\) be a finite simple graph on \(n\) vertices. Write \(e\) for its
edge count, \(r\) for its maximum number of edge-disjoint triangles, and
\(b\) for the minimum number of edges whose deletion makes it bipartite.
The current research bound is
\[
 n\ge76,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r.
\]

The [preceding theorem](order77/README.md) gives the implication for
\(n\ge77\). At \(n=76\), put \(m=e-r\). The hypothesis gives \(m\ge1426\).
If \(m\ge1464\), adjoining an isolated vertex preserves \(e,r,b\) and
gives \(2m>\binom{77}2\), so the order-77 theorem applies.

The earlier order-76 passes through the canonical window
\(1426\le m\le1463\) use block pruning, paired cuts, and bounds on color
classes of the graphs left after reserving sides. The research archive
contains the earlier frontiers, fitted records, and replay logs. Its
175-profile frontier is the starting point of the public replay below.
The eight strengthened comparisons reduce it to 172 profiles with
1,268 opening histories. The [120-record check](palette-transfer/README.md#the-120-record-check)
leaves just the following histories.

| \(m\) | Profiles | Histories | Final exclusions |
|---:|---:|---:|---|
| 1,427 | 33 | 65 | [Two exact archives](palette-transfer/README.md#the-full-slice-m1427-is-covered) |
| 1,426 | 65 | 432 | [Exact archives](palette-transfer/README.md#further-exclusions-at-m1426) and [the last three histories](palette-transfer/warm76-final1426.json.gz) |

The last three histories have packing numbers 384, 386, and 390.
They have the same first two opening counts \(t=3\) and \(v=43\).
Three cut inequalities for the threshold-twelve comparison exclude them.
The checker evaluates the inequalities at every admissible final opening
count, using the compatible witness multiplicities in the retained pieces.

From the \(\texttt{ongoing-research}\) directory run

~~~console
python -B -O palette-transfer/verify_order76.py .
~~~

The [complete replay](palette-transfer/order76-full-replay.txt) checked all 497 retained opening
histories using exact rational arithmetic and verified the original
upper bounds for their collective coverage. The split-graph consequence follows from Lemma 4 of
the [preprint](https://doi.org/10.5281/zenodo.25457087). The order-76
implication uses written arguments and exact certificates. Formalization
of this explicit bound in Lean remains open.
