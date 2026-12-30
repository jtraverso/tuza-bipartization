# Reducing the degree-eight case at 110 edges

Suppose $J$ has 19 vertices, 110 edges, packing number 24, and minimum degree eight, and every cut has at most 61 crossing edges. We reduce the remaining complement partitions from the [110-edge analysis](ORDER19-110-EDGES.md). That analysis gives $\alpha(J)\le4$ and rules out a matching of size nine in the complement.

A degree-eight vertex cannot have a perfect matching in its link. Otherwise delete the vertex and the four bases. The child has order 18, 98 edges, and packing number at most 20, so the [order-18 theorem](ORDER18.md) gives a cut of cost at most 40. Restoring the four bases and putting the vertex on its cheaper side costs at most eight more. This would give $b(J)\le48$.

## A twelve-clique

Suppose $Q$ is a twelve-vertex clique. Write $S=V(J)\setminus Q$, $s=e(J[S])$, and $w=e_J(S,Q)=44-s$. The degree sum on $S$ gives $s\ge12$. Every vertex of $S$ has at least two neighbors in $Q$, by minimum degree eight. There is a 20-triangle packing of $Q$ whose leave is a perfect matching. Any collection of disjoint pairs in $Q$ can be aligned with that leave.

For $s\ge16$, the [seven-vertex construction](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) gives at least four packed triangles in $S$. A pair of clique neighbors of any vertex of $S$ supplies the 25th triangle.

Suppose $12\le s\le15$, so $w\ge29$. Splitting $Q$ into two sets of six and flipping this division independently of a maximum cut of $J[S]$ gives
$$
36+\operatorname{MaxCut}(J[S])+w/2\le61.
$$
Consequently $b(J[S])\ge\lceil s/2\rceil-3\ge3$. If $J[S]$ had packing number at most one, then $s-\nu_3(J[S])\ge11$, and the order-seven case of the [small-order result](FINITE-WINDOW.md) would give $b(J[S])\le2$. Thus $S$ contains two packed triangles. Three distinct vertices of $S$ with disjoint pairs of neighbors in $Q$ would supply the other three triangles needed.

Choose $x\in S$ with the largest neighborhood $L_x$ in $Q$. If $|L_x|\ge6$, any two other vertices of $S$ with disjoint pairs can be joined by a third pair from $L_x$. If there are no two such vertices, their six neighborhoods all have size at most three. A set of size at least four would give a pair disjoint from any pair in another neighborhood. Thus those six vertices each have at least five neighbors in $S$. The sum of their degrees in $S$ is $2s-d_{J[S]}(x)\le30$. Equality is forced, so $x$ has no neighbors in $S$ and the six others form a clique with four packed triangles. A single pair from $L_x$ now suffices.

If $|L_x|\le5$, then $w\ge29$ forces $|L_x|=5$ and at least two other vertices with at least four neighbors in $Q$. Suppose a vertex $y\in S$ has a neighbor outside $L_x$. Choose a third vertex with at least four neighbors. The three neighbor sets each have size at least two, pairwise unions have size at least four, and their total union has size at least six. Hall's theorem applied to two slots for each of the three vertices supplies three disjoint pairs. In the remaining case all the neighborhoods are contained in $L_x$. The cut putting just $L_x$ on one side has size $35+w\ge64$. This completes the exclusion of a twelve-clique.

## Two universal vertices

