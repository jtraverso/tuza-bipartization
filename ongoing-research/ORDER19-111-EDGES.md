# Closing 111 edges at packing number 24

Suppose $J$ has order 19, 111 edges, packing number 24, and $b(J)\ge49$. Every cut then has at most 62 crossing edges. The [profile list](order19-complement.txt) and the [degree-eleven proof](ORDER19-COMPLEMENT-RESERVES.md) reduce the remaining case to $\delta(J)=10$.

The [independent-set cut bound](ORDER19-INDEPENDENCE.md) gives $\alpha(J)\le4$. Its arithmetic is reproduced in the accompanying verifier. At order 18 we use the [established residual implication](ORDER18.md) $e(L)-\nu_3(L)\ge77\Rightarrow b(L)\le2\nu_3(L)$. It follows that no degree-ten vertex $v$ of $J$ has a perfect matching in its link. Otherwise delete $v$ and the five matching bases. The child has 96 edges and packing number at most 19, since its packings extend by the five reserved triangles through $v$. Its cut of cost at most 38 extends to $J$ at cost at most ten: five for the bases and five for $v$ on its cheaper side.

## A nine-edge matching in the complement

The nine pairs and the singleton give ten independent classes. The [parity and conditional-mean inequalities](ORDER19-COMPLEMENT-RESERVES.md#application-to-111-edges) make each class degree sum even. For any two classes of degree sums $D,D'$ and weight $w$ between them, $20\le D+D'-8w\le28$.

Let $d$ be the singleton degree. Its weights to the pairs are one or two, since $d\ge10$ and each pair has degree sum at least 20. Exactly $d-9$ of the weights are two. The pair degree sums are $20+2y_i$, where the nine nonnegative integers $y_i$ sum to $21-d/2$. The weights between pairs must be in $\{2,3,4\}$ because a weight at most one violates the upper bound.

The verifier lists the integer partitions for the $y_i$ and the assignments of the singleton weights, sorting the weights within equal degree sums. It fills the symmetric matrix under the conditional-mean and row-sum constraints. Only three matrices in this ordering pass all divisions into five color classes against five.

| Singleton degree | Pair degree sums | Cuts of size 62 with the singleton on the first side |
|---:|---|---:|
| 12 | $30,28,28,22,22,20,20,20,20$ | 105 |
| 12 | $28,28,28,22,22,22,20,20,20$ | 105 |
| 14 | $28,28,28,22,22,20,20,20,20$ | 105 |

Fix the first pair class. For a target class with $c_j$ vertices and weight $w_j$ to the pair, the first vertex of the pair has between $\max(0,w_j-c_j)$ and $\min(w_j,c_j)$ neighbors there. The second vertex has the complementary count. For every cut of size 62, each vertex must have at least half its degree across the cut, since flipping it otherwise increases the cut. The verifier tests all permissible divisions of this one row. None passes in any of the three matrices. The calculation uses class weights and one split row.

## A matching of size at most eight in the complement

Use the [Tutte–Berge partition](ORDER19-COMPLEMENT-RESERVES.md#finding-nine-pairs-in-the-complement) with degree bound 10 in $J$ and degree cap eight in its complement. The cut inequality is $2C+10s-\binom{s}{2}\le124$, and the complement has 60 edges. The integer comparison leaves five rows.

| Separator size $s$ | Group sizes outside the separator |
|---:|---|
| 0 | $1,1,17$ |
| 0 | $1,3,15$ |
| 1 | $1,1,1,15$ |
| 2 | $1,1,1,1,13$ |
| 8 | Eleven singletons |

For sizes $1,3,15$, put the 15-vertex group opposite the other four vertices. All 60 crossing pairs are present. Every vertex of the large group has at least six neighbors in that group. The large group contains two nonadjacent vertices, since a clique of size 15 together with the crossing edges would already have 165 edges. Flipping those two vertices adds at least four crossing edges.

For $s=2$, let $W$ be the group of size 13, $U$ the four singletons, and $S$ the separator. Each vertex of $S$ sees at least five vertices of $W$. The cut with $W$ on one side has size $52+e(S,W)$, so $e(S,W)=10$ and the cut has size 62. There is a vertex of $W$ with no neighbors in $S$. It has four crossing edges and degree at least ten. Flipping it improves the cut.

### Two universal vertices

For sizes $1,1,17$, the two singletons form a set $U$ of universal vertices. For any degree-ten vertex $v$ outside $U$, let $A=N_J(v)\setminus U$ and let $B$ be the other eight vertices outside $U\cup\{v\}$. A matching of size three in $J[A]$ extends to a perfect link matching by matching the two unused vertices to $U$. Thus the matching number in $J[A]$ is at most two. It is exactly two since a maximum matching leaves an independent set and $\alpha(J)\le4$. By the [equality case in the link deficiency](ORDER19-INDEPENDENCE.md#equality-in-the-link-deficiency), $J[A]$ is a disjoint union of four odd cliques. The sizes are $3,3,1,1$ or $5,1,1,1$.

Put $A$ opposite $B\cup\{v\}$ and split the universal vertices. The cut has $e(A,B)+26$ crossing edges, since the two universal vertices contribute 18 and $v$ sends eight edges into $A$. Thus $e(A,B)\le36$. A vertex in a clique of size $p$ in $A$ sends at least $8-p$ edges to $B$, by minimum degree and its three neighbors in $U\cup\{v\}$. Sizes $3,3,1,1$ require at least 44 edges. Sizes $5,1,1,1$ require at least 36, so equality holds.

Let $Q$ be the size-five clique in $A$. Every vertex $q\in Q$ has degree ten and sends exactly three edges to $B$. Apply the four-odd-clique conclusion to $N_J(q)\setminus U$. This set contains the five-clique $(Q\setminus\{q\})\cup\{v\}$, so its three vertices in $B$ must be isolated in the link. Therefore the three neighbors of each $q$ in $B$ are private to it within $Q$. Five disjoint triples cannot fit in $B$.

### Three vertices universal off the separator

For $s=1$, let $z$ be the separator, $U$ the three singletons, and $W$ the group of size 15. The clique $U$ is complete to $W$. Suppose $v\in W$ has degree ten. The seven vertices in $N_J(v)\setminus U$ have a matching of size at least two because their independence number is at most four. A graph of matching number at most one has all of its edges in a star or a triangle.

If $z$ is absent from the seven neighbors, match the three unused vertices to $U$ to complete the link matching. The same completion works if $z$ has a neighbor in $U$. If $z$ is one of the seven neighbors and has no neighbor in $U$, its at least ten neighbors in $W$ meet the six neighbors of $v$ in $W$. Thus $z$ has a neighbor among the seven link vertices. A matching of size two there can be chosen to cover $z$, by replacing the matching edge at one of its neighbors if needed. Match the three unused vertices, all in $W$, to $U$. This gives the forbidden perfect link matching.

No vertex of $W$ has degree ten, and no vertex in $U$ can have degree ten. Thus $d_J(z)=10$. Now $e(J[W])=111-48-10=53$, and the degree sum on $W$ is at most $106+45+10=161$. This contradicts the required $15\cdot11=165$.

### Eleven clique vertices

For $s=8$, the eleven singletons induce $K_{11}$ in $J$. Write $A$ for those vertices and $B$ for the other eight. Since $2e(J[B])+e(A,B)\ge80$ and $e(J[B])+e(A,B)=56$, at most four edges are missing in $J[B]$.

There are at least six edge-disjoint triangles in $J[B]$. A packing of eight in $K_8$ leaves a perfect matching. If two missing edges are disjoint, align them with the leave to lose at most two triangles. If at most three edges are missing, aligning any one missing edge also loses at most two. Four missing edges with matching number at most one form a star, and the other seven vertices give a $K_7$ with seven edge-disjoint triangles.

A packing of seventeen in $K_{11}$ leaves a four-cycle, since its four unused edges have even degrees. Two distinct vertices of $B$ each have at least three neighbors in $A$. Choose a different base pair for each. Any two distinct pairs can be placed in the four-cycle leave by relabeling. The two extra triangles use no edges of the clique packings, giving $\nu_3(J)\ge17+6+2=25$. The verifier checks the small clique packings directly.

The cases exhaust the complement. Together with the degree-eleven exclusion, this closes $(r,e)=(24,111)$. Reproduce the comparisons with

    python verify-order19-111-edges.py
