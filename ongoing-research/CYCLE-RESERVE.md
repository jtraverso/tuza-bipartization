# Extending a cycle reserve to larger cliques

**Theorem.** Let $J$ contain a clique $P$ of order $m=6\cdot2^j-1$, $j\ge0$. Let $A$ be a disjoint set of $q\ge4$ vertices. If $e_J(A,P)\ge m+3q-4$, then
$$
 \nu_3(J)\ \ge\ \frac{\binom m2-4}{3}+3+\nu_3(J[A]).
$$
The result is local: additional vertices and edges are unrestricted. In particular one may keep any prescribed packing inside $A$.

**Proof.** For $m=5$ use two triangles sharing a vertex, leaving a four-cycle. To pass from $m$ to $2m+1$, partition the edges on the new $m+1$ vertices into $m$ perfect matchings. Label the new vertices by $\{\infty\}\cup\mathbb Z_m$ and use $\infty i$ and the pairs $i-t,i+t$ for $1\le t\le(m-1)/2$ in matching $i$. Every finite pair has a unique midpoint since $m$ is odd. Assign each matching to a different old vertex as anchor. This uses every new edge and leaves the old four-cycle available. Relabeling allows us to prescribe any four-cycle.

The [path argument](ORDER18-TWENTY-ONE.md#3-eleven-singletons) applies with these two parameters. For completeness suppose there is no path of three bases whose consecutive anchors are different. There must be $l\ge1$ neighborhoods of size at least four in $P$, since there are more than $3q$ incidences. Each such neighborhood has at most one point in the union of the other neighborhoods of size at least three. Indeed, two points shared with a single other neighborhood give the middle base there and the two outer bases in the large neighborhood. Two points shared with different neighborhoods allow the large neighborhood to supply the middle base and the others to supply distinct outer endpoints, since each intersects the large one in just one point.

Thus at least $m+3q-4-3(q-l)-l=m-4+2l\ge m-2$ points belong exclusively to their own large neighborhood among neighborhoods of size at least three. There is no room for another neighborhood of size three. Counting again, at least $m+3q-4-2(q-l)-l=m+q-4+l>m$ such private points would be required. This proves the path exists. Complete it to the reserved cycle. Its three bases give three mixed triangles with no shared edges, even if the first and last anchors coincide. Add the clique packing and the prescribed packing inside $A$.

## A simultaneous exclusion in arbitrary orders

For $m=11$ the theorem supplies twenty triangles before using $J[A]$. For any integer $s\ge20$, the two inequalities
$$
 e_J(A,P)\ge 3q+7,\qquad
 e(J[A])\ge\lfloor q^2/4\rfloor+2(s-20)+1
$$
therefore rule out $\nu_3(J)\le s$. In particular the following are sufficient, with no minimum-degree condition. Here $A$ is the entire complement of the selected clique in the vertex set. Each row also holds for a subset $A$ of the same size in a larger graph.

| Order | $q$ | Crossing edges at least | Inside $A$ for $\nu_3\ge21$ | Inside $A$ for $\nu_3\ge22$ |
|---:|---:|---:|---:|---:|
| 18 | 7 | 28 | 13 | 15 |
| 19 | 8 | 31 | 17 | 19 |
| 20 | 9 | 34 | 21 | 23 |
| 21 | 10 | 37 | 26 | 28 |

For the numerical implication, the elementary inequality $e(F)-2\nu_3(F)\le\lfloor q^2/4\rfloor$ follows by induction. Remove a vertex of minimum degree $d$. If $d>\lfloor q/2\rfloor$, its neighborhood has minimum degree at least $2d-q$. A maximal matching there has at least $d-\lfloor q/2\rfloor$ edges: any unmatched vertex sees only matched vertices, and if all are matched the conclusion follows from $d\le q-1$. Remove this matching too and restore its edges as triangles through the deleted vertex. For smaller $d$ use the empty matching. The increase of edge count minus twice the packing guarantee is at most $\lfloor q/2\rfloor$, precisely the increase of $\lfloor q^2/4\rfloor$.

These are sufficient structural conditions. The order-18 proof also treats the two smaller internal edge counts 13 and 14 at packing target 22 using the extra hypotheses there. The table makes no assertion that every residual graph at a displayed order has the indicated partition.
