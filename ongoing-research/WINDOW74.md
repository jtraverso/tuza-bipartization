# Bipartization from order 74

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge74,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-75 theorem](WINDOW75.md) covers \(n\ge75\). Put \(m=e-r\)
at \(n=74\). The strict density condition gives \(m\ge1351\),
since \(\binom{74}{2}=2701\). For \(m\ge1388\), add an isolated
vertex. This preserves \(e,r,b\), and \(2m\ge2776>\binom{75}{2}=2775\).
The remaining order-74 window is \(1351\le m\le1387\).

The block pruning and initial joint-opening bounds retain 1,779
profiles in this window. The initial transfer reduces the count
to 1,562 and the ambient-palette comparisons exclude nine more.
Each of the resulting 1,553 profiles has the initial upper
bounds on the opening counts recorded in the proof archive.

The [continuation archive](palette-transfer/orders73-75/README.md#continued-order-74-check)
contains the rational comparisons that exclude these profiles.
It reprices the [simultaneous four-edge request](palette-transfer/saturation-next-slice.md#excluding-partners-by-a-simultaneous-triangle-exchange)
for order 74, tests all pairs of sides of an intact triangle, and
conditions the witness cap on four fixed positions. The sharper
clique packing calculation uses collisions outside an embedded
subsystem to reduce the available palettes. Each comparison
concerns one stage of a common opening history.

Run the archive checks from the ongoing-research directory. The
aggregate check compares the exact profile sets with the inherited
window and the individual replay outputs.

~~~console
python -B palette-transfer/orders73-75/ambient/check_74_scope.py
~~~

The cut-lifting corollary follows from Lemma 4 of the
[preprint](https://doi.org/10.5281/zenodo.25457087). The explicit
order-74 result uses a written proof and exact certificates.
