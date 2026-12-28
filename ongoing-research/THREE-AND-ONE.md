# Three triangles through one center and a fourth across the cut

Use the [same opening rule and notation](TWO-CENTERS.md) for $P,H,F,h,r,T$. Assume $n\ge19$, $r\ge14$ and $h\ge T-27$. Suppose a cut costs at most seven on $H$ and one side contains three remaining triangles through a vertex $x$. Then **the opposite side contains no remaining triangle**. This applies at $n=19$ to both $e(J)=100$ and $101$ when $r=14$, even if the three triangles have multiple witnesses.

## 1. The two contact counts

Let $A$ consist of $x$ and its three disjoint leaf pairs, and suppose there is a remaining triangle $B$ across the cut. Write the sides as $A\cup U,B\cup V$, where $u=|U|$, $v=|V|$, $u+v=n-10$. Write $l=uv-e_H(U,V)$, $p=e_H(\{x\},V)$ and $\alpha=e_H(A,V)-3v$. All edges counted below are unused, that is, in $H$.

Let $a$ be the total of $(j-1)_+$ over incidences of a point of $V$ with a triple of $A$ in which it sees $j$ points. Each triple permits at most two extra contacts. The center is counted three times, so
$$
 \alpha\le a-2p\le6-2p .
$$
Equality in the first inequality means that every point of $V$ meets each triple. The triangle $B$ sends at most $u+9$ contacts to $A\cup U$. Thus the number $X$ of crossing edges satisfies
$$
 T-34\le X\le uv-l+3v+\alpha+u+9
       =(u+3)(v+1)+6+\alpha-l . \tag{1}
$$
For $n\ge21$ this is impossible since $\lfloor(n-6)^2/4\rfloor+12<T-34$, starting at $68<71$ and continuing by consecutive differences. At 20 we need equality at 61, hence $u=4,v=6,l=p=0,a=6$. Each leaf pair must then have two witnesses in $V$. Those two witnesses are a partner base, yet every point of $U$ sees both, impossible.

## 2. The narrow rectangle at order 19

Now $X\ge51$. Put $\delta=42-(u+3)(v+1)\ge0$. Then
$$
 \alpha\ge3+l+\delta .
$$
We have $u\ge2$ since $u\le1$ gives $\delta\ge6$. If $u=2$ or $5$, then $\delta=2$, forcing $p=0$, $l\le1$ and $a\ge5$. Two witnesses in $V$ on some leaf pair would require $l\ge u$ as above. Larger $u$ gives $\delta\ge6$. Hence $(u,v)$ is $(3,6)$ or $(4,5)$.

In fact $l<u$. Otherwise $u=l=3$, $p=0$ and $a=6$. All three leaf pairs have partner bases in $V$, disjoint because the three partner triangles contain $x$. Each point in $U$ must miss a point of each such pair, costing at least nine missing entries. Thus two extra contacts from $V$ on a triple always require a single point seeing the whole triple. We have $p\le1$ and only three possibilities.

## 3. The center misses $V$

For $p=0$ we have $a\le3$, hence $a=\alpha=3$, $l=0$, $X=51$. Each leaf pair has a witness in $V$ and every point of $V$ meets it. All $u+9$ allowed contacts from $B$ to $A\cup U$ are used. Every vertex of $A\cup U$ sees $B$.

Let $i$ be the number of points of $B$ seeing $x$ and $k$ the number of leaf pairs that have a second witness in $B$. Each such witness forms a partner base with the first witness in $V$. Thus it misses $U$ entirely. The $k$ points are distinct because the partners contain $x$, and none sees $x$. Hence $k\le3-i$. Write $e_H(A,B)=7+d$. Counting from the three triples gives
$$
 7+d+2i\le9+k .
$$
Since $d\ge i-1$ and $i\ge1$, this forces $i=1$ and $d\le k\le2$.

If $d=0$, both extra contacts received by $B$ come from $U$. They must come from a single witness seeing all of $B$, since two witnesses in $U$ would share the whole of $V$. Thus $B$ sends no internal edge to $V$. Also $x$ misses that full witness in $U$, as it sees a point of $B$.

If $d=1$, the two extra contacts on $B$ come from one point of $A$ and one of $U$, necessarily a partner base. The point in $A$ cannot see $V$ and so must be $x$. This contradicts $i=1$.

