# Reserving a single witness along with the double bases

Let $P$ be a maximum packing of $r$ edge-disjoint triangles in an arbitrary finite simple graph $J$. Write $H$ for the graph of unused edges, $d$ for degrees in $H$, $T=\lfloor n(n-1)/4\rfloor$, and $Q_i=\lfloor(n-i)^2/4\rfloor$. A witness of a pair is a common neighbor in $H$. Opening $abc$ at $ab$ means putting $ac,bc$ into the free graph and withholding $ab$. We need the free graph to be triangle-free. The argument does not assert the two-side rule after opening.

We begin with the [simultaneous opening theorem](OPENING-TOGETHER.md). Open every base with at least two witnesses except one per partner pair. Partners are the two packed triangles $abx,cdx$ with all four edges between $ab$ and $cd$ unused. In each pair leave the triangle of smaller degree sum unopened. The theorem allows either choice.

## 1. Equality supplies an opening

Choose $P$ maximizing $\sum_v d(v)^2$ among maximum packings. Suppose $n\ge19$. By the [degree lemma](OPENING-TOGETHER.md#2-how-many-openings-are-guaranteed), each unopened triangle has degree sum at most $n-2$.

**Lemma.** If $abc$ attains $n-2$, it has a single witnessed side, say $ab$, with exactly one witness $w$. Moreover
$$
 N_H(w)=N_H(c)\cup\{a,b\}.
$$
If $h=e(H)>2n-7$, no other tight triangle contains $c$. Any other packed triangle containing $c$ has just one witnessed side, opposite $c$, and the edge joining $c$ to its witness is packed in $abc$.

**Proof.** A swap from $abc$ to $abw$ gives $d(w)\ge d(c)+2$. The common-witness exception on four vertices would require its center to have degree at most four, since the sum of the four degrees is at most $n+2$. Applying the swap at all three vertices bounds their sum by six. In the partner exception, the larger of the two base degree sums would be at most five since the five degrees sum to at most $n+3$. But one can move the common apex to any base endpoint by repacking the five-clique. This transfers two units of degree from that endpoint to the apex. Hence each endpoint has degree at least the apex degree plus two. The smaller base degree sum is at most five and the apex has degree zero, again impossible.

Thus the sum $n-2$ requires every outsider to meet the triple, one seeing two vertices and the rest exactly one. The neighbors of $w$ other than $a,b$ cannot see $a$ or $b$ and so must see $c$. The swap inequality gives equality of the stated neighborhoods.

Suppose $cuv$ is another packed triangle. First let $u,v\ne w$. Each sees one of $a,b$ because it cannot see $c$. If they see different vertices, say $au,bv$ are unused, then $abw,cua,cvb$ replace two by three. Thus both see the same vertex, say $a$. Swap $abc$ for $abw$. Now $a$ sees all of $cuv$ in the new leave. It must be the unique witness of all three sides by maximality. No original witness on these sides could have been lost, since the only deleted edges were $aw,bw$. Thus originally only $uv$ has a witness, namely $a$, and $ca$ is packed. Also $b$ sees none of $cuv$, so this triangle is not tight.

Otherwise write the second triangle as $cwz$. Say $az$ is unused. If $y\in N_H(c)$, the neighborhood identity gives $wy$ unused and $y$ is outside the five vertices. Use $abw,acz,cwy$ in place of the two triangles. Thus $d(c)=0$, $N_H(w)=\{a,b\}$, and only $wz$ has a witness, namely $a$. If this triangle is tight as well, the same neighborhood identity gives $N_H(a)=\{w,z\}$. Every vertex outside the five must then see both $b$ and $z$. These vertices form an independent set. The five induce just the unused edges $aw,bw,az$, giving $h=2(n-5)+3=2n-7$. This proves the lemma. $\square$

**Corollary.** For $h>2n-7$ all the tight triangles may be opened simultaneously along with the initial double bases and the single bases admitted below.

Indeed none of the other selected triangles uses the apex $c$. After the opening its neighborhood is $N_H(w)$. Any two of these neighbors have the witness $w$, so no originally unwitnessed side joins them. Every released side in our construction is originally unwitnessed. Add the tight triangles last, one at a time. No triangle is created.

## 2. Reserving single witnesses away from equality

This step works with any maximum packing. Consider a triangle $abc$ with exactly one witness $w$ on $ab$ and none on $ac,bc$. Require initially that $cw$ is not a packed edge. It is not in $H$ either, since $w$ does not witness a second side. Make an auxiliary graph $L$ whose vertices are the edges of $H$. Such a triangle gives the edge joining $aw$ to $bw$. These edges are distinct because their end pairs determine their base. When applying the corollary, omit its triangles from $L$.

**Theorem.** Any matching of $L$ gives additional simultaneous openings at the indicated bases, along with the initial double bases and, when its hypotheses hold, the tight triangles of the corollary.

**Proof.** Postpone the corollary. Suppose a new triangle $D$ is created. By the double-base theorem it uses an edge released by a single-witness triangle. Each supplier contributes exactly one edge. Its third vertex lies outside $D$, and suppliers have distinct third vertices, since their supplied edges meet.

For each single supplier $abc$ releasing $ac$ in $D$, use the replacement $abw$. The witness $w$ is not the third vertex of $D$, since $cw$ is absent from $J$. Nor can $w$ be the outside vertex of another supplier. That supplier meets $ac$ and would need either the unused edge $aw$ as a packed edge or the absent edge $cw$. The two spokes therefore avoid $D$, and the matching makes the replacements pairwise edge-disjoint.

If there is one double supplier, its base joins a vertex of $D$ to its own outside vertex. When the other two edges of $D$ come from single suppliers, at most one of those suppliers meets this base, and then only at the vertex of $D$. It can block at most one witness. When the third edge of $D$ is unused, write it as $cx$ or $ax$ with $ac$ supplied as above. If the double base meets the single base at $a$, it cannot meet the unused edge $cx$. Otherwise only the unused edge can block a witness. In either case a choice remains.

If there are two double suppliers, let $D=acx$, with $ac$ supplied by the single. The bases of the other two suppliers join outside vertices $Y,Z$ to ends of $ax,cx$, respectively. Each double has at least two original witnesses, all outside $D$ since its three edges were packed. Only a base using $a$ can lose a choice to $abw$, and loses at most one. If the double bases share $x$, neither lost a choice and we use distinct witnesses. They cannot use each other's outside vertices, since $xY,xZ$ are packed. Otherwise the bases are disjoint. The only collision would require reciprocal choices of $Y,Z$. Choose first for the possibly restricted base and avoid the collision on the unrestricted one.

All replacements together with $D$ increase the packing. This contradiction proves the theorem, and the corollary finishes the construction. $\square$

For $s=|E(L)|$ and maximum degree $\Delta>0$ we therefore gain at least $\lceil s/(2\Delta-1)\rceil$ openings by greedy matching. A chosen edge eliminates at most $2\Delta-1$ candidates including itself. A second lower bound is
$$
 \left\lceil\frac{s^2}{\sum_{v\in V(L)}d_L(v)^2-s}\right\rceil
 \qquad(s>0).
$$
Order the candidate edges at random and take those coming first among all edges meeting them. Their expected count is the sum of reciprocals of $d_L(u)+d_L(v)-1$ over $uv\in E(L)$. Cauchy–Schwarz gives the bound. Neither estimate requires searching over sets of openings.


## 3. How many can remain unopened?

Let $n\ge19$, $e(J)-r>T$, and $h>2n-7$. Use the maximizing packing. Suppose $t$ triangles remain unopened after the construction. For these triangles we have the strict improvement
$$
 \sum_{v\in U}d(v)\le n-3.
$$
Here $U$ denotes any one of the remaining triangles. Thus for degrees $d_1\le\cdots\le d_n$, if $d_1+d_{s+1}+d_{s+2}\ge n-2$, each remaining triangle uses two vertices of the first $s$. Hence $t$ is at most the number of packed edges among those vertices, at most $\binom{s}{2}$. Also for any real $L_0>(n-3)/3$,
$$
 (3L_0-n+3)t\le\sum_v (L_0-d(v))_+\frac{d_J(v)-d(v)}2.
$$
The multiplier counts all packed triangles at $v$, and each remaining triangle contributes at least the coefficient on the left.

If $a$ triangles have a side with at least two witnesses, $p$ pairs are partners, and $\ell$ are tight among the originally unopened triangles, then
$$
 t=r-a+p-\ell-\nu_2(L)
$$
when we take a maximum matching in the auxiliary graph. All these bounds apply to the same choice. The resulting triangle-free graph $F$ satisfies
$$
 f=e(F)=e(J)-r-2t,\qquad b(J)\le b(F)+r+2t,
$$
by adding back one base per opening and three edges per remaining triangle.

## 4. Five remaining triangles suffice from order 19

**Claim.** Whenever $n\ge19$, $e(J)-r>T$, and $r\ge14$, any such triangle-free enlargement with $t\le5$ gives $b(J)\le2r$. This claim needs no assumption on $h$ or on the choice of the maximum packing.

We have $f\ge T-9$. For $n\ge20$ this is at least $Q_2+5$, and $Q_1+1-f\le 6$ since $T-Q_i$ is nondecreasing for $i=1,2$. The [pentagon cut estimate](OPENING-TOGETHER.md#3-converting-the-supply-into-a-cut) gives $b(F)\le3$. The same holds at 19 if $f\ge77$.

Take $n=19,f=76$. If $F$ is not bipartite, its shortest odd cycle has length five by the same shortest-cycle bound ($2n-7+Q_7=67$). If the exterior of this pentagon is bipartite, the same proof works since the deficit is $82-76=6<7=\lfloor(n-5)/2\rfloor$.

Otherwise the two-cycle bound $f\le Q_2+4=76$ is tight. Both cycles are pentagons, each vertex outside either cycle has exactly two contacts on it, and the remaining nine vertices induce $K_{4,5}$ by equality in Mantel's theorem. To see the equality directly, remove an edge and its endpoints from the nine-vertex graph. At most eight edges are lost, and at most twelve remain. Hence the endpoints have degree sum nine, and their independent neighborhoods partition the graph.

Number the first pentagon cyclically modulo five. Give every other vertex label $i$ if it sees $i-1,i+1$ on that pentagon. Edges can join only consecutive labels, since otherwise the ends have a common neighbor on the first pentagon. The second pentagon uses each label exactly once. Indeed a closed walk of length five around five labels must take all its steps in one direction. The complete bipartite remainder uses at most three consecutive labels. If one side has two distinct labels, the opposite side must use their unique common neighbor, and if both sides use just one label the assertion is immediate. Thus two consecutive classes each have size two. Alternate sides around the labels except at this pair. At most four edges are internal, so $b(J)\le4+r+10\le2r$. $\square$

### Consequences without enumeration

Under the assumptions of Section 3, each line suffices for $b(J)\le2r$ whenever $d_1+d_{s+1}+d_{s+2}\ge n-2$.

| $s$ | orders | packing size | extra condition |
|---:|---:|---:|:---|
| 3 | $n\ge19$ | $r\ge8$ | none |
| 4 | $n\ge19$ | $r\ge14$ | at most five packed pairs among the first four vertices |
| 4 | $n\ge23$ | $r\ge15$ | none |
| 5 | $n\ge35$ | $r\ge24$ | none |

The second line uses the claim above. For the others substitute $t\le3,6,10$, respectively, in the [cut estimate](OPENING-TOGETHER.md#3-converting-the-supply-into-a-cut). The change from $n-1$ to $n-2$ in the degree test is precisely the contribution of equality.

For $n=19,r=14,e(J)=100$ or $101$, the leave sizes are 58 and 59. In either case **nine simultaneous openings suffice**. A counterexample would require
$$
 a-p+\ell+\nu_2(L)\le8,\qquad d_1+d_4+d_5\le16.
$$
If $d_1+d_5+d_6\ge17$, all six pairs on the four lowest vertices must occur in six different unopened triangles. Each of these vertices belongs to at least three packed triangles. These are necessary restrictions, not an exclusion of every graph in the two layers.
