# Allowing missing contacts on two pentagons

**Theorem.** Let $J$ be a simple graph of order $n\ge39$, with $e$ edges, triangle packing number $r$ and minimum internal cut cost $b(J)$. Put
$$
 T=\lfloor n(n-1)/4\rfloor,\qquad Q_i=\lfloor(n-i)^2/4\rfloor,\qquad h=e-3r.
$$
With $d$ as in the table,
$$
 e-r\ge T+1,\qquad h\ge Q_2-d\quad\Longrightarrow\quad b(J)\le2r.
$$
The last column is the packing range guaranteed by this leave bound alone at the **first** order of the interval.

| Orders | $d$ | $Q_2-d$ at first order | All $r$ through |
|---|---:|---:|---:|
| 39–41 | 3 | 339 | 16 |
| 42–43 | 4 | 396 | 17 |
| 44–45 | 5 | 436 | 19 |
| 46–49 | 6 | 478 | 20 |
| 50–53 | 7 | 569 | 22 |
| 54–55 | 8 | 668 | 24 |
| 56 and up | 9 | 720 | 25 |

Indeed $h\ge T+1-2r$. At order 56 the threshold is $T-50$. The table implies the conclusion whenever $h\ge T-31$ under the density hypothesis, since $Q_2-d\le T-31$. This proof uses numerical inequalities in the order alone. It requires no enumeration of graphs in the new range.

## 1. What the cut must pay

