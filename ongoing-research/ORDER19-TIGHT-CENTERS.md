# Dominating triples through a common vertex

Let $P$ be a maximum packing of triangles in a simple graph $J$ of order $n$. Let $H=J-E(P)$. Assume every side of a triangle in $P$ has at most one common neighbor in $H$. If different sides of a packed triangle have witnesses, their witnesses must coincide. Indeed, replacing the triangle by the two extensions with distinct witnesses would augment $P$.

Call a packed triangle **tight** if its degree sum in $H$ is $n-2$ and it has no common witness of all three sides. Each exterior vertex then has at least one neighbor in the triangle and exactly one exterior vertex has two. A packed triangle without a common witness has degree sum at most $n-2$. A packed triangle with a common witness $w$ has degree sum at most $n+2-d_H(w)$. The latter bound counts the three edges of the star on the triangle and $w$, and uses at most one contact from each of the other $n-4$ vertices to that star. A witness of degree at most four can witness all three sides of at most one packed triangle because any two triples in a four-point neighborhood share a pair.

## The pairs through a common vertex

Suppose $p\ge3$ tight triangles contain $x$, and write their other vertices as disjoint pairs $W_1,\ldots,W_p$. Put $d=d_H(x)$, $N=N_H(x)$, and $U=V(H)\setminus(\{x\}\cup N\cup W_1\cup\cdots\cup W_p)$. Write $u=|U|=n-1-d-2p$. Let $k$ be the total number of packed triangles through $x$.

Each vertex of $W_i$ sees a vertex of $W_j$ for $j\ne i$ by domination and because it is not adjacent to $x$. Thus between every two pairs there is a matching of size two. If the endpoints of $W_i$ had a common neighbor outside $W_j$, use the matching between the pairs to replace $xW_i,xW_j$ by two triangles through $x$. The two new triangles use the original four spokes and two edges of $H$. The old base $W_i$ can then be used with that common neighbor for a third triangle. Since there are at least two choices of $j\ne i$, the endpoints of $W_i$ have no common neighbor at all in $H$.

It follows that the edges between $W_i$ and $W_j$ form exactly a perfect matching. Label the pairs $W_i=\{a_i,b_i\}$ so that the matchings with $W_1$ cross the two label classes. A matching between two other pairs that did not cross would give a triangle with one vertex of $W_1$. Thus the union of the pairs induces the complete bipartite graph on the two label classes with the $p$ paired edges omitted.

Each vertex of $U$ must contact exactly one member of each pair. The contacts all have the same label, for contacts of opposite labels from different pairs would close a triangle. Therefore the graph on the pairs together with $U$ is bipartite. It has exactly $pu$ edges between the pairs and $U$. There is exactly one edge from $N$ into each pair: this is the unique extra contact in the corresponding tight triangle, which cannot occur on its base. A vertex of $N$ that meets the pairs can see vertices of $U$ on only the same side as its contact.

Every other packed triangle through $x$ uses two points of $U$. Those points must be on opposite sides, since two points of $U$ on the same side have $p$ common neighbors among the pairs. Hence at least $k-p$ cross pairs in $U$ are missing from $H$. Each of the $2(k-p)$ partners in $U$ has at most one neighbor in $N$, since the side from it to $x$ has at most one common neighbor in $H$. Counting all edges gives the two bounds
$$
\begin{aligned}
 e(H)&\le d+\left\lfloor\frac{(n-1-d)^2}{4}\right\rfloor
               + k-p+d(n-1-d-2k),\\
 e(H)&\le d+p^2+u\Delta(H).
\end{aligned}
$$
For the first, count $p(p-1)$ edges among the pairs, $pu$ into $U$, and $p$ from $N$ to the pairs, along with the $d$ spokes and the bounds on $H[U]$ and $E_H(N,U)$. For the second, the identity is $\sum_{v\in U}d_H(v)=e(H)-d-p^2+e_H(U)$.

## The order-19 leave with 58 edges

