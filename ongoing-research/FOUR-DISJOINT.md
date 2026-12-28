# Four disjoint triples at the contact bound

Let $P$ be a maximum packing of $r$ edge-disjoint triangles of a simple graph $J$ of order $n$. Choose $P$ to maximize the sum of squared degrees of the unused graph $H$, put $h=e(H)$, and write $d$ for its degrees. A side has a witness if its ends have a common neighbor in $H$. Call a packed triangle **unwitnessed** if all three sides lack witnesses.

**Theorem.** Suppose $n\ge19$ and $P$ contains four vertex-disjoint unwitnessed triangles. Put $s=n-12$. Then
$$
 h\le B(n):=\lfloor s^2/4\rfloor+4s+18.
$$
If equality holds, the minimum internal cut size satisfies
$$
 b(J)\le r+s+5.
$$
In particular, at order 19 a counterexample with $r=14$ and $e=100$ or $101$ cannot contain such a family in any maximizing packing. Indeed $B(19)=58$, and even at equality the cut costs at most $14+12=26$.

The proof restores the points of low unused degree separately. It does not require a bound on their degrees in $J$.

## 1. Equality determines the unused edges

Write $U_1,\ldots,U_4$ for the disjoint triples and $R$ for the other $s$ vertices. The graph $H$ is triangle-free by maximality. An outsider has at most one neighbor in each triple. There are at most $4s$ edges to $R$ and at most three between each two triples. Mantel's bound on $R$ gives $B(n)$.

At equality $H[R]$ is complete bipartite with balanced parts $A,B$. Each point of $R$ selects exactly one neighbor in each triple. These four choices form an independent set in $H$. The choices made by $A$ and $B$ in any one triple are disjoint since every cross pair is present. Each two triples are joined by a perfect matching in $H$.

Two facts about arbitrary packed triangles will be useful. Distinct sides cannot have distinct witnesses, or two triangles would replace one. Also if $w$ witnesses $xy$ in a packed triangle $xyz$, then
$$
 d(w)\ge d(z)+2.
$$
Indeed the exchange for $xyw$ changes the squared degree sum by $4(d(z)-d(w)+2)$. Points of $R$ have degrees $4+|A|$ or $4+|B|$. A point in a triple has degree at most $3+\max(|A|,|B|)$. In particular no witness has degree two above the degree of any point of $R$. **The side opposite a point of $R$ in a packed triangle has no witness.**

## 2. Ordering the four triples

Identify the positions of each triple with $\mathbb Z/3\mathbb Z$. Matchings between triples are permutations of these positions. A composition around any three triples has no fixed point by triangle-freeness, so it is an even permutation. Transport the labeling of the first triple along its matchings to the others. Then all matching permutations are even, hence translations.

Fix a point of $A$ and translate in each triple to give its selected point label zero. No two zeros are joined. Orient a pair of triples from $i$ to $j$ when the matching adds one in that direction. A directed triangle would give the identity translation around it, impossible. The resulting tournament is transitive, so we may order the triples with every matching adding one from earlier to later.

No further packed triangle lies entirely in the twelve positions. It would have to use three distinct triples in increasing order. After a common translation its independent positions could only be
$$
 (0,0,0),\qquad(0,0,2),\qquad(0,2,2).
$$
In the first pattern the first two positions have a witness at label one of the third triple, and the last two have a witness at label two of the first. In the second pattern the first two have the same witness as before and the outer two have a witness at label one of the middle triple. In the last pattern the last two have a witness at label one of the first triple and the outer two at label one of the middle triple. Each violates the two-side rule.

## 3. The cut and its possible losses

Keep $A,B$ opposite. Put each position selected by at least one point of $R$ opposite its selectors. In each triple either all positions are now placed or exactly one remains. Call the latter positions free for placement. Each has unused degree three. Write $q$ for their number and $p=4-q$ for the number of fully placed triples.

A triple with a free position has two fixed positions, each selected by a whole part of $R$. Between this triple and any other, all matching edges with both endpoints fixed cross. Indeed a fixed endpoint in the other triple on the same side would share a selector. Between two fully placed triples the internal cost is at most one if they have their majority on the same side, since their minority positions share a whole part of selectors. If their majorities differ, at most two edges are internal. Thus the cost of fixed edges of $H$ is at most
$$
 \binom p2+\lfloor p^2/4\rfloor. \tag{1}
