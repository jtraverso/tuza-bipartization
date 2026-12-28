# At least three missing pairs in the enlarged rectangle

Use the [minimum-energy cut](MINIMUM-ENERGY-CUT.md) and its notation. In the two surviving cases $X=51,52$ we have seven internal edges of $H$, no released internal edge and no crossing withheld base. The cut is optimal in both $F$ and $J$.

**Theorem.** At least three pairs are missing from the unused rectangle $K,V$, where $K=U\cup L$. In particular, writing $p=e_H(C,V)$,
$$
 D=|K|v-e_H(K,V)=\ell+d-2+p\ge3 .
$$
Thus $p\ge g+(u-4)^2$ at 51 and $p\ge 1+g+(u-4)^2$ at 52, by the deficit identity. This does not exclude the whole range $D\ge3$.

## 1. The sizes

There is no five-contact point in $V$, so $d\ge1$ in the deficit notation. Equation (2) of the previous proof gives $2\le u\le6$. At $u=2,6$ we would need $d=1,\ell=g=0$, with one four-contact point $w$ and all others seeing three positions. Any further three-contact point not regular witnesses a pair. It can use only the third triple if $w$ has already witnessed two. We allow that possibility in the argument below.

Choose a center missed by $w$ or, if all are seen, one of the two centers of its full triple. It has degree at least $u+2$ by the witness inequality. It has at most one contact in $V$ by the four-contact argument. Three contacts to $B$ are impossible, since this would give full witnesses on both triples through the center, and two forbid all internal contacts. With at most one contact to $B$ its degree is at most three. Indeed if it sees $V$ it misses $U$, and otherwise it has at most one internal contact in $U$ by the [switch bound](HALL-SWITCH.md) as $v\ge4$ and $U,V$ are completely joined. This is a contradiction.

Consequently $m=|K|=u+3\ge6$, $v\ge5$, and $g\le4-(u-4)^2<m-1$. At least two points of $K$ see $B$, since at most $g$ points on the first side miss $B$.

## 2. A point of the opposite triple with two internal neighbors

Suppose $D\le2$. The core sets $K,V$ are independent in $F$ by common neighbors. Since pairs in $C$ and pairs in $B$ are packed, the seven internal edges run from $C$ to $K$ and from $B$ to $V$. Any two points of one core have at least three common neighbors in the other. The [switch bound (3)](HALL-SWITCH.md) implies that a center has at most one internal edge. A point of $B$ has at most two, since three would require at least $(3-1)^2=4$ missing pairs. Call a point of $B$ with two internal neighbors heavy. There must be at least one.

Fix a heavy point $b_0$ with internal neighbors $v_1,v_2$. By the switch bound at least four points opposite $b_0$ are marked, including a point $s\in K$. A marked point means an unused neighbor or an endpoint of a packed pair opposite the given vertex. By (2) of the switch lemma, $s$ misses at least one of $v_1,v_2$.

Suppose it sees $v_1$ but misses $v_2$. Then $b_0s$ is packed, witnessed by $v_1$, in a triangle $b_0st$ with $t$ opposite $b_0$. We have $t\in C$, since otherwise $st$ would have at least three witnesses, contradicting the two-side rule. Let $\delta_s,\delta_1$ count the missing core pairs at $s,v_1$ respectively. Their sum is at most two since $sv_1$ is present.

The witness degree inequality gives $d_H(t)\ge m-1-\delta_1$, as $v_1$ also sees $b_0$. On the other hand $t$ sees at most two points of $B$ and at most one point of $K$. In $V$ it sees at most $\delta_s$ points. Indeed every neighbor also seen by $s$ must be $v_1$, and the missed point $v_2$ cannot see $t$, since it would witness $b_0t$ separately. Hence
$$
 m-1-\delta_1\le d_H(t)\le 3+\delta_s .
$$
This forces $m=6$, $\delta_s+\delta_1=2$ and equality. In particular $t$ sees $v_1$ and has an internal neighbor $z\in K$. Thus $v_1$ misses $z$, forcing $\delta_1=\delta_s=1$. The two missing pairs are $zv_1,sv_2$.

Switching $t$ now requires at least five marked points. It sees both other points of $B$, while its edge to $b_0$ belongs to a triangle with $s$ on the side of $t$, so it is not marked. Its sole unused neighbor in $V$ is $v_1$. A further packed pair would have to lie in $V$. But the base of any such pair has at least three witnesses and neither endpoint can be $v_1$. The edge from $t$ to either endpoint has witness $z$, violating the two-side rule.

## 3. Both holes in a single row

Every heavy point therefore has its internal neighbors at the two holes in one row $s$ of $K$. Its four marked points are exactly $C\cup\{s\}$. In particular no other point of $K$ sees a heavy point.

There is an active center $a$ (one with an internal edge), since $B$ accounts for at most six edges. Suppose its internal neighbor $z$ is not $s$. It sees all of $V$. Thus $a$ sees no point in $V$, yet needs at least two marked points there. Each such point $v'$ must belong to a packed triangle $av'b'$ with $b'\in B$, since a pair in $V$ has at least three witnesses whereas $av'$ has witness $z$. The two points $b'$ are distinct and neither is heavy, since at a heavy point the edge to $a$ must be marked.

For each of these two points $b'$, its only possible neighbors in $K$ are $z,s$. Any other one would witness $v'b'$ separately. In fact $z$ is impossible. If $b'$ saw $z$, it could have no internal neighbor in $V$ and would have degree at most four (two centers and $z,s$). But $z$ sees $a,b'$ and all of $V$, so the witness inequality requires degree at least $v\ge5$ at $b'$. Consequently only $s$ could see $B$, contrary to Section 1.

All active centers now have their internal edge to $s$. Each heavy point must have $s$ marked. It cannot see $s$ in $H$, for then all three centers would have to be unused neighbors (no other marked points are available for a pair with a center, as all center pairs are packed). This would make an unused triangle with an active center. Hence it consumes an edge from $s$ to an **inactive** center in its packed pair. Different heavy points consume different such edges. If there are $a_0$ active centers and $b_0'$ heavy points, this gives $a_0+b_0'\le3$. But seven internal edges require $7\le a_0+3+b_0'$. This contradiction proves the theorem. $\square$