Assume $n=19$, $|P|=14$, $e(H)=58$, $b(H)\ge8$, and that every edge of $H$ has degree sum at most 13. The [degree and domination argument](ORDER19-NO-DOUBLES.md#the-58-edge-companion) shows that $\Delta(H)=7$ and the total deficit $D=\sum_v(6-d_H(v))_+$ is four or five, distributed over at least two vertices. Write $L$ for the low vertices of degree at most five, $M$ for degree six, and $S$ for degree seven. The set $S$ is independent. The cut separating it from the rest crosses 42 edges when $D=4$, and 49 when $D=5$.

Two consequences of the bounds above will be used. First, a degree-four vertex with seven packed triangles has at most two tight ones, since three would give $e(H)\le60-p\le57$. Second, a degree-five vertex belongs to at most three tight triangles with two other vertices in $M$. With $p\ge4$ the second bound gives $e(H)\le p^2+5+7(13-2p)\le56$ for $4\le p\le6$.

Suppose a degree-five vertex $x$ does have three such tight triangles. All six vertices in the pairs have degree six. Write $h=|N\cap S|$. The set $U$ has size seven and contains $|S|-h$ vertices of $S$. A degree-seven vertex in $N$ sees $x$, sees no other point of $N$, and sees no point of $S$ in $U$. It therefore needs at least $|S|-1-h$ contacts with the pairs. There are exactly three contacts from all of $N$ to the pairs, so $h(|S|-1-h)\le3$.

If $|S|=7$, this forces $h=0$, and moving $x$ into $S$ improves the cut by five. Thus no such degree-five center has three tight triangles when $D=5$. If $|S|=6$, the possibilities are $h=0,5$. At $h=5$ the degree sum of $N$ forces 27 edges from $N$ to $U$, after accounting for its spokes and the three contacts to the pairs. But $e_H(U)+e_H(N,U)=23$. Thus $h=0$ when $D=4$. Two such centers must be adjacent in $H$ since moving a nonadjacent pair into $S$ would increase the crossing count from 42 to 52. In particular there are at most two.

When $D=5$, moving a low vertex of degree four having at most one neighbor in $S$ improves the cut by at least two and is impossible. A full witness for a packed triangle avoiding $L$ must have degree at most three. In the degree types below with a degree-three vertex, such a witness has precisely the three degree-six vertices of that triangle as neighbors. Moving it into $S$ improves the cut by three. A degree-five single-low triangle of degree sum 17 cannot have a common witness of degree four either, since that witness would have at most one neighbor in $S$. A degree-three witness can account for at most one packed triangle with a single low vertex that is not tight.

### Total deficit four

List the positive individual deficits in decreasing order.

* **$(3,1)$.** At most seven triangles meet the degree-three vertex. There is at most one triangle fully witnessed by it. Every packed triangle other than a possible triangle fully witnessed by the degree-three vertex meets a low vertex. Among those, a triangle avoiding the degree-three vertex must be tight with the degree-five vertex and two vertices of $M$. There are at most three of these. The total is below fourteen.
* **$(2,2)$.** Each triangle meets a low vertex. Both degree-four vertices have seven packed triangles, and no triangle uses both. Since all pairs outside their leave neighborhoods are used, the two low vertices are adjacent in $H$. For either low vertex $x$, write $c_x=|N_H(x)\cap S|$. Its packed triangles use $6-c_x$ vertices of degree seven. Each such triangle has degree sum 17, since the other partner is of degree six. At most one can have a common witness, which must be the other low vertex. If neither center has three tight triangles, then $6-c_x-1\le2$ for both centers, so each has at least three neighbors in $S$. But either full witness would have at most two neighbors in $S$, since its three contacts on the witnessed triangle have degrees four, six, and seven. With no full witness, each center has at least three tight triangles. Both alternatives contradict the degree-four bound.
* **$(2,1,1)$.** Call the degree-four vertex $x$ and the degree-five vertices $a,b$. At most seven packed triangles use $x$, at most one of the others uses both $a,b$, and there are at most three tight triangles through each of $a,b$ containing just one low vertex. A further triangle containing just one low vertex, and avoiding $x$, must be fully witnessed by $x$. There is at most one. In its absence, all the preceding bounds must be attained, so $a,b$ each have three tight triangles and are nonadjacent in $H$, since their pair is packed. This is impossible. In its presence, $x$ has at most one high neighbor because it sees one degree-five vertex and two of degree six on the witnessed triangle. If seven packed triangles use $x$, at least five of its partners are in $S$. At most two can be paired with another low vertex. The other high partners yield tight triangles, since no full witness except $x$ could permit degree sum 17. This contradicts the degree-four bound. If at most six packed triangles use $x$, attaining fourteen again forces both $a,b$ to have three tight triangles and their pair to be packed.
* **$(1,1,1,1)$.** A low vertex with three tight triangles has no high neighbor. It needs at least two low neighbors, since its six packed partners leave just three vertices of $M$ available to be its neighbors in $H$. With one such center there are at most nine triangles with precisely one low vertex. The other five need distinct pairs in $L$ outside $H$, leaving at most one edge of $H[L]$. With two such centers there are at most ten single-low triangles, and therefore at most two edges of $H[L]$. But the two centers must be adjacent and each needs another low neighbor, requiring at least three edges. Thus none of the four low vertices has three tight triangles. To reach fourteen now requires all eight available single-low triangles and six triangles each using a different pair of low vertices. In particular $H[L]$ is independent and all six low pairs are used by the packing. Each low vertex lies in exactly five packed triangles.

### Total deficit five

* **$(4,1)$.** A degree-two vertex is in at most eight packed triangles and cannot fully witness a triangle. The other low vertex supplies at most two tight triangles avoiding the degree-two vertex. This does not give fourteen.
* **$(3,2)$.** Every packed triangle meets a low vertex, as an all-nonlow triangle would be fully witnessed by the degree-three vertex and permit the cut improvement above. Both centers must be in seven triangles, with none containing both. The degree-four center then uses fourteen partners from the ten vertices of degree six and the seven of degree seven, so at least four partners are high. If a triangle through the degree-four vertex uses two high partners, its degree sum is 18. It must be fully witnessed by the degree-three vertex, and the four-point star has total degree 21. Each of the five other high vertices must contact this star. None can meet the high partners, which are independent from the other high vertices, or the witness, which has only the three neighbors on the triangle. All five must therefore meet the degree-four vertex, which already sees the witness. This is impossible. Thus the high partners lie in distinct packed triangles of degree sum 17. At most one is fully witnessed by the degree-three vertex, leaving at least three tight triangles at the degree-four center.
* **$(3,1,1)$.** Every triangle meets a low vertex. At most seven meet the degree-three vertex. Except for at most one full witness there, the triangles avoiding it and containing just one low vertex are tight, with at most two for each of the degree-five vertices. At most one further triangle uses their pair. These counts sum to at most thirteen.

Before testing the forced use of low pairs in the deficit-four type, this leaves four degree types in the 58-edge branch with no doubles and a maximum edge degree sum of 13:
$$
 D=4:\ (1,1,1,1);\qquad
 D=5:\ (2,2,1),\ (2,1,1,1),\ (1,1,1,1,1).
$$
The deficit-four type also has the forced packing described above. For deficit five all remaining types have minimum degree at least four, so their single-low triangles through any degree-five vertex are tight and number at most two per center.

### Eight high-contact profiles in the four-low case

In the surviving deficit-four type all six pairs in $L$ are packed, so each pair has at most one common neighbor in $H$. Let $c_x=|N_H(x)\cap S|$ for $x\in L$. Each other low vertex has two tight triangles whose disjoint partner pairs lie in $M$. As $H[L]$ is independent, $x$ must have a neighbor in each of those two pairs. In particular $0\le c_x\le3$.

Since $L$ is independent, moving all low vertices with a positive cut gain into $S$ increases the number of crossing edges by exactly $\sum_x(5-2c_x)_+$. Thus this sum is at most eight.

There are $12+\sum_x c_x$ missing pairs between $S$ and $M$: the rectangle has size 54 and the degree sum on $S$ is 42. For any $v\in S$, the neighborhoods in $M$ of the low neighbors of $v$ are pairwise disjoint. Otherwise a pair of low vertices would have two common neighbors, one in $M$ and one in $S$. All these neighborhoods are disjoint from $N_H(v)$ by triangle-freeness. Counting across $S$ therefore requires
$$
12+\sum_{x\in L}c_x\ge\sum_{x\in L}c_x(5-c_x).
$$
The two inequalities leave the following nondecreasing tuples:
$$
\begin{gathered}
(0,1,3,3),\ (0,2,2,2),\ (0,2,2,3),\ (0,2,3,3),\ (0,3,3,3),\\
(1,1,3,3),\ (1,3,3,3),\ (3,3,3,3).
\end{gathered}
$$
These are necessary contact profiles, not realizations of the packing.

### Excluding the eight contact profiles

For $v\in M\cup S$ mark its set $N_H(v)\cap L$. Write $q_M,q_S$ for the numbers of unordered low pairs counted over these sets on $M,S$, respectively. Because each low pair is packed, $q_M+q_S\le6$.

Each of the eight tight single-low triangles needs a partner in $M$ whose marked set has size at least two. Otherwise its two partners could not dominate all three other low vertices. A partner with $j\ge2$ low neighbors can play this role at most $4-j$ times, since the edge from a center to the partner can be used only once. This gives $q_M\ge4$ and hence $q_S\le2$. Put $t=\sum_x c_x$. There are $t$ contacts from $S$ into $L$, distributed over six high vertices, so $q_S\ge t-6$. Thus $t\le8$.

If $q_M\le5$, no middle vertex has a marked set of size at least three. Such a vertex would consume at least three low pairs and serve at most one tight triangle. The remaining budget of at most two low pairs could serve at most four further tight triangles. Hence each nonsingleton marked set in $M$ has size two, and those sets are distinct.

If $q_M=4$, each of the four sets of size two must supply its middle vertex to both allowed centers, and each tight triangle uses exactly one such middle vertex. For each center there are therefore exactly two sets of size two avoiding it. The graph of these four pairs on $L$ has degree two at each low vertex. Every low label $z$ must also occur as a singleton in $M$: choose a pair $uv$ avoiding $z$ and use its partner at the center given by the fourth low vertex. Its other middle partner must have marked set $\{z\}$. In particular no $c_x$ can be three, because that would leave just two middle neighbors, both already accounted for by the graph of pairs.

If $t=8$, then $q_S\ge2$ so $q_M=4$. Both listed tuples with sum eight have a three, which is impossible. If $t=7$, the listed tuples likewise have a three, so $q_M=5$ and $q_S=1$. The five middle pairs are all the pairs except the unique pair in $S$. Every low vertex with $c_x=3$ must be in that missing middle pair, since it has only two middle neighbors. The unique low vertex with $c_x=0$ is outside the pair in $S$. At that center exactly two middle pairs are available. Its two tight triangles must use them separately. The two complementary singleton labels needed for them are precisely the two endpoints of the pair in $S$. At least one of those endpoints has $c_x=3$ and has no singleton in $M$. Thus $t=7$ is impossible.

This leaves $t=6$ and $c=(0,2,2,2)$. The bound on missing pairs between $S$ and $M$ is then an equality. Each missing pair is forced by a shared low neighbor. Let $a$ be the low vertex with $c_a=0$. If a middle vertex sees just $a$ in $L$, it shares no low neighbor with any high vertex and must see all six high vertices. Together with $a$ this gives degree at least seven, which is impossible for a middle vertex. Therefore all five middle neighbors of $a$ must also see another low vertex. At most three vertices can do so, because each of the three pairs containing $a$ has at most one common neighbor. This contradiction excludes the deficit-four type.

Consequently the 58-edge high-cost leave with no doubles and maximum edge degree sum of 13 can have only the three positive-deficit partitions
$$
(2,2,1),\qquad (2,1,1,1),\qquad (1,1,1,1,1).
$$
All have deficit five, maximum degree seven, and seven vertices of degree seven.

The [two-pair extension](ORDER19-SIX-REMAINDER.md) excludes all three of these degree types.
