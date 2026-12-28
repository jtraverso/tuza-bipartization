# Opening all bases with two witnesses

This note concerns the residual inequality for arbitrary simple graphs. All the statements below have direct proofs. They require neither a catalogue of graphs nor a search over packings.

Let $P$ be any maximum packing of $r$ edge-disjoint triangles of $J$. Write $H$ for the graph of unused edges, $h=e(J)-3r$, $d(v)=d_H(v)$, and $b$ for the minimum number of internal edges over bipartitions. A witness of a side of a packed triangle is a common neighbor of its ends in $H$. Two different sides cannot have distinct witnesses, since one could replace the packed triangle by two. In particular a base with at least two witnesses is unique within its triangle. Opening the triangle at that base adds its other two sides to $H$ and keeps the base out.

## 1. The exact obstruction for simultaneous triangle-freeness

Call $abx,cdx$ partners when the four edges between $ab$ and $cd$ are unused. Each base then has exactly the opposite two vertices as witnesses. A further witness $y$ of $ab$ would allow $aby,xac,xbd$ in place of two triangles. Thus a triangle has at most one partner.

**Theorem.** Select any triangles having bases with at least two witnesses. Opening them all gives a triangle-free graph $F$ if and only if no two selected triangles are partners.

This conclusion allows shared vertices and arbitrary rectangles away from the stated obstruction. It concerns triangle-freeness. The stronger preservation of the witness rule on untouched triangles in [the matching lemma](PAIRED-BASES.md) is a different conclusion.

**Proof.** Opening both partners creates $xac$. Conversely, suppose a triangle $D$ appears. It uses new edges since $H$ is triangle-free. Two of its edges cannot come from one supplier, whose third side is absent. Each supplier has its third vertex outside $D$, and these outside vertices are distinct since two edges of $D$ meet.

We will pack $D$ and one replacement on each supplying base. Each replacement uses a witness in the original $H$. The bases are distinct and outside the edge set of $D$. We need only keep the two unused edges of each replacement disjoint from the others and from $D$.

* **One supplier.** The new edge has no witness in $H$ by the two-side rule.
* **Two suppliers.** Write $D=abc$, with $ab,bc$ supplied by $abX,bcY$ and $ac$ unused. If the bases are $bX,bY$, choose distinct witnesses. Neither can be the opposite outside vertex since $bX,bY$ are packed. If the bases are $bX,cY$, avoid $a$ for $cY$. No collision is possible since neither $c$ nor $Y$ can witness $bX$. This also handles the reflected case. For bases $aX,cY$ discard $c$ and $a$, respectively. Both lists remain nonempty. The only collision would be using $Y$ and $X$, respectively, on the common edge $XY$. If forced, $c$ and $a$ must both have been in the original lists, so $ac,aY,Xc,XY$ are unused. These are precisely partners with apex $b$.
* **Three suppliers.** Each base joins an endpoint of its supplied edge to its outside vertex. All witnesses are outside $D$. If two bases use the same endpoint, choose distinct witnesses for those two. The third base uses a different endpoint. It loses at most one choice, since at most one earlier witness is its outside vertex, and a collision would require reciprocal choices of outside vertices. If the endpoints are all different, again only reciprocal choices can collide. If one list contains a vertex outside the three outside vertices, use it first and avoid a reciprocal choice for the last two. Otherwise each list contains the other two outside vertices. Choose cyclically.

In every possible case the replacements and $D$ increase the packing, a contradiction. $\square$

## 2. How many openings are guaranteed?

Open every eligible triangle except one per partner pair. Let $t$ count the triangles left unopened. Then
$$
 f=e(F)=e(J)-r-2t,\qquad b(J)\le b(F)+r+2t.
$$

**Degree lemma.** Suppose $n\ge6$. Among maximum packings choose one **maximizing** $\sum_v d(v)^2$. For each partner pair leave unopened the triangle of smaller degree sum. Then every unopened triangle has degree sum at most $n-2$ in $H$, with no minimum-degree hypothesis.

