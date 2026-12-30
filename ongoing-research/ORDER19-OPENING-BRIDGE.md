# Cut compatibility at 101 edges and a degree restriction at 100 edges

Let $J$ be a graph of order 19 with a maximum packing $P$ of 14 triangles. Choose $P$ to minimize the sum of squared degrees of the unused graph $H$. A witness of a side is a common neighbor of its endpoints in $H$. Opening a packed triangle adds its two spokes to $H$ and withholds its witnessed base. The resulting graph is denoted by $F$.

## Low-cost cuts under a common-neighbor condition

Suppose $e(J)=101$. Assume $F$ is triangle-free and every untouched side has at most two witnesses in $H$. Whenever a side has two witnesses, require that the witnesses have just the endpoints of that side as common neighbors in $H$. Then
$$
 b(F)\le7\quad\Longrightarrow\quad b(J)\le28.
$$

Take a minimum cut of $F$ of cost $c\le7$, and let $m$ count its monochromatic untouched triangles. Restoring the withheld bases and the untouched triangles costs at most $14+c+2m$ in total. Thus a counterexample has $m\ge4$. Write $X$ for the number of crossing edges of $H$. Since $H\subseteq F$ has 59 edges, $X\ge52$.

### All monochromatic untouched triangles on one side

If they have no common vertex, choose four with empty total intersection, as in the [one-sided proof](ORDER19-ONE-SIDED.md). The 101-edge replay of its [verifier](one-side-symmetry.cpp) applies under the present assumptions. The test called partnerRows checks that the two witnesses of a side have exactly its endpoints as common neighbors among the selected vertices. The check on the remaining rows then enforces the same property there. The other tests use the witness cap on the selected triangles, the minimum-cut condition in the triangle-free supergraph $F$, the minimum-square condition for $H$, and valid replacements in $J$.

