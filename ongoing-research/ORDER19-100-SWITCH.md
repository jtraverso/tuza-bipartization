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

At $b=7$ each of the three pairwise intersections of the available sets is nonempty. Two of them have distinct representatives. Otherwise all three intersections would be the same singleton, leaving three disjoint sets of size at least three in the other six points. If $\ell\le2$, every released base has at least three U-witnesses. A Hall failure would require four bases and at most three points in their union. Each of at least two U-vertices outside it must miss two B-neighbors, since a single B-vertex belongs to at most three bases. This would require at least four omissions. Thus $b=7$, $\ell\le2$ is excluded.

At $b=8$ there are again two distinct representatives, except when two available sets are the same four-set and the third is its complement. To see this, if there is just one nonempty pairwise intersection, the other two disjointness relations force exactly this configuration. If there are at least two nonempty intersections and both are the same singleton, then the third is nonempty as well. Failure of distinct choices would make all three equal to that singleton and require three disjoint sets of size at least three in seven points. When $\ell\le1$, the four U-vertices supply at least three witnesses per base. A failure for four bases would require one U-vertex to miss all four bases with a single omission, which is impossible. Thus at $b=8$, $\ell\le1$, only the complementary configuration of the available sets remains.

### Three omissions at opposite-side size seven

Let $b=7,\ell=3$. A Hall failure for four released bases would require at least four omissions, as above. A failure for three would require three rows outside their witness union. Each row must omit a single vertex incident to all three bases. Three distinct bases have at most one common endpoint, so all the omissions must be in one column $q$. A failure for two bases needs at least four omissions.

In the one-column case choose the two anchors to release at most two bases incident to $q$. If both anchors avoid $q$, only the two edges from the anchors to $q$ can be released. If any available set omits $q$, it has at least four points in the six-point domain outside $q$. It intersects both other sets there, which have at least three points each. If those intersections are the same singleton, both other sets contain that singleton and both points outside the first set, so their mutual intersection allows a distinct choice.

Otherwise all three sets contain $q$. Two of them share another point $r$, since three three-point sets in six points cannot be pairwise disjoint. Use $r$ at that side and $q$ at one of the other two sides. At most one center owns the packed B-base $rq$. Choose the side at $q$ to include that center if it is one of the two centers at $r$. The released bases incident to $q$ now come only from the two spokes at $q$. Hall gives the restoration.

### The complementary configuration at opposite-side size eight

Suppose $b=8,\ell\le1$, and $Y_1=Y_2=D$, $Y_3=B\setminus D$, with both parts of size four. The given cut costs exactly 29 in the original graph. Its cost is at most $14+7+2\cdot4$, and any smaller value settles the case. Moving just $y_i$ changes the cost by at most $|Y_i|-4-d_H(y_i,A)=-d_H(y_i,A)$, where $A$ contains $W\cup U$. Thus no $y_i$ has an internal unused edge.

Each unused degree of a $y_i$ into $B$ is even, since its four available spokes include two per packed B-pair. The first two unused neighbor sets lie in $D$ and intersect in at most one point: two B-witnesses would require at least four omissions from $U\times B$. Their degrees therefore sum to at most four, and all three $y_i$ contribute at most eight unused contacts into $B$.

Put $Z_i=N_H(z_i)\cap B$ and write $X_0$ for the available set at $x$. If some $|Z_i|\ge5$, the three intersections $X_0\cap Y_i,X_0\cap Z_i,Y_i\cap Z_i$ have sizes at least two, three, and one. They admit distinct representatives for the three-triangle arm switch. At most four B-bases need restoration, with at least three witnesses each. One omission cannot make a U-vertex fail to witness all four bases, since the bases come from two matchings. Thus assume all $|Z_i|\le4$.

There are no unused edges inside $B$ or inside $U$, since any pair there has a shared neighbor in the dense rectangle. The only possible internal H-edges at $x$ go to $U$, because its pairs with all six leaves in $W$ are packed. There are at most four such edges at $d=0$, at most one at $d=1$, and none at $d\ge2$. A $z_i$ with at least two B-neighbors has no U-neighbor. With one B-neighbor it has at most one U-neighbor, and with none it has at most four. The three $z_i$ span at most two unused edges. Also
$$
X\le32-\ell+d+8+\sum_i|Z_i|.
$$

If $d\ge2$ and all $|Z_i|\ge2$, the internal cost is at most two, so $X\ge56$. The upper bound forces $d=4,\ell=0,X=56$, contrary to the earlier conclusion that $d=4$ forces $X=51$. If just one set has size one, the internal cost is at most three, while the display gives $X\le53$. If just one is empty, the internal cost is at most six, forcing $d=4,\ell=0,X=52$, again impossible. With at least two sets of size at most one the display gives $X\le50$.

If $d=1$, any set of size at most one gives $X\le50$. Otherwise the internal cost is at most three, whereas the display gives $X\le53$. At $d=0$ any set of size at most one gives $X\le49$. Thus all have size at least two and the internal cost is at most six. This leaves $X=52,\ell=0$, all three $Z_i$ of size four, and eight contacts from the $y_i$.

For a size-four $Z_i$, the arm switch works if $Y_i\cap Z_i$ is nonempty. Both intersections with $X_0$ have size at least two. If the union of the three intersections had size two, those first two intersections would be equal, and both points outside $X_0$ would belong to both $Y_i,Z_i$. Then $Y_i=Z_i$, contradicting a union of size two. Thus each $Z_i$ is the complement of $Y_i$. In particular $z_1,z_2$ see all of $B\setminus D$.

Choose two available spokes at $x$ to $D$, with endpoints $a_1,a_2$, and two to $B\setminus D$, with endpoints $b_1,b_2$. Include both endpoints of any one packed B-pair at $x$ and complete to two in each part. This releases at most three bases at $x$. Choose $a\in D\setminus\{a_1,a_2\}$ and order $a_1,a_2$ so at least two of $y_1a_1,y_2a_2,y_1a,y_2a$ are unused. The degrees of $y_1,y_2$ into $D$ are four and zero or both two. For the latter, a contact into the chosen pair can be combined with any contact outside it. If both unused neighbor sets lie in the pair, order the pair to serve both centers. If both lie outside it, the common choice $a$ serves both.

Replace $y_1y_2y_3,xy_1z_1,xy_2z_2$ by $y_1y_2a,xy_1a_1,xy_2a_2,xz_1b_1,xz_2b_2$, releasing the B-triangles supplying the used spokes. This releases at most five B-bases, three at $x$ and two at the $y_i$. The four vertices of $U$ see all of $B$, so all but at most one base can be restored. The packing grows.

The remaining cases lie at $b=7$, $d\le3$, $\ell\ge4$, and at $b=8$, $d\le3$, $\ell\ge2$. Opposite-side size six is closed.

The [base-restoration refinement](ORDER19-100-BASE-RESTORATION.md) gives the current smaller ranges.
