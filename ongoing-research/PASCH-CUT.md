# Four pairwise intersections on one side of a cut

Let $n=19$ and use the [two-center opening rule](TWO-CENTERS.md). Suppose the unused graph $H$ has $h\ge58$ edges and at most seven internal edges in the cut. We show that four pairwise intersecting remaining triples on one side, with no point on three of them, cannot coexist with a remaining triple on the opposite side.

## The six positions

Label the four triples by the vertices of an abstract $K_4$. Each pair meets in a different point since the packing is edge-disjoint and there is no triple intersection. Thus the six points of their union $A$ are the six edges of the abstract $K_4$, and each triple consists of the three edges through its label. This is the Pasch configuration. Only the three pairs of opposite edges can be adjacent in $H[A]$. Here opposite means disjoint as edges of the abstract graph.

Write $B$ for a remaining triple across the cut, with $U,V$ the other points on the respective sides. Let $u=|U|$, $v=|V|$, $l=uv-e_H(U,V)$, $R=e_H(A,B)$ and $\alpha=e_H(A,V)-2v$. All contacts below refer to $H$. Each point of $A$ belongs to exactly two of the triples. Each triple receives at most two extra contacts, counting $(j-1)_+$ for a point seeing $j$ members. Thus
$$
 \alpha\le4,\qquad 2R\le 12+8-2\alpha .
$$
The second inequality uses the remaining extra contacts after at least $2\alpha$ have been spent on $V$. The number $X$ of crossing edges satisfies
$$
 51\le X\le uv-l+2v+\alpha+u+8
       =(u+2)(v+1)+6+\alpha-l\le52-l .
$$
Since $u+v=10$, we have $(u,v)=(4,6)$ or $(5,5)$ and $l\le1$. Both $U$ and $V$ are independent. Two extra contacts from $V$ to any one triple must come from a point seeing all three members. Otherwise the two witnesses would form a partner base, but they have a common neighbor in $U$, impossible. The same argument holds for contacts from $U$ to $B$.

## When $\alpha=4$

All four triples have a full witness in $V$. Every point of $V$ meets each triple. No extra contact from $B$ to the four triples is available. Therefore each point of $B$ sees at most two points of $A$, necessarily opposite if there are two. We have $R\le6$, and $B$ receives at least $u+7$ contacts across the cut.

First take $l=0$. No internal edge goes from $A$ to $U$. If $B$ receives two extras from $U$, its full witness precludes internal edges to $V$. Thus only the three possible edges in $A$ need be paid. Otherwise we need $R=6$ and one extra from $U$. Every point of $A$ must see $B$. Indeed a miss would require another point of $A$ to contribute an extra. That extra and the one from $U$ would form a partner base, impossible because every point of $A$ sees $V$ and $U,V$ are completely joined. Thus the three points of $B$ see the three opposite pairs, ruling out every edge in $A$. Only the point of $B$ outside the witnessed pair can have neighbors in $V$. This costs at most $v\le6$, and $X=51$ requires at least seven internal edges.

Now take $l=1$. We need $u+8$ contacts to $B$, so $R=6$, both extras are from $U$ and again the three opposite pairs share witnesses in $B$. Only the endpoint of the missing pair in $V$ can see $B$ internally, with at most one contact. Likewise only the endpoint in $U$ can see $A$ internally, and it misses at least two points there because every one of its neighbors in $V$ meets all four triples. At most five internal edges result, too few.

## When $\alpha=3$

All other inequalities in the crossing count are tight. In particular $l=0$, $X=51$, $B$ receives $u+8$ contacts, each point in $A\cup U$ sees $B$, and $6\le R\le7$. At least six extras come from $V$ to the four triples. At least two triples have full witnesses there, so at most one point of $A$ misses $V$.

If $R=6$, both extras on $B$ come from $U$, and there is no internal edge from $B$ to $V$. If all of $A$ sees $V$, at most three internal edges remain. Otherwise denote the point missing $V$ by $z$. The two triples through $z$ can receive at most one extra each from $V$. Thus precisely six extras are used, one on each triple through $z$ and two on each of the others. A further extra from $B$ to one of the first two triples would give a partner base with one endpoint in $V$ and the other in $B$. Both see the full witness of $B$ in $U$, which is impossible. Hence each point of $B$ sees at most two points of $A$, opposite when there are two. As $R=6$ and every point of $A$ sees $B$, this excludes every internal edge of $A$. Only $z$ can send internal edges to $U$, at most five.

If $R=7$, the two extras on $B$ come from one point of $A$ and one of $U$. The point in $A$ must miss $V$ entirely by the partner rule, so it is $z$ as above. Let $s,t$ be its two neighbors in $B$. Neither can see another point of a triple through $z$, since each such triple already has a witness in $V$ on the pair avoiding $z$. Thus $s,t$ can see only $z$ and its opposite in $A$. These account for at most two of the six positions. The third point of $B$ must see at least four points of $A$. That alone would require at least $2\cdot4-4=4$ extra contacts, with only two left. This proves the exclusion. $\square$

## What a two-sided cut can still contain

At $r=14$, $e(J)=101$, consider a minimum cost cut of $F$ of cost at most seven in a counterexample. At least four remaining triples are monochromatic since paying for the cut, the withheld bases and the remaining triples costs at most $7+r+2m$ when $m$ are monochromatic. If both sides have such triples, one side has exactly one by the [two-center boundary](TWO-CENTER-BOUNDARY.md). The other side has at least three. Any two of these intersect by the [three-disjoint bound](MONOCHROMATIC-CONTACTS.md). No three have a common point by the [three-and-one bound](THREE-AND-ONE.md). A fourth would give the excluded six-point configuration. Thus the only two-sided distribution left is three pairwise intersecting triples with distinct intersections opposite a single triple. The same conclusion holds at 100 edges whenever one side has exactly one monochromatic remaining triple. This argument does not dispose of the one-sided distributions or higher cut costs.
