# The three intersections in a minimum-energy packing

Let $J$ have 19 vertices, $r=\nu_3(J)=14$, $e=100$ or $101$, and $b(J)>28$. Among maximum packings choose $P$ **minimizing** the sum of squared degrees in its unused graph $H$. This choice is possible in both profiles. We do not combine it with results requiring a maximizer. Open all doubles except one per partner pair, as in [the simultaneous opening theorem](OPENING-TOGETHER.md), and take a minimum cut of the resulting triangle-free graph $F$.

Suppose the cut costs at most seven on $F$, and exactly four unopened triangles are monochromatic, three on six distinct points
$$
 abx,\quad bcy,\quad caz
$$
on one side, and one on a triple $B$ on the other. Use $C=\{a,b,c\}$, $L=\{x,y,z\}$, $A=C\cup L$ and sides $A\cup U,B\cup V$, with $u=|U|$, $v=|V|$. Put $K=U\cup L$. A leaf is opposite the center not in its triangle. Seeing a point means adjacency in $H$ unless $F$ is specified.

**Result.** The number $X$ of crossing edges of $H$ must be 51 at 100 edges and 52 at 101 edges. No point of $V$ sees five positions of $A$. The cut costs seven already on $H$, and every opened triangle releases two crossing edges. These restrictions concern the stated distribution only.

## 1. The exact switch budget

The [previous bound](INTERSECTION-DEFICIT.md) gives $X\in\{51,53\}$ or $\{52,54\}$ respectively. Write $h=e-42$, and let $j$ count opened monochromatic triangles. Then $h-X+2j=7$. The cut costs exactly 29 on $J$, so it is also optimal there. Every released internal edge belongs to one of the $j$ triangles. In particular no opened base crosses. We can apply all the [switch bounds](HALL-SWITCH.md). A witness $w$ on a side opposite $i$ forces
$$
 d_H(i)\ge d_H(w)-2. \tag{1}
$$

Use the nonnegative deficits
$$
 \ell=uv-e_H(U,V),\quad d=3v+2-e_H(A,V),\quad
 g=u+8-e_H(A\cup U,B).
$$
Thus
$$
 \ell+d+g+(u-4)^2=56-X. \tag{2}
$$
Every point outside a remaining triple can meet it once for free, with at most two extra contacts over all outsiders. If two outsiders witness pairs on the same triple, these pairs coincide and the two outsiders form a partner base with exactly two common neighbors. A point meeting all three vertices is the only witness on that triple. See the [intersection lemma](INTERSECTION-SLOTS.md) for these facts and the following consequences. At most one outsider sees four or more positions of $A$, none sees six, and if one sees five then all others seeing three see precisely $L$. Call points seeing precisely $L$ in $A$ regular.

If $g=0$, every point of $A\cup U$ sees $B$. Either a single point sees all of $B$, or two witnesses become adjacent in $F$ to all of $B$ by opening their partner. Hence any center with at least two contacts to $B$ then has no internal neighbors in $F$ once the leaves are independent and see $B$, since the only possible internal neighbors are its opposite leaf and $U$. In fact this conclusion needs only that the opposite leaf and all of $U$ see $B$.

## 2. Excluding five contacts at all four values of $X$

Suppose $w\in V$ sees five positions. Write $l$ for the number of its missing neighbors in $U$. Each center is opposite a pair witnessed by $w$ on at least one triple, so their degree sum is at least $3(u+3-l)$ by (1).

If $w$ misses a center, no other outsider sees two centers. The other points in $V$ contribute at most $d$ center contacts, since each nonregular one sees at most two positions, costing at least one unit of $d$. There are at most three center contacts from $B$, at most $u$ from $U$, and at most one internal center-leaf edge, as $w$ sees both endpoints of the other two opposite pairs. Thus
$$
 3(u+3-l)\le 2+d+3+u+1,\qquad 2u+3\le3l+d.
$$
If $w$ misses a leaf, at most one further outsider can see two centers, namely the center pair of the triple containing that leaf. Only the $l$ points of $U$ missing $w$ can see a center. The possible repeated pair and the one possible internal opposite edge together cost at most one, since opening the partner would join $w$ to the missed leaf in $F$. Now
$$
 3(u+3-l)\le3+d+3+l+1,\qquad 3u+2\le4l+d .
