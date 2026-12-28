# Opening every witnessed triangle in a narrow degree range

Let $J$ be a finite simple graph of order $n\ge19$. Write $r$ for its maximum number of edge-disjoint triangles, $h=e(J)-3r$, $T=\lfloor n(n-1)/4\rfloor$, and $b$ for the fewest internal edges in a bipartition. Use a maximum packing that maximizes the sum of squared degrees of the unused graph $H$. Write $d$ for degrees in $H$.

**Theorem.** Suppose $h>2n-7$, $k\ge5$ is an integer, $n\le3k+4$, and some such maximizing leave has minimum degree at least $k$. One can open every packed triangle having a witnessed side, simultaneously, so that the free graph stays triangle-free. The remaining triangles have three pairwise disjoint neighborhoods in $H$. Each misses at most one outside vertex.

An opening keeps a selected base out and puts the two other sides into the free graph. A witness of a side is a common neighbor of its endpoints in $H$. By maximality in size, two different sides cannot have different witnesses. The square-sum choice implies that a witness $w$ of $ab$ in $abc$ satisfies $d(w)\ge d(c)+2$, since replacing $abc$ by $abw$ changes the square sum by $4(d(c)-d(w)+2)$. In particular a vertex of degree at most $k+1$ cannot witness any packed side. Call such vertices low in this proof.

## 1. Which triangles require a new argument?

The [double-base theorem](OPENING-TOGETHER.md) lets us open every triangle with at least two witnesses on one side. Indeed the exception of two partners cannot occur. The sum of their five degrees would be at most $n+3<5k$. Nor can a single vertex see the three points of a packed triangle. The sum on the four vertices would be at most $n+2$, whereas the witness has degree at least $k+2$ and $4k+2>n+2$.

Call a triangle with exactly one witness a single. For a single $abc$ with witness $w$ on $ab$, write $m$ for the number of outsiders missing the triple. Counting contacts gives
$$
 m=n-2-d(a)-d(b)-d(c)\le2.
