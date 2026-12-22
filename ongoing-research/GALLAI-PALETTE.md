# Smaller palettes from critical components

The [paired cut inequality](PALETTE.md) improves when fewer color
classes are available. The following estimate uses the structure of a
vertex-critical graph to bound its missing edges.

## A bound on the complement of a critical graph

Suppose a graph fails to be $k$-colorable. Choose a vertex-minimal
induced obstruction $H$ on $h$ vertices. Its chromatic number is $k+1$
and its minimum degree is at least $k$. Write $H$ as the join of the
graphs $H_i$ on the components of its complement. These graphs are
vertex-critical, since the chromatic numbers add under joins and
deleting any vertex lowers the chromatic number of $H$. Write $h_i$
and $k_i$ for their orders and chromatic numbers, and put
$d_i=h_i-k_i$. Gallai's theorem gives $h_i\ge2k_i-1$, or
$h_i\le2d_i+1$. The theorem in the vertex-critical form is
[Corollary 2 of Stehlík's proof](https://pagesperso.g-scop.grenoble-inp.fr/~stehlikm/papers/Ste03.pdf).

Every vertex of $H_i$ has degree at least $k_i-1$ in that factor.
The complement degree is thus at most $d_i$. All missing edges of
$H$ lie within its factors, so with $d=h-k-1=\sum_i d_i$,
$$
 \binom h2-e(H)
 \le \frac12\sum_i h_i d_i
 \le \frac12\sum_i d_i(2d_i+1)
 \le \frac12d(2d+1).
$$
The last inequality follows by iterating the identity
$(a+b)(2(a+b)+1)-a(2a+1)-b(2b+1)=4ab$.
The [Certo certificate](certo_gallai_defects.cert.json) verifies this
scalar step for nonnegative defect sizes through 80.

It follows that $H$ has at least
$$
 e_0(h,k)=\max\left(\left\lceil\frac{hk}{2}\right\rceil,
    \binom h2-\left\lfloor\frac{d(2d+1)}2\right\rfloor\right)
$$
edges. If this exceeds the graph's edge count, the proposed
obstruction order is impossible. Otherwise take a spanning subgraph
of $H$ with exactly $e_0(h,k)$ edges and use the
[triangle count and permuted clique packing](PALETTE.md) on it.
The resulting lower bound on its packing number gives another
way to exclude the obstruction order. Testing $k+1\le h\le n$
gives the following uniform even palettes over the opening windows.

| Order | 75 | 76 | 77 | 78 | 79 | 80 |
|---:|---:|---:|---:|---:|---:|---:|
| Even palette | 54 | 56 | 56 | 56 | 58 | 58 |

The uniform test uses the largest $m=e-r$ allowed by the isolated
vertex reduction and the largest $r$ allowed by the balanced-cut
inequality. The same calculation with the actual $(m,r)$ can
permit fewer colors.

## Exact evaluation at the smaller palette

In a cut test with an even palette of size $k$, replace the
denominator 73 in the correlated product by $k-1$. Carry out the
same replacement in the comparisons around a fixed triangle or
path, and keep the unmodified product in conditional squares.
The [example](gallai-cut-example.json.gz) uses 54 colors on a
threshold-twelve history at order 78. Its linear combination is
checked directly by the arithmetic verifier.

~~~console
python -B check_gallai_palette.py
certo verify certo_gallai_defects.cert.json --spec certo_gallai_defects.py --expect sign --complete
~~~
