# Two centers on opposite sides of a cut

Let $P$ be a maximum packing of $r$ edge-disjoint triangles in a simple graph $J$ of order $n$. Let $H$ consist of the unused edges, and write $h=e(J)-3r$. Form $F$ by [opening every double except one per partner pair](OPENING-TOGETHER.md). The [additional single openings](WITNESS-DEGREES.md) are allowed. A triangle of $P$ is **remaining** if it was not opened. All contacts below are edges of $H$ unless otherwise specified.

Call a remaining triangle ordinary if it has at most one witness in all, counting common neighbors on its three sides. The two other possibilities are a unique witness of all three sides and a triangle left over from a partner pair. In the latter case the two witnesses of the base are the endpoints of the partner base. No further witness of either base is possible.

**Theorem.** Suppose $n\ge19$, $r\ge14$, $T=\lfloor n(n-1)/4\rfloor$, $h\ge T-27$ and a cut of $F$ costs at most seven internal edges. Suppose each side contains at least two remaining triangles.

* For $n\ge20$ these hypotheses are incompatible.
* For $n=19$ and $h\ge59$, these hypotheses are also incompatible, by the [multiple-witness bound](TWO-CENTER-BOUNDARY.md).
* For $n=19$ and $h=58$, we have $b(J)\le2r$ if on each side one can choose two ordinary remaining triangles.

