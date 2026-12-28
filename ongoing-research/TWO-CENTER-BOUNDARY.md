# The crossing bound for two centers with multiple witnesses

Use the notation of [the two-center argument](TWO-CENTERS.md). We prove the following strengthening of its crossing count, without any assumption that the four chosen triples are ordinary.

**Lemma.** At order 19, if $h\ge58$ and each side contains two remaining triples, then $X\le51$. In particular, for $h\ge59$ no such cut costs at most seven on $H$.

## 1. How the two centers restrict the witness pairs

Suppose otherwise. Then $X\ge52$. Section 1 of the two-center argument shows that the selected triples on each side intersect. Recall that $U,V$ are the points outside the two five-point sets, $u+v=9$, $l$ is the number of missing pairs from $U$ to $V$, and $p,q$ count the contacts of the centers with the opposite outside set. Put
$$
 D=l+20-uv .
$$
By (1)–(3) of that argument,
$$
 4+D\le S\le\min\{4+\min(b-i,a-j)-p-q,\ 2+(a+b)/2+\epsilon-p-q\}. \tag{5}
$$
Thus $D\le3$, $u,v\ge3$ and $l<\min(u,v)$. Indeed if the smaller size is three then $uv=18$ and $l\le1$. There are no internal edges of $H$ in $U$ or $V$ since two points always have a common neighbor across.

Here are three consequences of the witness rule. We state them for $A$ with their transposes understood.

1. If one of its triples has two extra contacts from $V$, these must come from one point seeing all three vertices. Otherwise two points of $V$ witness the same base and form the opposite base of a partner. Each point of $U$ must miss at least one of them, contrary to $l<u$. In particular $p=0$ implies $a\le2$.
2. With $l=0$, if a triple has one extra from $V$ and a further extra from $B$, the two witnesses form a partner base. The witness in $B$ has no neighbor in $U$, since any such neighbor would see both witnesses. If the first extra is on a leaf pair, the partner triangle contains $x$. Two such partner triangles through $x$ cannot reuse the same point of $B$.
3. If $\alpha=a-p$, each point of $V$ sees each of the two triples at least once. This follows by equality in the count defining $\alpha$. With $l=0$, any vertex of $A$ seeing $V$ has no internal neighbor in $U$.

In all that follows $X=48+S-D$. By symmetry take $p\ge q$.

## 2. At least one center misses the opposite outside set

Let $q=0$, so $b\le2$.

If $p=0$ as well, (5) forces $a=b=2$, $\epsilon=1$, $D=0$ and $S=4$. Equality in (3) requires $\alpha=\beta=2$. Thus each leaf pair on either side has a witness in the opposite outside set. None can have another witness in the opposite five-point set. Every leaf there sees the outside set on our side, and the opposite center already sees our center, so it cannot be a second witness of a leaf pair. Consequently $R\le10-i\le9$, contradicting $S=4$.

Now $p\ge1$. The first bound of (5) gives $p+i+D\le b\le2$. If $\epsilon=0$, the second bound forces $p=1$, $D=0$, $a=4$, $b=2$ and equality in (3). All of $A$ sees the same point of $V$. Both leaf pairs of $B$ have witnesses in $U$ and cannot have another witness in $A$ by consequence 2. Neither side has any extra contacts left in the central rectangle. The leaf count in (3) with these allowances zero gives $R\le8$, whereas $S=4$ requires at least nine.

It remains that $\epsilon=1$. Then $p=i=1$, $b=2$, $D=0$, and $S=4$. Equality in the first bound of (5), on the side using $b-i$, gives
$$
 \alpha=a-1,\qquad \beta=2,\qquad R=13-a .
$$
All four extras on the $A$ side must be used across the cut. Each leaf pair in $B$ has a witness in $U$. The only point of $B$ without a neighbor in $U$ is $y$. Thus any triple in $A$ with just one extra from $V$ must have its other witness at $y$. Its witnessed pair must contain $x$, since $xy$ is unused. Its first witness must therefore be the unique neighbor of $x$ in $V$. Both triples cannot do this, since the two partners would reuse the same base.

