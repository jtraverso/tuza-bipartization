# Reserving the intersection triangle before assigning witnesses

Let $P$ be a maximum packing of edge-disjoint triangles of a simple graph $J$, and $H$ its graph of unused edges. We use only original unused edges for witness assignments. The [tripartite comparison](TRIPARTITE-TRANSFER.md) motivates the separation of three roles. The following exchange is integral and needs no density assumption.

## An assignment theorem at every order

Choose a subfamily $P_0$ of $P$ of the form $uv\ell$, with $u,v$ in a center set $C$ and a distinct leaf $\ell$ for each triangle outside $C$. Let $W$ be any set disjoint from the centers and leaves. The left vertices of a bipartite graph are the triangles in $P_0$. On the right use the physical unused edges $hw$ with $h\in C,w\in W$. Join $uv\ell$ to $hw$ when $h\in\{u,v\}$ and $\ell w\in H$.

Even for a packing $P$ that is not maximum, if $M$ is a matching of this graph and $D_M$ consists of the center pairs of its matched left vertices, then
$$
 \nu_3(J)\ge |P|+\nu_3(D_M). \tag{1}
$$
Indeed replace each matched triangle by $h\ell w$. Its spoke $h\ell$ belonged to the removed triangle. The edges $hw$ are distinct by matching, and the edges $\ell w$ are distinct by the leaf assumption. These three edge classes are disjoint. Every matched center pair is now free, so we may pack $D_M$ as well.

The same test for saturating any prescribed set of left vertices works with fractional matchings, by the bipartite matching theorem. There is no probabilistic rounding loss. The distinct-leaf assumption is essential to this argument. For maximum $P$, every such $D_M$ is triangle-free. In particular a fractional assignment of total mass greater than $\lfloor |C|^2/4\rfloor$ under unit vertex capacities is impossible by integrality and Mantel's bound.

## The three-to-one cut

In the [remaining two-sided configuration](PASCH-CUT.md), write the three same-side triangles as
$$
 abx,\quad bcy,\quad caz .
$$
The six displayed vertices are distinct. Use $C=\{a,b,c\}$ and take for $W$ the entire opposite side, or even **all** vertices outside these six. The fourth triangle need not be moved. Define the three sets of available edges by
$$
 S_x=\{hw\in H:h\in\{a,b\},\ w\in W,\ xw\in H\}
$$
and cyclically for $S_y,S_z$. If they admit distinct representatives, (1) retains one triangle for each leaf and adds $abc$. At $r=14$ this gives fifteen.

Hall's theorem gives the following precise alternatives in any maximum packing.

1. Some leaf has no available edge.
2. Two leaves have the same single available edge. It must use their shared center.
3. Neither of the first two failures occurs, but all available edges together number just two. They use different centers, and some one witness in $W$ sees both of these centers and all three leaves.

To prove the last assertion, if all sets are nonempty and every two have union of size at least two, only the full Hall inequality can fail. A single center is incident with just two of the three center pairs. Thus the two edges use different centers, say $a,b$. The leaves $y,z$ can use only the edges at $b,a$ respectively. The set $S_x$ must contain both, or two singletons coincide. The two witnesses on $ax,bx$ must agree. Otherwise one could replace $abx$ by two triangles using those witnesses. This common point sees $a,b,x,y,z$ and cannot see $c$, which would give another available edge. This proves the alternatives. They describe failure of the specified exchange only.

## A bound on contacts with the six positions

Suppose the three triangles are remaining under the [double opening rule](OPENING-TOGETHER.md). Each has at most two witnesses on any side, with the two-witness case possible only for a partner base. If two different sides have witnesses they have a common unique witness. Consequently $|S_i|\le2$ for each leaf, and the Hall alternatives give
$$
 |S_x|+|S_y|+|S_z|\le4 . \tag{2}
$$
Here a shared edge is counted once for each eligible leaf. For example, with an empty set the other two give at most four, and with two coincident singletons the third gives at most two. In the last case the sizes are $2,1,1$.

Write $A=\{a,b,c,x,y,z\}$ and $j_w=|N_H(w)\cap A|$. The six center-to-leaf spokes form a cycle of length six. Deleting the $6-j_w$ points not seen by $w$ removes at most $2(6-j_w)$ cycle edges. Each surviving cycle edge contributes a distinct incidence in (2), tagged by the leaf and the physical edge at its center. Hence
$$
 \sum_{w\in W}(j_w-3)_+\le2,\qquad e_H(A,W)\le3|W|+2 . \tag{3}
$$

In fact **at most one outsider sees four or more points of $A$**. To see this, each such point sees at least two vertices in at least two of the three triples. Otherwise it could see at most one vertex in each of two triples whose union has five points, plus the sixth point. Thus two such outsiders would witness pairs on the same triple. They must witness the same pair, forming a partner base. Neither sees the third point of that triple. Their two subsets of $A$ have size at least four within the same five points and so overlap in at least three. A third common neighbor outside the original pair contradicts the partner property.

