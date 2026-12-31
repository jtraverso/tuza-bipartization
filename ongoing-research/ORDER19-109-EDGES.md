# Complement partitions at packing number 23

Let $J$ be a remaining graph on 19 vertices with 109 edges and packing number 23. Every cut has size at most 62. The [independence bounds](ORDER19-INDEPENDENCE.md) give $\alpha(J)\le6,5,5,4$ for minimum degrees $8,9,10,11$, respectively. The 110-edge pair at packing number 23 has only minimum degree 11 left, and every cut there has size at most 63.

## Two constraints common to the two pairs

Both pairs require at least nine colors. If there is a coloring with at most eight classes, pad with empty classes and split the eight classes uniformly into two sets of four. Each edge crosses with probability $4/7$. At 109 edges the mean $436/7$ exceeds 62. At 110 edges the sum of the deficits from 63 over the 70 class subsets is ten. A cut has the parity of the sum of the degrees of its four classes. If the number of odd class degrees is $0,2,4,6,8$, the number of even cuts is $70,30,38,30,70$, respectively. Every even cut contributes at least one to the deficit, a contradiction.

In particular, the complement cannot have three disjoint triangles whose deletion leaves a perfect matching. Their three triples and five pairs would give eight independent classes. Nor can the complement be bipartite. Its two sides then give cliques in $J$. If the smaller side has at most six vertices, the larger contains a $K_{13}$, whose triangle decomposition has 26 blocks. For side sizes $7,12$ the two clique packings give $7+20$ triangles. For $8,11$ they give $8+17$. For $9,10$ each clique contains a $K_9$ with twelve blocks. The clique constructions here use the [prime cyclic 13-point decomposition](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator), the [small clique packings](ORDER19-111-EDGES.md#eleven-clique-vertices), and the twelve lines of the affine plane on nine points.

## Tutte–Berge partitions

Write $d=\delta(J)$ and $e=e(J)$. If $\overline J$ has no nine-edge matching, the [Tutte–Berge reduction](ORDER19-COMPLEMENT-RESERVES.md#finding-nine-pairs-in-the-complement) gives a separator of size $a$ and $a+3$ odd groups. Let $C$ be the largest product of sizes of two complementary unions of those groups. The necessary cut and edge conditions are
$$
2C+ad-\binom a2\le 2(e-47),\qquad
171-e\le \min\left\{a(18-d)+\sum_i\left\lfloor\frac{p_i\min(18-d,p_i-1)}2\right\rfloor,
\left\lfloor\frac{a(18-d)+\sum_i p_i\min(18-d,p_i+a-1)}2\right\rfloor\right\}.
$$
The integer comparison gives no partition at $d=11$, for either edge count. At 109 edges it gives the following partitions.

| Separator | Odd groups | Minimum degrees retained |
|---:|---|---|
| 0 | $1,1,17$ or $1,3,15$ | 8, 9, 10 |
| 1 | $1,1,1,15$ | 8, 9, 10 |
| 2 | $1,1,1,1,13$ | 8, 9, 10 |
| 6 | $1^8,5$ | 8, 9 |
| 6 | $1^7,3,3$ | 8 |
| 7 | $1^9,3$ | 8, 9 |
| 8 | $1^{11}$ | 8, 9, 10 |

At a vertex of degree eight or nine, a matching of four in its link is impossible. Deleting the vertex and its four bases leaves an order-18 graph with packing number at most 19 and at least 96 edges. The [order-18 implication](ORDER18.md) supplies a cut of cost at most 38. Restoring the bases and placing the vertex costs at most eight more.

### Two universal vertices

For groups $(1,1,17)$ the two singletons are universal. The other graph $W$ has 17 vertices and 74 edges.

At $d=8$, let $v$ have degree six in $W$, let $A=N_W(v)$, and let $B$ be the ten other vertices of $W$. Put $t=e(W[A])$ and $E=e_W(A,B)$. Two disjoint edges in $W[A]$, together with matches to the two universal vertices, would give a perfect link at $v$. Thus $t\le5$. Putting $A$ opposite the rest of $W$ and placing both universal vertices on the side of $A$ gives $E+28\le62$.

Choose five uniform vertices of $B$ to join $A$, and put both universal vertices opposite this enlarged side. The expectation is
$$
28+\tfrac12 E+\tfrac59(68-t-E).
$$
For $t\le3$ this exceeds 62 even at $E=34$. If $t=4$ or 5, the edges of $W[A]$ form a star. Move its center to the side of $v$, leaving five vertices of $A$ on the first side, and again move five uniform vertices of $B$ to join them. Put both universal vertices opposite the first side. The expectation is
$$
25+t+\tfrac12 E+\tfrac59(68-t-E)>62.
$$

At $d=9$, choose $v$ of degree seven in $W$. The graph on its seven neighbors $A$ has matching number at most one, since a two-edge matching extends using the two universal vertices. By $\alpha(J)\le5$, it consists of a triangle and four isolated vertices. Let $E$ be the edges from $A$ to the nine other vertices of $W\setminus\{v\}$. Splitting the universal vertices and putting $A$ opposite the rest gives $18+7+E\le62$. Thus the sum of degrees on $A$ in $W$ is $6+7+E\le50$. Every degree is at least seven, so at least two of the three triangle vertices have degree seven. The same triangle-and-four-isolates link description applies to either such vertex. Its four neighbors outside $A\cup\{v\}$ must be nonadjacent to the other two triangle vertices. Those two private four-sets, and the at least four neighbors of the third triangle vertex, cannot fit in nine vertices.

### The four-vertex side and the two-vertex separator

For groups $(1,3,15)$ the cut separating the group $W$ of size 15 has size 60, and $e(J[W])\ge43$. An internal degree at least seven can be flipped to increase the cut by three. If all internal degrees are at most six, their sum is at least 86, so at least eleven are six. Two such vertices are nonadjacent and can be flipped together to increase the cut by four.

For separator size two, write $S$ for the two vertices, $U$ for the four singleton groups, $W$ for the group of size 13, and $E=e(S,W)$. The cut separating $W$ has size $52+E$, so $E\le10$. The sum of the gains from flipping individual vertices of $W$ is at least $32-3E$, since $e(J[W])\ge42-E$. If $E=10$, at least one flip improves this size-62 cut. If $E\le8$, at least six edges join $S$ to $U$ by minimum degree eight, so at least two vertices of $U$ are universal.

Suppose $E=9$. A vertex $y\in S$ with at most three neighbors in $W$ improves the cut by at least two. Otherwise let $y,z$ have four and five such neighbors. If $d_J(y)\ge9$, it gives a gain of at least one. If no vertex of $W$ has gain at least two, at least five have gain one by the sum bound. At least one is nonadjacent to $y$, and the two flips give the required gain of two. It remains that $d_J(y)=8$. If there are at most one universal vertex in $U$, at most five edges join $S$ to $U$. The minimum degrees then force the edge $yz$, three neighbors in $U$ for $y$, and two for $z$.

Put $X=N_W(y)$ and $Y=N_W(z)$. If they intersect, match $z$ to a vertex of $X\cap Y$ in the link at $y$, and match the other three vertices of $X$ to the three neighbors of $y$ in $U$. If $J[X]$ has an edge, use it, match $z$ to a common neighbor in $U$, and match the other two vertices of $X$ to the remaining two in $U$. Thus $X,Y$ are disjoint and $X$ is independent. Flip $y$, which has zero gain. For the resulting size-61 cut the absence of a gain of at least two at any vertex of $W$ gives degrees at most 9 on $X$, at most 11 on $Y$, and at most 9 on the other four vertices. Their degree sum is at most $4\cdot9+5\cdot11+4\cdot9=127$, and at least $2(42-9)+52+9=127$. This forces gain one at every vertex of $W$. Two nonadjacent vertices of $W$ therefore give the required gain of two.

### A one-vertex separator at minimum degree nine

Let $z$ be the separator, $U$ the three singletons and $W$ the group of size 15. A degree-nine vertex in $W$ has six neighbors outside $U$, containing an edge by $\alpha(J)\le5$. Match three of the unused neighbors in $W$ to $U$, omitting $z$ if necessary. Thus $d_J(z)=9$ and the vertices of $W$ all have degree at least ten. We have $e(J[W])=52$. Put $t=d_U(z)$, $X=N_W(z)$ and $Y=W\setminus X$.

* If $t=3$, an edge among the six vertices of $X$ extends to four link matches. If $t=2$, a two-edge matching among the seven vertices of $X$ also extends. Its absence forces a triangle and four isolated vertices on $X$. The degree bound gives at least $3\cdot4+4\cdot6=36$ edges from $X$ to $Y$, so separating $X$ gives a cut of size at least 64.
* If $t=1$, the matching number of $J[X]$ is at most two, hence it has at most 13 edges. Start with $X$ on one side and place three uniform vertices of $Y$ with it. The expected cut is at least $41+\tfrac47(52-13)>62$.
* If $t=0$, put $E=e(X,Y)$, which is at most 26 by the cut separating $X$. Placing three uniform vertices of $Y$ with $X$ gives an expected cut of $45+E/2+3e(J[Y])/5$. If $e(J[X])\le19$ this exceeds 62. A matching of size four in $J[X]$ is impossible. By Tutte–Berge, $J[X]$ with at least 20 edges must consist of a seven-vertex group $T$ and two isolated vertices $I$. For separators of size one or two the edge bounds are 18; a separator of size three would leave six independent vertices. The maximum for separator size zero with groups other than $(1,1,7)$ is 13. Each isolated vertex of $J[X]$ must be complete to $Y$ to reach degree ten in $J$. Put $U,z$, one uniform vertex of $T$, and three uniform vertices of $Y$ on one side. The fixed contribution of the other edge categories is 47. The expected cut is at least $47+\tfrac27 e(J[T])+\tfrac12(40-e(J[T]))\ge125/2$.

At minimum degree eight, suppose that $z$ is a minimum-degree vertex and all vertices in $W$ have degree at least nine. Then $e(J[W])=53$. The same notation gives the following restrictions.

* If $t=3$, $X$ has five vertices and must be independent, since an edge there extends to four link matches. Separating $X$ gives $E=e(X,Y)\le42$. Put five uniform vertices of $Y$ with $X$ to obtain an expected cut of $35+5\cdot53/9-E/18>62$.
* If $t=2$, the graph on the six vertices of $X$ has matching number at most one and therefore at most five edges. Put four uniform vertices of $Y$ with $X$ to obtain an expected cut of at least $36+5(53-5)/9>62$.
* If $t=1$, the graph on the seven vertices of $X$ has matching number at most two and at most eleven edges. Write $E=e(X,Y)\le34$ by the cut separating $X$. If $e(J[X])\le10$, placing four uniform vertices of $Y$ with $X$ gives an expected cut of at least $40+4(53-10)/7-34/14>62$. At eleven edges the Tutte–Berge partition is a two-vertex separator joined completely to five independent vertices: the bounds for separators of size zero or one are ten and nine. Call the two vertices $T$ and the independent set $I$. There are at least fifteen edges from $I$ to $Y$ by degree at least nine on $W$. Put $I$, the one neighbor of $z$ in $U$, and three uniform vertices of $Y$ on one side. If $j=e(T,Y)$ and $k=e(I,Y)$, the expected cut is $41+3j/8+5k/8+15(42-j-k)/28\ge3487/56>62$, using $j\le16$ and $k\ge15$.

Therefore when $z$ is the unique minimum-degree vertex, it has no neighbor in $U$.

### Separators of size six and seven

For groups $(1^7,3,3)$ the thirteen vertices off the separator have missing edges confined to two triples. Place the two triples in disjoint blocks of the 13-point decomposition and discard them to retain 24 triangles.

For groups $(1^8,5)$ put $z=e(J[W])$ for the five-vertex group and $s=e(J[S])$ for the separator. There are $41-z-s$ edges from $S$ to its complement and $s\ge6d-41+z$. Put all of $W$, one uniform singleton, and three uniform separator vertices on one side. The expected cut is $62.5-z/2+s/10$. For $d\ge9$, we have $s\ge13+z$ and $z\le2$, so the mean exceeds 62. For $d=8$ it also exceeds 62 if $z\le2$.

For $z\ge5$, the at most five holes on $W$ include a wedge if there are five holes. Place the wedge in one block of the decomposition of the thirteen vertices off the separator. At most four blocks are lost, leaving at least 22 triangles. For $z=4$, the six holes either include a triangle or form a $K_{2,3}$. In the first case place the triangle in a block. In the second, place two wedges meeting in just one vertex in two blocks meeting in one vertex. Again at most four blocks are lost. Since $s\ge7+z\ge11$, there are two additional packed triangles in $S$ by the six-vertex check below.

At $z=3$, the cut mean and degree lower bound force $s=10$ and equality in the cut mean. Fix one singleton and a three-set $T\subset S$. Compare the two cuts using $T$ and its complement. Each has size 62, their contributions off $S$ sum to 84, and each edge from $S$ to its complement crosses once. Thus every balanced cut of $J[S]$ has size six. Swapping two specified vertices $x,y$ in such a cut implies that the differences $1_{xt\in E(J)}-1_{yt\in E(J)}$ are constant over the other four vertices $t$: every pair of the differences has the same sum. Consequently the degrees in $J[S]$ differ by zero or four. Their sum of 20 forces five degrees equal to four and one zero, giving $K_5$ and an isolated vertex. The seven holes on $W$ include a triangle and a wedge meeting that triangle in at most one vertex. To find the wedge, use the edge between the two outside vertices with an incident edge if it exists; otherwise four edges join the two outside vertices to the triangle and some triangle vertex sees both. Align the triangle and wedge with two blocks meeting in one vertex. At most four blocks are lost, and the two triangles in the separator finish the packing.

For separator size seven and $d=9$, the three-vertex group induces $z$ edges and the separator induces at least $17+z$. The twelve vertices off the separator give the [nineteen-triangle packing](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) with a reserve on any specified pair that meets a singleton. If the separator has at least 18 edges it gives five triangles by the same construction. If it has 17 edges, then $z=0$ and it gives four triangles. There are 29 edges to its complement, so some separator vertex has a neighbor in a singleton class. Its pair of neighbors can be reserved, giving 24 triangles altogether.

At $d=8$ the same argument excludes at least 16 separator edges. There are four packed triangles in the separator and at least $46-3-21=22$ edges to its complement. At most 21 of these end in the three-vertex group. A vertex seeing a singleton has at least two neighbors across by minimum degree eight, so it supplies the additional triangle.

### Separator size eight

Let $A$ be the eleven-clique and $B$ the eight-vertex separator, with $z=e(J[B])$ and $w=54-z$ edges between them. The degree sum on $B$ gives $54+z\ge8d$. If $z\ge21$, the [eight-vertex packing check](ORDER19-110-DEGREE8.md#separators-of-sizes-seven-and-eight) gives at least five triangles in $B$. There are at least 26 edges between $A$ and $B$, so two distinct vertices of $B$ can choose distinct pairs of neighbors in $A$. Any two distinct pairs can be aligned with the four-cycle leave of the seventeen-triangle packing of $A$. This gives 24 triangles and also covers the entire separator case for $d=10$.

For $z\le20$, if $B$ contains four packed triangles, three more can be added using the crossing graph and the clique reserve. For $w\ge35$, the [six-edge path bound](ORDER19-110-DEGREE8.md#separators-of-sizes-seven-and-eight) supplies the three bases. For $w=34$, either that path exists or the no-path construction reserves five bases after discarding one of the seventeen clique triangles. It gives at least as many triangles. This leaves only masks $J[B]$ with packing number at most three.

The [augmented separator check](check-order19-degree8.cpp) uses $w=54-z$, the surplus $54+z-8d$, and cut allowance $64-w-2c$ in the [parity and Hall tests](ORDER19-110-DEGREE8.md#sparse-separators-of-size-eight). It strengthens the lower bounds on overlaps of the clique neighborhoods as follows.

For a degree-$d$ pivot $v\in B$ and an adjacent vertex $u\in B$, suppose that one clique neighbor common to $u,v$ would complete four disjoint link matches. This can be tested by taking a matching on $N_B(v)\setminus\{u\}$ and pairing the unused clique neighbors. In that case the two rows $N_A(v),N_A(u)$ must be disjoint. Record all such pairs of rows. A clique in the graph of disjointness conditions occupies exactly the sum of its row sizes in $A$. If $u,v$ are both required to avoid every row in such a clique of total size $f$, their common neighborhood in $A$ has size at least $a_u+a_v-11+f$. The verifier takes the largest such lower bound for each pair and applies Hall's test again. These are necessary conditions on every possible placement of the rows.

The same lower bounds can supply four clique bases even when $B$ has only three packed triangles. For four distinct cyclically ordered vertices of $B$, consider the four common neighborhoods in $A$ of consecutive vertices. If the $j$th smallest lower bound is at least $j$ for every $1\le j\le4$, Hall's theorem supplies four distinct vertices of $A$. They form an alternating eight-cycle through the four vertices of $B$. Assign each of its four bases to the corresponding vertex of $B$ and align the bases with the four-cycle clique reserve. The seventeen clique triangles, four crossing triangles, and three triangles of $B$ give 24 in total.

The replay excludes all $10\le z\le20$ for $d=8$ and all $18\le z\le20$ for $d=9$. It generates the masks on eight vertices and the degree allocations, and checks the binomial mask count. The one-argument invocation retains the earlier 110-edge check at packing number 24.

```sh
python verify-order19-r23-partitions.py
c++ -std=c++20 -O3 -mpopcnt check-order19-degree8.cpp -o check-order19-degree8
for z in 10 11 12 13 14 15 16 17 18 19 20; do ./check-order19-degree8 "$z" 8 || exit 1; done
for z in 18 19 20; do ./check-order19-degree8 "$z" 9 || exit 1; done
```

Thus a surviving profile at 109 edges and minimum degree nine must admit nine complement pairs. At minimum degree eight, the complements without nine pairs reduce to separator size one or to size seven with at most 15 separator edges. At minimum degree ten, the complements without nine pairs reduce to two universal vertices or three vertices universal off a one-vertex separator. The profile at minimum degree eleven at either edge count already requires nine complement pairs. These restrictions leave the five numerical profiles in the current list.