In particular $h\ge T-27$ holds at $r=14$ under $e(J)-r>T$. The result requires only the indicated four triangles. Other remaining triangles are allowed, including ones through neither center. When six triangles remain, the [cut bound](SIX-REMAINING.md#3-a-cut-of-cost-at-most-seven) provides a cut of cost at most seven under this density hypothesis. The distribution between its sides is an additional condition.

## 1. Two intersecting pairs

Write $X$ for the number of crossing edges in $H$. We need $X\ge h-7\ge T-34$.

Suppose the two chosen triples on one side are disjoint. With two disjoint triples also on the other side, let $u,v$ count the other points on each side. A triple receives at most two extra contacts above one per outsider, so
$$
 X\le uv+2u+2v+12+8\le\lfloor(n-8)^2/4\rfloor+16 .
$$
Here the twelve is the allowance of one contact per outsider from the two opposite triples to each of the first two. Extra contacts in the central rectangle are counted at most once in the upper bound by using the allowance from its first side.

If the opposite triples meet, use their union of five points and the same notation for the other points. Counting from the disjoint triples in the central rectangle gives
$$
 X\le uv+2u+2v+10+8\le\lfloor(n-7)^2/4\rfloor+14 .
$$
Both bounds are below $T-34$ for $n\ge20$. At order 19 the first is at most 46 and the second at most 50. Thus each chosen pair meets at one point. Denote the centers by $x,y$ and their five-point sets by $A,B$, respectively. Each consists of its center and two disjoint leaf pairs. Denote the other points on the respective sides by $U,V$ of sizes $u,v$, where $u+v=n-10$.

## 2. The contact budget

Let $l=uv-e_H(U,V)$, $R=e_H(A,B)$, and
$$
 \alpha=e_H(A,V)-2v,\qquad \beta=e_H(B,U)-2u.
$$
Then
$$
 X=uv+2(u+v)+10+S-l,\qquad S=\alpha+\beta+R-10. \tag{1}
$$
Let $a$ be the sum of the positive extra contacts from $V$ on the two triples in $A$. Thus an outsider seeing $j$ points of one triple contributes $(j-1)_+$ for it. Define $b$ symmetrically from $U$. Put $p=d_H(x,V)$, $q=d_H(y,U)$, $i=d_H(x,B)$ and $j=d_H(y,A)$, writing $d_H(z,D)$ for the number of neighbors in $D$. Counting the center twice gives
$$
 \alpha\le a-p,\quad\beta\le b-q,\qquad
 R\le10+4-a-i,\quad R\le10+4-b-j.
$$
In particular
$$
 S\le4+\min(b-i,a-j)-p-q . \tag{2}
$$

A second comparison is useful. Let $\epsilon$ indicate the edge $xy$ in $H$. Count contacts to $A$ from the four leaves in $B$. The result is at most $8+4-a-(i-\epsilon)$. Add the $j$ contacts from $y$, then average with the transposed inequality. This gives
$$
 R\le8+4-(a+b)/2+\epsilon,\qquad
 S\le2+(a+b)/2+\epsilon-p-q\le7 . \tag{3}
$$
In the ordinary case both occurrences of the allowance 4 in the count can be reduced to 2, giving
$$
 S\le(a+b)/2+\epsilon-p-q\le3 . \tag{4}
$$

## 3. From order 20 on

For $n\ge21$, (1) and (3) give
$$
 X\le\lfloor(n-10)^2/4\rfloor+2(n-10)+17<T-34 ,
$$
starting at $69<71$ and continuing by consecutive differences.

At $n=20$ we require $S\ge6+l+25-uv$. Thus $l\le1$ and $u,v\ge4$. Neither triple in $A$ can have two contacts in excess from $V$ unless one contributor sees $x$. Indeed otherwise the leaf pair would have two witnesses in $V$, making it a partner base. Every point of $U$ would miss at least one of these two witnesses, forcing $l\ge u$. Thus $p=0$ implies $a\le2$, and similarly for $q,b$.

If $p+q\ge2$, (3) gives $S\le5$. If $p+q=1$, one of $a,b$ is at most two, so again $S\le5$. Finally $p=q=0$ gives $a+b\le4$ and the same bound. This rules out order 20.

## 4. The ordinary boundary at order 19

At order 19 we need $S\ge3+l+20-uv$. For four ordinary triples (4) forces equality. Hence $\{u,v\}=\{4,5\}$, $l=p=q=0$, $a=b=2$, $\epsilon=1$, $R=9$, $X=51$, $h=58$. The internal cost of $H$ and of $F$ is seven. No released edge is internal.

Each leaf pair has one common neighbor in the opposite outside set, and every member of that set sees at least one of the pair. Since these witnesses exhaust the extra contacts, the centers see only each other across the cut. Every two opposite leaf pairs are joined by a perfect matching. Indeed the eight leaf-to-leaf edges have at most two per pair of pairs, with maximum degree one in each such rectangle.

Every leaf has a contact in the opposite outside set, so none sees a point of the outside set on its own side. Within the four leaves on one side there is at most one edge. The witness of either pair sees a point of the other pair, prohibiting internal neighbors for that point in the first pair. This leaves at most one eligible point in each pair. The sets $U,V$ are independent. Consequently at least five internal edges are at the two centers, joining them to $U,V$ respectively.

There are no additional monochromatic **remaining** triangles. On the side of $x$, a third one through $x$ would need two points in $U$, with at least four witnesses in $V$. One avoiding $x$ must likewise avoid using two points in $U$, so it must use one point $z$ of $U$ and one leaf from each pair. Both leaves see $V$, and $z$ sees all of $V$. By the two-side rule, the leaves have the same unique neighbor in $V$ and cannot share a neighbor in $B$. Hence in each opposite leaf pair their contacts are complementary. The point $z$ sees at least one point in each opposite pair, giving it a second witness with one of the leaves, a contradiction. The other side is identical.

## 5. A simultaneous pair exchange

Here is the general exchange, valid without restrictions on the order or the cut. Suppose $xy$ is unused and $xst,ysu$ are packed, with $x,y,s,t,u$ distinct. If $st$ and $su$ have distinct witnesses $a,b$ respectively, then
$$
 xst,\ ysu\quad\longrightarrow\quad xys,\ sta,\ sub
$$
increases the packing. Indeed $xys$ uses the two packed spokes and $xy$. The other triangles use the old bases and four unused spokes. The witnesses cannot be either center because $sx,sy$ are packed, and neither can be the other leaf because $st,su$ are packed. The only possible repeated spoke would be at $s$ with $a=b$. Thus if both bases have witnesses, their witness sets are the same singleton.

Return to the boundary of Section 4. We claim that $x$ cannot occur in any packed triangle $xst$ on two leaves of $B$. They must belong to different leaf pairs because the two pair edges are already packed. Each of $s,t$ sees one point of each leaf pair in $A$.

* If the two choices differ in some pair $a_1,a_2$ in $A$, they form a perfect matching. Say $sa_1,ta_2$ are unused. The pair $a_1,a_2$ has a witness $z$ in $V$. Replace $xst,xa_1a_2$ by $xsa_1,xta_2,a_1a_2z$ as in the [one-center exchange](CENTER-EXCHANGE.md#3-exchanging-two-pairs).
* Otherwise $s,t$ share a witness in each of the two leaf pairs in $A$. But $ysu$ is packed for the mate $u$ of $s$ in $B$, and $su$ has a witness in $U$. This is the simultaneous exchange just proved.

The same conclusion holds at $y$.

## 6. Switching both centers

In general, take two opposite centers joined by an unused edge. For each center $z$ let $I_z$ be its internal degree in $H$, $D_z$ its crossing degree in $H$ excluding the other center, and $p_z$ the number of packed triangles in which $z$ is the only point on its side. Write $m_0$ for the number of monochromatic packed triangles avoiding both centers. Moving both centers keeps their joining edge across the cut. No packed triangle uses both. Thus the new cost is exactly
$$
 r+c_H+2m_0+\sum_{z\in\{x,y\}}(D_z-I_z+2p_z),\qquad c_H=h-X.
$$
Here we count all of $P$, including opened triangles.

In our boundary $c_H=7$, $I_x+I_y\ge5$, $D_x=D_y=0$ and $m_0=0$. Indeed an opened monochromatic triangle would have internal released edges. If $I_x\ge2$, no triangle $xst$ counted by $p_x$ can use $s\in V$. The pair $xs$ has at least two witnesses in $U$. The point $t$ cannot be $y$, and whether $t$ is a leaf or belongs to $V$ it sees some point of $U$. Hence $st$ also has a witness, violating the two-side rule. Section 5 excludes two leaves, so $p_x=0$. The same argument applies to $y$.

At least one center satisfies this condition. The other can use at most four pairs since there are at most nine opposite points besides the other center. Consequently the new cost is at most
$$
 r+7-5+2\cdot4=r+10\le2r .
$$
If both internal degrees are at least two the bound improves to $r+2$. This finishes the proof. $\square$

## Scope at order 19

At $r=14$ write $e=e(J)$. For $e=101$, no cut of $F$ of cost at most seven can have two remaining triangles on each side. At $e=100$, such a distribution in a counterexample requires exactly 51 crossing edges of $H$ by the [boundary proof](TWO-CENTER-BOUNDARY.md), seven internal edges of $H$, and no internal released edge. On at least one side at most one of the monochromatic remaining triangles is ordinary. These are necessary conditions. Distributions with fewer than two on one side and cuts of higher cost still require arguments. Neither numerical profile is closed by these results alone.
