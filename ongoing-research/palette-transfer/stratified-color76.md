# Stratified color-class cuts

Fix a proper coloring in at most an even number \(k\) of colors, and pad by
empty classes. Injectively assign its classes the \(k\) strata of the unit
interval by a uniform random permutation. In each stratum draw an independent
uniform point. If the prescribed sign mean of a vertex is \(a\), give it
positive sign when the point of its class is below \(p=(1+a)/2\).

Write \(s_i(p)=\max(0,\min(1,kp-i))\), for \(0\le i<k\). For two vertices in
different classes, with prescribed means \(a,b\) and thresholds \(p,q\), the
expected product is
\[
 ab-\frac{4}{k-1}\left(\frac1k\sum_i s_i(p)s_i(q)-pq\right).
\]
Indeed, the probability of two positive signs is
\([k^2pq-\sum_i s_i(p)s_i(q)]/[k(k-1)]\), by summing over distinct strata.
The summands in
\[
 k\min(p,q)-\sum_i s_i(p)s_i(q)
 =\sum_i\bigl(\min(s_i(p),s_i(q))-s_i(p)s_i(q)\bigr)
\]
can be nonzero only if both thresholds are in the same stratum. If their
fractional positions inside that stratum are \(x,y\), the sum is
\(\min(x,y)-xy\). This gives the alternative expression
\[
 ab-\frac{1-|a-b|-ab}{k-1}
 +\frac{4\,[\min(x,y)-xy]}{k(k-1)},
\]
taking the last term as zero when the thresholds lie in different strata.

The construction applies to root-dependent means after conditioning on the
roots, as does the existing paired construction. A valid cut bound must
satisfy both tests. For example when \(k=48\) and \(a=b=-1/2\), both
thresholds lie on stratum boundaries. The correction from \(ab\) is
\(3/(4\cdot47)\), compared with \(1/(4\cdot47)\) for paired classes.
The paired construction can give the stronger bound for means on opposite
sides of zero.

With integer means in thousandths, the exact product times
\((k-1)10^6\) is an integer plus a rational with denominator \(k\).
Rounding that expression up yields an upper bound on the product, hence a
lower bound on the cut gain. This gives a rational five-position cut test.

## Pairing only the vertices with nondeterministic signs

Fix two roots and a prescribed mean \(a_v\) for each vertex. Let
\(X=\{v:|a_v|<1\}\) and \(M=|X|\). The edges with an endpoint outside
\(X\) have deterministic sign at that endpoint, so their expected sign product
is exactly the product of their means. Color \(K[X]\) with at most
\(h=\min(k,2\lceil M/2\rceil)\) colors and use paired color classes there.
For \(M\ge2\) this gives the factor \(1/(h-1)\) on the paired correction.
In particular,
\[
 \frac1{h-1}
 \ge\frac1{k-1}+\frac{k-M-1}{(k-1)^2}.
\]
To see this, use the tangent inequality for \(1/t\) at \(t=k-1\)
and then \(h\le M+1\). Cases with \(M<2\) have zero paired correction
on every edge.

For an edge \(uv\), the quantity
\(C_{uv}=1+a_u a_v-|a_u+a_v|\) is nonnegative and is zero whenever
one sign is deterministic. Therefore the expected product on every edge is
at most
\[
 a_u a_v-\frac{C_{uv}}{k-1}
 -\frac{(k-M-1)C_{uv}}{(k-1)^2}.
\]
The weaker term when \(M\) is large can be avoided by using the existing
fixed-palette cut as a separate test. Conditional on the roots, averaging
\(M C_{uv}\) uses one additional vertex with the same two roots. Thus
averaging the last expression fits in five positions, including exact
coincidence corrections. This is a valid additional inequality for all the
histories. Its effect on the unresolved profiles has yet to be certified.