## What equality forces

If one outsider $w$ sees five positions, no other outsider sees two points of any triple unless it witnesses the same pair as $w$. Indeed $w$ sees at least two points in every triple. In the repeated-pair case, the new witness can see only that pair within $A$. It cannot see the third point of that triple, the only point missed by $w$, or any additional point seen by $w$, by the partner property.

Therefore every other outsider with three contacts sees precisely $x,y,z$. The reason is that an outsider meeting each triple at most once can use no center if it sees three points, since a center already meets two triples. In particular equality $e_H(A,W)=3|W|+2$ requires one five-contact point and every other point seeing just the leaves.

For the cut with opposite side $B\cup V$, where $B$ is the single monochromatic triangle, put $U$ on the side of $A$ outside $A$, $u=|U|$, $v=|V|$ and $l=uv-e_H(U,V)$. Then $u+v=10$ at order 19. Apply (3) with $W=V$. The triangle $B$ receives at most $u+8$ contacts from $U\cup A$, so the crossing count satisfies
$$
 X\le uv-l+3v+2+u+8=(u+3)(v+1)+7-l\le56-l .
$$
For a cut of cost at most seven on the enlarged graph we require $X\ge52$ at 101 edges and $X\ge51$ at 100 edges. Thus $l\le4$ or $l\le5$, respectively.

## The boundary of 56 crossing edges

Suppose now that exactly these four remaining triangles are monochromatic, three on $A$ and one on $B$, and $h=e(H)$ is 58 or 59. We claim that $X=56$ already gives $b(J)\le28$ at $r=14$. The cut need not be optimal, but its cost on $F$ must be at most seven.

Equality forces $u=4$, $v=6$, $l=0$, one point $w$ of $V$ seeing five positions, and the other five points of $V$ seeing just the leaves. Every point of $A\cup U$ sees $B$, with exactly two extra contacts. Both $U$ and $V$ are independent. There is at most one unused edge inside $A$. In fact the three centers are pairwise joined by packed edges, the leaves have common neighbors in $V$, and the only other candidates are the three disjoint pairs joining a center to its opposite leaf. At most one of those pairs avoids having $w$ as a common neighbor.

Write $R=e_H(A,B)$. We have $R\ge6$. If $w$ misses a leaf, every point of $A$ sees $V$. Then $R=7$ is impossible. The two extras on $B$ would come from one point of $A$ and one of $U$. These points would be a partner base, but they have a common neighbor in $V$. Also $R=8$ would require two points in $B$ seeing three positions each, hence both seeing just the leaves. The third point cannot cover all three centers, since a three-contact point must see just the leaves. Thus $R=6$.

If $w$ misses a center, call it $a$. No point of $B$ sees two centers. Indeed, on each of $abx,acz$, $w$ witnesses the pair avoiding $a$. On $bcy$ it is the full witness. Another point seeing two centers would violate the two-side rule on one of these triples. Thus each point of $B$ must see one center to cover them all, and hence sees at most two positions in total. Again $R=6$.

Both extras on $B$ now come from $U$. They must come from a single point $u_0$ seeing all of $B$, since two witnesses in $U$ would form a partner base with a third common neighbor in $V$. There is therefore no internal edge from $B$ to $V$. A position seeing $V$ has no internal edge to $U$. Since $h-X\ge2$, the one possible internal edge of $A$ cannot account for the entire cost. Thus $w$ misses a center $a$ having at least one unused neighbor in $U$. It does not see $u_0$, since it shares a neighbor in $B$ with $u_0$.

Switch $a$ across the cut. In $H$ it gains only one internal edge and loses at least one. Of the four monochromatic remaining triangles two cease to be monochromatic. A newly monochromatic packed triangle would have to be $ast$ with $s,t$ across the original cut. Neither $s$ nor $t$ can belong to $V$. For if $s\in V$, the pair $as$ has a witness in $U$ different from $u_0$, whereas $st$ has witness $u_0$ whether $t$ belongs to $B$ or $V$. This contradicts the two-side rule. Hence only a pair within $B$ could contribute, and even this is impossible since all three pairs belong to the packed triangle $B$.

Let $c_H=h-X$ and let $j$ count originally monochromatic opened triangles. Each contributed two internal released edges, so $c_H+2j\le7$. After switching, the cost on $J$ is at most $r+c_H+2j+4\le25$. This proves the claim.

In summary, in an order-19 counterexample with this exact distribution and the cut-cost hypothesis, the crossing count must satisfy
$$
 51\le X\le55\quad(e=100),\qquad
 52\le X\le55\quad(e=101).
$$
For comparison, summing only the three individual allowances of two extra contacts gives $\sum_{w\in V}(j_w-3)_+\le3$, since each contact beyond three requires at least that many centers, counted twice. That estimate alone gives $X\le57$. The new bound concerns this family of cuts. It does not close either profile or change the universal cutoff.
