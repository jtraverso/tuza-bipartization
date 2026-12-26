# Simultaneous reserves and the tenth packed triangle

Let $J$ be a finite simple graph with $n$ vertices and $e$ edges. Let $r$ be the maximum size of an edge-disjoint triangle packing and $b(J)$ the smallest number of internal edges in a bipartition. Write
$$
 T=\lfloor n(n-1)/4\rfloor,\qquad Q_i=\lfloor(n-i)^2/4\rfloor,\qquad h=e-3r.
$$
We assume $e-r\ge T+1$, equivalently $2(e-r)>\binom n2$.

**Result.** For $18\le n\le21$ and for $n\ge27$, the implication $b(J)\le2r$ holds whenever $h\ge T-19$. This includes every $r\le10$ since $h\ge T+1-2r$. The thresholds at orders 18 through 21 are 57, 66, 76, and 86. At order 18 this covers both $(r,e)=(10,87),(10,88)$ and also some larger packing numbers. The proof at 18–21 uses integer computation. From 27 on we give a direct proof.

We also give a sufficient condition using only inequalities for the full range $18\le n\le59$. In particular, if $10\le r$ and $h\ge Q_2+5$ the conclusion follows without enumerating free graphs.

## The number of reserves can exceed four

Fix a maximum packing with leave $H$, the triangle-free graph of its unused edges. For each packed side call a common neighbor of its endpoints in $H$ a witness. Two sides of a packed triangle cannot have distinct witnesses. Otherwise two triangles replace one. If two sides have witnesses the same vertex sees the whole triangle and there are no other witnesses. Call a triangle heavy if a side has at least four witnesses. Reserve that side and release its other two sides.

**Lemma 1.** Open any number of heavy triangles, all measured in the original $H$. In the enlarged free graph $F$ every set of at most four edges can be avoided by a packing of size $r$ retaining all untouched triangles. In particular $F$ is triangle-free and the same two-side rule holds for witnesses in $F$ on every untouched triangle.