$$
Both inequalities imply $u\in\{3,4\}$ and $l=u$, except that $u=4,l=3,d=2$ is possible. Indeed $d+l\le5-(u-4)^2$ and $l\le u$. For $l\le u-1$ the upper bounds $3l+d\le 2(u-1)+5-(u-4)^2$ and $4l+d\le3(u-1)+5-(u-4)^2$ both force $u=4,l=3,d=2$. For $l=u$ we need $u+(u-4)^2\le5$.

In particular $X\le52$, so all seven internal edges belong to $H$. In the exceptional case $u=4,l=3,d=2$ we have $\ell=3,g=0$. Otherwise $l=u$ and $(\ell-l)+d+g\le1$. There are at least three regular points. The leaves and $U$ together are independent since all share a regular point adjacent to all of $U$. The set $V$ is independent as well. Two points other than $w$ share a neighbor in $U$, and each sees at least two positions of $A$ if $d\le1$. If $d=2$, a point seeing only one position still shares a neighbor in $U$ with $w$.

Each center has at most one internal neighbor in $U$. Indeed two would share all but at most two points in $V$, contrary to (3) of the [switch lemma](HALL-SWITCH.md). Thus the first side costs at most four.

If $g=0$, there is a point in $U$ or a leaf seeing all of $B$ in $F$, by the [full witness argument](INTERSECTION-DEFICIT.md). At most two points of $V$ miss such a point of $U$, or at most $1+d\le3$ miss such a leaf. Each sends at most one internal edge to $B$, whose two extras are spent. The only possible total of seven requires $d=2$ and $w$ missing the full leaf. But then the only possible opposite edge has endpoints sharing a neighbor in $B$, since every center sees $B$. The first side costs at most three.

If $g=1$, then $l=\ell=u,d=0$. All of $V$ except $w$ are regular and see $U$. No point of $B$ can see two regular points internally by (3) of the switch lemma, since they see all of $K$. Two points of $B$ with regular internal neighbors would miss both $U$ and the leaves. This would require at least seven contacts from $B$ to $A$, whereas these two points see at most three centers in total and the third sees at most three positions. If two points of $B$ see $w$ internally they each see at most one position, so there are at most five contacts from $B$ to $A$. Thus $U$ supplies both extra contacts and its full witness in $F$ forbids every regular internal neighbor. Three points of $B$ seeing $w$ would provide only three contacts, too few. The second side therefore costs at most two. This finishes the exclusion.

## 3. Four contacts at the two upper values

Assume $X\ge53$. Then $j=1$, $3\le u\le5$, $v\ge5$, $d\ge1$ and $\ell+d+g\le3-(u-4)^2$. In particular $\ell\le2$ and $u-\ell\ge2$. Two points of $V$ cannot witness pairs on one triple since they share a neighbor in $U$. Each center has at most one internal neighbor in $U$ by (3) of the switch lemma. Its only other possible internal neighbor is its opposite leaf.

Suppose $w\in V$ sees four positions. It witnesses pairs on at least two triples. If it misses a center $i$, the two points it sees in some triple through $i$ force
$$
 d_H(i)\ge u+2-l,\qquad l=u-d_H(w,U). \tag{3}
$$
Indeed it sees at least two positions in one of the two triples through $i$, since their union misses only one position. If it sees all three centers, one full triple forces (3) on its two centers, and we may choose either.

Write $p=d_H(i,V)$ and $q=d_H(i,B)$. Among the other points of $V$ at most one three-contact point is nonregular, and there are at most $d-1$ points with fewer contacts. Thus for a missed center $p\le d$. If $w$ sees all centers, all other three-contact points are regular. In that case for $d=1$ take either forced center, for $d=2$ take one of the two forced centers missed by the possible two-contact point (it cannot repeat their pair), and for $d=3$ take either. This gives $p\le d$ again, and $p\le1$ in the all-center case for $d\le2$.

We detail the comparison for a missed center. If $p>0$ the number of its internal neighbors in $U$ is at most $\ell-l$, since a neighbor would have to miss its contacts in $V$ other than $w$. If $p>\ell$ it has none. Whenever $q=3$, all its internal neighbors must miss $B$, of which there are at most $g$ among $A\cup U$.