For $r\le15$ use the [previous theorem](FIFTEEN.md). Suppose $r\ge16$. Choose a maximum packing with minimum sum of squared degrees in the unused graph $H$. Use the [three-witness construction](TWELVE.md#1-three-witnesses-suffice). Open as many packed triangles as possible with at least three witnesses on some pair in $H$, up to $r-5$ openings. Opening releases the two edges incident to the opposite vertex. The enlarged graph $F$ is triangle-free and $f=e(F)\ge h$. If $f\ge Q_1-5$, the [dense case](DENSE-OPENINGS.md#the-exchange-argument) applies. This includes reaching the opening limit since $h+2r-10\ge T-9$.

Every untouched triple therefore has at most two witnesses per pair in $H$. For any cut of $F$ of cost $c$ let $u$ count the monochromatic untouched triples and $X$ count the crossing edges of $H$. A counterexample would require
$$
 c+2u\ge r+1,\qquad X\ge h-c.
$$
The first inequality follows by restoring at most one edge per opening and paying one edge per untouched triple plus two per monochromatic one. If $c\le r-2$, at least two untouched triples are monochromatic. The [two-triple contact bound](TWELVE.md#2-the-common-reduction) then gives
$$
 X\le\max(Q_3+4,Q_6+n+1).
$$
It suffices to construct a cut with $c\le r-2$ and cost small enough that the two estimates on $X$ contradict each other.

## 2. Removing shortest odd cycles

Put $H_0=Q_2-d$ and $A_i=5i^2+2i(n-5i)$. At most $A_i$ edges meet $i$ disjoint pentagons. Each pentagon has five edges, receives at most two edges from each outside vertex, and shares at most ten joining edges with another pentagon. A shortest odd cycle is induced. An outside vertex has at most two neighbors on it, since otherwise the gaps between successive neighbors include an odd gap giving a shorter odd cycle, with the other two gaps at least two each.

Remove shortest odd cycles until the graph is bipartite. The comparisons
$$
 A_i+2(n-5i)-7+Q_{5i+7}<H_0\quad(i=0,1),\qquad
 A_2+Q_{11}+1<H_0
$$
imply that at most two cycles are needed and both are pentagons. Indeed a cycle of length $j\ge7$ in the remaining graph of order $m$ gives at most $2m-j+\lfloor(m-j)^2/4\rfloor$ edges there by Mantel's theorem. After two pentagons, the same bound at $j=5$ suffices. A bipartite $F$ already gives $c=0$.

## 3. Two pentagons

The bipartite exterior has order $n-10$. The deficit $Q_2+4-f$ is the sum of the exterior imbalance from the maximum bipartite product, missing exterior cross pairs, missing contacts from the exterior to the two cycles, and missing edges from the maximum of ten between the cycles. It is at most $4+d<\lfloor(n-10)/2\rfloor$.

Each exterior part contains a vertex seeing all vertices of the other part and two on each cycle. In fact, if a part of size $a$ had no such vertex it would cost at least $a$ missing incidences in addition to the imbalance. For any $a+b=m$,
$$
 \lfloor m^2/4\rfloor-ab+a\ge\lfloor m/2\rfloor .
$$
Choose one such vertex in each part. They are adjacent, so their contact pairs on each cycle are disjoint. Place those pairs opposite the corresponding exterior vertices. There is no internal edge among the placed vertices. Pairs on the same side have a common neighbor, and full exterior visibility forbids internal contacts to the exterior.

For either unplaced cycle vertex let $s,t$ be its degrees to the exterior parts. All $st$ cross pairs are missing, hence $st\le4+d$. It has one already placed neighbor on each side of its own cycle and at most two placed neighbors on the other cycle. If one exterior degree is at most one, pay at most four. Otherwise $(s-2)(t-2)\ge0$ gives $s+t\le2+\lfloor(4+d)/2\rfloor$. Placing the vertex on the cheaper side costs at most half its degree to the placed vertices, rounded down. Pay one more for the possible edge between the final vertices. Thus
$$
 c\le C_2=2\left\lfloor\frac{6+\lfloor(4+d)/2\rfloor}{2}\right\rfloor+1.
$$

## 4. One pentagon

Write $z=n-5$, $a+b=z$ for the exterior part sizes, and $D$ for the missing exterior cross pairs. Put
$$
 W=Q_1+1-H_0=\lfloor z/2\rfloor+3+d,\qquad U=W-Q_5+ab .
$$
The missing contacts to the cycle number at most $U-D$. Call a vertex good if it has two contacts and misses at most one opposite vertex.

If each part has a good vertex then there is an adjacent good pair. Otherwise every double-contact vertex misses at least one opposite vertex. There are at least $z-U+D$ double-contact vertices. If $g$ of them are good, the sum $2D$ of missing degrees is at least $2(z-U+D)-g$. This forces $g>2$, whereas no adjacent good pair would allow at most one good vertex per side.

Suppose instead that the part of size $a$ has no good vertex. Let $k,l$ count the double-contact vertices in the two parts. The other part must have a double-contact vertex seeing the entire first part. Indeed, otherwise
$$
 2D\ge2k+l\ge (a-U+D)+(z-U+D).
$$
This would give $a+2(Q_5-ab)\le2W-z\le6+2d$, impossible since the left side is at least $\lfloor z/2\rfloor>6+2d$ by the imbalance inequality in Section 3. This is the key to allowing two misses on just one side. If some double-contact vertex of the first part misses only two opposite vertices, pair it with that fully adjacent vertex.

In both situations the two chosen vertices are adjacent and have at most two missing incidences **in total**. Put their disjoint contact pairs on the opposite sides. Each missing incidence costs at most two internal contacts. The fifth vertex has one cycle neighbor per side and the product of its two exterior degrees is at most $D$. Consequently
$$
 c\le 5+\lfloor\sqrt D\rfloor,\qquad D\le\min(W,2r).
$$
Here $D\le Q_1+1-f\le Q_1-T+2r\le2r$.

It remains to consider the case when every double-contact vertex in the first part misses at least three opposite vertices. Then $3k\le D$ and $a-k\le U-D$. Thus
$$
 D\le\lfloor3(U-a)/2\rfloor\le\lfloor3(3+d)/2\rfloor .
$$
The fully adjacent vertex in the second part has two cycle contacts that cannot see the first part. Hence at most three cycle vertices see both parts. The sum of the squares of their smaller exterior degrees is at most $2D$, since each missing cross pair has at most two common contacts on the cycle. Placing each cycle vertex on its cheaper side pays at most $\sqrt{6D}$ exterior edges. A constant placement would cost at least $2\min(a,b)-U+D$. Writing $\min(a,b)=\lfloor z/2\rfloor-t$, the imbalance is at least $t^2$, so this is at least $\lfloor z/2\rfloor-4-d+D>\sqrt{6D}$. A nonconstant placement adds at most three cycle edges. We obtain
$$
 c\le C_1=3+\left\lfloor\sqrt{6\lfloor3(3+d)/2\rfloor}\right\rfloor .
$$

## 5. Closing the comparisons

Since $C_1,C_2\le13$ and $5+\sqrt{2r}\le r-2$ for $r\ge16$, the cut forces two monochromatic triples. Put
$$
 C=\max(C_1,C_2,5+\lfloor\sqrt W\rfloor).
$$
The contradiction is
$$
 X\ge H_0-C>\max(Q_3+4,Q_6+n+1).
$$

The [integer checker](check_pentagon_deficit.py) checks the comparisons for orders 39 through 57. To propagate from 56 and 57 by steps of two, $d=9$ is constant. The increment of $H_0$ is $n-1$, that of $T$ is $n$ or $n+1$ depending on the residue modulo four, and the increment of $Q_i$ is $n-i+1$. In Section 2 the left sides increase by $n-i-2$ and $n-2$, respectively. The order-dependent lower bounds in Sections 3 and 4 increase, and $C$ grows by at most one. Thus $H_0-C$ grows by at least $n-2$, enough for both contact bounds. This proves the theorem for all larger orders.