**Proof.** Among all the opened triangles keep intact every one whose released sides are not requested. At most four triangles are left to replace. Apply the [four-request construction](DENSE-OPENINGS.md#the-exchange-argument) just to those triangles, forbidding the requested edges of $H$. Their replacements use their own reserved bases and spokes from $H$, so they miss all triangles kept intact. A triangle in $F$ would require only three requests to augment. Two distinct witnesses on different untouched sides would require only four requests to replace one triangle by two. $\square$

For $r\ge6$ open $p=\min(r-5,\text{number of heavy triangles})$. Then $f=e(F)=h+2p$. If $f\ge Q_1-5$, apply the [dense leave argument](https://github.com/jtraverso/tuza-bipartization/blob/81748b19b4279cb63bab2d3e0e4081b04f7b3842/ongoing-research/FIVE17.md) to $F$ and the $s=r-p\ge5$ untouched triangles. As explained in the four-request construction, it requires just the two properties in Lemma 1. Restoring the bases costs at most $p$, giving $b(J)\le2s+p$. In particular $p=r-5$ suffices since then $f\ge T-9\ge Q_1-5$.

Henceforth, in the remaining case $f<Q_1-5$, every untouched triangle is light in $H$. For a cut of $F$ costing $c$ and having $u$ monochromatic untouched triangles we have
$$
 b(J)\le c+p+s+2u=c+r+2u.
$$
If $b(J)>2r$, then $2u\ge r+1-c$. In this same cut let $X$ count crossing edges of $H$. Thus $X\ge h-c$. Each monochromatic untouched triple sends at most $z+3$ edges to any $z$ vertices opposite it, by the two-side rule and lightness in $H$.

## Five monochromatic triples

**Lemma 2.** For $n\in\{18,19,20\}$, $r\ge10$ and $h\ge T-19$, a cut of $F$ costing at most two suffices.

**Proof.** A counterexample requires at least five monochromatic untouched triples. Select five of them, including a disjoint pair if one exists. We have $X\ge T-21$, respectively 55, 64, or 74. Call the parts $A,B$ of sizes $a,l$.

First, all five triples lie on the same side. Otherwise two in $A$ face one in $B$, after interchanging the parts if necessary. If the two in $A$ intersect, their five rows outside the opposite triple send at most $2(l-3)+6$ edges. Its three columns contribute at most $a+3$. Thus
$$
 X\le(a-5)(l-3)+2(l-3)+6+a+3\le Q_5+12.
$$
Disjoint triples give the same bound with $a-6$ instead of $a-5$. Either bound is too small. Similarly four triples through one vertex are impossible, as their nine rows give $X\le(a-5)l+12$.

**Pairwise intersecting triples.** Some vertex $x$ belongs to three of the five, since a triple must meet four others in its three vertices. The three pairs opposite $x$ are disjoint. Denote their crossing degree sums by $l+3-D_i$ for $1\le i\le3$. The other two triples avoid $x$ and choose one vertex of each pair. They differ in at least two choices, say the first two. Thus
$$
 2(l+3)\ge 2(l+3)-D_1-D_2+2(3-D_3),
$$
because each endpoint of the third pair has crossing degree at least $3-D_3$. On the other hand, if $d$ is the crossing degree of $x$, then $D_i\ge d$ and
$$
 X\le(a-4)l+9+d-\sum_i D_i.
$$
Consequently $\sum_i D_i-d\ge6-D_3-d$ and $\sum_i D_i-d\ge D_3+d$. Their maximum is at least three. Hence $X\le Q_4+6$.

**A disjoint pair.** Two disjoint triples give $X\le(a-6)l+2(l+3)\le Q_4+6$ directly.

In both cases only equality at $n=18$ is left, with $X=55$, $a=11$, $l=7$, and $h=57$. The two internal edges of $H$ exhaust the cost allowance. Thus no opened triangle was monochromatic. We detail the equality cases to identify a vertex that can be moved.

* In the intersecting case the inequalities above force $D_3+d=3$, $D_1+D_2=2d$, and $D_1=D_2=d$. Since $D_3\ge d$, we have $d\le1$. The first two triples attain $l+3$ contacts each. In each, exactly three columns see two vertices, always the pair opposite $x$ since $d<3$. Every other column sees one vertex. The four rows outside the three triples through $x$ are full. If there is a disjoint pair among **any** of the monochromatic triples, use the next case instead. Otherwise every further triple must be a transversal of the three pairs. For any two transversals the index left out of the two differences must be the unique index with $D_i=3-d$. Thus they differ on the first two pairs, and there can be at most two transversals. Exactly five triples occur.
* In the disjoint case take two disjoint triples $U,V$. Both attain ten contacts, and the five outside rows are full. Neither triple has two full rows, since every side has at most three witnesses. Any further triple must meet both. Indeed if it missed $U$, equality for this new disjoint pair would make every row of $V$ outside the new triple full, including at least two rows. Each further triple therefore uses a row of $U$, a row of $V$, and a full row. Both chosen rows have degree at most three. If both degrees are positive, both must be one by the two-side rule with the full row. There is at most one row of degree at most one in either original triple, since its sum is ten. At least three distinct pairs must be chosen, so a zero occurs. Its triple has degrees $0,3,7$, by lightness. Some chosen pair must now use the degree-three row, forcing a zero in the other triple. Both triples have degrees $0,3,7$ and there are just three possible additional pairs, of degrees $(0,0),(0,3),(3,0)$. Again exactly five triples occur. Take $x$ to be a zero row. It belongs to three triples, including one with a full row and a degree-three row.

In both cases move $x$ across the cut. This costs at most three internal edges in $H$ since $d\le1$. A counterexample needs at least four monochromatic triangles of the original packing in this new cut. Just two of the original five avoid $x$, so some new triangle has the form $xwz$ with $w,z$ in the old $B$. The pair $wz$ has at least four common neighbors among the full outside rows. In the original cut choose a triangle $xuv$ from the first two saturated triples in the intersecting case, or the original triple containing $x$ in the disjoint case. Its pair $uv$ has three common neighbors in $B$ and meets every column except possibly the unique column seeing $x$ in the intersecting case. There is therefore a bridge in $H$ from $\{u,v\}$ to $\{w,z\}$. Use the bridge with $x$, and each of the two bases with a free common neighbor outside the other base. These three edge-disjoint triangles replace two, a contradiction. $\square$

## Four internal edges at order 21

**Lemma 3.** At $n=21$, $r\ge6$ and $h\ge86$, a cut of $F$ costing at most four suffices, provided all untouched triples are light in $H$.

**Proof.** For convenience the contact bounds of [the earlier proof](DENSE-OPENINGS.md#a-cut-with-at-most-two-internal-edges-in-f) give the following limits at order 21.

| Number of monochromatic light triples | Upper bound on $X$ | Reason |
|---:|---:|---|
| 2 | 87 | Intersecting triples give $Q_3+6$, disjoint ones on a side give $Q_4+6$, and opposite ones give $Q_6+n+6$. |
| 3 | 85 | After excluding disjoint or opposite pairs above 83, use $Q_4+9$ for three through one point and $Q_3+4$ otherwise. |
| 4 | 81 | A mixed choice gives $Q_5+12$. On one side use $Q_4+6$ for disjoint pairs or all multiplicities at most two and $Q_4+9$ for three through one point. |

For $r=6,7$ we need two and $X\ge88$. For $r=8$ we need three and $X\ge86$. For $r\ge10$ we need four and $X\ge82$. Only $r=9$ remains, with $h\ge88$. We need at least three and $X\ge84$. There are exactly three, on one side $A$, pairwise intersecting and without a common vertex. At least three internal edges are in $H$ since $X\le85$, so no opened triangle was monochromatic.

Call the vertices in two triples shared and the other three private. Write $l=|B|$, let $S$ be the total crossing degree of the three shared vertices, and let $t,w$ count missing contacts of private rows and of rows outside the six vertices, respectively. Then
$$
 84\le X=(18-l)l+S-t-w,\qquad 2S\le9+t.
$$
In particular $S\ge3+t+w$, $t+2w\le3$, and $8\le l\le10$. At least four outside rows are full.

If no private row is full then $t=3,w=0,S=6$. Each private row misses one column. All three contact bounds are tight, so the shared degrees sum to four on each pair, and each is two. Each shared row sees at least one column of the private row in its triple. By the two-side rule both must see the same single such column. Both also see the private row's missing column, giving their pair two witnesses, impossible.

We may therefore choose a full private row with at least one positive shared degree in its triple. Indeed, if a full row had two zero shared degrees, the remaining shared degree would be at least $3+t+w$. Each of the other two triples bounds it by three plus its own private loss. This forces $t=w=0$ and gives another full private row meeting that positive degree.

Denote the chosen triple by $xuv$ with $u$ full and $v$ of positive crossing degree. Then $x$ has crossing degree at most one, by the two-side rule. Moving $x$ increases the internal cost of $H$ to at most five. At least three original packed triangles must now be monochromatic. Only one avoids $x$, so two new bases in $B$ are available. Choose a witness of $uv$ in $B$ and a new base avoiding that witness. The full row $u$ supplies a bridge and a full outside row supplies a witness for the new base. Using the bridge with $x$ and both bases with their respective witnesses again replaces two packed triangles by three. $\square$

## Larger cut costs

For orders 18–20 use the [preceding result](DENSE-OPENINGS.md) when $r\le9$. At order 21, $r\le5$ already follows from the small packing results cited there. We can thus use Lemma 1 with $r\ge6$ in every remaining case. The opening stops no later than five bases in the range needing a search, since $h+10\ge T-9\ge Q_1-5$. Lemmas 2 and 3 let us require every cut of $F$ to cost at least three at orders 18–20 and at least five at order 21.

For each $T-19\le f<Q_1-5$ put
$$
 j=\lfloor(f-T+19)/2\rfloor,\quad L=10-j,\quad D=3+2j.
$$
We have $p\le j$ and $s\ge L$ since $f\ge T+1-2s$. For every untouched triangle the three common-neighbor sets in $F$ have size at most $D$. Indeed, each new common neighbor of a fixed pair requires at least one of the $2p$ added edges. If two sets are nonempty, their union with the third is a singleton by Lemma 1.

The [integer verifier](five_reserves.cpp) reconstructs triangle-free graphs $F$ by the [neighborhood enumeration](DENSE-OPENINGS.md#enumeration-and-symmetry), including the lexicographic order within equal prefixes and the twin rule. It does not enumerate graphs $J$. Here are the additional details for this computation.

* Choose a maximum-degree vertex $v$ minimizing the internal cost of the cut with $N_F(v)$ on one side. That cost is $f-\sum_{w\in N_F(v)}d_F(w)$ because the neighborhood is independent. Hence it is exactly the edge count of $P=F-N_F[v]$, denoted by `p` inside the program. Reject a completed graph if a different maximum-degree vertex has smaller cost.
* The outside order $k$ is at most $n-1-\lceil 2f/n\rceil\le11$. Each column of the incidence matrix has capacity $d_F(v)-d_P(i)$. A full column cannot occur in another row. For a set of columns moved to the neighborhood side, use the earlier upper bound on final cost with the appropriate new minimum. All these restrictions are necessary for the chosen pivot.
* Keep independent triples satisfying the witness restrictions above. The program first tries a pair cover, then, if necessary, searches for $L$ triples sharing no pair. If such a packing is possible, let $m$ count **all** retained triples monochromatic in the pivot cut of cost $c$. The original graph then has a cut of cost at most $c+r+2m$. Thus $c+2m\le10$ suffices for orders 18–20. At 21 use the weaker test $c+2m\le L\le r$. Any remaining graph would cause an immediate stop with its adjacency masks.

~~~console
g++ -std=c++20 -O3 five_reserves.cpp -o five_reserves
./five_reserves
~~~

The arguments `n` and `n f` select one order and one comparison, respectively. The [replay](five-replay.txt) combines the separate runs in increasing order of $(n,f)$ with a single header. Counts include repeated representatives. The runs through order 20 used a build with 1,140 triple slots and a fixed minimum cut cost of three. The combined source allocates 1,330 slots to include order 21 and selects the cut threshold by order. All bounds on the first three orders are unchanged. These are exact integer checks accompanied by a written proof of coverage. They have not been formalized in Lean.

## An order-independent way to use the reserves

The following test avoids the catalog computation altogether. It separates the density needed to find a cheap cut from the density needed to use it.

**Proposition.** Suppose $n\ge18$ and $r\ge6$. Use Lemma 1 with $p=\min(r-5,\text{number of heavy triangles})$. If the earlier $Q_1-5$ test has not already settled the graph, assume
$$
 f=h+2p\ge Q_2+5,\qquad C=1+\lfloor\sqrt{Q_1+1-f}\rfloor .
$$
Then any one line of the following table implies $b(J)\le2r$.

| Required $r$ | Required $h-C$ |
|---|---|
| $r\ge C+2$ | $>Q_3+6$ |
| $r\ge C+4$ | $>Q_3+4$ |
| $r\ge C+6$ | $>Q_4+9$ |
| $r\ge C+8$ | $>Q_4+6$ |

**Proof.** First we show $F$ has a cut of cost at most $C$. This is immediate for a bipartite graph. A shortest odd cycle of length $j$ in a triangle-free graph is chordless and each exterior vertex sees at most two cycle vertices. Three contacts would give a shorter odd cycle by using an odd gap between contacts. Mantel's inequality therefore gives
$$
 f\le 2n-j+Q_j .
$$
For $j\ge7$ this is less than $Q_2+5$. For a pentagon the bound is $Q_1+1$. Its exterior must be bipartite. Indeed, if not, the same estimate at order $n-5$, with shortest odd length at least five, bounds the exterior by $Q_6+1$. Adding $5+2(n-5)$ gives exactly $Q_2+4$.

For the two exterior parts the imbalance from the largest bipartite product, the missing cross pairs, and the missing contacts with the pentagon have sum $Q_1+1-f$. This is at most $\lfloor(n-1)/2\rfloor-4$, strictly below $\lfloor(n-5)/2\rfloor$. Each part therefore has a vertex seeing the entire other part and two pentagon vertices. Otherwise its size plus the imbalance is at most the deficit, whereas their sum is at least $\lfloor(n-5)/2\rfloor$ by the product formula.

The two full vertices are adjacent, so their two contact pairs are disjoint. Place each contact pair opposite its full vertex and set aside the fifth vertex $x$. This is a bipartition of $F-x$ because the two pairs are independent and a wrong contact would form a triangle. If $x$ has $i\le j'$ neighbors in the parts then all $ij'$ pairs between the two neighborhoods are missing. Hence
$$
 f\le Q_1-ij'+i+j',\qquad (i-1)(j'-1)\le Q_1+1-f.
$$
Place $x$ on its cheaper side. This costs $i\le C$.

The four lines require respectively two, three, four, or five monochromatic light triples in a counterexample. For two or three use the counts in Lemma 3 with variable $n$. The largest bounds are $Q_3+6$ and $Q_3+4$ for $n\ge18$. For four use the third line of its contact table. For five use the count in Lemma 2 through $X\le Q_4+6$, before the equality analysis. All comparisons follow by expanding the two parities of $n$. Each contradicts $X\ge h-C$. $\square$

For example, throughout $18\le n\le59$, if $r\ge10$ and $h\ge Q_2+5$ then $C\le6$ and $h-C\ge Q_2-1>Q_3+4$. More generally, for $21\le n\le32$, $r\ge10$ and $h\ge T-19$, the third line applies as soon as $f\ge Q_2+5$, since $C\le4$ and $T-23>Q_4+9$. The number of heavy triangles sufficient at the bottom of this band is therefore as follows, allowing the earlier test to take over if $p=r-5$.

| Order | 21–22 | 23–24 | 25–27 | 28–30 | 31–32 |
|---|---:|---:|---:|---:|---:|
| Sufficient heavy triangles | 5 | 4 | 3 | 2 | 1 |

For all $n\ge33$ we already have $T-19\ge Q_2+5$. When $h\ge T-19$, either the earlier dense leave result applies or $Q_1+1-f\le20-\lfloor n/4\rfloor\le12$. Thus $C\le4$ and $h-C\ge T-23>Q_3+6$. The first line applies for every $r\ge6$. The lower packing numbers follow from the small packing results above. The inequalities in $n$ follow by substituting $n=4k+i$ for $0\le i<4$.

## Two pentagons instead of an enumeration at 28–32

**Lemma 4.** A triangle-free graph $F$ on $28\le n\le32$ vertices with $f\ge T-19$ has a cut of cost at most seven.

**Proof.** Assume $F$ is not bipartite. Choose a shortest odd cycle. It is a pentagon by the shortest-cycle bound used above. If its exterior is nonbipartite, take a second shortest odd cycle there. This too is a pentagon. After these removals the exterior is bipartite. To see the numerical bounds, after $t$ disjoint pentagons the edges touching them number at most
$$
 A_t=5t+10\binom t2+2t(n-5t).
$$
For $t=0,1$ the quantity $A_t+2(n-5t)-7+\lfloor(n-5t-7)^2/4\rfloor$ is below $T-19$, ruling out shortest length at least seven. For $t=2$ even $A_2+Q_{11}+1<T-19$.

Write $A,B$ for the exterior parts of sizes $a,b$, let $D$ count their missing pairs and $\Delta=Q_{5t}-ab$. In addition to $D+\Delta$, charge one unit for each missing contact from the allowance of two per exterior vertex per cycle, and each shortfall from ten between two cycles. The exact total is $Q_t+t^2-f$. For $n=28,29,30,31,32$ the respective upper bounds are
$$
 (13,13,13,13,12)\quad(t=1),\qquad (3,2,2,1,0)\quad(t=2).
$$

**One cycle.** Call a vertex good if it has two cycle contacts and misses at most one opposite vertex. Call it full if it misses none and has both contacts.

Suppose first that one part, say $A$, has no good vertex. If $k$ vertices there have two contacts then $D\ge2k$ and $\Delta+D+a-k\le13$. Since $\Delta+a\ge\lfloor(n-5)/2\rfloor\ge11$, this implies $D\le4$. Both part sizes are at least ten. For $a\le9$ we would have $\Delta+a\ge15$ by minimizing at $a=9,n=28$, and $b\le9$ would give $a\ge14$. Some vertex of $B$ is full. Indeed the losses in $A$ and the missing cross pairs leave at most $13-\Delta-a+k-D$ missing cycle contacts in $B$, so at most $13-\Delta-a+k\le4$ vertices of $B$ can fail to be full.

For cycle vertex $i$ let $a_i,b_i$ be its exterior degrees on the two sides. At most three indices have $a_i b_i>0$ because a full vertex of $B$ forbids all $A$-contacts at its two neighbors. Also $\sum_i a_i b_i\le2D$ by triangle-freeness. Placing each cycle vertex on its cheaper side costs at most $\lfloor\sqrt{6D}\rfloor\le4$ exterior edges. This placement cannot be constant, since either part has at least $2\cdot10-13=7$ contacts. A nonconstant cut of the pentagon costs at most three more edges.

Otherwise both parts have good vertices. We claim there are adjacent good vertices whose two contact pairs, placed opposite their respective vertices, cause at most three internal exterior contacts. These pairs are disjoint. A wrong contact must come from a vertex missed by the good vertex defining the pair, by triangle-freeness. Thus each pair costs at most two. If either good vertex is full, choose it and any good vertex opposite, giving at most two in total.

It remains to justify the claim when neither part has a full vertex. Put $q=n-5$ and $U=13-\Delta$. At least $q-(U-D)$ exterior vertices have two contacts and each misses an opposite vertex. Therefore $2D\ge q-U+D$, whence $D\ge q-U\ge10$ and $\Delta\le1$. Both parts have size at least ten. If $u_A$ counts vertices of $A$ with fewer than two contacts, then at least $2(a-u_A)-D$ vertices of $A$ are good by counting missing pairs at their endpoints in $A$. This is at least $2a-2U+D\ge4$. The same holds in $B$. Summing before bounding the losses, there are at least $2q-2U\ge20$ good vertices in all. Let $A$ have at least ten.

Among these good vertices in $A$ there are at most two distinct contact pairs. Any two have a common good neighbor in $B$, so their contact pairs together occupy at most three cycle vertices. They therefore intersect, and three distinct pairwise intersecting independent pairs of a pentagon are impossible. For each such pair at most one vertex of $B$ has that pair, since it would have to be missed by the corresponding good vertex of $A$. Thus at most two vertices of $B$ can be responsible for a cost of two on the pair of a good vertex of $A$. All but at most $U-D$ vertices of $B$ need at least one missing cross pair. The at most two exceptional vertices together are incident with at most $D-(b-(U-D)-2)=U-b+2\le5$ missing pairs. Choose a good vertex of $A$ adjacent to every exceptional vertex and any adjacent good vertex in $B$. This proves the claim.

The fifth cycle vertex has one cycle neighbor on each side. Its two exterior degrees have product at most $D$, so the cheaper placement costs at most $1+\lfloor\sqrt D\rfloor\le4$. Together the cost is at most seven.

**Two cycles.** Here $D+\Delta\le3$. Each part has a full vertex with two contacts on each cycle, since its size plus the imbalance is at least nine. Use the same two full vertices on both cycles. Place their contact pairs opposite as above. All placed vertices form a bipartite graph, since vertices placed on the same side from different cycles share a full neighbor. This leaves one vertex on each cycle, say $x,y$.

Each has one neighbor on each side of its own cycle. If $D\le2$, its two exterior degrees have product at most two. If their minimum is zero it can be placed at cost at most three, ignoring $xy$. Otherwise their sum is at most three, and there are at most two contacts with the other cycle. The cheaper placement again costs at most three. Including $xy$ costs at most seven in all.

If $D=3$, the two cycles have all ten contacts. Each vertex of the second sees a pair of the form $\{i-1,i+1\}$ on the first, with indices modulo five. Adjacent vertices have consecutive labels $i$, so the cyclic order is preserved up to reflection. The contact pairs of a full vertex on the two cycles have the same labels. Indeed the vertices on the second avoiding both contacts on the first are exactly the corresponding pair. Thus $x,y$ have the same label, are nonadjacent, and each has one neighbor on either side of the other cycle. Their cheaper placements cost at most $1+1+\lfloor\sqrt3\rfloor=3$ each. $\square$

For $r\ge9$ the seven-edge cut forces at least two monochromatic untouched triangles. But $X\ge T-26>Q_3+6$ for $28\le n\le32$. If $6\le r\le8$ then $h\ge T-15\ge Q_2+5$, and the proposition above gives $C\le4$ and $h-C>Q_3+6$. This proves the dense leave result throughout 28–32.

## One more order by moving the intersection

**Lemma 5.** The same dense leave conclusion holds at order 27.

**Proof.** Here $T=175$, $h\ge156$, $Q_1=169$, and $Q_2=156$. We first show that $F$ has a cut of cost at most eight. Use the pentagon argument of Lemma 4. The same shortest-cycle comparisons apply, and the deficits are now at most 14 with one cycle and four with two.

With two cycles the exterior still has a full vertex on each side. For each unplaced vertex, the exterior degrees have product at most four. If the smaller is zero or one, it costs at most $1+1+2=4$ ignoring the edge between the two unplaced vertices. If the smaller is two both are two, and the other cycle has at most two contacts, again giving at most four by the cheaper placement. When the unplaced vertices are adjacent, each has at most one additional contact on the other cycle. The respective costs then drop to at most three each before restoring the edge.

With one cycle write $U=14-\Delta$ and $a+b=22$. If both parts have good vertices, an adjacent good pair suffices. The two pairs cost at most four contacts and the fifth vertex costs at most four. In the absence of full vertices, the same degree counts as in Lemma 4 give $D\ge22-U$, $\Delta\le3$, and at least $2a-2U+D$ good vertices on the first side. Substitution of $a=10,11,12$ (the only sizes with $\Delta\le3$) gives at least two on each side. Thus we can find the adjacent pair.

If $A$ has no good vertex, the earlier inequalities give $a+\Delta\le14$, $D\le6$, and at most three vertices of $A$ with two contacts. There is a full vertex of $B$ since at most $U-a+3\le6$ vertices there can fail to be full. Each side has at least nine vertices and at least five contacts. The bound $\sum_i\min(a_i,b_i)\le\sqrt{6D}$ now gives at most five unless $D=6$ and equality holds. Equality requires three contested cycle vertices with $a_i=b_i=2$ on each. All six missing pairs must have two common contacts. This requires exactly three double-contact vertices of $A$, each missing two vertices, with their six contacts distributed twice at each contested vertex. Their three pairs would be all three pairs of a three-element set. A pentagon has no independent set of size three. Thus five suffices. If all five cycle vertices were placed on one side, the exterior cost would be at least $2a-U$ on $A$, or $2b-U$ on $B$. Both exceed five for $a+\Delta\le14$. Hence at most three cycle edges cost extra.

For $r\le7$ use the earlier small packing bounds or the proposition with $h\ge162$ and $C\le3$. For $r=8,9$ the deficits drop to at most $10,0$ and $12,2$, respectively. For eight, one pentagon gives full vertices in both parts and cost at most four. With two pentagons there is no deficit, and the aligned placement of Lemma 4 costs at most four. For nine, the one-cycle proof of Lemma 4 applies with budget twelve, giving cost at most seven. Indeed if one side has no good vertex then $D\le2$ and both sizes are at least ten. If neither side has a full vertex then $D\ge10$, each side has at least six good vertices and there are at least twenty in all. With two cycles use the same bound of seven. Thus in both packing ranges two light monochromatic triples would be required with $X>150=Q_3+6$.

Suppose now $r\ge10$ and every cut costs more than $2r$ in $J$. In the eight-edge cut there are at least two monochromatic untouched triples and $X\ge148$. They must be on one side and intersect, by the disjoint and opposite bounds. For any two meeting at $x$ let $d$ be its crossing degree in $H$. Then
$
 148\le X\le(a-3)l+6-d\le150-d.
$
Here $a,l$ denote the sizes of the two sides of the cut, with the triples on the first. Thus $d\le2$, $11\le l\le13$, and at most two contacts are missing outside these five rows.

There cannot be three such triples. Three concurrent ones give $X\le Q_4+9=141$. Otherwise use the private-row argument of Lemma 3. Now $S\ge4+t+w$ and $2S\le9+t$, giving $t\le1$. Every full private row forces the two shared degrees in its triple to sum to at most two, since each is at most two and if both are positive they must both equal one. With $t=0$ this gives $S\le3$, and with $t=1$ the two full rows give $S\le4$. Both are impossible.

Move the common vertex $x$ across. The old cost $c_H$ in $H$ is at least six and at most eight, and the new one is at most $c_H+d\le10$. If $c_H\ge7$, no opened triangle was monochromatic and at least one new monochromatic triangle through $x$ is necessary. If $c_H=6$, at most one opened triangle was monochromatic and the new cost in $H$ is at most eight, again requiring a new triangle through $x$. Write its opposite base as $wz$.

The two original contact bounds $l+3$ have combined slack at most $2-d$. If $d>0$, choose a tight triple. Its pair opposite $x$ has three witnesses and sees every column except the neighbors of $x$, which cannot include $w,z$. If $d=0$, choose a triple with slack at most one. Its opposite pair has at least two witnesses and misses at most one column altogether, since at most three columns are doubled. In either case there is a bridge from the chosen pair to $wz$. Use the bridge with $x$, the chosen pair with a witness avoiding the bridge endpoint in $\{w,z\}$, and $wz$ with a full row outside the five. This last choice prevents any collision even when the first witness is the other endpoint of $wz$. We have replaced two triangles by three. $\square$

## Updated order-18 window

The [previous list](order18-after.txt) records 85 pairs $(r,e)$ with 418 possible minimum-degree profiles. The inequality $e-3r\ge57$ now removes the following pairs.

| $r$ | $e$ |
|---:|---|
| 10 | 87, 88 |
| 11 | 90, 91 |
| 12 | 93, 94 |
| 13 | 96, 97 |
| 14 | 99, 100 |
| 15 | 102 |

The [remaining list](order18-ten.txt) contains 74 pairs and 364 minimum-degree profiles. Each line gives $r,e$, followed by the possible minimum degrees. The first two pairs are $(11,88)$ and $(11,89)$. None of these necessary conditions implies the existence of a counterexample.

Run `python -B check_five_reserves.py` to check the intervals, elementary numerical comparisons and the update of the list. This check verifies the coverage and format of the saved outputs. Regenerating the graph checks requires running the C++ program. The remaining interval at packing number ten is 22–26 in this argument, subject to the sufficient conditions above. Order 18 as a whole remains open.
