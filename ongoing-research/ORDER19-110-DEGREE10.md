# Closing minimum degree ten at 110 edges

Suppose $J$ has 19 vertices, 110 edges, minimum degree ten, and every cut has at most 61 crossing edges. The [complement reduction](ORDER19-110-EDGES.md#which-tutteberge-partitions-remain) leaves two cases after the eleven-clique case is excluded for packing number 24. They have either two universal vertices or three vertices universal off a one-vertex separator. The following cut arguments eliminate both.

## Two universal vertices

Let $W$ denote the graph on the other 17 vertices. It has 75 edges and minimum degree at least eight. The two universal vertices, placed on opposite sides, contribute 18 edges to every cut of $W$.

The complement of $W$ has a matching of size eight. Otherwise a Tutte–Berge separator of size $s$ gives $s+3$ odd groups on $17-s$ vertices, using the [odd-group construction](ORDER19-COMPLEMENT-RESERVES.md#finding-nine-pairs-in-the-complement). For the best subset product $C$ of those groups, we have $2C+8s-\binom{s}{2}\le86$, since the two universal vertices contribute 18 crossing edges. The complement has 61 edges and maximum degree eight. The integer comparison in the verifier gives no group sizes compatible with these bounds.

Let $v$ be the vertex exposed by this matching and $d$ its degree in $W$. The eight pairs give an eight-vertex weighted quotient $Q$ of total weight $m=75-d$. For a set $S$ of three pairs write $c_Q(S)$ for its crossing weight in $Q$. Put the two universal vertices on the side of the six vertices in $S$. If $v$ is on the other side, the universal vertices contribute 22 crossing edges. If $v$ is on the side of $S$, they contribute 20. The two bounds on the cut in $W$ therefore give $2c_Q(S)+d\le80$.

The mean crossing weight of a uniform three-set is $15m/28$. For odd $d$ this is $(19-d)/28$ above $\lfloor40-d/2\rfloor$. For $d=16$, the singleton $v$ is universal in $W$. Placing it with the six vertices in $S$ gives ten further crossing edges, so $c_Q(S)\le31$, below the mean $15\cdot59/28$. Both cases contradict the bound.

It remains to consider $d=8,10,12,14$. Put $k=40-d/2$ and let a three-set's deficit be $k-c_Q(S)$. The deficits are nonnegative integers and sum to $56k-30m=2(d-5)$. Let $D_i$ be the weighted degree of a pair class. The number of odd $D_i$ is even. If it is two, four, or six, then respectively 30, 28, or 26 of the 56 three-sets have odd crossing weights. In each of these cases at least 26 three-sets disagree with the parity of $k$, exceeding the total deficit budget. Thus all $D_i$ are even when $k$ is even and all are odd when $k$ is odd.

The sum of deficits over the three-sets containing a fixed class $i$ is
$$
21k-10m-5D_i=90-d/2-5D_i.
$$
This uses the fact that an edge incident to $i$ crosses 15 such cuts and any other edge crosses ten. At $d=8$ this gives $D_i\le17$, hence $D_i\le16$ by parity, contradicting the degree sum 134. At $d=14$ it gives $D_i\le16$, hence $D_i\le15$, contradicting the degree sum 122.

At $d=10$, the bounds on the incident deficit give $15\le D_i\le17$. The degrees are odd and their sum is 130, so three classes have degree 15 and five have degree 17. Each low class is incident to all the deficit. Every triple of high classes therefore has crossing weight 35 and its three internal weights sum to eight. At $d=12$, the same bounds give $14\le D_i\le16$ with even degrees and sum 126. Exactly one class has degree 14 and it is incident to all the deficit. Every triple of high classes has crossing weight 34 and its three internal weights sum to seven.

In a complete weighted graph on at least five vertices, if all triples have the same internal weight, all pair weights are equal. Compare the triples formed using each of two fixed vertices in turn and any two of the remaining vertices. The two differences in weights sum to zero for every such pair, forcing each difference to vanish. For integer pair weights the common internal weight must therefore be divisible by three. Eight and seven both contradict that condition.

## Three vertices universal off the separator

Write $U,W,z$ for the three singletons, the fifteen-vertex group, and the separator. If $z$ sees two vertices of $U$, the graph has two universal vertices and the preceding proof applies. Otherwise choose two vertices $U_2\subset U$, including the neighbor of $z$ in $U$ if it has one. Let $t\in\{1,2\}$ be the number of missing edges from $U_2$ to $z$. The third vertex of $U$ is nonadjacent to $z$.

The graph $J[W]$ has $62-d_J(z)$ edges and minimum degree at least six. Its complement has $43+d_J(z)$ edges and maximum degree at most eight. If the complement had no matching of size seven, use a separator of size $s$ and $s+3$ odd groups as above. For groups of total sizes $x,y$ on opposite sides, place all three vertices of $U$ on the side with fewer group vertices. Place the separator vertices randomly and choose the better side for $z$. The expected cut is at least
$$
xy+3\max(x,y)+\frac{9s-\binom{s}{2}+d_J(z)}{2}.
$$
The first two terms count the group edges and the edges from $U$ to the groups. The $9s$ uses degree at least six in $J[W]$ and three neighbors in $U$. The integer verifier excludes all group partitions compatible with this cut bound and the complement edge count for $10\le d_J(z)\le16$. Hence there is a seven-edge matching.

Pair $z$ with the third vertex of $U$, and use the seven pairs in $W$. This gives eight independent pairs in $J-U_2$, with one exposed vertex of degree $d$ there. Let $P$ be the pair containing $z$. The weighted quotient of pairs has total weight $75+t-d$, since the two removed vertices account for $35-t$ edges. The weighted degree $D_P$ is at least 24, from the 15 neighbors of the third vertex of $U$ and at least nine neighbors of $z$ in $J-U_2$.

Use the same two cuts for each three-set of pairs containing $P$. The missing edges from $U_2$ to $z$ are internal in both cuts, so again $2c_Q(S)+d\le80$. The sum of crossing weights over those 21 three-sets is $10(75+t-d)+5D_P$, by counting 15 cuts for each edge at $P$ and ten for every other edge. Its lower bound $870+10t-10d$ exceeds the upper bound $21(40-d/2)$.

This completes the minimum-degree-ten case. The integer comparisons can be reproduced with

    python verify-order19-110-edges.py
