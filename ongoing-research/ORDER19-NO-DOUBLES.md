# The 59-edge leave with no double sides

Suppose $J$ has order 19 and a maximum packing of fourteen triangles whose triangle-free leave $H$ has 59 edges. Assume each side of each packed triangle has at most one common neighbor in $H$. If the maximum edge degree sum of $H$ is at most 13, then $b(H)\le7$. In particular, a high-cost leave in this branch must have a maximum degree-sum edge with at most five vertices outside its two neighborhoods.

## Bounding the degrees

Suppose $b(H)\ge8$. The degree-sum bound on edges gives
$$
\sum_x(d_H(x)-6)^2
=\sum_{xy\in E(H)}(d_H(x)+d_H(y))-732
\le35 .
$$
A vertex of degree at least nine would contribute at least nine, and nine of its neighbors, of degree at most four, would contribute at least 36. Thus the maximum degree is at most eight.

Write $j,ell$ for the number of vertices of degrees eight and seven, and put $D=\sum_x(6-d_H(x))_+$. Since the total degree is 118, we have $2j+ell=D+4$. All vertices of degree at least seven form an independent set. Its incident edges cross the cut separating it from the rest, so $8j+7ell\le51$.

If $j\ge1$, an eight-vertex's eight neighbors have degree at most five, so $D\ge8$. Consequently $2j+ell\ge12$ and $51\ge8j+7ell\ge84-6j$. This forces $j\ge6$. In fact $j=6$ and $ell=0$ by the cut bound. Thus $D=8$, and there are exactly eight vertices of degree at most five, all of degree five. All six vertices of degree eight would be adjacent to each of the eight, which is impossible.

It follows that $j=0$, $ell\le7$, and $D\le3$.

## Counting the packed triangles

Let $T$ be a packed triangle. Its vertices are independent in $H$. If no exterior vertex meets all three, then at most one exterior vertex meets two. Otherwise two different witnesses would either witness one side twice or permit a two-for-one exchange on two distinct sides. Hence the sum of the three degrees is at most 17. In case of equality, every exterior vertex sees a vertex of $T$.

If a vertex $w$ is a common witness of all three sides, then every exterior vertex other than $w$ has at most one contact with $T\cup\{w\}$. Two contacts in $T$ would give a second witness, and a contact to both $w$ and a vertex of $T$ would close a triangle in $H$. Summing the degrees on these four vertices gives at most $6+15=21$. Thus the degree sum on $T$ is at most $21-d_H(w)$.

Call a vertex low if its degree is at most five. With at most two low vertices and minimum degree at least four, each packed triangle meets a low vertex. The total packing capacity at those vertices is at most thirteen: the capacity at degree $d$ is $\lfloor(18-d)/2\rfloor$, and $D\le3$ permits at most one vertex of degree four and at most one other of degree five in this case. If the minimum degree is three, its vertex is the unique low vertex. At most seven packed triangles use it. Any other packed triangle has degree sum at least 18 and must consist of all three of this vertex's neighbors, so there is at most one more.

Therefore there are exactly three low vertices $L$, all of degree five. There are seven vertices of degree seven and nine vertices $M$ of degree six. Every packed triangle meets $L$, because the degree sum is now at most 17 for every packed triangle. Each triangle with precisely one vertex in $L$ has its other two in $M$, has degree sum 17, and has no common witness of all three sides. It follows that each of these triangles dominates all the vertices outside it in $H$.

Set $s=e_H(L)$. This is 0, 1, or 2. The triangles meeting $L$ in at least two vertices use distinct pairs of $L$ outside $H$. Thus there are at least $p\ge11+s$ triangles with just one low vertex. Write $p_x$ for the number of them through $x\in L$. For each $x$, their pairs in $M$ are disjoint, so $p_x\le4$. They use $2p$ distinct edges from $L$ to $M$ in the packing. In particular,
$$
e_H(L,M)\le27-2p\le5-2s.
$$

For each pair of distinct low vertices $x,y$ nonadjacent in $H$, the vertex $y$ must meet each of the $p_x$ disjoint pairs in $M$ associated with $x$. Each edge of $H[L,M]$ can serve this requirement for at most two choices of the other low vertex. Hence
$$
\sum_{x\in L}(2-d_{H[L]}(x))p_x\le 2e_H(L,M).
$$
For $s=0$ the left side is at least 22 and the right side is at most 10. For $s=1$ the bounds are 12 and 6. For $s=2$ the middle vertex of the two-edge path contributes zero, so the bounds are $p-4\ge9$ and 2. All cases contradict the inequality.

## Use with a degree-sum edge

If $b(H)\ge8$ under the no-double assumption, the maximum edge degree sum is therefore at least 14. For an edge attaining that sum its two neighborhoods are disjoint and independent by triangle-freeness. Their complement has at most five vertices. This restriction concerns only the 59-edge leave with no doubles. The proof used domination by the light triangles of degree sum 17 to count missing edges across two disjoint groups of vertices.