This choice is local to the degree lemma. The separate computer-assisted proof at order 19 uses a minimizer, not this maximizer.

**Proof.** For a triangle with witnesses on at most one side and at most one witness there, count contacts from its $n-3$ outside vertices. At most one extra contact is possible. If two sides have witnesses, all three have the same unique witness. On these four vertices there are three unused edges, and an outsider has at most one contact. Indeed two contacts to the triple violate the witness rule, and a contact to the witness and to the triple creates a triangle in $H$. Subtracting the witness degree from $6+n-4$ gives the claim when its degree is at least four. If the witness has degree three, replace a face $abc$ by the face through the witness and $a,b$. The new leave loses two incidences at the witness and gains two at $c$. The square sum changes by $4(d(c)-1)$. Maximality forces $d(c)=1$. The same holds for $a,b$, proving the bound.

For partners the five vertices have four unused edges and each outsider has at most one contact. Two contacts across the bases make an unused triangle. Two to the same base give a third witness. For contacts to $x,a$ from $y$, use $xay,xbc,abd$ in place of the partners. The degree sum on five vertices is therefore at most $8+n-5$. Subtracting the larger of the two base degree sums proves the bound unless all four base endpoints have degree two. In that case replace $abx,cdx$ by $abx,acd$. The four unused edges now join $\{x,b\}$ to $\{c,d\}$. Only $a$ and $x$ change degrees, by $-2,+2$. The square sum increases by $4d(x)$, forcing $d(x)=0$. The unopened degree sum is four. $\square$

Order the degrees as $d_1\le\cdots\le d_n$. If
$$
 d_1+d_{s+1}+d_{s+2}\ge n-1,\qquad 1\le s\le n-2,
$$
then $t\le\binom{s}{2}$. Each unopened triangle consumes a different pair among the first $s$ vertices. One may count just the edges of $J-H$ on those vertices. Alternatively for any real $L>(n-2)/3$,
$$
 (3L-n+2)t\le\sum_v (L-d(v))_+\,\frac{d_J(v)-d(v)}2 .
$$
Indeed each such triangle charges at least $3L-n+2$ in degree deficits, and the multiplier counts all packed triangles at that vertex.

For an arbitrary maximum packing with $\delta(H)\ge4$ the same estimates hold directly by the two subtraction arguments. No optimization is needed in that case.

## 3. Converting the supply into a cut

Let $Q_i=\lfloor(n-i)^2/4\rfloor$ and $T=\lfloor n(n-1)/4\rfloor$. Suppose $n\ge19$ and $e(J)-r>T$. If $t\le u$, put $f_0=T+1-2u$ and $D_0=Q_1+1-f_0$. The following conditions suffice:
$$
 f_0\ge Q_2+5,\qquad
 2u+\begin{cases}0&D_0<0,\\1+\lfloor\sqrt{D_0}\rfloor&D_0\ge0\end{cases}
 \le r .
$$
One can always replace $T+1$ by the actual $e(J)-r$.

**Proof.** It suffices to bound $b(F)$ when $F$ is not bipartite. A shortest odd cycle has length $j\ge5$ and is induced. An outsider sees at most two of its vertices. With three or more, an odd gap between successive contacts would give a shorter odd cycle since every other gap is at least two. Mantel's bound on the exterior gives $f\le2n-j+Q_j$. At $j\ge7$ this is below $Q_2+5$, so the cycle is a pentagon and $f\le Q_1+1$. Its exterior is bipartite, since a second shortest odd cycle there would give $f\le 2n-5+2(n-5)-5+Q_{10}=Q_2+4$.

Write $A,B$ for the exterior parts. The deficit $D=Q_1+1-f$ is the sum of $Q_5-|A||B|$, missing cross pairs, and missing contacts relative to two per exterior vertex. We have $D\le Q_1-Q_2-4<\lfloor(n-5)/2\rfloor$. In each part there is a vertex adjacent to the whole opposite part and to two cycle vertices. Otherwise the deficit is at least the size of that part plus the imbalance term, at least $\lfloor(n-5)/2\rfloor$.

