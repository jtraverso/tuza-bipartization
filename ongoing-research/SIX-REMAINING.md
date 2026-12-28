# Six remaining triangles and the five lowest degrees

Let $J$ be a simple graph, $n\ge19$, $T=\lfloor n(n-1)/4\rfloor$, and $Q_i=\lfloor(n-i)^2/4\rfloor$. Suppose the maximum number $r$ of edge-disjoint triangles is at least 14 and $e(J)-r>T$. Write $b$ for the minimum number of edges internal to a bipartition.

Choose a maximum packing maximizing the sum of squared degrees in the unused graph $H$. Let $h=e(H)$ and write its degrees in increasing order $d_1,\ldots,d_n$.

**Theorem.** Suppose $h>2n-7$ and
$$
 d_1\ge5,\qquad d_1+d_2+d_3\ge n-6,\qquad
 d_1+d_2+d_6\ge n-3,\qquad d_1+d_6+d_7\ge n-2.
$$
Then $b(J)\le2r$.

At order 19 and $r=14$, this settles both $e(J)=100,101$ when $d_1\ge5$ and $d_6\ge6$. In particular a counterexample must have a vertex of unused degree at most four or at least six vertices of unused degree five in **every** maximizing leave. The proof uses no enumeration.

## 1. A bound on common neighbors among the remaining pairs

