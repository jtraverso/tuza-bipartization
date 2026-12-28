# Concentration on the two sides of the cut

At order 19 take $r=14$, $e=100$ or $101$, and let $H$ be the unused graph of a maximum packing. Thus $h=e(H)\ge58$. Use the [witness-degree openings](WITNESS-DEGREES.md), with one double opened in each partner pair, and let $F$ be the resulting triangle-free graph. All unopened triples are independent in $F$.

**Lemma.** If a minimum internal cost cut of $F$ costs $c\le7$, at most two vertex-disjoint unopened triples can be monochromatic in that cut.

Here and below, a contact is an edge of $H$ unless $F$ is specified. The proof uses two properties of each unopened triple.

* In any set of outsiders the contacts exceed the number of outsiders by at most two. More precisely, the sum of $(j-1)_+$ over outsiders making $j$ contacts is at most two.
* If an outsider sees at least two points of the triple and the triple is not a single, then that outsider sees all three in $F$. Indeed either it already sees all three or it witnesses a base in an unopened partner. Opening the other partner joins that witness to the common apex.

## 1. Three disjoint monochromatic triples leave at most one missing pair

Write $X$ for the number of crossing edges of $H$ and $c_H=h-X$. Then $X\ge51$ and $c_H\le7$. Suppose three disjoint triples are monochromatic. If all lie on one side and the opposite side has $b$ points, then
$$
 X\le(19-b-9)b+3b+6\le48.
$$
Thus one side contains two triples $P,Q$ and the other one triple $T$. Write the parts as $P\cup Q\cup U$ and $T\cup V$, with $u=|U|$, $v=|V|$, $u+v=10$. Let $l$ count missing pairs of $H$ between $U,V$.

Write $a$ for the total extra contacts of $P,Q$ from $V$, and $b$ for those of $T$ from $U$, counting only positive excesses as above. The rectangle from $P\cup Q$ to $T$ has at most $6+\min(4-a,2-b)$ edges by counting from both ends. Hence
$$
\begin{aligned}
 X&\le uv-l+2v+a+u+b+6+\min(4-a,2-b)\\
  &=(u+2)(v+1)+4-l+\min(4+b,2+a)\\
  &\le52-l .
\end{aligned}
$$
In particular $l\le1$, $a\ge3$, $b\ge1$. Both $P,Q$ receive an extra contact from $V$, and $T$ receives one from $U$. The product must be at least 41, so it is 42 and $(u,v)$ is $(4,6)$ or $(5,5)$. There is no edge of $F$ within $U$ or within $V$, because any two such points share a neighbor across the rectangle.

## 2. A full rectangle

Let $l=0$. For each of the three triples other than singles, an opposite point of the rectangle sees its entire triple in $F$. No point of that triple can have an internal edge to the rectangle on its own side. If there are no singles, the only internal edges of $H$ run between $P,Q$. There are at most five such edges by the contact bound. But $c_H\ge58-52=6$.

If there is a single, there is only one. Indeed the already required extras consume at least one on each triple and at least five in total, including the rectangle between triples if needed. Two singles would permit at most four. With one single, $X=51$, $c_H=7$ and all five extras must be used. The other two triples receive both extras from the opposite rectangle points. To see this directly, the effective extra count is $a+b+\min(4-a,2-b)$, with the allowance on the side containing the single decreased by one. An extra edge above six between the triples would consume an extra on each side, wasting one of the five. Thus the edges of $H$ between $P,Q$ form a matching of size $m\le3$.

Only the apex of the single can send internal edges to the rectangle, since the two base endpoints have a common witness there on the opposite side. It must send at least $7-m$ such edges in $H$. This precludes any neighbor in the opposite rectangle in $F$. By local optimality of the cut, the apex must have at least $7-m$ crossing edges in $F$. If the single is $P$ or $Q$, only the three points of $T$ are available. If it is $T$, at most $6-m$ points of $P\cup Q$ are available since the neighbors must avoid taking both endpoints of any matching edge. Both bounds are too small.

## 3. One missing pair

Let $l=1$ and let $ij$ be the missing pair, $i\in U$, $j\in V$. We need equality throughout the crossing bound. Thus $X=51$, $c_H=7$, $a=4$, $b=2$. Each triple has two extras from the opposite rectangle and every such outside point makes at least one contact. The edges between any two triples on opposite sides form a perfect matching. The internal edges between $P,Q$ form a matching of size at most three.

For an internal edge of $H$ from $U$ to $P$ or $Q$, its endpoint in $U$ must be $i$. Moreover the triple must have a unique common witness $j$ seeing all three vertices. Indeed any other witness seeing the whole triple in $F$ would create a triangle with this edge. This rules out the partner case with two different witnesses. At most two points of such a triple see $i$, because some point of $V$ other than $j$ has a contact with the triple and also sees $i$. The analogous conclusion holds for edges from $V$ to $T$.

These internal contacts cannot occur on both sides. If they did, $i$ would see all of $T$ and some point of $P$ or $Q$ matched into $T$, violating triangle-freeness. If $i$ sends internal contacts to both $P$ and $Q$, they share the witness $j$, so there are no edges between them. The internal count is then at most four. In every other case it is at most $3+2=5$. This contradicts $c_H=7$ and proves the lemma. $\square$

## Consequence for restoration

Let $t$ be the total number of unopened triples and $m$ the number monochromatic in the cut. Restoring the withheld bases and the triples gives $b(J)\le c+r+2m$. A counterexample requires $m\ge\lceil(15-c)/2\rceil\ge4$. By the lemma these monochromatic triples are hit by at most six vertices, the union of a maximal disjoint subfamily. The conclusion applies in particular for $t=6$, since $e(F)\ge74$ and the [six-triple cut estimate](SIX-REMAINING.md#3-a-cut-of-cost-at-most-seven) gives $c\le7$. For larger $t$ the cut-cost hypothesis must still be checked. A small hitting set alone does not bound the expense of moving its vertices.
