# Closing the 100-edge unilateral pattern by renewable bases

Continue the [100-edge unilateral pattern](ORDER19-100-BASE-RESTORATION.md). Use $A=W\cup U$, with $W=\{x,y_1,y_2,y_3,z_1,z_2,z_3\}$, and put $b=|B|$, $d=d_H(x,B)$. The three arms are $xy_i z_i$. Let $E_i$ count, over columns in $B$, the excess contacts into arm $i$ beyond one per column, and let $D_i$ count its columns with no contact. Put $E=\sum E_i$ and $D=\sum D_i$. The exact crossing count is
$$
 e_H(A,B)=56-\ell-2d+E-D,\qquad E-D\ge \ell+2d-5.
$$
Here $E_i\le2$. An excess of two on an arm is either a full B-witness or two witnesses on one side. An ordinary excess of one is either a witness on the leaf base $y_i z_i$ or a single B-witness on a side containing $x$.

Call a B-base of a packed triangle centered at $x$ **renewable** here if it has a common neighbor in $U$. The triangles centered at $x$ on two vertices of $B$ have disjoint bases. Any base that is not renewable consumes at least $|U|$ omissions in its two columns. In particular if there are $p$ of these packed triangles and $g$ renewable bases, then
$$
 g\ge p-\left\lfloor\frac{\ell}{|U|}\right\rfloor .
$$

## Two replacements using a renewable base

Suppose a B-vertex $t$ witnesses $y_i z_i$. Let $ab$ be a renewable base of a packed triangle $xab$. If an endpoint $v\in\{a,b\}\setminus\{t\}$ has an unused edge to a leaf of the arm, say $y_i$, replace $xy_i z_i,xab$ by
$$
 xy_i v,\qquad y_i z_i t,\qquad ab u,
$$
where $u\in U$ witnesses $ab$. The first two use the appropriate edges of the removed triangles and the indicated unused edges, and they are disjoint from the third. This increases the packing. Thus apart from at most $t$, each endpoint of a renewable base at $x$ misses the whole arm in $H$. None of these endpoints is adjacent to $x$ in $H$.

The same idea applies to a paired arm. The arm and its partner form a five-clique, with all edges either unused or in those two packed triangles. For any edge of a five-clique one can pack two triangles avoiding it: select a common apex off that edge and pair the other four vertices so that this edge is not one of the pairs. Suppose a renewable base $ab$ at $x$ is outside that five-set and one of its endpoints $v$ has an unused contact to a leaf $w$ of the paired arm. Repack the five-clique avoiding $xw$, and use $xwv$ and $abu$ with the edge $xv$ from the removed $xab$ and a witness $u\in U$. This gives four triangles in place of three. Thus all endpoints of outside renewable bases miss the paired arm.

If two paired arms have the same apex $x$ and the five-sets otherwise are disjoint, there is no unused edge between their sets of four other vertices. In fact an edge $vw$ between those sets would allow repacking each five-clique avoiding, respectively, $xv$ and $xw$, and adding $xvw$. This gives five triangles in place of four.

## Opposite-side size seven

Only $\ell\ge8$ remains in the [earlier reduction](ORDER19-100-BASE-RESTORATION.md). Therefore $d\le1$.

Suppose first that $d=1$. The available B-spokes at $x$ have size seven: there are $d$ unused ones plus twice the number of supplying triangles, and the size is at least six. The original cut costs 29 in a putative counterexample. Moving $x$ destroys three named monochromatic untouched triangles and can create at most three original monochromatic triangles. The change in cost is at most $1-d_H(x,A)$. Therefore $d_H(x)\le2$. The minimum-square choice of the packing now gives $d_H(t)\le4$ for a full B-witness $t$ of an arm, by exchanging its apex $x$ for $t$. There is only one candidate for $t$ because $d=1$. It cannot be full on two arms, since it would have five neighbors in their union. A double cannot be on a side containing $x$, as that would require two unused B-neighbors of $x$. A double on a leaf base is paired at $x$ and costs at least five omissions in its two witness columns. Since $\ell\le9$, there is at most one such double. Thus $E\le5$ and $\ell+2d-5=\ell-3\le5$. The only possibility is $\ell=8,E=5,D=0$, with one full witness and one double. The full witness has at least three neighbors in its arm and degree at most four, so its column has at least four omissions in $U$. Its column is not in the double's B-base, since the latter is packed at $x$ whereas the full witness is an unused neighbor of $x$. The two columns of the double require another five omissions. This contradicts $\ell=8$.

