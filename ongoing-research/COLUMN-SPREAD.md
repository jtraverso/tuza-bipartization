# How far must the missing pairs spread?

We use the [minimum-energy packing and cut](MINIMUM-ENERGY-CUT.md). On one side the remaining monochromatic triangles are $abx,bcy,caz$, on the other the triangle $B$. Write $C=\{a,b,c\}$, $L=\{x,y,z\}$, $A=C\cup L$, and $K=L\cup U$. The two sides are $C\cup K$ and $B\cup V$. All contacts and degrees below refer to the unused graph $H$ unless specified. Put $u=|U|$, $m=u+3$, $v=|V|$ and
$$
 \ell=uv-e_H(U,V),\quad g=m+5-e_H(C\cup K,B),\quad
 D=mv-e_H(K,V).
$$
A column is a point of $V$. It is complete if it sees all of $K$ and defective otherwise.

**Spread lemma, independent of order.** Suppose the cut is optimal in $J$, the only monochromatic packed triangles are the four displayed above, and every opening releases two crossing edges. Suppose $K,V$ are each independent in the triangle-free enlargement $F$, each column sees at most four points of $A$, and
$$
 m\ge6,\qquad v\ge5,\qquad m>\ell+g+2,\qquad D<2(m-g).
 \tag{1}
$$
If there are at most two defective columns, the internal cost in $H$ is at most six.

Here and below we open every double except one per partner pair. The maximum packing minimizes the sum of squared unused degrees. We use the [witness rules](OPENING-TOGETHER.md) and the [switch inequalities](HALL-SWITCH.md). In particular $g$ pays for every point of $C\cup K$ missing $B$, plus every extra contact used at $B$ by $V$. This follows by allowing a first contact at each point and two extra contacts in total. For two contacts the extra charge is one, for three it is two.

## Proof

Internal edges can only join $C$ to $K$ or $B$ to $V$. All pairs in $K$ have at least three common neighbors. A center with two internal neighbors would need at least six marked points, hence at least three in $V$. None could be complete by the switch inequalities. Thus each center has at most one internal neighbor.

We show that any $b_0\in B$ seeing a complete column $w$ internally has no second internal neighbor $z$. Otherwise at least four opposite points are marked, including some $s\in K$. Since $sw$ is unused, the edge $b_0s$ must be packed in $b_0st$ with $t$ opposite $b_0$. If $t$ were in $K$, its edge to $s$ would have at least three witnesses, inconsistent with the witness $w$ on a different side. Thus $t\in C$. Minimizing the sum of squared unused degrees gives
$$
 d_H(t)\ge d_H(w)-2\ge m-1.
$$
But $t$ sees at most two points of $B$. It misses $z$, which would separately witness $b_0t$. Of the complete columns it can see only $w$, since another would witness $st$. If $z$ is complete, then $w,z$ share all of $K$ and the switch inequality forbids marking $s$. Thus $z$ is defective. An inactive $t$ sees at most two columns. An internally active $t$ sees no complete column, and at most one defective column besides $z$. In either case $d_H(t)\le4$, a contradiction.

Suppose now the internal cost is at least seven. At least four internal edges must come from $B$. Let $h$ count its points seeing a complete column. Each such point misses all of $K$.

* If $h\ge2$, only $h=2$ can reach four edges. The third point sees both defective columns. At least $m-g$ points of $K$ see that third point, so both columns miss them, contradicting (1).
* If $h\le1$, at least three contacts come from defective columns. No column can see all three points of $B$. Indeed it sees at least $u-\ell$ points of $U$, all of which would miss $B$, and it uses two extras. This would give $g\ge u-\ell+2$. Nor can two columns both see two points of $B$. They would have to form a partner base whose released spokes to the third point of $B$ are internal. Thus $h=1$ and some column sees both other points of $B$. Again all its neighbors in $U$ miss $B$ and it uses one extra, giving $g\ge u-\ell+1$, contrary to (1).

This proves the lemma. $\square$

## Application at both edge counts

For the two order-19 profiles in the [three-to-one branch](TWO-HOLES.md), $u=3,4,5$, $v=10-u$, the internal cost is seven and
$$
 \ell+d+g=56-X-(u-4)^2,\qquad d=3v+2-e_H(A,V)\ge1.
$$
Suppose there are at most two defective columns. Then $K$ is independent in $F$ by the complete columns. Also $\ell\le u$, so any two columns share a neighbor in $U$ unless $\ell=u$. Equality requires $X=51$, $u=3$ or $4$, $g=0$ and $d=1$. There is then one four-contact column and every other column sees three positions of $A$. Two columns with disjoint contacts in $A$ would partition $A$ into two triples. Neither triple can consist of all centers, as the four-contact column witnesses a center-leaf pair incompatible with the three center pairs. Thus each of the two columns witnesses a pair on a different packed triple. The four-contact column witnesses pairs on at least two triples, so one pair is witnessed twice. Opening its partner gives one of the partitioning columns the third position in $F$, shared with the other column. Thus $V$ is independent in $F$ even at equality.

We have $m>\ell+g+2$. Put $p=e_H(C,V)$. Then $p\le6$. Indeed if a complete column sees a center, it sees all three leaves and witnesses two center-leaf pairs, excluding any other column seeing all three centers. There is at most one such complete column, giving $p\le1+2+2$. Otherwise only the two defective columns contribute. Hence
$$
 D=\ell+d-2+p\le9-(u-4)^2-g<2(m-g),
$$
where the strict comparison uses $g\le4-(u-4)^2$ and $3\le u\le5$. The lemma contradicts cost seven.

**Conclusion.** At both $X=51$ and $X=52$ the missing pairs occupy at least three distinct columns. This sharpens the [bound on their number](TWO-HOLES.md). The [shared-column argument](SHARED-COLUMNS.md) uses this additional information.