Suppose $J$ has two universal vertices, and let $W$ be the other 17 vertices. It has 75 edges and minimum degree at least six. If the complement of $J[W]$ has a matching of size eight, use the [eight-pair cut proof](ORDER19-110-DEGREE10.md#two-universal-vertices). The exposed degree $d$ in $J[W]$ can now be six or seven as well. The same odd-degree mean excludes seven, and for six the three-set deficits sum to two. Their parity forces every pair degree to be odd, while the incident-deficit formula bounds each degree by 17. This is incompatible with total degree 138.

Otherwise take a Tutte–Berge separator of size $a$ in $\overline{J[W]}$ and $a+3$ odd groups. For any division of these groups of sizes $x,y$, place the separator at random and either split the two universal vertices or place both on the smaller group side. The two choices give the lower bound
$$
xy+\max\{18,2\max(x,y)+a\}+\frac{6a-\binom a2}{2}
$$
for the best cut. The complement has maximum degree at most ten and 61 edges. The exact separator comparison retains three possibilities:
$$
 (a,\text{group sizes})=(0,(1,1,15)),\quad(6,(1^8,3)),\quad(7,(1^{10})).
$$
The first gives two further universal vertices in $J$. A degree-eight vertex with four universal neighbors has a perfect link matching by pairing them with its four other neighbors. In the second case $J$ contains a thirteen-clique with holes confined to a triple. Place that triple in a block of the [thirteen-vertex decomposition](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) and discard the block, leaving 25 triangles. In the last case the ten singletons and the two original universal vertices form a twelve-clique as above. All three cases are excluded.

## Further parent partitions

The partition of $\overline J$ into groups of sizes $(1,3,15)$ gives a cut of size 60 by separating the group of size 15. If all vertices of the group had internal degree at most five, its edge count would be at most 37. In fact it has at least $110-60-6=44$. Flipping a vertex with internal degree at least six gains at least two.

For separator size two with groups $(1,1,1,1,13)$, let $S$ be the separator, $W$ the group of size 13, $U$ the four singletons, and $E=e_J(S,W)$. The cut separating $W$ has size $52+E$, so $E\le9$. If $E=9$, then $e(J[W])\ge43-E$, and the sum of the cut gains over vertices of $W$ is $2e(J[W])-52-E\ge34-3E>0$. A single flip then gives a larger cut. For $E\le8$ the minimum degrees of $S$ imply $e_J(S,U)\ge14-E\ge6$. At most two of the eight edges between $S$ and $U$ are missing, so at least two vertices of $U$ are universal. The preceding argument applies.

For separator size one with groups $(1,1,1,15)$, let $z$ be the separator, $U$ the three singletons, and $W$ the group of size 15. A degree-eight vertex in $W$ would have five neighbors in addition to $U$. Those five contain an edge by $\alpha(J)\le4$. Pair the remaining three with $U$ to get a perfect link matching. Thus $z$ has degree eight. If $z$ sees two vertices in $U$, there are two universal vertices. If it sees exactly one, set $X=N(z)\cap W$, $Y=W\setminus X$ and $E=e_J(X,Y)$. A three-edge matching in $J[X]$ would complete the link, so the [matching bound](DEGREE-SUPPORT.md#2-keeping-the-possible-degrees-throughout-the-induction) gives $e(J[X])\le11$. Now $e(J[W])=54$ and the cut around $X$ gives $28+E\le61$. Moving four uniform vertices of $Y$ to the side of $X$ gives an expected crossing count of at least
$$
40+\frac E2+\frac47e(J[Y])\ge40+\frac47\cdot43-\frac{33}{14}>61.
$$
It remains to consider $z$ with no neighbor in $U$. Now $|X|=8$, $|Y|=7$, and the analogous cut formed by moving three uniform vertices of $Y$ gives
$$
41+\tfrac47\bigl(e_J(X,Y)+e(J[Y])\bigr)=41+\tfrac47(54-e(J[X])).
$$
If $e(J[X])\le17$, this exceeds 61. Also $J[X]$ has no perfect matching, since $X$ is the link of $z$. A Tutte–Berge separator of size $a$ in $J[X]$ gives $a+2$ odd groups. For $a=1,2$, the maximum possible numbers of edges over such partitions are 17 and 16, respectively. For $a=3$ the partition has five singleton groups, contradicting $\alpha(J)\le4$. Thus $a=0$, and at least 18 edges force the groups $(1,7)$. In particular, the link of $z$ has one isolated vertex and between 18 and 21 edges on its other seven vertices.

Write $x$ for the isolated link vertex and $T=X\setminus\{x\}$. Put $U$ and $z$ on the first side and $x$ on the second. Independently choose one vertex of $T$ and four vertices of $Y$ for the first side. The edges with an endpoint in $U\cup\{z\}$ contribute 37 crossings. Edges in $T$ cross with probability $2/7$. Edges in $Y$ and from $x$ to $Y$ cross with probability $4/7$. Edges between $T$ and $Y$ cross with probability $27/49$. All $54-e(J[T])$ edges of $J[W]$ outside $T$ are of the last two kinds. The expected cut is therefore at least
$$
37+\tfrac27 e(J[T])+\tfrac{27}{49}(54-e(J[T]))
\ge37+6+\tfrac{27}{49}\cdot33>61.
$$
This excludes the separator of size one.

## Separators of size six

For group sizes $(1^7,3,3)$, the thirteen vertices off the separator form a clique with holes within two disjoint triples. The [thirteen-vertex decomposition](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) contains disjoint blocks, for instance $\{0,1,4\}$ and $\{2,3,6\}$. Align them with the two triples and discard them to retain 24 triangles. With at most six holes, at most 38 edges meet the separator. The degree sum of the separator is at least 48, so it induces at least ten edges. It contains a triangle by Mantel's theorem, giving 25 in total.

For group sizes $(1^8,5)$, write $U$ for the eight singletons, $W$ for the five-vertex group, and $S$ for the separator. Put $z=e(J[W])$ and $s=e(J[S])$. There are $42-z-s$ edges from $S$ to the other groups, and the degree sum bound gives $s\ge6+z$. Put all of $W$, one uniform vertex of $U$, and three uniform vertices of $S$ on one side. The expected cut has size
$$
42+\tfrac12(42-z-s)+\tfrac35 s=63-z/2+s/10.
$$
If $z\le5$, this is at least $63+3/5-2z/5>61$. For $z=6$, four edges are missing on the five vertices of $W$. Two of them meet at a vertex and can be aligned with edges of a single block in the thirteen-vertex decomposition. At most three blocks need to be discarded, leaving at least 23 triangles off the separator. Now $s\ge12$, which guarantees two packed triangles on six vertices. To see this, remove any triangle and apply Mantel's theorem. If there is no second triangle, equality in Mantel forces the leave to be $K_{3,3}$ and the removed triangle to lie in one part. Two of its sides with different anchors across the bipartition then give two packed triangles instead. Finally, for $z\ge7$, at most three edges are missing on $W$. If there are three, two must meet, so at most two blocks need to be discarded. The resulting 24 triangles extend by any triangle in $S$.

## Separators of sizes seven and eight

At size seven, let $W$ be the group of size three and $S$ the separator. If $J[W]$ is complete, the twelve vertices off the separator form a clique. Otherwise the [nineteen-triangle construction](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) applies to those twelve vertices. When $e(J[S])\ge18$, there are five triangles in $S$. There are at least $47-2-21=24$ edges from $S$ to its complement. At most 21 end in $W$, so a vertex of $S$ has a neighbor outside $W$ and at least two neighbors across in total. Its base can be aligned with one pair of the leave outside $S$, giving a 25th triangle. Only $e(J[W])\le2$ and $e(J[S])\le17$ remain at this separator size.

At size eight, let $A$ be the eleven-clique, $B$ the separator, and $z=e(J[B])$. The [clique packing proof](ORDER19-110-EDGES.md#the-eleven-vertex-clique) for $z\ge24$ did not use minimum degree nine, so it still applies. For $20\le z\le23$, the crossing graph has $w=55-z\ge32$ edges. Each vertex of $B$ has at least one crossing neighbor. Remove the $k$ vertices of $B$ having exactly one such neighbor. The [six-edge path bound](ORDER19-110-EDGES.md#the-case-with-no-such-path) applies with the remaining $8-k$ vertices and eleven possible neighbors. Adding back the $k$ edges, the bounds for $k=0,1,\ldots,8$ are $34,32,30,28,26,25,28,18,8$. These are integer evaluations of the same recursion.

If $w\ge33$, either the path exists or $k=0$ and the previous no-path packing argument applies. If $w=32$ and $k=1$, the recursion permits only the branch with a maximum-degree vertex of degree eight, one touching vertex of degree eight, and no further neighbors of the touching vertex outside their common support. The five other positive-degree vertices of the pruned side must supply 15 edges on the three remaining vertices of $A$. They therefore all see that triple. Five new triangles can be reserved as in the no-path argument, using three different vertices on the triple and one each on two disjoint pairs in the support of size eight. The case $w=32$ with $k=0$ is already covered by the same no-path argument, and $k\ge2$ forces the path. At $z=20$ the existing check gives either the cut contradiction in $B$ or five triangles there. For $21\le z\le23$ it gives five triangles. This extends the exclusion to every $z\ge20$. The degree bound $55+z\ge64$ leaves $9\le z\le19$ at separator size eight.