Now let $d=0$. There are three packed B-bases centered at $x$, since the availability is even and at least six. Full B-witnesses and doubles on a side containing $x$ are impossible. If there are two doubles, the two paired five-sets meet only at $x$, and their B-pairs are disjoint. At least ten omissions are required, so there can be no third double. The no-contact property between the two five-sets yields at least four missing arm contacts: both vertices of either B-pair miss the other paired arm. Thus $E-D\le5-4=1<\ell-5$.

With exactly one double, $E\le4$, so $\ell\le9$. The double uses at least five omissions in its B-pair. This leaves at most four holes outside the pair, hence the other two B-bases at $x$ are renewable. Their four endpoints miss the paired arm, giving $D\ge4$ and again too small an excess.

Finally with no doubles, $E\le3$ forces $\ell=8,E=3,D=0$. Every arm has a single leaf-base B-witness, and every column meets one of its leaves. At least one of the three x-bases is renewable, because blocking three of them requires fifteen omissions. One endpoint of such a base is distinct from the leaf-base witness and meets a leaf of the arm. The first switch in this note gives the contradiction. This completes the seven-vertex side.

## The remaining eight-vertex side

There are at least two B-bases at $x$. If $d=0,1$, there are at least three, so $g\ge1$ since $\ell\le11$. If $d=2,3$, there are at least two, so again $g\ge1$ since $\ell\le7$.

Consider a full witness: its vertex is an unused B-neighbor of $x$, so is **not** an endpoint of a renewable base. Consequently the first switch makes $D_i\ge2g$. A double on any side is paired, and the paired-five switch likewise makes $D_i\ge2g$. In using this switch the renewable B-bases are outside the five-set: for a leaf double the partner uses a packed x-base, and for a double on a side containing $x$ the B-pair consists of unused neighbors of $x$. For a single leaf witness the bound is $D_i\ge2g-1$.

Thus a full witness, a double, or a single leaf witness gives $E_i-D_i\le0$. Each gives $E_i-D_i\le-2$ if $g\ge2$. Only a single witness on a side containing $x$ can give a positive contribution, and that contribution is at most one. The six surviving pairs of parameters follow.

* If $d=0$, then no arm contributes positively, so $\ell\le5$. For $\ell=4,5$ we have $g\ge2$ and the lower bound $E-D\ge-1$ rules out all B-witnesses on the arms.
* If $d=1$, then $\ell-3\le3$, giving $4\le\ell\le6$. Here $g\ge2$. A full witness, double or leaf witness would contribute at most minus two, while the other two arms together contribute at most two. This is incompatible with $E-D\ge\ell-3\ge1$.
* If $d=2$, then $\ell-1\le3$ forces $\ell=4$. All three arms must have single crossing witnesses on sides containing $x$, with $D=0$.
* If $d=3$, the required $E-D\ge\ell+1\ge5$ cannot hold.

In every remaining case the unused B-neighborhoods of the two leaves of each arm are disjoint.

## Splitting an arm through the center

If $a\in X_0\cap N_H(y_i)$ and $b\in X_0\cap N_H(z_i)$ belong to one renewable x-base, replace the arm and that supplying triangle by $xy_i a,xz_i b$ and the restored base in $U$. If $a,b$ belong to different renewable bases that can be restored at distinct U-witnesses, the same replacement gains one triangle. Thus the contacts from a renewable base to the two leaves of any arm cannot split between the leaves. If a renewable base has at least two U-witnesses and meets an arm, then no other renewable base can meet the opposite leaf. We will also use that a common H-neighbor of the endpoints of a packed x-base has unused degree at most $d_H(x)+2$, by the minimum-square choice of packing.

For $d=0$, at most one x-base is not renewable, since $\ell\le5$. There are at least two renewable bases, and one has at least two U-witnesses since two singleton lists require at least six omissions in their disjoint columns. The total arm deficit is at most one. For any arm all but at most one renewable endpoint meet a leaf, and the splitting argument forces their contacts to one leaf. This leaf has at least $2g-1$ neighbors in $B$ and sees both endpoints of some x-base. If $|X_0|=6$, then $d_H(x)=0$, whereas the leaf has degree at least three. If $|X_0|=8$, then $d_H(x)\le2$ and the leaf has degree at least five. Both contradict the witness bound. This excludes $d=0$.

Consider a single B-witness $t$ on a side of an arm containing $x$, say the side $xy_i$. If a renewable endpoint $a$ sees the other leaf $z_i$, replace the arm and the supplying triangle at $x$ by $xy_i t,xz_i a$ and restore the base in $U$. This is valid since $t$ is an unused neighbor of $x$ and does not belong to any supplying base at $x$. Thus in a zero-deficit arm with this witness, the witness leaf $y_i$ sees all renewable endpoints and also $t$. The corresponding statement holds when the side is $xz_i$.