## The 58-edge companion

The same method restricts the 58-edge case. Suppose $J$ has order 19 and a maximum packing of fourteen triangles, each of whose sides has at most one witness in the triangle-free leave $H$. Suppose $e(H)=58$, $b(H)\ge8$, and all edge degree sums are at most 13. Then $H$ has maximum degree seven, has six or seven vertices of degree seven, and has total degree deficit $D=\sum_x(6-d_H(x))_+\in\{4,5\}$. That deficit must be spread across at least two vertices.

First, $\sum_x(d_H(x)-6)^2\le46$. A vertex of degree at least nine contributes at least nine, and nine of its neighbors contribute at least 36. The remaining nine vertices have total degree deviation at least 17: the whole deviation is two, while the degree deviation at the vertex of degree $d$ plus those of its nine neighbors is at most $(d-6)+9(7-d)\le-15$. The remaining square sum then exceeds one. This contradiction bounds the maximum degree by eight.

Use $j,ell$ as before. This time $2j+ell=D+2$ and $8j+7ell\le50$. If $j\ge1$, then $D\ge8$ as before. Therefore $4\le j\le6$. Let $L$ be the vertices of degree at most five, and $M$ those of degree six.

* If $j=4$, the bounds force $ell=2$ and $D=8$. Thus $L$ has eight vertices of degree five and $M$ has five vertices. Write $z$ for the edges from the vertices of degree at least seven to $M$. Only vertices of degree seven can supply them, so $z\le10$. Those vertices and the vertices of degree eight send $46-z$ edges to $L$. The edges from $L$ to $M$ are at most $40-(46-z)$. Mantel's theorem on $M$ shows that its degree sum is at most $12+z+(z-6)\le26$, contradicting 30.
* If $j=5$ and $ell=0$, then $D=8$. The five vertices of degree eight saturate every vertex of $L$, leaving the six vertices of $M$ with no neighbors outside $M$. Their degrees cannot be six.
* If $j=5$ and $ell=1$, then $D=9$. The five vertices of degree eight need 40 incidences to $L$. With just eight low vertices their degree sum would be only 39. Thus there are nine low vertices of degree five and four vertices of $M$. Now $z\le4$, and the degree sum on $M$ is at most $8+z+45-(47-z)\le14$, contradicting 24.
* If $j=6$, then $ell=0$ and $D=10$. The 48 incidences from the vertices of degree eight force at least ten low vertices, since nine vertices have degree sum at most 45. Thus $L$ has ten vertices of degree five and $M$ has three vertices. Only two incidences remain at $L$ for edges to $M$. Even with a triangle inside $M$, its degree sum would be at most eight, contradicting 18.

We now have $j=0$, $ell\le7$, and $D\le5$. If $D\le3$, the packing argument above again forces three low vertices of degree five. Here $|M|=11$. Let $p_x,p,s$ be as above. Then $p\ge11+s$, $p_x\le5$ and $e_H(L,M)\le33-2p$. For distinct nonadjacent $x,y\in L$, domination gives $d_H(y,M)\ge p_x$. Also $d_H(y,M)+2p_y\le11$, by counting the edges from $y$ to $M$ in the leave and in the selected triangles.

* If $s=0$, summing the domination bounds over both choices of $x$ for each $y$ gives $e_H(L,M)\ge p$. With $p\ge11$ and $e_H(L,M)\le33-2p$, both bounds must be equalities and $p=11$. Equality forces $d_H(y,M)=p_x$ for both $x\ne y$, so all three $p_x$ are equal. Their sum cannot be 11.
* If $s=1$, let $xy$ be the edge and $z$ the remaining low vertex. We have $2p_x+p_z\le11$ and $2p_y+p_z\le11$, hence $p\le11$. This contradicts $p\ge12$.
* If $s=2$, let $x,y$ be the endpoints of the two-edge path and $z$ its center. The endpoints have at most four neighbors in $M$ each. From their nonadjacency and domination we get $p_x,p_y\le4$. With $p_z\le5$ and $p\ge13$, equality holds. In that case $e_H(L,M)\ge p_x+p_y=8$, while $e_H(L,M)\le33-2p\le7$.

Thus $D=4$ or 5. If the entire deficit lies at one vertex, it has degree two or one. No packed triangle avoiding that vertex can have a common witness of degree less than four, since the only low vertex has fewer than three neighbors. Thus every packed triangle must contain that vertex, which can support at most eight. This excludes the last single-vertex deficit patterns.

The maximum degree-sum edge still needs to be handled when it has sum 13 and the deficit is distributed in one of these remaining ways. For larger degree sums the remainder has at most five vertices.

The [dominating-pair argument](ORDER19-TIGHT-CENTERS.md) now reduces the edge-degree-sum-13 branch to three degree types, all of total deficit five.