* If $g=0$ and $q\ge2$, there are no internal neighbors. Also $q=3$ is impossible because the two triples through a full center would both have full witnesses in $B$, repeating a witness from $V$. Hence $d_H(i)\le d+2<u+2-l$ since $d+\ell\le u-1$. For $q\le1$ and $p=0$ the degree is at most three. For $p>0$ it is at most $d+2+\ell-l<u+2-l$.
* If $g=1$, either $d=1,\ell\le1$ or $d=2,\ell=0$ with $u=4$ in the latter case. For $d=1$, $p=0$ gives at most four, and $p=1,q\le2$ gives at most $4+\ell-l$. For $p=1,q=3$ the degree is at most five. In fact $q=3$ forces one of the two triples through $i$ to have a witness in $B$, and any internal neighbor must be the unique point missing $B$. If this is the opposite leaf, both triples would have full witnesses, impossible. If it is in $U$, then $\ell-l\ge1$. Thus the degree is again at most $4+\ell-l$, too small as $\ell\le u-3$. For $d=2$ we need six. This requires $q=3,p=2$ and an internal opposite leaf, impossible for the same reason.
* If $g=2$, necessarily $u=4,d=1,\ell=0$. The degree is at most five since $p\le1$ and $p=1$ precludes internal neighbors in $U$.

When $w$ sees all centers, $q=3$ is impossible for $g\le1$, since at least one triple through $i$ would have a full witness in $B$. For $d=1$ all points of $V$ other than $w$ are regular, and $p=1$. An internal neighbor in $U$ must miss $w$. It cannot coexist with an internal opposite leaf, since the two neighbors would share all but at most $\ell$ points of $V$, contradicting (3) of the switch lemma. Thus the degree is at most three for $g=0$ (use the full witness rule if $q=2$), four for $g=1$ and five for $g=2$, always too small. For $d=2$ our chosen center has $p=1$. At $g=0$ its degree is at most four while $u+2-l\ge5$. At $g=1$ it is at most five while six is required. Finally $d=3$ gives $u=4,\ell=g=0$. There is no internal neighbor in $U$ and the degree is at most five. This excludes four contacts.

## 4. The remaining three-contact points

Now $d=2$ or $3$. Either all points of $V$ see three positions, or one sees two and all others see three. In the latter case $u=4,\ell=g=0$. In the former case $\ell+g\le1$ and $u-\ell\ge3$. At most three points of $V$ witness pairs, so there are regular points. Every center has at most two three-contact neighbors in $V$, since each such neighbor must witness a pair on one of its two triples and each triple has at most one witness in $V$.

Suppose a three-contact point $w$ witnesses a center-leaf pair on $abx$, say $ax$. Then
$$
 d_H(b)\ge u+1-l,\qquad l=u-d_H(w,U).
$$
If $b$ is missed by $w$, at most one other three-contact point can see $b$, on account of $bcy$. With $d=3$ this gives $p=d_H(b,V)\le2$. We need five, impossible since two contacts to $B$ would forbid internal neighbors, three contacts to $B$ are impossible by the witness on $abx$, and $p>0$ precludes internal neighbors in $U$.

With $d=2$ and $g=0$, we have $p\le1$. Again $q=d_H(b,B)\ge2$ gives degree at most three. For $q\le1$, if $p=0$ the degree is at most three and if $p=1$ it is at most $3+\ell-l$, too small. At $g=1$ we need five and $\ell=0$. The only way to attain five with $p\le1$ is $q=3$ and an internal opposite leaf, or $q=3,p=0$ with two internal neighbors. The latter would require two points missing $B$, the former would give full witnesses on both triples through $b$, which is impossible.

It follows that every three-contact point witnessing a center-leaf pair sees the whole corresponding triple. Suppose $w$ sees $abx$. Both $a,b$ need degree at least $u+1-l$. At $d=3$ each needs five, requiring three contacts in $V$ by the same degree bounds. They would both see the exceptional two-contact point, repeating the pair $ab$. At $d=2$, each must see a second point of $V$. Indeed, if only $w$ sees a given one, say $a$, then for $g=0$ and $q\ge2$ the degree is at most three. For $q\le1$ it could reach four only with two internal neighbors, one in $U$ and the opposite leaf. At $g=1$ the same comparison requires a degree of five and $w$ sees all of $U$, so two internal neighbors are impossible and a full center would require an internal opposite leaf. The only boundary still to check is $g=0,\ell=l=1,u=4$ with two internal neighbors.
Here the neighbor in $U$ sees all of $V$ except $w$. Outside $w$ the only possible nonregular three-contact sets are the two other full triples. Three centers would repeat $ab$. Thus the opposite leaf $y$ sees all of $V$ except possibly $w$ and the full witness on $acz$. This excludes the two internal neighbors by (3) of the switch lemma.