$$
Postpone the singles with $m=0$. By the [equality argument](SINGLE-RESERVES.md#1-equality-supplies-an-opening), we can control every other packed triangle through their apex $c$. Every single with $m>0$ has degree sum at most $n-3\le3k+1$, so all three vertices are low.

For **every** single, including the postponed ones, at least $d(w)-2-m\ge k-2\ge3$ neighbors of $w$ are neighbors of $c$. Indeed, outside $a,b$, neighbors of $w$ cannot see $a,b$ by triangle-freeness, and $cw$ is not free. Thus if $cw$ is packed, it is a double base and will not be released. This also resolves the postponed case. The equality argument shows that any other packed triangle through a postponed apex would be a single with its apex-to-witness edge packed in the postponed triangle. That edge would be a double base, impossible. Hence the postponed apex belongs to no other packed triangle. Its neighborhood after opening will be $N_H(w)$, independent even after all other openings since any pair there has a witness and we release only unwitnessed sides.

## 2. When two singles ask for the same free edge

First open the doubles and the singles with $m>0$. Suppose there is a new triangle $D$. Each supplying triangle contributes just one edge. Its third vertex is outside $D$, and different suppliers have different third vertices, since their contributed edges meet. Each single $abc$ supplying $ac$ can be replaced by $abw$. The two free edges $aw,bw$ avoid $D$, since $cw$ was not released and $b$ lies outside $D$.

We show that two of these replacements cannot conflict. Witnesses have degree at least $k+2$ and the single suppliers consist of low vertices. Thus a conflict requires the same witness $w$ and the same base endpoint $a$. The singles are $abc,ade$ with witnessed sides $ab,ad$. They meet only at $a$, so $D=ace$. The pair $ce$ is originally free or released and therefore has no original witness.

Let $W=N_H(w)\setminus\{a,b,d\}$. It has at least $k-1\ge4$ elements, none equal to $c,e$. Each misses at least one of the two singles. Indeed it cannot see $a,b,d$, and cannot see both $c,e$. Together the singles have at most four missed incidences. Equality follows. Their missed sets partition $W$, and neither misses any other outsider. In particular $d$ sees $c$ and $b$ sees $e$, since $w$ sees $a,b,d$. So $ce$ cannot be free, as $e$ already sees $b$ and only $w$ can see two points of $abc$.

Write $cef$ for the third supplier. We have $f\ne w$ since $cw,ew$ would both have to be double bases in the same triangle. The vertex $f$ is outside $W$, since otherwise it would miss both singles. Thus $f$ sees either $a$ or both $b,d$. The latter gives distinct witnesses $d,b$ for $cf,ef$, impossible. In the former case $f$ sees neither $b$ nor $d$. One of $cf,ef$ is the witnessed base of the third supplier, say $cf$ with witness $g$. Then
$$
 abw,\qquad acd,\qquad aef,\qquad cfg
$$
replace the three suppliers by four triangles. In fact $g$ is not $a,b,e$ since $ca,cb,ce$ are packed, not $d$ since $df$ is not free, and not $w$ since $cw$ is not free. This contradiction proves compatibility.

## 3. Including the double bases

There is at least one single supplier by the double-base theorem. If none of the witnesses of single suppliers is the outside vertex of a double supplier, the [single-witness proof](SINGLE-RESERVES.md#2-reserving-single-witnesses-away-from-equality) applies verbatim to $D$. Its matching hypothesis was used only to keep the replacements for the singles disjoint, and the absence of $cw$ was used only to exclude $w$ from $D$ and the other suppliers' outside vertices. Both facts now hold. A single's witness cannot be the outside vertex of another single by the degree separation.

It remains to consider $D=acx$ with single supplier $abc$ and double supplier having outside vertex $w$, the witness of $ab$. The latter must supply $cx$ since $aw$ is free. It must be $cwx$ with base $cw$, having at least three witnesses. None of its choices conflicts with $abw$, since $ca,cb$ are packed. If $ax$ is free, it cannot block a choice for $cw$. If $ax$ is supplied by a single, its replacement uses two spokes with a common endpoint. Neither $c$ nor $w$ is a base endpoint of this single, and its witness cannot be $c$ by degree or $w$ since $wx$ is packed if the base uses $x$. If its base uses $a$, a choice of $w$ would conflict with $abw$, already excluded. Hence its spokes avoid $cw$ and its endpoints.

Finally, if $ax$ has a double supplier, first choose for that base while avoiding $abw$. Its base has at most the endpoint $a$ in common with $\{a,b,w\}$, so it loses at most one choice. The two double bases are disjoint, so this choice can block at most one choice for $cw$ by reciprocal use of endpoints. These replacements and $D$ give an augmentation in all cases. This proves triangle-freeness. We can now open the postponed triangles as in Section 1.

## 4. A common order-independent estimate

Each remaining triangle has no witnesses, so its three neighborhoods are disjoint and miss at most $n-3-3k\le1$ outsiders. Call these triangles *remaining* throughout. If a vertex $v$ lies on $p$ remaining triangles, let $A=N_H(v)$, let $B$ consist of the $2p$ partners of $v$ on those triangles, and let $Y$ be the rest outside $A,B,v$. Write $a=|A|$, $y=n-1-a-2p$. Then $A$ is independent and has no edges to $B$. Between any two partner pairs in $B$ the free edges form a matching, possibly of size two. Each vertex in $Y$ sees at most one vertex per pair. Here $p$ triangles can be selected even if there are more at $v$.

No remaining triangle avoiding $v$ can contain two points of $B$. Indeed two such points would come from different pairs $ab,cd$. Suppose the third triangle is $acx$. The point $c$ must miss $vab$. It cannot see $v,a$, and if it saw $b$ then its other neighbors could see none of $v,a,b$ by the disjoint-neighborhood condition on the three triples and triangle-freeness. There is room for at most one such miss. Likewise $a$ misses $vcd$ and $v$ misses $acx$, by the same argument with the roles of the three triangles permuted. It follows that $b,d,x$ are pairwise adjacent in $H$. For example $b$ must see $vcd$ and cannot see $v$ or $c$, so sees $d$. This is impossible. This argument also works if $x\in B$.

For any $L\subseteq Y$ of size $l$, counting its incident edges separately gives
$$
 h\le a+p(p-1)+p(y-l)+M(a,y-l)+\sum_{z\in L}d(z), \tag{1}
$$
where $M(a,s)=\lfloor(a+s)^2/4\rfloor$ if $s>a$ and $M(a,s)=as$ otherwise. This is Mantel's bound on $A\cup(Y\setminus L)$, sharpened for $s\le a$. In that case let $q$ be the independence number on the $s$ vertices. At most $aq$ edges join them to $A$, and at most $s(s-q)$ edges touch the complement of a maximum independent set within those $s$ vertices. Their sum is at most $as$.

**Corollary.** Suppose $r\ge14$ and $e(J)-r>T$. Under the assumptions of the theorem, $b(J)\le2r$ whenever
$$
 h>\max\left\{\left\lfloor (n-11)^2/4\right\rfloor+3n-23+2k,\quad
 n^2/4-7n/4+63/16\right\}. \tag{2}
$$
Indeed six or fewer remaining triangles suffice by the [six-triangle cut proof](SIX-REMAINING.md#4-four-monochromatic-triples-cannot-fit) and the [five-triangle bound](SINGLE-RESERVES.md#4-five-remaining-triangles-suffice-from-order-19). Their degree sums are at least $n-4$.

Choose seven remaining triangles if possible. If a vertex lies on at least three of them, use $p=3$. Each of the other four uses at most one point of $A$ since $v$ would witness a pair there. It uses at most one point of $B$ by the previous argument. It cannot use both and a point of $Y$. Indeed an $A$ endpoint has at least $k-1$ neighbors in $Y$, a $B$ endpoint at least $k-2$, and these disjoint sets would have to avoid the third point, although $y\le2k-3$. Another triangle through $v$ uses two points of $Y$ as well. Select one pair in $Y$ per triangle. The four distinct pairs use at least four points, each of degree at most $k+1$. Take any four of them for $L$, with degree sum at most $4k+4$. Equation (1) and $a\ge k$ give
$$
 h\le a+6+3(n-11-a)+\lfloor(n-11)^2/4\rfloor+4k+4
 \le\lfloor(n-11)^2/4\rfloor+3n-23+2k.
$$

Otherwise put $w_v$ equal to half the number of the seven triangles containing $v$, and $z_v=1-w_v$. These weights are nonnegative and $\sum w_v=21/2$. At any vertex the sum of neighbor weights $w$ is at most $7/2$, since each triple contributes at most once. Also $\sum w_v d(v)\le 7(n-3)/2$. Weighted Mantel gives $2\sum_{uv\in E(H)}z_uz_v\le(\sum z_v)^2/2$ by replacing each vertex by $2z_v$ independent copies. Hence
$$
 2h\le \tfrac72(n-3)+\tfrac72(n-21/2)+\tfrac12(n-21/2)^2.
$$
This gives the second term of (2). $\square$


For example, at order 46 take $k=14$. The two bounds in (2) are $449$ and $452+7/16$, so $h\ge453$ suffices. At order 49 take $k=15$. They are $515$ and $518+7/16$, so $h\ge519$ suffices. Since $h\ge T+1-2r$, these include $14\le r\le32$ and $14\le r\le35$, respectively, subject to the stated minimum degree of the maximizing leave. At order 19 a [sharper contact count](SEVEN-CONTACTS.md) works all the way down to $h=58$ when $k=5$.