For $d=1$ we have $|X_0|=7$, $d_H(x)\le2$ and at least two renewable bases. A zero-deficit arm with an excess has a witness leaf of degree at least five which sees both endpoints of an x-base. This contradicts the witness bound. Thus each arm with an excess has a deficit, contrary to $E-D\ge\ell-3>0$.

For $d=2,\ell=4$, all three arms have an excess and zero deficit. If every x-base is renewable, then at $|X_0|=6$ the witness leaf has degree at least five with $d_H(x)=2$. At $|X_0|=8$ it has degree at least seven with $d_H(x)\le4$. Neither is possible. Hence exactly one x-base has no U-witness, and all four omissions are in its two columns, one per U-row. As its columns are distinct from the two unused neighbors of $x$ in $B$, every U-vertex sees both unused B-neighbors of $x$. Triangle-freeness forbids all unused edges from $x$ to $U$, and the other pairs at $x$ in $A$ are already packed. Hence $d_H(x)=2$. This also excludes $|X_0|=8$, which would leave two renewable bases and force degree at least five at the witness leaf.

The last case of the unilateral branch therefore has $b=8,d=2,\ell=4,|X_0|=6$, with one renewable x-base and one empty x-base. Write $R$ for the two endpoints of the renewable base, $C$ for those of the empty base, and $O=B\setminus(X_0)\,$. For each arm let $v_i$ be its witness leaf (the leaf adjacent to the B-witness on the side containing $x$) and let $w_i$ be its other leaf. The B-neighborhood of $v_i$ is exactly $R$ together with one unused B-neighbor of $x$ and possibly one point $m_i\in C\cup O$. The degree bound $d_H(v_i)\le4$ gives the latter restriction. The B-neighborhood of $w_i$ is $C\cup O$ minus $m_i$, interpreted as all four points if there is no extra point.

Thus every leaf has an unused B-neighbor in $R\cup O$ seen by every vertex of $U$. The same holds for $x$ by using either unused B-neighbor of $x$. Any two vertices of $U$ also have a common neighbor in $R$. Triangle-freeness therefore forbids all internal unused edges involving $U$. Inside $W$, the witness leaves share $R$ and the other leaves have pairwise intersecting B-neighborhoods. Only edges $v_iw_j$ for $i\ne j$ are possible, at most six. The crossing count is exactly 51, so there must be seven internal unused edges. If both columns of $C$ have a U-neighbor, the only possible internal B-edge would be the already packed C-base. This is impossible. Hence the four omissions are all in one column of $C$.

## The partner of the opposite triangle

Write $C=\{q,t\}$, with every omitted U-to-B edge at $q$. Every pair of B-columns avoiding $q$ then has a common neighbor in $U$. Recall that $y_1y_2y_3$ is an untouched packed triangle in the standard opening. A side with two witnesses must be paired, and its two witnesses have no common H-neighbor outside the five vertices of the pair.

At most one $y_i$ is a witness leaf $v_i$. Indeed two witness leaves share both columns of $R$, which also share every neighbor in $U$. Thus at least two $y_i$ are other leaves $w_i$. Any two such leaves see at least two common vertices in $C\cup O$. For a side of $y_1y_2y_3$ there must be exactly two, and one must be $q$. This forces the corresponding two omitted points $m_i$ to exist, to be distinct, and to avoid $q$. Three other leaves are impossible because then two different sides of the packed triangle would have distinct witnesses. Relabel the arms so that $y_1=w_1,y_2=w_2,y_3=v_3$.

The second common neighbor of $y_1,y_2$ cannot be $t$, since the partner would then use $qt$, already packed at $x$. Label $O=\{a,b'\}$ so that the partner is $y_3qb'$. By exchanging arms 1 and 2 if necessary, the two omitted points are $m_1=t,m_2=a$.

Now $w_3$ is outside the five vertices of this partner pair. Every outside vertex has at most one unused neighbor in the pair, by the [five-vertex contact bound](OPENING-TOGETHER.md). In particular $w_3$ cannot see both $q$ and $b'$, so $m_3\in\{q,b'\}$. All three omitted points exist and are distinct. For $i\ne j$, the vertices $v_i,w_j$ therefore have the common unused neighbor $m_i$. This excludes the last possible internal edges in $W$.

Every internal unused edge now lies in $B$ and meets $q$. The edges $qt$ and $qb'$ are packed, so at most five such edges are unused. This contradicts the required seven and completes the unilateral case. Together with the [previous check](ORDER19-ONE-SIDED.md) and the [two-sided reductions](ORDER19-TWO-TO-TWO.md), it excludes all low-cost minimum cuts under the standard opening at both edge counts 100 and 101. The high-cost analysis uses a [separate opening choice](ORDER19-JOINT-OPENINGS.md). The two order-19 pairs remain open.