So both centers see second points and the other two triples have full witnesses in $V$. Every center now sees exactly two points of $V$, hence none sees $U$ internally. At $g=0$, the points of $B$ each meet each triple at most once, and each point of $A$ sees $B$. Counting contacts to a center twice gives a lower bound of nine, also the upper bound. Each point of $B$ therefore sees one center and its opposite leaf. No opposite edge remains available inside $A$, giving degree three at the centers. At $g=1$ each center needs at least two contacts in $B$ to attain degree five, yet the three points of $B$ can each see at most one center. This excludes all full triples.

## 5. The lone monochromatic opening

A nonregular three-contact point now has to see the three centers. There is at most one such point $w$. If it exists then $g=0$ implies a full witness of $B$ in $F$ in $U$ or at a leaf, since $w$ witnesses all three center pairs. Thus the second side costs at most three in $F$. Indeed a full witness in $U$ permits at most the single missing cross pair's endpoint to send internal edges, at most two since it sees another point of $U$. A full leaf permits at most one internal edge from $w$ (the common-contact argument in the [deficit proof](INTERSECTION-DEFICIT.md)) and at most two from the possible two-contact point. All leaves see the regular points, and if $\ell=0$ the first side costs at most three as every center sees $w$. If $\ell=1$, there is no two-contact point. There is only one point of $V$ that can send internal edges to $B$, either the deficient point for a full witness in $U$ or $w$ for a full leaf. Thus the unique opened monochromatic triangle cannot be on that side, as both $V$ and $B$ are independent in $F$ and its base cannot be a packed pair from $B$. On the first side $K$ is independent since all its points share a regular neighbor. The two released internal edges must run from one center to two points of $K$, since pairs of centers are already packed. The only possible endpoints are the opposite leaf and the deficient point in $U$. The apex therefore has no internal neighbor in $H$, and at most four crossing neighbors there (only $w$ and points of $B$). But a regular point seeing all of $K$ witnesses the base, forcing degree at least $|K|-2=5$ by (1).

When $g=1$ and $w$ sees the centers, $\ell=0$ and all other points of $V$ are regular. The first side costs at most three in $F$. Each point of $B$ sees at most one regular point internally, by (3) of the switch lemma. It cannot see both $w$ and a regular point internally since their neighborhoods cover the first side, leaving no crossing neighbor in $F$. Thus at least two points of $B$ must have internal edges to reach five internal edges of $H$. Both miss $U$, so $B$ sends at least seven contacts to $A$. At least one point of $B$ sees two centers. Otherwise each point seeing a center sees no leaf, since $w$ witnesses all center pairs, and at most one point can see all leaves. Two leaf-only points and a point seeing one center give at most six. If all are leaf-only they give at most five by the two-extra rule. A repeated center pair forces $w$ to see the corresponding leaf in $F$ by opening the partner. Hence the first side costs at most two, and only two points of $B$ can have internal edges since $U$ must see $B$. This is too few.

Finally assume all three-contact points are regular. The rectangle $K,V$ is complete except possibly for one missing pair or the entries in the unique two-contact column. If there is no two-contact column, both core sides $K,V$ are independent in $F$, and all pairs within either have at least three common neighbors in $H$. The unique opened monochromatic triangle must have a hub as apex (a center or a point of $B$), and two core vertices as base, since pairs within each hub set are already packed. The two endpoints together see the whole opposite core. A common witness there has degree at least five, while the apex lies in at least two monochromatic packed triangles. This contradicts (4) of the switch lemma.

In the two-contact case $u=4,v=6$ and all of $U,V$ are joined across. Again the two core sides are independent in $F$, by common neighbors. An apex at a center has at most one contact in $V$. It has degree at most four in $H$ since two contacts in $B$ forbid internal neighbors and otherwise at most two internal neighbors are possible. But a regular witness has degree at least seven. For an apex in $B$, at least one of the released internal edges goes to a regular point. Hence the apex has crossing degree at most three in $F$, as it misses $K$. By minimality its internal degree in $F$ is at most three, so its degree in $H$ is at most four after discounting the two released edges. Every point in $U$ witnesses its base and sees all of $V$ and at least one point in $B$, forcing degree at least five at the apex. This completes the exclusion of $X=53,54$. $\square$

The argument does not exclude $X=51,52$ in general. A proof for the two complete profiles also has to treat other distributions and larger minimum costs. No enumeration of graphs or computer search enters this proof.
