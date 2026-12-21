# Fewer color classes in the cut inequalities

The [cut construction](DESCENSO97.md) pairs independent color classes before assigning sides. With an even number $k$ of classes, its expected product on an edge whose endpoint means are $a,b\in[-1,1]$ is
$$
 \Phi_k(a,b)=ab-\frac{1+ab-|a+b|}{k-1}.
$$
An empty class can be added when the available coloring uses an odd number of colors. To use a smaller denominator, one needs an upper bound on the chromatic number of the original graph. Any graph used in an opening test has a subset of its physical edges, so the coloring also works there.

## A bound from triangle packings in critical subgraphs

Let $J$ have order $n$, edge count $e$, and packing number $r$. If $J$ is not $k$-colorable, it has an induced subgraph $U$ that is minimal with that property. Every vertex in $U$ has at least $k$ neighbors in $U$, since otherwise a coloring of its deletion would extend. Write $h=|U|$. Necessarily
$$
 k+1\le h\le\min(n,\lfloor 2e/k\rfloor).
$$
The graph $U$ has a spanning subgraph with exactly $\lceil hk/2\rceil$ edges. We give a lower bound on the packing number of any graph with these parameters.

Let $f=\binom h2-\lceil hk/2\rceil$, and write $2f=ha+b$ with $0\le b<h$. The number of pairs of missing edges with a common endpoint is at least $(h-b)\binom a2+b\binom{a+1}2$, by balancing their degrees. Subtract from $\binom h3$ all triples containing a missing edge, counting them first with multiplicity. A triple with two missing edges restores one unit in this count, and one with three restores two. This restoration is at least two thirds of the total number of pairs of missing edges with a common endpoint. The number of triangles is therefore at least
$$
 t_h=\max\left(0,\binom h3-f(h-2)
 +\left\lceil\frac{2}{3}\left((h-b)\binom a2+b\binom{a+1}2\right)\right\rceil\right).
$$

The complete graph on the labels modulo $h$ has an edge-disjoint packing using all triples of distinct labels summing to zero. Each pair lies in one such triangle unless the third label would repeat an end. The failed unordered pairs are precisely $\{x,-2x\}$ with $3x\ne0$. These pairs are distinct, since repetition in the opposite orientation would imply $3x=0$. Thus the packing has size
$$
 p_h=\frac{1}{3}\left(\binom h2-h+\gcd(h,3)\right).
$$
Uniformly permute this packing. Each of its triples is a triangle of the spanning subgraph with probability at least $t_h/\binom h3$. The surviving triples are edge-disjoint. Hence
$$
 \left\lceil \frac{p_h t_h}{\binom h3}\right\rceil>r
 \quad\text{for every }k+1\le h\le\min(n,\lfloor2e/k\rfloor)
$$
suffices for $k$ colors. This test uses just the order, edge count, and packing number. It does not enumerate critical graphs.

The largest relevant $e,r$ for each order in the [opening window](WINDOW86.md) give the following bounds. The same test at an individual pair $(e,r)$ can give fewer colors.

| Order | 80 | 81 | 82 | 83 | 84 | 85 | 86 | 87 | 88 | 89 | 90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Colors | 62 | 62 | 63 | 64 | 65 | 65 | 66 | 67 | 68 | 68 | 69 |
| Even number of classes for pairing | 62 | 62 | 64 | 64 | 66 | 66 | 66 | 68 | 68 | 68 | 70 |

The [integer checker](colors_critical.py) verifies the table. The cut comparisons must use the resulting denominator in both the root cut and the tests on packed pieces. Conditional squares retain ordinary products. The new color bounds on their own make no claim about the outcome of the remaining comparisons at 85 and 84.