The second bound in (5) gives $a\ge2$. If $a=2$ or $3$, at least one triple in $A$ therefore has two extras from $V$. It sees a common witness there. At least one leaf of the other triple also sees $V$, by consequence 3 and $p=1$. At most one point in $A$ thus misses $V$ entirely. When $a=2$, $j\ge1$, and when $a=3$, $j\ge2$ because the mixed pair of witnesses includes $y$ seeing $x$ and a leaf. In both cases the number of extras required on the $B$ side from $A$ is at least
$$
 R+j-10=3-a+j\ge2 .
$$
This would require a second witness for **each** leaf pair in $B$, using two different vertices of $A$ missing $V$ entirely. This is impossible by consequence 2.

If $a=4$, all of $A$ sees the same point $z$ in $V$. There are no internal edges on the side of $A$. In $B$ there is at most one edge between the two leaf pairs, since a witness in $U$ for either pair sees a point of the other pair, excluding that point from internal contacts with the first. Only $y$ can send internal edges to $V$, and it misses $z$ since $xy,xz$ are unused. The internal count is at most $1+v-1\le5$, whereas $X=52$ requires at least six.

## 3. Both centers have outside contacts

Assume $p\ge q\ge1$. Then $S\le5$, $D\le1$ and $\{u,v\}=\{4,5\}$. If $a=b=4$, every triple has a witness seeing all three of its points in the opposite outside set. For $l=0$ no internal edges can go to $U,V$ and at most two edges join the two leaf pairs on each side. Indeed every outside point other than the full witness sees at most one point of its triple. The total of at most four is less than $h-X\ge5$.

For $a=b=4$ and $l=1$, (5) forces $p=q=1$, $\epsilon=1$, $S=5$ and equality in (3). All five points on each side share a witness across the cut, so they are independent. An internal edge to $U$ must go to the endpoint of the missing pair there. Each other point of $V$ besides the full witness sees at least one leaf in each pair by consequence 3. Thus at least two leaves cannot see the missing endpoint in $U$. This leaves at most three internal edges on that side. The same holds on the other side. To reach $h-X\ge6$, both sides would have to contribute three edges. Both endpoints of the missing pair would then be full witnesses for the opposite stars. But the endpoint in $U$ would see $y$ and could not see $x$ since $xy$ is unused. Thus it could send at most two edges, a contradiction.

If either $a$ or $b$ is below four, (5) forces $p=q=1$, $\epsilon=1$, $D=0$ and $\min(a,b)\ge3$. Take $a=3$ by symmetry. Now $S=4$.

If $b=3$, equality requires $\alpha=\beta=2$ and $R=10$. On each side one triple has a full witness in the opposite outside set, and the other must have one extra contact there and one in the central rectangle. As the opposite center sees the outside set, it cannot be the witness in the rectangle by consequence 2. Moreover $i=j=1$ by the bounds on $R$. Hence the mixed witnesses must be on a leaf pair on both sides. All leaves then see the opposite outside set, leaving no possible witness for either mixed pair.

Finally let $b=4$. The bound $R\le10+4-b-j\le9$ forces $R=9$, $\alpha=2$ and $\beta=3$. All points of $B$ share a witness in $U$, so that side has no internal edge. In $A$ one triple has a full witness in $V$. At least one leaf of the second triple sees $V$ by consequence 3. At most one point of $A$ can therefore send edges to $U$, costing at most $u$. Between the leaf pairs there are at most two edges. If a leaf misses $V$ entirely, the other leaf of its pair sees all of $V$. Indeed the extra contact on that triple must involve $x$ and this other leaf. The other leaf therefore shares a witness with both leaves of the first triple. Only the leaf missing $V$ can send an internal edge to the first triple, and it can send at most one. Moreover it cannot see all of $U$. Indeed $R=9$ and $j=1$ imply that each leaf of $A$ sees one leaf of each pair in $B$, since all extra contacts on the $B$ side have been used. Those leaves see the full witness in $U$. Thus the internal count is at most $\max(2,u)\le5$. We need at least six. This finishes the proof. $\square$
