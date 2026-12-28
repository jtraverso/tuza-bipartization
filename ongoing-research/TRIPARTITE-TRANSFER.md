# A finite packing test from tripartite decompositions

Let $J$ be a finite simple graph, $e=e(J)$, $r=\nu_3(J)$ its maximum number of edge-disjoint triangles, and $b(J)$ the minimum internal cost of a cut. We study $2(e-r)>\binom n2\Rightarrow b(J)\le2r$. At $n=19$, $r=14$, both $e=100$ and $101$ remain open. To exclude a proposed packing number of fourteen it suffices to construct fifteen edge-disjoint triangles.

## What the fractional result supplies

Qingyong Liu's [preprint](https://doi.org/10.5281/zenodo.25649775) and [source at revision 99ee6fc](https://github.com/thriller1982/fractional-tripartite-triangles/blob/99ee6fcb5126121c02a39c4e3cf370cc9ad32986/fractional-tripartite-triangles.tex#L40-L76) treat a tripartite graph with $m$ vertices per part. Each vertex must have equal degrees into the other two parts, of size at least $3m/4$. The conclusion assigns nonnegative weights to triangles with total load one on each edge. The integral transfer in the preprint requires positive slack and sufficiently large part size.

The [intermediate Lean statement](https://github.com/thriller1982/fractional-tripartite-triangles/blob/99ee6fcb5126121c02a39c4e3cf370cc9ad32986/Lean/Tripartite/CirculationProof.lean#L19-L25) is useful in its own right. With the three pairs oriented cyclically, local balance and
$$
 3k_{uv}\ge 2\max(D_u,D_v)
$$
suffice on every edge, where $D$ denotes the common partite degree and $k$ counts triangle completions. The proof controls the load on edges where the optimizing circulation vanishes, then sums against the cubic derivative of a quartic penalty. The partite minimum degree is used to obtain the displayed local inequality. The [project's verification report](https://github.com/thriller1982/fractional-tripartite-triangles/blob/99ee6fcb5126121c02a39c4e3cf370cc9ad32986/Lean/VERIFICATION.md) concerns Liu's formalization. No Lean replay or formal verification of the arguments below is claimed here.

There is a precise obstruction to using three copies of $J$ directly. Put a copy of each vertex in each part, joining two copies in different parts exactly when their originals are adjacent. Balance is automatic. For $m=19$ the partite minimum would have to be at least 15, whereas $\delta(J)\le\lfloor2e/19\rfloor=10$. Even the local sufficient condition cannot hold everywhere in these profiles. A fractional decomposition of the copy graph projects to one of $J$ by summing the weights of the six lifts of each triangle and dividing by six. Each physical edge has six lifts, each covered once. Hence $\nu_3^*(J)=e/3>28$, contrary to [Krivelevich's bound](https://www.math.tau.ac.il/~krivelev/2.pdf#page=4) $\nu_3^*(J)\le2r$. This argument applies whenever $e>6r$. The unused graph of a maximum packing is itself triangle-free and provides no triangle completions on any of its edges.

## Independent rounding at the anchors

Take **disjoint** vertex sets $A,B,C$ of $J$. Use only transversal triangles and let $\phi$ be any fractional packing on them, with load at most one per edge. Put $\lambda_{ab}=\sum_{c\in C}\phi_{abc}$, extending by zero outside triangles. There is an integral packing of at least
$$
 \left\lceil\sum_{ab\in E(A,B)}
 \left(1-\prod_{c\in C}(1-\phi_{abc})\right)\right\rceil
 \tag{1}
$$
transversal triangles.

For each $c$, the matrix $(\phi_{abc})_{a,b}$ is a fractional bipartite matching by the capacities on $ac$ and $bc$. Decompose it as a convex combination of matchings by integrality of the bipartite matching polytope. Draw one independently at each $c$. All radial edges are respected. For each base $ab$ used multiple times keep only one triangle. Independence gives the probability in (1) of retaining that base. Linearity of expectation proves the assertion.

For a fractional decomposition let $k_{ab}$ count completions of $ab$. The arithmetic-geometric mean inequality bounds its contribution from below by $1-(1-1/k_{ab})^{k_{ab}}$ since $\lambda_{ab}=1$. In particular with $m$ vertices per part the bound is at least
$$
 \left\lceil |E(A,B)|\, [1-(1-1/m)^m]\right\rceil .
$$
At $m=5$ and 20 bases this uniform estimate gives only 14. The next construction removes this loss at the local target.

## Aligning the missing pairs

Let $|A|=|B|=|C|=m$ be odd, and let $M$ count missing cross pairs in the three rectangles. Suppose $s$ vertex-disjoint transversal triples of positions each contain at least two missing pairs. Then at least
$$
 m^2-M+s \tag{2}
$$
edge-disjoint transversal triangles exist.

Label each part separately by $\mathbb Z/m\mathbb Z$ so that the three positions in each selected triple have the same label. In the complete tripartite graph use $a+b=2c$ on labels. Every cross pair occurs once because two is invertible. The selected triples occur on the diagonal. Discard every triangle containing a missing pair. The count $M$ charges each discarded triangle at least once and each selected diagonal at least twice. This proves (2).

For $m=5$, if every vertex misses at most one vertex in each opposite part, the missing pairs in $A,B$ and $A,C$ are matchings. Extend each to a bijection, then label the corresponding positions alike. All missing pairs of these two rectangles lie in just five diagonal positions. The third rectangle destroys at most five more triangles. Thus **at least fifteen** survive. In fact the third rectangle only needs at least 20 edges, without individual degree conditions there. Local balance is unnecessary.

For every $m\ge6$ with minimum partite degree $D\ge\lceil3m/4\rceil$, take a cyclic Latin square and randomly relabel the three parts independently. Each $AB$ edge has at least $2D-m$ completions and its assigned third point is uniform. The expected number retained is at least $D(2D-m)$, hence at least 20 for $m=6,7$ and at least $3m^2/8\ge24$ for $m\ge8$.

Consequently either order-19 profile at $r=14$ excludes even a **subgraph** on three disjoint five-vertex sets satisfying the two matching conditions and the third edge count above. More generally, for any order one can add every triangle of a packing using no edges of the three rectangles to the lower bounds just proved. One cannot add a preexisting packing that uses those edges. These are sufficient tests, not assertions that the density hypothesis forces these rectangles.

## Relevance to the last cut

In the [three-to-one distribution](PASCH-CUT.md) it is more useful to reserve the triangle on the three intersections first. The [resulting assignment problem](INTERSECTION-SLOTS.md) has an integral bipartite formulation. That local reduction is separate from Liu's theorem. It works without a partite degree assumption.