Apply the [single-witness construction](SINGLE-RESERVES.md). Call a triangle remaining if it was not opened. Its degree sum is at most $n-3$. Every pair in such a triangle has at most one witness in $H$. Indeed the only possible exception is an unopened partner. Its degree sum is at most $n+3-2d_1\le n-7$ by the [five-vertex contact bound](OPENING-TOGETHER.md#2-how-many-openings-are-guaranteed), contrary to the second degree condition.

Consider a remaining triangle $abx$ of degree sum $n-3$. At most one outside vertex misses it entirely in $H$. This follows by counting contacts. There can be at most one extra contact, since the exception of a common witness on all three sides would give degree sum at most $n+2-d(w)$ with $d(w)\ge d_1+2$ by the maximizing swap.

Suppose $ac,bc$ are both pairs of remaining triangles, with $c$ outside $abx$. They are absent in $H$. If $cx$ belongs to $H$, every neighbor of $c$ other than $x$ is outside $abx$ and cannot see $x$. At most one sees $a$, at most one sees $b$, and at most one misses the triple. Hence $d(c)\le4$, impossible. Thus $c$ misses the triple. In particular **there is at most one such $c$**.

More generally, with the same one-witness bound on all remaining pairs, a remaining triple of degree sum $n-2-k$ without a common witness on all three sides has at most $k$ missed outsiders. If $d_1>k+3$, the same proof bounds the number of such $c$ by $k$.

## 2. Reducing the five vertices to six triangles

Let $S$ consist of the five lowest-degree vertices. By the last degree condition every remaining triple uses at least two points of $S$. By the third condition a triple using exactly two has degree sum $n-3$. Draw a graph $R$ on $S$ using all pairs belonging to remaining triples. For $t$ remaining triples, $g$ wholly inside $S$, we have $e(R)=t+2g$. Each edge from a triple extending outside $S$ has at most one common neighbor in $R$ by Section 1.

Suppose $t\ge6$. If $g>0$, then $e(R)\ge8$ and $g\le2$. For $g=2$ we would have the complete graph, where no edge can extend outside $S$. For $g=1$ there is a vertex of degree four, with at least three neighbors of degree at least three, since at most two edges are missing. The edges to those neighbors each have at least two common neighbors. At most two of them can belong to the unique triple inside $S$, a contradiction.

Thus $g=0$. If $R$ has a triangle, each of the other two vertices meets at most one point of it, giving at most six edges. Otherwise Mantel gives the same bound. Consequently $t\le6$, and in case of equality **every remaining triple has degree sum $n-3$**.

## 3. A cut of cost at most seven

Five or fewer triples suffice by the [previous argument](SINGLE-RESERVES.md#4-five-remaining-triangles-suffice-from-order-19). With six, the triangle-free enlarged graph $F$ has $f=e(J)-r-12\ge T-11$. We show $b(F)\le7$.

For $n\ge23$, $T-11\ge Q_2+5$ and $Q_1+1-f\le8$, so the [one-pentagon estimate](OPENING-TOGETHER.md#3-converting-the-supply-into-a-cut) suffices. For $19\le n\le22$ we give the short calculation behind the [pentagon method](PENTAGON-DEFICIT.md). Delete shortest odd cycles until the rest is bipartite. In a triangle-free graph on $m$ vertices a shortest odd cycle of length $j$ accounts for at most $2m-j$ edges, including incident edges, since each outsider sees at most two cycle vertices. A cycle of length at least seven at the first or second step would give respectively
$$
 f\le 2n-7+Q_7,\qquad
 f\le 2n-5+2(n-5)-7+Q_{12}.
$$
Three cycles would give $f\le4n-20+Q_{11}+1$. All three bounds are below $T-11$ on these four orders. Thus there are at most two cycles, both pentagons.

With two pentagons the total deficit from $Q_2+4$ is at most two. It counts imbalance of the bipartite remainder, missing cross pairs, missing contacts relative to two per cycle per exterior vertex, and the shortfall from ten between the cycles. Each exterior side has a vertex seeing the entire other side and two points on each cycle. Otherwise the imbalance plus the size of that side would be at most two, impossible since their sum is at least $\lfloor(n-10)/2\rfloor$. Place the two contact pairs on each cycle opposite their respective vertices. These pairs are disjoint and introduce no internal edges by triangle-freeness. Each unplaced point has one placed neighbor per side on its own cycle and at most two on the other. Its two exterior degrees have product at most two. If one vanishes, pay at most three by using that side. Otherwise their sum is at most three, so at most seven edges go to placed vertices and the cheaper side costs at most three. Pay at most one more between the unplaced points.

With one pentagon let the exterior parts have sizes $a,b$, $z=a+b=n-5$, and let $D$ be the number of missing cross pairs. The budget for missing contacts and missing cross pairs together is
$$
 U=Q_1+1-f-(Q_5-ab)\le8-(Q_5-ab).
$$
Call an exterior vertex good if it sees two cycle vertices and misses at most one opposite vertex. If each side has a good vertex there is an adjacent good pair. Otherwise each side has just one good vertex and every vertex with two contacts misses at least one opposite vertex. Counting missing degrees gives $2D\ge2(z-U+D)-2$, impossible.

If the first side has no good vertex, let $k,l$ count vertices with two contacts on the respective sides. The other side has such a vertex seeing all of the first side. Otherwise $2D\ge2k+l\ge a+z-2U+2D$, impossible since $a+Q_5-ab\ge\lfloor z/2\rfloor$. If $k>0$ some such first-side vertex misses at most two opposite vertices. Indeed $3k\le D$ and $a-k\le U-D$ would imply $2k\le U-a\le1$.

In either adjacent-pair case place their contact pairs as before. At most two missing incidences at the selected vertices cost at most four edges. The last cycle vertex costs at most $1+\lfloor\sqrt D\rfloor\le3$. If $k=0$, then $D\le U-a\le1$. Each cycle vertex has exterior degree product at most one, and at most two vertices see both parts, since a missing cross pair shares at most two contacts. Put each on its cheaper side and pay at most five cycle edges and two exterior edges. This proves the cut bound.

## 4. Four monochromatic triples cannot fit

We prove a stronger cut lemma here. Assume only $d_1\ge3$ and that each of the six remaining triples has degree sum at least $n-4$. Each has at most two missed outsiders. Indeed the common-witness exception would need a center of degree at most six by the four-vertex bound, forcing all three degrees to be at most four by the swap, whereas $n-4\ge15$. For an unopened partner with apex $x$, each of the four base endpoints has degree at least $d(x)+2$ by the repacking in the [equality proof](SINGLE-RESERVES.md#1-equality-supplies-an-opening). The partner sum is at most $n+3-2(3+2)=n-7$. Thus we have at most one extra contact.

Use a minimum cut of $F$ of internal cost $c\le7$. If $u$ of the remaining triples are monochromatic, restoring the bases and the six triangles gives $b(J)\le c+r+2u$. Failure would require $u\ge4$. Each monochromatic triple in a part of size $a$ sees at least $a-5$ distinct vertices of that part in $H$. There cannot be one on each side, since $n-10>7$.

Write $A$ for the side containing four such triples, $a=|A|$, $b'=n-a$. We have $6\le a\le12$, since their twelve distinct pairs need at least six vertices and $a-5\le7$. At $a=6$ a single internal edge in $A$ already requires $n-6$ missing cross pairs by triangle-freeness, exceeding the available $6(n-6)-T+18$ for all $n\ge19$. Thus $a\ge7$. If the internal edges in $F[A]$ have matching number at most one they form a star by triangle-freeness. Every one of the four triples must contain its center, since otherwise it sees at most one vertex in $A$. But their union then has nine vertices. None of its eight noncentral points can be a leaf of the star, since the triples are independent in $F$. Hence each such triple sees at most $a-9$ vertices in $A$, impossible.

Take two disjoint internal edges in $A$. Each costs at least $b'$ missing cross pairs because its endpoints have disjoint cross neighborhoods. The budget remaining outside the four endpoints is at most
$$
 ab'-f+c-2b'\le (a-2)(n-a)-T+18\le Q_2-T+18\le5.
$$
For $6\le a\le8$ the same expression is negative, since $6(n-8)-T+18<0$ from order 19. Thus $a\ge9$. Every vertex has crossing degree at least two by local optimality and minimum degree at least three. Consequently each vertex incident with an internal edge of $A$ misses at least two opposite neighbors. At $a=9$ the budget outside the four endpoints is at most $7(n-9)-T+18\le3$. At $a\ge10$ it is at most five. The number of nonisolated vertices of $F[A]$ is therefore at most five or six, respectively, in either case at most $a-4$.

A triple seeing $a-5$ distinct neighbors would need exactly one nonisolated point of its own, adjacent to all other nonisolated points. By triangle-freeness this gives a star, contradicting the two disjoint edges. This proves the cut lemma, and completes the theorem since Section 2 gives the stronger degree sum $n-3$ when $t=6$. $\square$

## 5. A second degree criterion

Still assume $n\ge19$, $r\ge14$, $e(J)-r>T$, and $h>2n-7$. The following three conditions also suffice:
$$
 d_1\ge3,\qquad d_1+d_5+d_6\ge n-2,\qquad d_1+d_2+d_5\ge n-4.
$$
Each remaining triple uses two of the four lowest vertices, so there are at most six. If there are exactly six, each uses exactly two of the four, since the six pairs are exhausted. Each therefore has degree sum at least $n-4$, and Section 4 applies.

At order 19 this includes, for example, the pattern $d_1=4$, $d_2\ge5$, $d_5\ge6$, $d_6\ge7$ for both edge counts.
