# Switching at the remaining 100-edge one-sided pattern

Suppose the order-19 graph has 100 edges and packing number 14, and use the opening choice and minimum-square packing of the [one-sided check](ORDER19-ONE-SIDED.md). This note narrows the remaining one-sided low-cost branch. It uses the recorded passes for indices 0 through 13 and for the side sizes through ten at index 14.

## The four triangles and the remaining side sizes

The outstanding four-triangle configuration has three triangles $xy_i z_i$ meeting at $x$, and the triangle $y_1y_2y_3$. Call their seven-vertex union $W$. They lie on one side of a minimum cut of the enlargement $F$. If all monochromatic untouched triangles have the same center, use the [center-exchange proof](CENTER-EXCHANGE.md).

No fifth monochromatic untouched triangle can occur at the remaining configuration. If it contains $x$, it avoids all $y_i,z_i$, and it can replace one of the three triangles through $x$ to give a checked four-triangle type. If it avoids $x$, its intersection with $y_1y_2y_3$ is empty or a singleton. Choose two of the triangles through $x$ avoiding that singleton. These two with the fifth triangle and $y_1y_2y_3$ have no concurrent triple and no common center, so again give a checked type.

Let $B$ be the side opposite $W$, $b=|B|$, and let $U$ be the rest of the side containing $W$. Let $d=d_H(x,B)$, and let $p$ count the original packed triangles consisting of $x$ and a pair of $B$. The cut of $F$ must cost exactly seven, since restoring with four monochromatic untouched triangles costs at most $14+c+8$ when the cut costs $c$. Moving $x$ alone splits the three chosen triangles through it. It adds at most $d$ to the leave cost and creates at most $p$ new monochromatic packed triangles. Thus
$$
6\le d+2p\le b.
$$
This rules out all side sizes of $W$ greater than thirteen. Together with the recorded checks through ten, only $b=6,7,8$ remains.

For each center on the first side let its available spokes into $B$ be its unused spokes in $H$ together with the spokes of its original packed triangles with two vertices in $B$. For $x$ this set has size $d+2p$. Moving just $y_i$ splits two named monochromatic packed triangles, so its available set has size at least four. These switch bounds count potential new monochromatic triangles in the original packing, whether opened or untouched.

## A switch using bases already in the packing

Let $\ell=|U||B|-e_H(U,B)$. A base on $B$ has at least $|U|-\ell$ possible witnesses in $U$. When selecting up to four bases from triangles through two centers, the selected bases are the union of two matchings. If every base has at least three possible witnesses, Hall's condition can fail only for four bases whose candidate union has size at most three. Each vertex outside that union misses at least two B-neighbors: one omitted neighbor can meet at most two bases. This proves Hall's condition whenever $|U|=6$ and $\ell\le3$.

For $b=6$ all six spokes at $x$ are available. Suppose some $z_i$ has at least three unused neighbors in $B$. Write $y=y_i,z=z_i$. Choose $t$ in the intersection of the available set at $y$ with the unused neighbors of $z$, choose $q\ne t$ from the available set at $y$, and choose an unused neighbor $s$ of $z$ different from $q,t$. Remove $xyz$ and any packed triangles supplying the four spokes from $x$ to $q,s$ and from $y$ to $q,t$. Insert $xyq,xzs,yzt$. Each removed triangle other than $xyz$ has a distinct B-base, which can be restored with distinct witnesses in $U$ under the preceding Hall condition. This increases the packing.

The switch also works if $z$ has exactly two unused neighbors in $B$ and one belongs to the available set at $y$. Use those two different unused neighbors as $s,t$, taking $t$ available at $y$, and choose another available $q$ there.

