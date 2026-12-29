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
