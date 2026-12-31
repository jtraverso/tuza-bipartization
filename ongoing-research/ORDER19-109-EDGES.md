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

It remains, when $z$ is the unique minimum-degree vertex, to consider $t=0$. Then $|X|=8$, $|Y|=7$, and every vertex of $W$ has degree at least nine in $J$. Write $b=e(J[X])$. Put $X$ and three uniform vertices of $Y$ opposite $U$ and $z$. The expected cut has size $41+4(53-b)/7$. Hence $b\ge17$.

The link at $z$ has no perfect matching. Tutte–Berge gives a separator in $X$ of size $a$ with at least $a+2$ odd components, where $0\le a\le3$. For $a=0$, at least 17 edges require odd groups of sizes one and seven. Indeed, every other partition with at least two odd groups has at most 16 pairs within its groups. For $a=1$, 17 edges require groups of sizes one, one, and five with every allowed edge present. For $a=2$, the maximum is $13+3=16$. For $a=3$, the five remaining vertices are independent. Write $S$ for the separator in this last case and $I=X\setminus S$. The two edge counts $(e(J[S]),e(S,I))$ must be $(2,15)$, $(3,14)$, or $(3,15)$.

For $a=1$, write $T$ for the five-vertex group, $I$ for the two singletons, and $z'$ for the separator. Put four uniform vertices of $T$, $I$, and three uniform vertices of $Y$ opposite $U,z,z'$. The expected size of the cut is
$$
43+\frac47\cdot36-\frac{e(T,Y)+5e(z',Y)}{35}.
$$
The degree sum on $Y$ gives $e(J[Y])\ge6$. Each vertex in $I$ has at least four neighbors in $Y$, so $e(T,Y)+e(z',Y)\le22$. Also $e(z',Y)\le7$. The displayed mean is at least $435/7>62$.

For $a=3$, put $I$, one vertex of $U$, and three uniform vertices of $Y$ on one side. For $(2,15)$ or $(3,15)$ the mean is $45+[4(53-b)-e(S,Y)]/7$. In the first case $e(S,Y)\le21$ suffices. In the second, the degree sum on $Y$ gives $e(J[Y])\ge7$ and the degrees on $I$ give $e(I,Y)\ge10$, so $e(S,Y)\le18$. Both means exceed 62. For $(3,14)$, put $I$ and four uniform vertices of $Y$ opposite all of $U$. The mean is $46+[4(53-b)-e(I,Y)]/7$. Here $e(I,Y)\le30$ because $e(J[Y])\ge6$, so the mean also exceeds 62.

Finally suppose $a=0$ with singleton $v$ and seven-vertex group $T$. Put $i=e(v,Y)$, $c=e(T,Y)$, and $j=e(J[Y])$, so $b+c+i+j=53$ and $i\ge5$. Put four uniform vertices of $T$, all of $U$, and $v$ on one side, with $z$ and all of $Y$ opposite. The mean is $35+i+4(b+c)/7$. The cut cap gives $4j\ge23+3i$, so $i+j\ge15$. If $b=17$, put six uniform vertices of $T$, four uniform vertices of $Y$, and $v$ opposite $U$ and $z$. The mean is $(2990-i+6j)/49>62$ by $i\le7$ and $j\ge10$. Thus $b\ge18$.

The eleven vertices $T\cup U\cup\{z\}$ induce a clique with at most three missing edges, all in $T$. Place two of the missing edges in the four-cycle leave of the [seventeen-triangle packing](ORDER19-111-EDGES.md#eleven-clique-vertices), or place all the missing edges there if there are fewer than two. Two pairs, whether incident or disjoint, embed in a four-cycle. At most one triangle must then be discarded, leaving at least sixteen.

We use the following elementary fact. Every graph on eight vertices with at least fifteen edges has eight edges properly colorable with three colors. Take a fifteen-edge subgraph. A matching of size four can be followed by two matchings of size two, since the intermediate graphs have eleven and nine edges and a graph of matching number at most one has at most seven. Otherwise take a maximum matching of size three. If the remaining twelve edges contain three disjoint edges, a last matching of size two finishes. In the remaining case the twelve edges have a two-vertex cover: Tutte–Berge applied to matching number at most two on eight vertices gives a separator of size at most two. With no separator the groups contribute at most ten edges, and with a one-vertex separator they contribute at most three in addition to its seven incident edges. A two-vertex separator leaves six singleton groups. This argument also proves that the original fifteen-edge graph has a matching of size at least three. At least two edges avoid the cover since at most thirteen can meet it. The edges avoiding it belong to the removed matching, so there are two or three such edges. Consequently at least eleven spokes join the two cover vertices to the other six. Choose two of the edges avoiding the cover for color one. The two vertices not on these edges admit distinct spokes from the cover vertices because the spokes omit at most one of the twelve possible edges. Add these spokes to color one. Assign two more spokes at each cover vertex to colors two and three. Each cover vertex has at least four unused neighbors before these choices, so the spokes of either color can be chosen with distinct endpoints. This gives eight edges in three matchings.

Apply this fact to $Y\cup\{v\}$, which has $i+j\ge15$ edges. The three vertices of $U$ serve as anchors, one for each color, giving eight triangles outside the edges used by the sixteen-triangle packing. This contradicts $r=23$ and closes the one-vertex separator when $z$ is the unique vertex of degree eight.

### A degree-eight vertex outside the separator

Now suppose $v\in W$ has degree eight. Let $\eta$ indicate $vz\in E(J)$ and keep $t=d_U(z)$. Write $A=N_W(v)$ and $B=W\setminus(A\cup\{v\})$, so $|A|=5-\eta$ and $|B|=9+\eta$. If $\eta=0$, then $A$ is independent: an edge of $A$ and three disjoint matches from the other vertices of $A$ to $U$ would give four matches in the link at $v$. If $\eta=1$, $z$ has no neighbor in $A$ by the same test, reserving $z$ for the first match. If also $t>0$, then $A$ is independent: an edge in $A$, a match from $z$ to $U$, and two matches joining the unused vertices of $A$ to the unused vertices of $U$ would give four. These restrictions are all necessary by the order-18 induction.

Put $a_z=e(z,A)$, $b_z=e(z,B)$, $g=e(J[A])$, $h=e(A,B)$, and $j=e(J[B])$. The edge count within $W$ is $61-d_J(z)$, so $g+h+j=61-d_J(z)-|A|$. The degree sums on $A$ and $B$ imply
$$
2g+h+a_z\ge4|A|,\qquad 2j+h+b_z\ge5|B|.
$$
The [verifier](verify-order19-one-separator.py) applies cuts that select fixed numbers of uniform vertices of $A$, $B$, and each of the two classes $N_U(z)$ and $U\setminus N_U(z)$. The side containing $v$ is fixed. Vertices from different classes $C_i,C_j$, of sizes $s_i,s_j$, with chosen counts $k_i,k_j$, are separated with probability $(k_i(s_j-k_j)+k_j(s_i-k_i))/(s_i s_j)$. Within one class it is $2k_i(s_i-k_i)/(s_i(s_i-1))$. The verifier calculates the expected cut using only the five edge counts and the fixed adjacencies to $v,z,U$. A mean greater than 62 excludes the entire tuple.

Of the 5,371 tuples satisfying the edge and degree conditions, seven survive. All have $\eta=1$, $t=a_z=0$, and $b_z=7$. Split $B$ into $X=N_B(z)$ and $Y=B\setminus X$ of sizes seven and three. The vertex degrees force
$$
2e(J[X])+e(X,Y)+e(A,X)\ge28,\qquad
2e(J[Y])+e(X,Y)+e(A,Y)\ge15.
$$
Apply the same expected-cut formula with separate uniform selections from $A,X,Y$ and fixed selections from $U,\{v\},\{z\}$. Four choices of class sizes suffice to give a mean above 62 for each of the 4,108 refinements satisfying the degree and edge counts. This excludes the one-vertex separator at minimum degree eight. The verification uses no adjacency enumeration.

```sh
python verify-order19-one-separator.py
```

### Separators of size six and seven

For groups $(1^7,3,3)$ the thirteen vertices off the separator have missing edges confined to two triples. Place the two triples in disjoint blocks of the 13-point decomposition and discard them to retain 24 triangles.

For groups $(1^8,5)$ put $z=e(J[W])$ for the five-vertex group and $s=e(J[S])$ for the separator. There are $41-z-s$ edges from $S$ to its complement and $s\ge6d-41+z$. Put all of $W$, one uniform singleton, and three uniform separator vertices on one side. The expected cut is $62.5-z/2+s/10$. For $d\ge9$, we have $s\ge13+z$ and $z\le2$, so the mean exceeds 62. For $d=8$ it also exceeds 62 if $z\le2$.

For $z\ge5$, the at most five holes on $W$ include a wedge if there are five holes. Place the wedge in one block of the decomposition of the thirteen vertices off the separator. At most four blocks are lost, leaving at least 22 triangles. For $z=4$, the six holes either include a triangle or form a $K_{2,3}$. In the first case place the triangle in a block. In the second, place two wedges meeting in just one vertex in two blocks meeting in one vertex. Again at most four blocks are lost. Since $s\ge7+z\ge11$, there are two additional packed triangles in $S$ by the six-vertex check below.

At $z=3$, the cut mean and degree lower bound force $s=10$ and equality in the cut mean. Fix one singleton and a three-set $T\subset S$. Compare the two cuts using $T$ and its complement. Each has size 62, their contributions off $S$ sum to 84, and each edge from $S$ to its complement crosses once. Thus every balanced cut of $J[S]$ has size six. Swapping two specified vertices $x,y$ in such a cut implies that the differences $1_{xt\in E(J)}-1_{yt\in E(J)}$ are constant over the other four vertices $t$: every pair of the differences has the same sum. Consequently the degrees in $J[S]$ differ by zero or four. Their sum of 20 forces five degrees equal to four and one zero, giving $K_5$ and an isolated vertex. The seven holes on $W$ include a triangle and a wedge meeting that triangle in at most one vertex. To find the wedge, use the edge between the two outside vertices with an incident edge if it exists; otherwise four edges join the two outside vertices to the triangle and some triangle vertex sees both. Align the triangle and wedge with two blocks meeting in one vertex. At most four blocks are lost, and the two triangles in the separator finish the packing.

For separator size seven and $d=9$, the three-vertex group induces $z$ edges and the separator induces at least $17+z$. The twelve vertices off the separator give the [nineteen-triangle packing](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator) with a reserve on any specified pair that meets a singleton. If the separator has at least 18 edges it gives five triangles by the same construction. If it has 17 edges, then $z=0$ and it gives four triangles. There are 29 edges to its complement, so some separator vertex has a neighbor in a singleton class. Its pair of neighbors can be reserved, giving 24 triangles altogether.

At $d=8$ the same argument excludes every separator containing four packed triangles, in particular every separator with at least 16 edges. There are at least $46-3-21=22$ edges from the separator to its complement. At most 21 of these end in the three-vertex group. A vertex seeing a singleton has at least two neighbors across by minimum degree eight, so it supplies the additional triangle.

It remains to consider $10+z\le s\le15$, where the lower bound comes from the degree sum on $S$. A cut of $S$ with $c$ crossings extends to $Q$ by choosing six vertices of $Q$ on each side with $W$ entirely in one side, and uniformly choosing whether to flip the two parts of $Q$. All 36 pairs between the two parts of $Q$ are edges, and the expected contribution between $S$ and $Q$ is $(46-z-s)/2$. Thus $2\operatorname{MaxCut}(J[S])\le s+z+6$.

The [seven-vertex separator verifier](check-order19-separator7.cpp) uses the [cut and link tests for nine singletons](ORDER19-110-DEGREE8.md#separators-of-sizes-seven-and-eight) with cut cap 62. It enumerates the induced graphs of $S$ up to relabeling and the attachments of the three vertices of $W$ to $S$, including $z=3$. Let $B'=S\cup W$ and $w=e(U,B')$. If there are $j$ edges from $S$ to $W$, then $w=73-z-s-j$. The available surplus in the degree allocation into $U$ is computed after accounting for the 27 edges from $W$ to $U$. A cut crossing $c$ edges of $J[B']$ has median allowance $84-w-2c$, since a balanced cut of the nine-clique crosses 20 edges. For every allocation surviving these allowances the Hall test must fail to give four disjoint matches at every vertex of degree eight. A successful Hall test contradicts the order-18 implication. The degree constraints put every vertex outside $S$ above degree eight, so at least one degree-eight vertex must occur in $S$.

The [six replay rows](order19-separator7-r23-replay.txt) exclude all the remaining separator sizes. The one-argument mode still verifies the earlier seven-vertex cases at packing number 24.

```sh
c++ -std=c++20 -O3 -mpopcnt check-order19-separator7.cpp -o check-order19-separator7
for s in 10 11 12 13 14 15; do ./check-order19-separator7 "$s" 23 || exit 1; done
```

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

### Almost-universal vertices at minimum degree ten

The remaining separator of size one at degree ten gives three singletons $U$, a fifteen-vertex group $W$, and the separator vertex $z$. If $z$ sees at least two vertices of $U$, those vertices are universal in $J$. Suppose instead that it sees at most one. Choose $U_2\subset U$ of size two including that neighbor if present, and let $t\in\{1,2\}$ count the missing edges from $z$ to $U_2$.

The graph $J[W]$ has $61-d_J(z)$ edges and minimum degree at least six. Its complement has $44+d_J(z)$ edges and maximum degree at most eight. If it had no seven-edge matching, a Tutte–Berge separator of size $a$ would give $a+3$ odd groups on $15-a$ vertices. Divide the groups into sides of sizes $x,y$, place all three vertices of $U$ on the side containing fewer group vertices, assign the separator vertices uniformly, and then place $z$ on its better side. The expected cut size is at least
$$
xy+3\max(x,y)+\frac{9a-\binom a2+d_J(z)}2.
$$
Here every separator vertex from $W$ has at least nine neighbors in $J-z$. The [integer check](verify-order19-universal-pairs.py) uses $10\le d_J(z)\le16$, this cut inequality, and the two bounds on missing edges from the Tutte–Berge partitions. No admissible partition survives. Thus the complement of $J[W]$ has seven pairs.

Along with the nonedge between $z$ and the third member of $U$, they give eight independent pairs of $J-U_2$ and one exposed vertex of degree $d$ there. Let $P$ be the pair containing $z$ and $c_Q(S)$ the cut weight of a three-set of pair classes $S$. The quotient has total weight $74+t-d$, and the degree sum of $P$ is at least 24. For each $S$ containing $P$, put $U_2$ on the side of $S$ and test both placements of the exposed vertex. The missing edges from $z$ to $U_2$ are internal in both cuts. The contributions from $U_2$ are 22 and 20, respectively, and the exposed vertex contributes $d$ across the two cuts. Their sum gives $2c_Q(S)+d\le82$.

Over the 21 three-sets containing $P$, the sum of crossing weights is at least $10(74+t-d)+5\cdot24=860+10t-10d$. Indeed a quotient edge at $P$ crosses 15 such cuts, and any other quotient edge crosses ten. The upper bound is $21(41-d/2)$, which is strictly smaller. This excludes the one-vertex separator unless it already gives two universal vertices.

If $J$ has two universal vertices, let $W$ be the other 17 vertices. Then $e(J[W])=74$, $\delta(J[W])\ge8$, and every cut in $W$ crosses at most 44 edges because putting the two universal vertices on opposite sides adds 18. The same integer check shows that $\overline{J[W]}$ has eight disjoint pairs: its 62 edges cannot fit any Tutte–Berge partition with cut bound 44 and maximum complement degree eight.

Every balanced cut of $W$ crosses at least 21 edges. To prove this, suppose it crosses at most 20, so the parts of sizes nine and eight have at most ten holes in total, since their clique capacities sum to 64 and their internal edge count is at least $74-20=54$. Adjoin both universal vertices to the nine-vertex part to obtain an eleven-vertex set $A$. Adjoin one of the universal vertices to the eight-vertex part to obtain a nine-vertex set $B$. The two sets meet in one vertex, so packings on them have disjoint physical edges. Start with seventeen triangles and a four-cycle leave in $K_{11}$ on $A$, and the twelve lines of the affine plane on $B$.

For at most seven holes in total, two holes in $A$ can be put into the four-cycle leave, so at most five packed triangles are lost. If there is one hole in $A$, leave it. Six holes in $B$ contain two incident edges because they all lie in the original eight-vertex part. Place those two edges together in an affine line, so again at most five triangles are lost. If there is no hole in $A$, the same argument handles up to six holes in $B$.

For seven holes in $B$, a triangle of holes can be assigned to a single line. When the holes form a triangle-free graph, there are two two-edge paths of holes whose vertex sets meet in at most one vertex. A vertex of degree four gives two such paths centered at that vertex. At maximum degree three, take a vertex of degree three and its three neighbors. If another hole touches one of those neighbors, it goes outside the four vertices. Use that edge together with its spoke and use the other two spokes for the second path. If none does, the four remaining holes are on at most four other vertices and contain a two-edge path. At maximum degree two, a path of length at least four or a cycle of length at least five gives two paths meeting in at most one vertex. If there is a four-cycle instead, the other three edges lie on at most four other vertices and have two incident edges. If there are no cycles, seven edges on at most eight vertices force a path of length seven. These cases give the two paths. The affine plane has both disjoint lines and lines meeting at one vertex, so the two paths can be assigned to two lines in either case. The triangle or the two paths save two lines relative to discarding one line per hole. Hence at most five of the original 29 triangles are lost in every case.

Suppose there are exactly eight holes. With one hole in $A$, the seven-hole argument on $B$ still gives 24 triangles. With at least two holes in $A$ and two incident holes in $B$, put two holes in the four-cycle leave and the incident pair in a single line. This also saves three triangles relative to discarding one per hole.

Now suppose there are at least two holes in $A$ and the holes in $B$ form a matching. Put two holes in the four-cycle leave to retain at least 23 triangles across the two parts. If $A$ has two incident holes, choose those two and put the universal vertex $u$ outside $B$ in the fourth position of the cycle. This reserves a pair $ux$ with $x$ a noncentral endpoint of the wedge. If both sets of holes are matchings, there are exactly four in each. Put two holes of $A$ into the leave and place a third on a packed triangle disjoint from the cycle, giving this triangle $u$ as its third vertex. Such a triangle exists since the four cycle vertices each belong to four packed triangles and there are seventeen triangles. Discarding the triangle leaves a pair $ux$ at either of the hole's endpoints. In both constructions $x$ has a neighbor $y$ in the original eight-vertex part of $W$, since $x$ has a missing neighbor in the nine-vertex part and $\delta(J[W])\ge8$. The triangle $uxy$ uses the reserved base and neither of its other edges belongs to a packing on $A$ or $B$. In particular this construction of one extra triangle is available whenever $A$ contains at least three holes, independent of the holes in $B$.

We also use a seven-triangle packing on the original eight-vertex part together with the two universal vertices, using no edge inside $A$, whenever that eight-vertex graph has at least 19 edges. Its maximum packing has size at least two. Indeed, a maximal packing of size one would leave at least sixteen edges. Equality in Mantel forces the leave to be $K_{4,4}$, with the packed triangle inside one part. Two of its edges, with distinct anchors across the bipartition, yield two packed triangles. If a maximum packing has size two, its triangle-free leave has at least 13 edges and hence a matching of size three, since a triangle-free graph on eight vertices with matching number at most two has at most $2(8-2)=12$ edges. Removing three bases leaves at least ten edges and hence a matching of size at least two. Use one universal vertex for each matching. If the packing size is at least three, take three packed triangles. The ten or more remaining edges supply two successive two-edge matchings, since a graph on eight vertices with matching number at most one has at most seven edges. The two universal vertices again anchor those matchings. This handles all eight holes in $B$ with $A$ intact.

For nine holes in total, if $A$ has at most two holes, keep seventeen triangles in $A$ and apply the seven-triangle construction on the eight-vertex part. If $A$ has at least three holes and $B$ has two incident holes, save two holes in the four-cycle leave and one by placing the incident pair on a single line. This retains at least 23 triangles, and one more comes from the reserved pair constructed above.

It remains that the holes of $B$ form a matching and at least five holes lie in $A$. If a wedge of holes in $A$ has an endpoint of degree at least two in the graph of holes, use the wedge in the four-cycle leave with $u$ as its fourth vertex. Both endpoint bases to $u$ are available. Each endpoint has a neighbor across the cut in $W$, and one has at least two by its two holes and $\delta(J[W])\ge8$. Choose distinct anchors across the cut for the two bases. The initial packings retain at least 22 triangles, and both new triangles can be added. If no such wedge exists, the hole graph is a union of stars and single edges. If there is a star of degree at least three, put two of its spokes in the four-cycle leave with $u$. The diagonal from the center to $u$ belongs to a packed triangle whose third vertex lies outside the cycle. Put the third spoke there. Discard that packed triangle to reserve the diagonal, in addition to the base from $u$ to a leaf on the cycle. The center has at least three neighbors across the cut and the leaf has at least one. Use distinct anchors for the two new triangles.

The remaining stars have degree at most two. If there are two wedges, put one into the cycle and one into a packed triangle outside the cycle. This saves three holes, and the reserved pair from the first wedge gives the last triangle. If there is exactly one wedge, there must be three disjoint single edges off that wedge, since there are at least five holes on nine vertices. Put two of the single edges into the four-cycle leave. In the [listed eleven-vertex packing](verify-order19-111-edges.py), the triangles $(0,1,3)$ and $(5,7,9)$ are disjoint and avoid the four-cycle on $\{2,6,8,10\}$. Place the wedge in the first triangle and the third single edge in the second, with $u$ as its remaining vertex. Discarding that block leaves a base from $u$ to a hole endpoint, giving the last triangle as above.

For ten holes we use a second packing on the eight-vertex part and both universal vertices. The [explicit thirteen-triangle packing](verify-order19-universal-pairs.py) of $K_{10}$ leaves a three-edge star and three disjoint pairs. Put the universal vertices at the center and one leaf of the star, with $u$ at the center. The edge between them and up to two prescribed spokes from $u$ to the eight-vertex part can all be kept in the leave. The other six vertices of that part can be assigned freely to the three disjoint leave pairs. This packing has no edge inside $A$ and can be combined with the reserved triangles through $u$.

If $A$ contains at least five holes, its hole graph has the constructions just given for a wedge with a high-degree endpoint or for a union of stars. Those constructions use the four-cycle leave to absorb two holes. They either reserve two triangles through $u$ with distinct anchors or absorb a wedge in a single block and reserve one triangle through $u$. In both cases they save four relative to losing one triangle per hole. Keep the required spokes in the $K_{10}$ leave. Starting from $17+13=30$ triangles, this gives at least $30-10+4=24$.

If $A$ contains three holes, the seven-hole argument on $B$ saves two triangles and the construction on $A$ saves two more in the leave and reserves one additional triangle. Here the original affine-plane packing on $B$ suffices. If $A$ contains four holes, its four-cycle leave and one reserved triangle save three. Among the six holes of the eight-vertex part, one avoids the anchor $y$ of the reserved triangle unless all six meet $y$. In the former case put that hole in one of the three disjoint leave pairs of $K_{10}$, keeping the spoke $uy$ in the star. This saves one further triangle, giving at least 24 out of 30. If all six holes meet $y$, put two wedges centered at $y$ into two intersecting affine lines of $B$. This saves two of the six while the one reserved triangle through $u$ avoids all edges of the packing on $B$.

If $A$ contains at most two holes, retain seventeen triangles in $A$. The seven-triangle construction using no edges inside $A$ extends to an eight-vertex graph with 18 edges, which suffices in this case. To see this, a maximum packing of size one would leave a triangle-free graph with 15 edges on eight vertices. Such a graph is bipartite. If it had a shortest odd cycle of length five or seven, that cycle would be induced, its outside vertices would have at most two or three neighbors on it, respectively, and Mantel's theorem on the remaining vertices would give at most 13 edges. The bipartite leave is a complete $K_{3,5}$ or a $K_{4,4}$ missing one edge. The packed triangle lies in one part since at least two crossing pairs are needed to straddle the parts. Two of its sides can be used with distinct opposite anchors to give two triangles.

If the maximum packing has size two, its triangle-free leave has twelve edges. Matching number at most two would force $K_{2,6}$: the four matched vertices span a $K_{2,2}$ by equality in Mantel, and each unmatched vertex has two neighbors on the same side of that $K_{2,2}$. If both sides were used, two edges from unmatched vertices and the remaining crossing edge would give a three-edge matching. Both packed triangles must therefore lie in the six-vertex part, and one of them could be replaced by two triangles with distinct anchors in the two-vertex part, contradicting maximal packing size. Thus a matching of size three exists, followed by one of size two after three bases are removed. If there are three packed triangles, choose three. The nine remaining edges have four edges in two matchings. If there is a three-edge matching, some edge remains for the other matching. Otherwise take a two-edge matching and another two-edge matching in its complement if possible. If the latter does not exist, the seven remaining edges form a star. The two removed edges are disjoint pairs of leaves. Give each pair a different spoke avoiding its own ends to get two matchings of size two. This proves the seven-triangle extension at 18 edges.

```sh
python verify-order19-universal-pairs.py
```

The [local clique-reserve checks](ORDER19-BALANCED-CLIQUE-RESERVES.md) extend the balanced-cut exclusion through 25 crossings. Thus every surviving graph at 109 edges and minimum degree eight, nine, or eleven admits nine complement pairs, as does every survivor at 110 edges and minimum degree eleven. At 109 edges and minimum degree ten, the only remaining case without nine pairs has two universal vertices, eight complement pairs on the other vertices, and every balanced cut on those vertices has between 26 and 44 crossings. These restrictions leave the five numerical profiles in the current list.