A second switch excludes a common witness $t\in B$ of $yz$, provided the selected bases can be restored. Choose $q\ne t$ available at both $x,y$, and replace $xyz$ by $xyq,yzt$, releasing at most two B-bases and restoring them through $U$. With $b=6$ and $\ell\le5$, at most one choice of $q$ can prevent the restoration. For each choice, any two released bases are distinct and share $q$. If they have no distinct possible witnesses, their lists both equal the same singleton. All five other vertices of $U$ must miss an endpoint of both bases. With at most five missing pairs, each has to miss only their common endpoint $q$. This singles out at most one value of $q$. There are at least three available choices after excluding $t$.

## The six-vertex opposite side

The original leave has 58 edges and at least 51 cross this cut. Each of the three triangles through $x$ sends at most b+2 contacts across the cut. In the notation above, if $E$ is the sum of the extra contacts beyond one per triangle and column, then $E\le6$ and the total crossing count satisfies
$$
X\le (|U|+3)b-2d+E-\ell .
$$
The parity of $d$ is even for $b=6$ because $d+2p=6$. The inequality excludes $d=6$.

If $d=0$, there are three packed B-pairs through $x$. Consider the rectangle between an arm pair $\{y_i,z_i\}$ and one of these B-pairs. If it contains a perfect matching, the B-pair has no unused common neighbor outside that arm pair: otherwise one can use the cross matching to replace the two triangles through $x$ and then use the B-base with its unused witness. Thus this B-pair receives at most 14 edges across the cut, four from the arm pair, four from the other arms and six from $U$. Every B-pair receives at most 18: if no arm has a matching, each arm contributes at most two, and $U$ contributes at most twelve. Since $14+18+18<51$, no such rectangle has a matching. It follows that $\ell\le3$, by counting the three arm pairs against all three B-pairs. Each individual arm has at least five outgoing contacts, since the other two can each supply at most six and $U$ supplies at most 36. At most one $y_i$ is the active endpoint of a star in its arm: two active $y_i$ would contribute at least nine contacts between them, giving three common B-neighbors on a side of $y_1y_2y_3$. To see the star property, if an arm pair has an unused matching into any two B-vertices, use those two spokes through $x$ to replace its triangle and release at most two B-bases. Their restoration through $U$ augments the packing by one. Thus some inactive $y_i$ has $z_i$ with at least five outgoing contacts, and the three-triangle switch gives a contradiction.

For $d=2$ or 4, the displayed crossing inequality gives $\ell\le9-2d\le5$. Two B-witnesses on the same side of a chosen triangle would be the witnesses in its paired configuration and would have no common neighbor in $U$. This would require at least six omissions. The two-side rule and the second switch therefore bound the extras at each arm by one: a common B-witness of all three sides would witness its base $y_i z_i$. With $E\le3$, the case $d=4$ is impossible and $d=2$ forces $\ell\le2$. Also
$$
\sum_i d_H(z_i,B)\ge 51-(36-\ell)-2-(6+2)=5+\ell,
$$
using the contact bound at $y_1y_2y_3$. When $\ell=2$ some $z_i$ has degree at least three into $B$, so the first switch applies. For $\ell\le1$, the same switch bounds every $d_H(z_i,B)\le2$. Whenever an arm has exactly two such contacts, the available set at $y_i$ is their complement in $B$, by the two-neighbor version of the switch. The remaining case $d=2,\ell\le1$ is excluded by switching at $y_1y_2y_3$. Let $Y_i\subseteq B$ be the available set at $y_i$, so each has size at least four. The three sets $Y_i\cap Y_j$ have size at least two and admit distinct representatives. If their union had size two, all three $Y_i$ would contain that same pair and would have pairwise disjoint complements to that pair within themselves, each of size at least two. This exceeds the four remaining points of $B$. Choose distinct representatives $q_{12},q_{13},q_{23}$.