These two vertices are adjacent, so their contact pairs are disjoint. Put the contacts opposite their respective vertices. No edge from those contacts into the exterior is internal by triangle-freeness. The two independent pairs alternate along the four-vertex path. The remaining cycle vertex pays one cycle edge and the smaller of its two exterior degrees. Their product is at most $D$, since all cross pairs between its neighbors are missing. This proves $b(F)\le1+\lfloor\sqrt D\rfloor$ and finishes the proof. $\square$

### Uniform families without enumeration

For a maximizing packing assume $d_1+d_{s+1}+d_{s+2}\ge n-1$. Each line gives a sufficient condition for $b(J)\le2r$.

| $s$ | orders | lower bound on $r$ | upper bound on $t$ | upper bound on $D_0$ |
|---:|---:|---:|---:|---:|
| 3 | $n\ge19$ | 8 | 3 | 2 |
| 4 | $n\ge23$ | 15 | 6 | 7 |
| 5 | $n\ge35$ | 24 | 10 | 12 |

Indeed $T-Q_1$ and $T-Q_2$ are nondecreasing by direct substitution modulo four. At the three starting orders $T-Q_2$ is respectively 13, 16, and 25. These are conditional families, not closures of all graphs at any of these orders.

At $n=19,r=13$, both $e=99$ and $100$ are settled by hand whenever $t\le4$. At $100$ even $t=5$ works. Thus a counterexample needs at least five or six unopened triangles, respectively, **for every maximum packing**. For every square-sum maximizer it must also satisfy $d_1+d_4+d_5\le17$.

## 4. Equality forces private vertices

There is a second test even when many vertices attain the degree threshold. Use a square-sum maximizer, $n\ge19$, and $\delta(H)\ge4$. Call an unopened triple tight if its degree sum is $n-2$. Let $B$ be the number of vertices in the union of all tight triples, and $l$ their number. Then
$$
 l+2\sqrt l\le B .
$$

**Proof.** A partner cannot be tight since its other two degrees total at least eight. In the four-vertex exception equality would require a common witness of degree four. Swapping a face shows that each of the three vertices has degree at most two, impossible. Thus a tight triple $abc$ has a unique witness $w$ on one base $ab$, and every outsider meets the triple. The witness has no other neighbors except neighbors of $c$, by triangle-freeness and this last contact property. The swap $abc\mapsto abw$ gives $d(w)\ge d(c)+2$ by the square-sum choice. Consequently
$$
 N_H(w)=N_H(c)\cup\{a,b\}.
$$

The apex $c$ is private among tight triples. Suppose $cuv$ is another one. Neither $u$ nor $v$ is $w$, since $cw$ has at least four witnesses. Each of $a,b$ sees at least one of $u,v$ by tightness, since $ac,bc$ are packed. They must see different vertices, or $ab$ would have a second witness. After interchanging $u,v$ if necessary, $au,bv$ are unused. Now $abw,cua,cvb$ replace two by three.

It follows that the $l$ base edges form a simple graph on $B-l$ vertices. This graph is triangle-free. Indeed if $xy,xz,yz$ are three bases, write $yzt$ for the third triple. Then $x$ must see $t$ in $H$ by tightness. Every other neighbor of $x$ must see $y$ or $z$, since it cannot see $t$. But $xy$ and $xz$ have just one witness each. Hence $d(x)\le3$, a contradiction. Mantel gives $l\le(B-l)^2/4$. $\square$

For example, if $d_1+d_2+d_3\ge n-2$, all unopened triples are tight and supported on vertices of degree at most $d_3$. With at most eight such vertices we get $t\le4$, sufficient from order 19 for $r\ge11$. With at most eleven we get $t\le6$, sufficient from order 23 for $r\ge15$. These tests only need the degree sequence of a maximizing leave. They do not require finding the joint witnesses of a prescribed list of triangles.