$$

Every designated triple already meets both sides. Any other monochromatic packed triangle must meet $R$ by Section 2. A monochromatic triangle with all three vertices in $R$ is impossible by the restriction opposite a point of $R$, and one with two vertices in $R$ must have a free third vertex.

For a free position $x$ call a point $z$ in $R$ a miss at $x$ if none of its four selections is an $H$-neighbor of $x$. This means exactly that $xz$ has no witness. Every monochromatic packed triangle admits a charge to a distinct pair $xz$ with $x$ free and $z$ a miss on its side. For two points of $R$ this follows from the unwitnessed sides opposite those points. For just one point $z$ of $R$, at most one of its two incident sides has a witness. Otherwise a common witness would see all three vertices, impossible by the restriction opposite $z$. A fixed position on the same side as $z$ shares a neighbor with it in $R$. Thus at least one of the two positions is free and missed by $z$. The charges use distinct edges since $P$ is a packing.

## 4. Restoring the free positions

Call $x$ exceptional if both parts of $R$ have a miss at $x$. We give the details since different points in one part may make different selections.

In every other triple the neighbor of an exceptional $x$ cannot be the only position selected by a part. Otherwise every member of that part sees a neighbor of $x$. Thus in another triple with a free position the neighbor must be free, and in a fully placed triple it must be one of the two positions selected by the part with two choices. In particular there can be at most two exceptional positions. If there are two, then $q=2$, since a third free position would make an unused triangle with them.

Each nonexceptional free position can be placed on a side with no misses, paying at most three internal edges of $H$. With a single exceptional position place it last. Its cost is the number of internal incident edges of $H$ plus twice the number of misses on its side. The sum of these costs over its two possible placements is at most $3+2(s-1)$, as at least one neighbor was selected by some point of $R$ when $p>0$. When $p=0$ instead use $3+2s$. The cheaper placement therefore costs at most $s$ for $p>0$, or $s+1$ otherwise.

For $q=0,1,2,3,4$ expression (1) is at most $10,5,2,0,0$, respectively. With no exceptional position this gives at most 12 after adding $3q$. With one exceptional position and $q\le2$ it gives at most $s+5$. For $q=3,4$ with one exceptional position, any two of the other free positions are nonadjacent since both see the exceptional one. Each therefore sees a fixed position in another triple with a free position. Place it opposite that fixed position. All members of the part on its chosen side selected that neighbor, so there is no miss to charge. Of the three edges at this vertex, one crosses and one goes to the exceptional position and will be counted later. Thus each costs at most one before the last placement. The total is at most $s+4$.

Suppose finally that $x,y$ are both exceptional. They are adjacent. In each of the two fully placed triples their two neighbors are distinct by triangle-freeness, so these are precisely the two positions selected by the part with two choices. Call that part the variable part of the triple. Within a variable part no point can miss both $x,y$, since it selects one of their neighbors.

If the two variable parts agree, put $x,y$ on that side. All four edges to the fully placed triples cross. The cost is at most $1+1+2\lceil s/2\rceil$, including (1), the edge $xy$, and the misses. If the variable parts differ, put both on the smaller side. Each vertex pays one internal edge to a fully placed triple. The cost is at most $2+1+2+2\lfloor s/2\rfloor$. This proves the claimed bound, since any packed triangle costs one edge plus two if monochromatic. $\square$

## Consequence for a concentration argument

At order 19 let $\mathcal U$ be the unwitnessed packed triangles. In either profile of a counterexample a maximal vertex-disjoint subfamily of $\mathcal U$ has at most three members. Its at most nine vertices hit every member of $\mathcal U$. In particular, if $\Delta$ is the largest number of members through a point and $\mathcal U$ is nonempty, then
$$
 |\mathcal U|\le 3(3\Delta-2).
$$
Each selected triangle meets at most $3(\Delta-1)$ others. This counts only unwitnessed triangles. A remaining triangle with one witness cannot be included in this bound without an extra argument.