Now suppose all $k=m$ monochromatic untouched triangles contain a vertex $x$. Let $B$ be the opposite side, $b=|B|$, and $d=|N_H(x)\cap B|$. Moving $x$ alone destroys at least these $k$ monochromatic packed triangles. It creates at most $p$ new ones, where $p$ counts original packed triangles centered at $x$ using two vertices of $B$. The argument of the [common-center proof](CENTER-EXCHANGE.md#1-what-the-switch-must-cost) gives $d+2p\ge15-c\ge8$. In particular $b\ge8$. The contact count on the $k$ triangles and the other vertices on the side of $x$ gives
$$
 X\le(18-k-b)b+2k-(k-1)d.
$$
For $k\ge5$ the right side is at most $(13-b)b+10\le50$. Thus $k=4$. The bound for $k=4$ excludes $b\ge10$, and it excludes $b=9$ if $d\ge1$. Suppose $b=9$ and $d=0$. There is only one vertex outside the four arms on the side of $x$, so $d_H(x)\le1$. A witness in $B$ must witness a leaf base, and its degree is at most $d_H(x)+2\le3$ by the minimum-square exchange. It cannot witness two disjoint leaf bases. Thus the witness pairs on the arms with two witnesses are disjoint, and each pair forces an omission at the unique outside vertex. These omissions pay for the second excess contact on each such arm. There are at most four net extra contacts, giving $X\le(14-9)9+4=49$.

We are left with $b=8$ and $d+2p=8$. The latter makes $d$ even, and the contact bound excludes $d\ge2$. Therefore $d=0$ and four B-bases at $x$ partition $B$ into pairs. There are two vertices outside the arms on the side of $x$. For each of the four packed B-pairs, if some arm's two leaves send at least three unused edges to the pair, those leaves have a matching to it. The [pair exchange](CENTER-EXCHANGE.md#3-exchanging-two-pairs) then forbids a common neighbor of the B-pair outside the two leaves. In this case the B-pair receives at most $4+6+2=12$ edges. If every arm sends at most two, the B-pair receives at most $8+4=12$. Summing over the four pairs gives $X\le48$, a contradiction.

### Monochromatic untouched triangles on both sides

The [two-sided transfer](ORDER19-61-CUTS.md) uses the same common-neighbor property. Its exclusions for a disjoint or concurrent selection opposite one triangle use only $X\ge52$. In the disjoint case the first inequality forces $X=52$. In the concurrent case the bound $4+\ell+\delta\le\alpha\le6-2p$ and the subsequent witness count also force $X=52$ before the internal edges are counted. Thus these exclusions are valid throughout the present range. The other configurations are two intersecting triangles on each side or three with distinct pairwise intersections opposite one triangle.

For two intersecting triangles on each side, use the notation $u,v,\ell,S,a,b,p,q,\epsilon$ of the [two-center count](TWO-CENTERS.md#2-the-contact-budget). For $X=52,53$ the existing transfer checks apply. If $X\ge54$, the bounds
$$
 X=uv+28+S-\ell,\qquad
 S\le2+(a+b)/2+\epsilon-p-q\le7
$$
force $\{u,v\}=\{4,5\}$, $\ell\le1$, and $S\ge6$. If $p=0$, two excess contacts on an arm on the first side would require two distinct witnesses in the opposite outside set. Every vertex of $U$ would then miss at least one of these two columns by the common-neighbor property. This contradicts $\ell<u$. Therefore $a\le2$ if $p=0$, and symmetrically $b\le2$ if $q=0$. When $p+q=0,1$, or at least two, the displayed bound gives $S\le5$ in each case.

For the three distinct intersections, the transfer bound is $X\le57-(u-4)^2$. The same exact contact verifier now covers all $52\le X\le57$. Only its input range changed. The new replays passed at [54](transfer61-three-one-54.txt), [55](transfer61-three-one-55.txt), [56](transfer61-three-one-56.txt), and [57](transfer61-three-one-57.txt). Their row counts are 22, 12, 5, and 1, respectively. In particular they include every nonnegative deficit tuple for these four crossing counts.

This proves the low-cost assertion. It applies with $F=H$ when $P$ has no double.

### Choosing an enlargement for both cost branches

Call a double base exceptional if it has at least three witnesses, or if it has exactly two witnesses which have an additional common neighbor in $H$. Thus the low-cost assertion applies once all exceptional bases have been opened, provided $F$ is triangle-free. A paired base is never exceptional, by the [five-vertex contact bound](OPENING-TOGETHER.md#2-how-many-openings-are-guaranteed).

We claim that $b(J)\le28$ if $P$ contains a double and contains at most two exceptional bases. With just one double, open it. With just two doubles having the full cross rectangle and neither exceptional, open either one. In the latter case both doubles are unpaired by the [paired-base exclusion](ORDER19-JOINT-OPENINGS.md#no-paired-base-in-the-two-remaining-leaves), since there is no strong base. The retained double has exactly two witnesses whose common neighbors are its endpoints. These are the two one-opening configurations. Their 61-edge enlargements satisfy the hypotheses of the low-cost proof and the [61-edge high-cost check](ORDER19-61-REPLAY.md).

In the other configurations, choose two unpaired doubles including all exceptional bases. When there are two exceptional bases, use both. When there is at most one, there is at most one strong base, so the paired-base exclusion makes all doubles unpaired. Two disjoint weak bases with all four cross edges are both nonexceptional, since the opposite base determines the two witnesses and has exactly two witnesses itself. Thus a choice containing an exceptional base is compatible under the [two-opening lemma](ORDER19-JOINT-OPENINGS.md#a-simultaneous-opening-lemma). If there are no exceptional bases and at least three doubles, some pair is compatible. Indeed a two-witness base can have the full cross rectangle with at most one other base, whose endpoints must be those two witnesses. Two weak bases without the full cross rectangle also work when there are just two. Opening the chosen pair gives 63 edges, preserves the two-side rule in $F$, and leaves only sides with at most two witnesses in $H$. For $b(F)\ge8$ this meets the [completed high-cost checks](ORDER19-ODD-CYCLE.md#a-four--or-five-vertex-remainder-at-62-edges). For $b(F)\le7$ the low-cost assertion applies to the same enlargement. This proves the claim.

Two further families close when there are at least three exceptional bases. If they are all strong, use the [simultaneous strong opening lemma](TWELVE.md#1-three-witnesses-suffice). If they are all weak and their bases form a matching, use the [simultaneous two-witness opening lemma](PAIRED-BASES.md#the-exact-obstruction-for-one-opening). Weak exceptional bases are unpaired and cannot have the full cross rectangle with one another. In each family open all exceptional bases, stopping at nine openings if there are more. With at most eight openings all exceptional bases have been opened, and the same low-cost assertion or high-cost check applies. With nine openings the 77-edge enlargement and its five untouched triangles meet the [dense leave bound](DENSE-OPENINGS.md#the-exchange-argument).

The [simultaneous exceptional opening lemma](ORDER19-EXCEPTIONAL-OPENINGS.md#simultaneous-exceptional-openings) now covers arbitrary collections of exceptional bases. With at least three exceptional bases, open all of them up to a maximum of nine. With fewer than nine openings the two cost ranges above use the same graph. With nine openings the dense leave bound applies directly. Thus at 101 edges a counterexample must have a high-cost leave with no double in the chosen packing.

To reproduce the new comparisons, run the following commands from this directory.

    c++ -std=c++20 -O3 -mpopcnt transfer61-three-one.cpp -o transfer61-three-one
    for x in 54 55 56 57; do ./transfer61-three-one "$x" || exit 1; done

## The degree-sum-13 branch of a 60-edge enlargement

Now take $e(J)=100$ and a [compatible single opening](ORDER19-JOINT-OPENINGS.md#consequences-for-the-high-cost-checks) from $H$ at apex $c$ on base $xy$. In $H$ all untouched sides have at most one witness, with the possible exception of the weak rectangle's one surviving side. In $F$ the untouched triangles obey the two-side witness rule and their sides have at most three witnesses. Suppose $b(F)\ge8$ and every edge degree sum of $F$ is at most 13.

The [degree-sum comparison](ORDER19-JOINT-OPENINGS.md#transferring-the-verified-60-edge-layer-to-61-edges) gives maximum degree at most seven. The degree-seven vertices are independent and there are at most seven of them, since cutting off eight crosses at least 56 edges. The total degree is 120. Hence the only sequences are six sevens and thirteen sixes, or seven sevens, eleven sixes, and one five. We exclude the first sequence.

Use degrees in $F$ unless indicated otherwise. An untouched triangle has degree sum at most 19. If one witness sees its three vertices, all other outside vertices have at most one contact to the four-vertex set consisting of the triangle and the witness. This follows from the two-side rule and triangle-freeness, so the triangle has degree sum at most $21-d_F(w)\le15$, where $w$ is that witness. Thus under the assumed degree sequence each untouched triangle has witnesses on at most one side. A triangle with at most two witnesses on each side has degree sum at most 18. In the equality case it dominates every outside vertex, since the sum is at most the number of outside vertices plus the number of extras on one side.

An untouched triangle missing $c,x,y$ cannot gain a witness from the two added spokes. To have degree sum at least 18, it must use the exceptional original side with two witnesses. Hence at most one untouched triangle misses all of $c,x,y$. An untouched triangle through $x$ or $y$ avoids the other two vertices of the opening, since the edges between them belong to the opened triangle. It can gain at most one witness on a side and has at most two witnesses on any side. Thus it consists of degree-six vertices and dominates the outside. If $x$ or $y$ has degree seven, no untouched triangle uses it. There are then at most six triangles at $c$, at most five at the other base endpoint (the base is withheld), and at most one missing all three. This gives fewer than 13. We may assume $d_F(x)=d_F(y)=6$.

Write $k_x,k_y,k_c$ for the numbers through the three opening vertices. For the triangles at $x$ and $y$ let $X,Y$ be their respective sets of other vertices. These sets have sizes $2k_x,2k_y$. No triangle through $y$ can use two vertices of $X$, because $x$ has no $F$-edge to either vertex or to $y$, contrary to domination. The same holds with $x,y$ exchanged. Hence
$$
 2(k_x+k_y)-\min(k_x,k_y)\le |X\cup Y|.
$$

If $d_F(c)=7$, all five of its $H$-neighbors have degree six, by the edge-degree-sum bound. Every untouched triangle at $c$ uses two degree-six vertices. Among the eleven degree-six vertices other than $x,y$, at most six are available for these triangles, so $k_c\le3$. The last display with $|X\cup Y|\le11$ gives $k_x+k_y\le7$, leaving fewer than 13 untouched triangles in total.

Suppose $d_F(c)=6$. In this case $|X\cup Y|\le10$, so $k_x+k_y\le6$ and $k_c\ge6$. Since $k_c\le6$, equality holds in both counts and there is exactly one triangle avoiding the three vertices. Let $s$ count the degree-seven neighbors of $c$. Each triangle through $x$ or $y$ has two witnesses on one side. One of them is $c$, since the triangle otherwise has only its original witnesses. Thus each such triangle uses an edge from its base endpoint to a degree-six vertex of $N_H(c)$. There are $4-s$ such vertices, so $6=k_x+k_y\le2(4-s)$, giving $s\le1$.

Among the ten degree-six vertices apart from $c,x,y$, the number of nonneighbors of $c$ is $6+s$. The six triangles through $c$ therefore use at least $6-s$ degree-seven vertices. A triangle through $c$ using a degree-seven vertex has degree sum 19 and needs a side with three witnesses in $F$. That side is $cv$ with $v\in N_H(x)\cap N_H(y)$, since two additional witnesses can only come from the released spokes at $c$. The minimum-square exchange at the opening gives $d_H(v)\le d_H(c)+2=6$ for every such $v$. So $v$ is the degree-six member of the triangle other than $c$. Distinct triangles require distinct such members. Consequently
$$
  6-s\le |N_H(x)\cap N_H(y)|\le5.
$$
Thus $s=1$ and the intersection has size five. In $F$, the two nonadjacent vertices $x,y$ have identical neighborhoods (their five $H$-neighbors together with $c$). An untouched triangle through one of $x,y$ then has no contact to the other. This contradicts domination, since $k_x+k_y=6$.

Only the sequence with a degree-five vertex survives in this degree-sum-13 branch. Its degree-five vertex cannot be the opening apex. Otherwise each witness of $xy$ has $F$-degree at most $d_H(c)+2=d_F(c)=5$ by the same exchange, and at least two distinct witnesses would require two vertices of degree at most five outside the apex. The other high-cost 60-edge cases and the global selection of a compatible enlargement remain separate obligations.

The [refined packing choice](ORDER19-60-DEGREE-13.md) now excludes this last sequence and completes the degree-sum-13 branch.
