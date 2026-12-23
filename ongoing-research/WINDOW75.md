# Bipartization from order 75

Let \(J\) be a finite simple graph on \(n\) vertices. Write \(e\) for its
edge count, \(r\) for its maximum number of edge-disjoint triangles, and
\(b\) for the minimum number of edges whose deletion makes it bipartite.
The sufficient bound is
\[
 n\ge75,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r.
\]

The [order-76 theorem](WINDOW76.md) covers \(n\ge76\). Put \(m=e-r\)
at \(n=75\). The hypothesis gives \(m\ge1388\). If \(m\ge1426\),
adjoin an isolated vertex. The three quantities \(e,r,b\) are preserved
and \(2m\ge2852>\binom{76}2=2850\). It suffices to check
\(1388\le m\le1425\) at order 75.

Within this window the block pruning and preliminary polarization leave
6,923 profiles. Repricing the earlier cuts leaves 1,517 profiles.
The subsystem palettes reduce that set to 1,145 profiles with the same
initial upper bounds on the opening counts. The next transfer and its
two refinements bring this count to 1,003. The
[profile archive](palette-transfer/orders73-75/README.md#continued-order-75-check)
excludes those profiles by testing compatible opening counts in every
round. It contains the exact integer and rational comparisons and
their individual replay outputs.

A new comparison uses the [simultaneous exchange](palette-transfer/saturation-next-slice.md#excluding-partners-by-a-simultaneous-triangle-exchange)
to exclude candidate partners of an intact packing edge. The four
sides of two proposed replacements form a simple path in the free
graph. Reserving that path permits both replacements at once,
contradicting maximal size. Counting admissible partners gives a
five-position inequality with zero correction at the terminal stage.

From the ongoing-research directory, the aggregate scope check is

~~~console
python -B palette-transfer/orders73-75/ambient/check_75_scope.py
~~~

The [archive index](palette-transfer/orders73-75/README.md) gives the
commands to replay the individual certificates and the opening-count
reductions. The split-graph corollary follows from Lemma 4 of the
[preprint](https://doi.org/10.5281/zenodo.25457087). The explicit
order-75 result uses a written proof with exact certificates.