Replace $y_1y_2y_3$ by the three triangles $y_i y_j q_{ij}$, releasing every packed triangle supplying one of their six spokes. There are at most six released B-bases and each has at least five possible witnesses in $U$. Hall can fail only if there are six bases whose witness union omits a point of $U$. Since there is at most one omission in $U\times B$, that point could fail to witness all six bases only if they all contain the same vertex of $B$. But the bases are the union of three matchings, one per center, so at most three contain any given vertex. Thus the bases can be restored with distinct witnesses, and the switch increases the packing. This finishes opposite-side size six.

## The seven- and eight-vertex opposite sides

Here $(|U|+3)b=56$, so $X\ge51$ implies $2d+\ell\le11$. If $d\ge5$, then $d=5$ and $\ell\le1$. At least two vertices lie in both available sets at $x,y_i$, since their sizes are at least six and four. To exclude a full witness $t\in B$, choose a common vertex $q\ne t$ for the two-triangle switch. The at most two released bases have at least three U-witnesses each, so can be restored. Double B-witnesses are also impossible because $\ell<|U|$. This gives $E\le3$ and contradicts $X\ge51$ when $d=5$.

If $d=4$, then $\ell\le3$. At opposite-side size seven, the two bases released by the switch each have at least two witnesses. The same holds at opposite-side size eight if $\ell\le2$. The switch and the absence of double B-witnesses give $E\le3$, so $51\le X\le51-\ell$. This forces $\ell=0$ and $X=51$.

It remains to exclude $b=8,d=4,\ell=3$. The crossing bound forces $E=6$. Since $\ell<|U|=4$, there are no double B-witnesses and each arm has a full witness $t_i\in N_H(x)\cap B$. If the switch fails for every arm, each must have exactly two vertices available at both $x,y_i$: its witness $t_i$ and a choice $q$ whose two B-bases have the same singleton list in $U$. In fact both released bases must exist, and since they share $q$, the three omissions must all meet $q$, as in the six-vertex argument. Thus this failed choice $q$ is the same for the three arms. There must be exactly two vertices of $B$ unavailable at $x$, and both are available at every $y_i$. The triangle through $y_i$ supplying its spoke to $q$ must pair $q$ with one of these two unavailable vertices: the only other common choice is $t_i$, whose spoke to $y_i$ is unused. The three triangles at the three distinct centers would then have to share one of the two available B-bases at $q$, a contradiction.

### Two replacements of the opposite arm triangle

One can also replace $y_1y_2y_3$ by just two triangles, using any two of its sides and distinct anchors in their respective available intersections. This releases at most four B-bases. If they can all be restored through $U$, the packing grows by one. Each B-vertex belongs to at most three of the released bases because they come from the three matchings at $y_1,y_2,y_3$.

At $b=7$ each of the three pairwise intersections of the available sets is nonempty. Two of them have distinct representatives. Otherwise all three intersections would be the same singleton, leaving three disjoint sets of size at least three in the other six points. If $\ell\le2$, every released base has at least three U-witnesses. A Hall failure would require four bases and at most three points in their union. Each of at least two U-vertices outside it must miss two B-neighbors, since a single B-vertex belongs to at most three bases. This would require at least four omissions. Thus $b=7\$, $\ell\le2$ is excluded.

At $b=8$ there are again two distinct representatives, except when two available sets are the same four-set and the third is its complement. To see this, if there is just one nonempty pairwise intersection, the other two disjointness relations force exactly this configuration. If there are at least two nonempty intersections and both are the same singleton, then the third is nonempty as well. Failure of distinct choices would make all three equal to that singleton and require three disjoint sets of size at least three in seven points. When $\ell\le1$, the four U-vertices supply at least three witnesses per base. A failure for four bases would require one U-vertex to miss all four bases with a single omission, which is impossible. Thus at $b=8\$, $\ell\le1$, only the complementary configuration of the available sets remains.

The unresolved cases lie at $b=7\$, $d\le3\$, $\ell\ge3$, and at $b=8\$, either $d\le3\$, $\ell\ge2$, or the complementary configuration with $\ell\le1$ under the preceding bounds on $d$. Opposite-side size six is closed.