If $d=2$, then $k=2$. The two second witnesses in $B$ see no point of $U$, so the third point sees every point of $U$. This third point is the one seeing $x$, ruling out all contacts from $x$ to $U$. Neither second witness sees $V$ since it sees both leaves of a pair that every member of $V$ meets. Thus again there are no internal edges on the side of $B$.

Every leaf sees $V$ and cannot see $U$. Between any two leaf pairs there is at most one internal edge, since a witness in $V$ for either pair sees at least one leaf of the other pair, which therefore sends no edge to the first. Both outside sets are independent. The internal cost is at most $3+u-1\le6$, whereas $h-X\ge7$.

## 4. One contact at the center and five extra contacts

Now $p=1$, so $a\ge5$. Let $z$ be the neighbor of $x$ in $V$. If $a=5$, then $\alpha=3$, $l=0$, $X=51$. The point $z$ sees two full triples. Every point of $V$ sees each of the three triples. Again every point in $A\cup U$ sees $B$, with both extra contacts used. At least seven internal edges are required.

Let $s,t$ be the last leaf pair. At least one of them sees $V$. At most one can send edges to $U$, and each has at most one contact with each of the first two triples since $z$ is their full witness. Together they send at most two edges to those triples if both see $V$ and at least one sees $z$, since that one cannot see any of the first two triples internally. If neither sees $z$, they have at most four such edges in total and none to $U$. If one leaf misses $V$, the other sees all of $V$ since the extra contact then involves $x$. Thus in every case the internal count on this side is at most $\max(4,u+2)\le6$.

If both extra contacts of $B$ come from $U$, a full witness there forbids all internal edges from $B$ to $V$. They cannot both come from $A$, since the sum of contacts from $B$ to the three triples is at most ten, while nine edges to $A$ with $x$ counted three times would need at least eleven.

It remains that $B$ has a partner base with one endpoint in $A$ and one in $U$. The first endpoint must miss $V$, so it is a leaf, say $s$. It sees two points of $B$. These cannot see $V$ because they see the second endpoint in $U$. The third point of $B$ sees $t$, since $t$ sees some point of $B$ and cannot have a common neighbor with $s$. Indeed $x,t$ already have witness $z$ and $s$ misses $z$. But $t$ sees all of $V$, so the third point also misses $V$. The internal count is again too small.

## 5. Three full triples

If $p=1$ and $a=6$, then $z$ sees all seven points of $A$. At most one unit can be lost among missing pairs of $U\times V$, missed incidences from $V$ on the three triples and the shortfall from $u+9$ contacts to $B$. In particular $l\le1$, $X\le52$ and at least six internal edges are needed.

If $l=1$, all other counts are tight. Each point of $A$ sees $B$. No point of $B$ can see more than one point of each of the three triples. Consequently $e_H(A,B)+2i\le9$ with $i=d_H(x,B)\ge1$, forcing exactly seven edges to $A$. Both extra contacts on $B$ are from $U$, hence there is a full witness there. The only possible internal contact from $B$ to $V$ goes to the missing endpoint in $V$, and there is at most one such edge since both extras on $B$ are spent. Internal edges from $A$ to $U$ require the missing endpoint in $U$ and the missing endpoint in $V$ must then be $z$. Every other point of $V$ sees a leaf of each pair, ruling out at least three of the seven possible edges. There are at most five internal edges in all.

Finally let $l=0$. There is no internal edge on the side of $A$. If $B$ gets two extra contacts from $U$, it has a full witness there and cannot see $V$. Otherwise $B$ sends at least seven edges to $A$, since it sends at least $u+8$ to $A\cup U$. Each point of $B$ sees at most three points of $A$, so all three see $A$ and none sees $z$. With both extra contacts spent across the cut this leaves at most $v-1\le5$ internal edges. If fewer than two extras were spent, at least one unit was lost, so $X\le51$. At most one extra remains, giving at most $v\le6$ internal edges where seven are required. This last contradiction proves the assertion. $\square$

## Consequence

In both order-19 profiles with $r=14$, if the cut costs at most seven on $F$ and one side has three monochromatic remaining triples through one point, all monochromatic remaining triples lie on that side. By the [common-center argument](CENTER-EXCHANGE.md) a counterexample then needs another such triple missing the center. The proof does not rule out a one-sided family without a common center, nor three pairwise intersecting triples with three different intersections.
