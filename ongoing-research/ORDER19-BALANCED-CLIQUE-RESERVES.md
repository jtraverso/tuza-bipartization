# Clique reserves for balanced cuts at order 19

Let $J$ have two universal vertices, and let $W$ be its other 17 vertices. Suppose $e(J[W])=74$ and $\delta(J[W])\ge8$. The [clique reserve through ten holes](ORDER19-109-EDGES.md#almost-universal-vertices-at-minimum-degree-ten) excludes a balanced cut with at most 20 crossing edges when $\nu_3(J)\le23$. We extend the exclusion to 29 crossings under $\operatorname{MaxCut}(J)\le62$. Placing the universal vertices on opposite sides gives $\operatorname{MaxCut}(W)\le44$.

Write $X,Y$ for the sides of sizes nine and eight, $c=e(X,Y)$, and $a=36-e(J[X])$, $b=28-e(J[Y])$ for their numbers of holes. Then $h=a+b=c-10$. The degree sums on the two sides give
$$
 72\le 2(36-a)+c,\qquad 64\le 2(28-b)+c.
$$
Consequently $a\le\lfloor(h+10)/2\rfloor$ and $b\le\lfloor(h+2)/2\rfloor$. In particular, $5\le a\le11$ if $h=11$ or 12, $6\le a\le12$ if $h=13$ or 14, and $7\le a\le12$ if $h=15$.

## The local packing checks

On $X$ and the two universal vertices, start with $K_{11}$ and remove the $a$ holes, all within $X$. The first verifier exhibits an edge-disjoint packing for each input whose nine missing degrees are in nonincreasing order. Every input can be relabeled in this order, fixing the two universal vertices. The verifier counts all $\binom{36}{a}$ masks before applying the ordering. Each successful packing deletes exactly the three physical edges of each selected triangle. The greedy choice is followed by an exact search when needed. At a chosen physical edge the exact search either uses a triangle containing it or omits the edge, exhausting both possibilities. The upper bound on the number of edges that can be packed subtracts at least one half of the number of odd-degree vertices, since each such vertex must still be odd in the leave. Bounds at a given number of holes apply to fewer holes by deleting additional edges in $X$ before packing.

On $Y$, allow a packing of its internal triangles and triangles anchored at either universal vertex, using no edge between the universal vertices. Reserve up to two spokes at a single universal vertex when the construction on $X$ requires them. The second verifier counts all masks with the given number of edges on $Y$ and checks the degree-ordered ones. For each it tries every prescribed set of reserved spokes of the given size. It chooses the internal triangles and then two matchings of remaining bases on $Y$, one per anchor. Its search checks that the two matchings use distinct bases and that the first matching avoids the reserved endpoints. Each success gives the stated packing using only edges internal to $Y$ or joining $Y$ to the anchors. Bounds at a given edge count and spoke budget apply at larger edge counts and smaller budgets.

## Eleven or twelve holes

If $5\le a\le8$, the [construction on the eleven-vertex set](ORDER19-109-EDGES.md#almost-universal-vertices-at-minimum-degree-ten) saves four relative to losing one triangle per hole. It either puts two holes in the four-cycle leave and reserves two extra triangles, or puts two holes in the leave, puts a wedge of holes in one packed triangle, and reserves one extra triangle. These constructions need only the holes on $X$ and the condition $d_{J[W]}(x)\ge8$ when a hole at $x$ requires a neighbor across the cut. Neither uses the graph of holes on $Y$. They give at least $21-a$ triangles using at most two spokes to $Y$ at one universal vertex. The two-anchor check avoids those spokes.

If $a=9$, the eleven-vertex check gives twelve triangles without using any spokes to $Y$. For $a=10$ or 11 we use eleven triangles and again need no spokes to $Y$. The lower bound for the number of edges in $Y$ is $16+a$, since $h\le12$.

| Holes in $X$ | Triangles using $X$ | Edges in $Y$ guaranteed | Spokes reserved at one anchor | Triangles on $Y$ with the anchors |
|---:|---:|---:|---:|---:|
| 5 | 16 | 21 | 2 | 8 |
| 6 | 15 | 22 | 2 | 9 |
| 7 | 14 | 23 | 2 | 10 |
| 8 | 13 | 24 | 2 | 11 |
| 9 | 12 | 25 | 0 | 12 |
| 10 or 11 | 11 | 26 | 0 | 13 |

The two packings are edge-disjoint. The only possible common resources are the reserved spokes, and the second packing avoids them. Each line therefore gives at least 24 triangles.

## Thirteen through fifteen holes

Here it suffices to use the two local packings with no cross-part reservation. The first packing uses only $X$ and the universal vertices. The second uses no edge between the universal vertices. The lower bound for the number of edges in $Y$ is $13+a$, and equals at least 20 when $a=6$, since that row can occur only for $h\le14$.

| Holes in $X$ | Triangles on $X$ with the universal vertices | Edges in $Y$ guaranteed | Triangles on $Y$ with the anchors |
|---:|---:|---:|---:|
| 6 | 14 | 20 | 10 |
| 7 | 14 | 20 | 10 |
| 8 | 13 | 21 | 11 |
| 9 | 13 | 22 | 11 |
| 10 | 13 | 23 | 11 |
| 11 | 12 | 24 | 12 |
| 12 | 12 | 25 | 12 |

Every line again gives at least 24 triangles.

## Sixteen or seventeen holes

The degree sums give $7\le a\le13$, with $a=7$ possible only for sixteen holes. For $a=9$ and $a=12$, use an additional single-edge reservation in the eleven-vertex check. For each local graph on $X$ and the two universal vertices the verifier finds a vertex $x\in X$ incident with a hole, and a packing avoiding the base $ux$ at a fixed universal vertex $u$. Such an $x$ has some neighbor $y\in Y$ by $\delta(J[W])\ge8$, since $x$ has at most seven neighbors in $X$. The triangle $uxy$ augments the first packing. The packing on $Y$ avoids the spoke $uy$, and contains neither of the other two edges used by the extra triangle.

| Holes in $X$ | Triangles on the eleven-vertex set | Additional triangle | Edges in $Y$ guaranteed | Spokes reserved at an anchor | Triangles on $Y$ with the anchors |
|---:|---:|---:|---:|---:|---:|
| 7 or 8 | 14 | 0 | 19 | 0 | 10 |
| 9 | 13 | 1 | 20 | 1 | 10 |
| 10 or 11 | 13 | 0 | 21 | 0 | 11 |
| 12 | 12 | 1 | 23 | 1 | 11 |
| 13 | 12 | 0 | 24 | 0 | 12 |

For $a=7$ the edge count $e(J[Y])\ge19$ uses $h=16$. For $a=8$ through 13 it follows from $e(J[Y])\ge11+a$. Each line gives 24 triangles.

## Eighteen holes and the minimum balanced cut

Consider a minimum balanced cut of the 17-vertex graph $W=J-\{u,u'\}$, with $|X|=9$ and $|Y|=8$. Write $c=e_W(X,Y)$, and let $a,b$ be the numbers of missing pairs within $X,Y$. Since $e(W)=74$, we have $a+b=c-10$. Write $\ell_v$ for the missing degree of $v$ on its own side, and $r_v$ for its cross degree. The assumption $\delta(W)\ge8$ gives $r_x\ge\ell_x$ for $x\in X$ and $r_y\ge1+\ell_y$ for $y\in Y$. In particular, $2a\le c$ and $8+2b\le c$. For $c=28$, the possible values of $a$ are $8,\ldots,14$, and $e(W[Y])=10+a$.

Swapping $x\in X$ with $y\in Y$ cannot decrease $c$. Counting the changed edges yields
$$
r_x+r_y+\ell_x+\ell_y\le15+2\mathbf 1_{xy\in E(W)}.
$$
Sum over $y\in Y$ and use $r_x\ge\ell_x$ to obtain $c+2b+14\ell_x\le120$. In particular, the maximum missing degree in $X$ is at most five when $a=8$ and at most six when $a=14$. At $a=14$ we also have $r_x=\ell_x$ for every $x$. If some $x$ has $\ell_x=6$, every one of its swap inequalities is tight. Thus $r_y+\ell_y$ equals five at its neighbors and three at its nonneighbors. This implies $\ell_y\le2$, and any two vertices of missing degree six in $X$ have identical neighborhoods in $Y$.

The first two rows use the following capacity comparison. Call $x$ good if the indicated packing on $X\cup\{u,u'\}$ can avoid the spoke $ux$. Call $y$ bad if the indicated packing on $Y\cup\{u,u'\}$ cannot avoid $uy$ while leaving $uu'$ unused. If $G_X$ is the set of good vertices and $B_Y$ the set of bad vertices, then
$$
e_W(G_X,Y)\ge\sum_{x\in G_X}\ell_x,
\qquad
e_W(X,B_Y)\le \sum_{y\in B_Y}(1+\ell_y)+c-8-2b.
$$
The second inequality follows by allocating the entire excess of the cross-degree sum on $Y$ to the bad set. For $a=8$, the local checks give a good capacity of at least eleven and a bad capacity of at most nine, with zero excess. For $a=9$, their respective bounds are 18 and 14, with excess two. In either case there is an edge $xy$ from a good $x$ to a vertex $y$ that is not bad. The two packings can be combined with $uxy$.

| $a$ | Triangles on $X$ with the anchors | Cross triangles | $e(W[Y])$ | Triangles on $Y$ with the anchors | Reservation |
|---:|---:|---:|---:|---:|---|
| 8 | 14 | 1 | 18 | 9 | Capacity comparison |
| 9 | 13 | 1 | 19 | 10 | Capacity comparison |
| 10 | 13 | 1 | 20 | 10 | One spoke |
| 11 | 13 | 0 | 21 | 11 | None |
| 12 | 12 | 1 | 22 | 11 | One spoke |
| 13 | 11 | 2 | 23 | 11 | Two spokes at one anchor |

In each row with a single prescribed spoke on $X$, its endpoint in $X$ is incident to a hole and therefore has a neighbor in $Y$. In the row with two spokes, their endpoints in $X$ are incident to holes, with at least two holes at one endpoint. Since the corresponding cross degrees are at least one and two, Hall's theorem gives them distinct neighbors in $Y$. Reserving both corresponding spokes at $u$ on the $Y$ side allows both cross triangles. Every row gives 24 triangles.

### Reserving an internal base across a local cut

Suppose there is a cut $P\sqcup Q$ of $X$ and a set $C\subseteq X$ such that every pair between $P\setminus C$ and $Q\setminus C$ is an edge of $W$ that can be left unused by an eleven-triangle packing on $X\cup\{u,u'\}$. If each $y\in Y$ has its neighbors outside $C$ in just one side, place it on the other side. At least $e_W(P,Q)+c-\sum_{x\in C}r_x$ edges then cross in $W$. If this exceeds 44, some $y$ sees both an $x\in P\setminus C$ and a $z\in Q\setminus C$. Take the eleven-triangle packing avoiding $xz$, the twelve-triangle packing on $Y$ and the two anchors avoiding $uu'$, and the triangle $xzy$. These three collections are edge-disjoint. This criterion is available at $a=14$, since $e(W[Y])=24$ and $r_x=\ell_x$.

For instance, if $W[X]$ is a complete join of a five-vertex graph with one edge and a four-vertex graph with one edge, take $C=\varnothing$ and let $P,Q$ be the two parts of the join. The cross edges fall in four classes according to whether each endpoint lies on its part's sole edge. The [four explicit reservations](verify-order19-crossing-base.py) give eleven triangles avoiding a representative of each class. Since $20+28>44$, this configuration is excluded. It is a configuration where distributing two reservations over the two universal vertices cannot give eleven triangles on the first side.

At $a=14$ the [generator of hole graphs](nine-hole-types.cpp) produces 15,615 isomorphism types with nine vertices and fourteen edges. It adds one vertex at a time, retaining only extensions in which the new vertex has minimum degree. This is exhaustive because one can delete a minimum-degree vertex of any graph. Deleting such a vertex from a graph of order $i$ with at least $m$ edges leaves at least $m-\lfloor 2m/i\rfloor$ edges, as the latter expression is nondecreasing in $m$. The generator uses this lower bound recursively from order nine. To identify isomorphic graphs, it takes the least adjacency mask among all labellings in nonincreasing degree order. Within one group of equal degrees it skips a permutation choice only when the two candidate vertices are interchangeable by a transposition preserving the graph and fixing the already placed vertices.

The degree-six bound leaves 14,976 types. The packing check covers all of them by the following alternatives.

| Construction on $X$ and the two anchors | Number of types | Completion |
|---|---:|---|
| Twelve triangles | 14,954 | Twelve triangles on $Y$ with $uu'$ unused |
| Eleven triangles avoiding two spokes at one anchor | 17 | Two cross triangles by Hall's theorem and eleven triangles on $Y$ avoiding the prescribed spokes |
| The cut criterion with $e_W(P,Q)-\sum_{x\in C}\ell_x\ge17$ | 5 | One cross triangle with a base in $X$ and twelve triangles on $Y$ with $uu'$ unused |

The two-spoke case uses an endpoint with at least two holes and another with at least one. This gives the same Hall condition as for $a=13$. In the last case, the verifier tests both the cut bound and the existence of an eleven-triangle packing avoiding each individual candidate base. The crossing vertex in $Y$ and the base are chosen before that packing is selected.

The cut argument also gives a criterion for multiple reservations. Let $D$ consist of the pairs between $P\setminus C$ and $Q\setminus C$, and assume $D\subseteq E(W[X])$. Suppose every set of at most $k$ bases in $D$ can be avoided by a packing of size $p$ on $X$ and the two anchors. After selecting $j<k$ triangles of the form $xzy$ with $xz\in D$, let $W'$ be $W$ with their edges removed. Include one endpoint of each used base in $C$. Its additional cost is at most $j\max_{x\in X}r_x$. If there is no next triangle using an unspent base, each vertex of $Y$ has its remaining neighbors outside the enlarged set in just one of $P,Q$. Placing each on the opposite side exhibits a cut in $W$ with at least
$$
 e_W(P,Q)+c-\sum_{x\in C}r_x-j\bigl(2+\max_{x\in X}r_x\bigr)
$$
crossing edges. Here the first term counts the original edges of $W[X]$, also after the packing has used some of them. Only the two consumed edges into $Y$ per triangle are lost from the cross-part count. If this expression for $j=k-1$ exceeds $\operatorname{MaxCut}(W)$, the $k$ triangles can be chosen one at a time. The packing on $X$ then avoids their $k$ bases by assumption. This extends the one-base criterion whenever the local packing can avoid the reserved set simultaneously.

## Cuts with 29 crossings

For $c=29$, the possible hole counts are $9\le a\le14$, with $a+b=19$. Summing the swap inequality over $x\in X$ for fixed $y\in Y$ gives a second bound,
$$
c+2a+9\ell_y+7r_y\le135,
\qquad c+2a+16\ell_y\le128.
$$
Thus the largest missing degree on $X$ is at most five. On $Y$ it is at most five if $a=9$, and at most four if $10\le a\le14$.

At $a=11$, $W[Y]$ has 20 edges. The verifier gives thirteen triangles on $X$ and the anchors while avoiding a spoke $ux$ at a hole endpoint. As before, $x$ has a neighbor $y$ on the other side. The twenty-edge check packs ten triangles on $Y$ and the anchors, even with $uy$ reserved and $uu'$ unavailable. The triangle $uxy$ completes a packing of size 24.

At $a=10$, $W[Y]$ has 19 edges. Its ten-triangle check gives bad capacity at most 14, as at 28 crossings. There are three excess cross degrees on $Y$, so at most 17 edges go from $X$ into the bad set. For a vertex $x\in X$, the sum of its swap inequalities also gives
$$
r_x\le \min\left\{8,\left\lfloor\frac{73-8\ell_x}{6}\right\rfloor\right\}.
$$
The local check on $X$ first tries to pack fourteen triangles without reservations, which together with the ten on $Y$ suffices. In the other types, it lets $G_X$ consist of the hole endpoints that can reserve their spoke in a thirteen-triangle packing. The two degree bounds give
$$
e_W(G_X,Y)\ge \max\left\{\sum_{x\in G_X}\ell_x,\ 29-\sum_{x\notin G_X}\min\left\{8,\left\lfloor\frac{73-8\ell_x}{6}\right\rfloor\right\}\right\}.
$$
The verifier checks that this maximum exceeds 17. A good endpoint in $X$ therefore has a neighbor in $Y$ whose spoke can be reserved, giving $13+10+1$ triangles.

For $a=12,13,14$, let $D$ be the graph on $Y$ whose edges can be left unused by some eleven-triangle packing on $Y\cup\{u,u'\}$ that avoids $uu'$. The local check separates graphs with twelve triangles avoiding $uu'$, graphs with $\alpha(D)\le3$ at $a=12,13$ or $\alpha(D)\le2$ at $a=14$, and graphs where a single prescribed spoke can always be reserved. The third outcome occurs only at $a=12$.

* At $a=12$, there are twelve triangles on $X$ and the anchors, with an optional reserved spoke at a hole endpoint. If $Y$ has twelve triangles, combine the two packings. In the case $\alpha(D)\le3$, choose $x\in X$ with at least four cross neighbors and use an edge of $D$ among them for a crossing triangle. In the remaining outcome, reserve spokes at the ends of a cross edge from the chosen hole endpoint, and add the resulting triangle.
* At $a=13$, there are twelve triangles on $X$ and the two anchors by the earlier check for thirteen holes. If the packing on $Y$ has only eleven triangles, choose $x\in X$ with $r_x\ge4$, which exists since $c=29>3\cdot9$. Its neighborhood in $Y$ contains an edge of $D$. Take the packing on $Y$ avoiding this base and add the crossing triangle.
* At $a=14$, use the three alternatives already verified at 28 crossings. Twelve triangles on $X$ permit the same argument. Eleven triangles and two avoided spokes are completed by the earlier 23-edge check on $Y$, which avoids both prescribed spokes at one anchor. In the cut-reserve alternative, $\sum_{x\in X}(r_x-\ell_x)=1$. So $e_W(P,Q)-\sum_{x\in C}\ell_x\ge17$ implies $e_W(P,Q)+29-\sum_{x\in C}r_x\ge45$. The cut argument supplies a triangle $xzy$ with a reservable base $xz$ in $X$. If $Y$ contributes eleven triangles, choose $w\in X\setminus\{x,z\}$ with $r_w\ge3$. Such a vertex exists because each cross degree on $X$ is at most six, and two vertices of degree six and seven of degree two would give only 26 cross edges. An edge of $D$ among the neighbors of $w$ gives the second crossing triangle. The two crossing triangles use distinct physical edges because $w\notin\{x,z\}$. The local packings can then avoid their respective prescribed bases.

These constructions give 24 triangles for $a=10,11,12,13,14$. The last case, $a=9$, $b=10$, uses a simultaneous reservation of a base and a spoke.

### The nine-hole side at 29 crossings

The graph on $Y$ has eighteen edges. Its earlier nine-triangle check gives a bad capacity of at most nine. There is just one excess cross degree on $Y$. Hence at least nineteen of the 29 crossing edges have an endpoint in $Y$ whose spoke can be reserved in a nine-triangle packing. Call these edges usable.

For $x\in X$ put $q_x=\min\{8,\lfloor(71-8\ell_x)/6\rfloor\}$, so that $r_x\le q_x$ by the swap inequality. Fifteen triangles on $X$ suffice. If there are fourteen triangles after reserving a spoke, use the two capacity bounds to check whether their possible spoke endpoints receive more than ten crossing edges. In that case at least one of those edges is usable and provides the last triangle.

For the remaining local graphs, put an internal edge $xz$ of $X$ in $D_X$ if the following condition holds. Charge $q_x+q_z$. For each other vertex $w$ of $X$, charge $q_w$ if thirteen triangles cannot be packed on the eleven-vertex set while avoiding both $xz$ and $uw$. The sum of these charges must be less than nineteen. Suppose some $y\in Y$ sees both ends of an edge $xz\in D_X$. The charge bound gives a usable edge $wv$ with $w\notin\{x,z\}$ at which a simultaneous reservation is possible. Pack thirteen triangles on $X$ and the anchors avoiding $xz$ and $uw$. Pack nine on $Y$ and the anchors avoiding $uu'$ and $uv$. Add $xzy$ and $uwv$. The added triangles have disjoint edges even when $y=v$.

The verifier finds either $\alpha(D_X)\le3$ or a unique independent four-set $S$ with $e_{W[X]}(S,X\setminus S)\ge17$. In the first case some vertex of $Y$ has at least four neighbors in $X$, since $29>3\cdot8$. Its neighborhood contains the required base. In the second case, if no neighborhood contains a base, every neighborhood has size at most four and each one of size four equals $S$. At least five neighborhoods have size four, because $29-3\cdot 8=5$. The cut isolating $S$ in $W$ then crosses at least $17+20=37$ edges. Putting both universal vertices with $S$ adds 26, contradicting $\operatorname{MaxCut}(J)\le62$.

Among the 771 types of graphs of nine holes, 737 have largest missing degree at most five. In order, the four tests above cover 84 by a fifteen-triangle packing, 535 by one spoke, 112 by $\alpha(D_X)\le3$, and six by the cut isolating $S$.

## Reproduction

The [replay record](order19-balanced-clique-replay.txt) lists the two checks in the order below. The first counts masks and degree-ordered inputs. The next column gives the largest number of deterministic greedy attempts needed, with 151 recording that the exact search was used after 150 attempts. If present, a final column gives the number of bases reserved. The second counts masks and degree-ordered inputs and tests all placements of the specified number of reserved spokes at one universal vertex.

```sh
c++ -std=c++20 -O3 -mpopcnt check-nine-with-universal-edge.cpp -o check-nine-with-universal-edge
./check-nine-with-universal-edge 6 14
./check-nine-with-universal-edge 7 14
./check-nine-with-universal-edge 8 13
./check-nine-with-universal-edge 9 13
./check-nine-with-universal-edge 10 13
./check-nine-with-universal-edge 11 12
./check-nine-with-universal-edge 12 12
./check-nine-with-universal-edge 8 14
./check-nine-with-universal-edge 11 13
./check-nine-with-universal-edge 13 12
./check-nine-with-universal-edge 9 13 1
./check-nine-with-universal-edge 12 12 1
c++ -std=c++20 -O3 -mpopcnt check-eight-with-two-anchors.cpp -o check-eight-with-two-anchors
./check-eight-with-two-anchors 21 8 2
./check-eight-with-two-anchors 22 9 2
./check-eight-with-two-anchors 23 10 2
./check-eight-with-two-anchors 24 11 2
./check-eight-with-two-anchors 20 10 0
./check-eight-with-two-anchors 21 11 0
./check-eight-with-two-anchors 22 11 0
./check-eight-with-two-anchors 23 11 0
./check-eight-with-two-anchors 24 12 0
./check-eight-with-two-anchors 25 12 0
./check-eight-with-two-anchors 26 13 0
./check-eight-with-two-anchors 19 10 0
./check-eight-with-two-anchors 20 10 1
./check-eight-with-two-anchors 23 11 1
```

For the six completed rows at 28 crossings, use the [additional replay record](order19-eighteen-holes-replay.txt). Mode 3 reports the total missing degree of good endpoints on $X$, or the total capacity of bad endpoints on $Y$, taking the minimum or maximum over the local inputs. On $X$, mode 5 restricts the largest missing degree to five and checks that the good capacity exceeds nine. The commands are

```sh
./check-nine-with-universal-edge 8 14 5
./check-nine-with-universal-edge 9 13 3
./check-nine-with-universal-edge 10 13 1
./check-nine-with-universal-edge 12 12 1
./check-nine-with-universal-edge 13 11 2
./check-eight-with-two-anchors 18 9 3
./check-eight-with-two-anchors 19 10 3
./check-eight-with-two-anchors 22 11 1
./check-eight-with-two-anchors 23 11 2
python verify-order19-crossing-base.py
c++ -std=c++20 -O3 -mpopcnt nine-hole-types.cpp -o nine-hole-types
./nine-hole-types 14 > nine-hole-types-14.txt
./check-nine-with-universal-edge 14 12 4 --types < nine-hole-types-14.txt
./nine-hole-types 10 > nine-hole-types-10.txt
./check-nine-with-universal-edge 10 13 6 --types < nine-hole-types-10.txt
./check-nine-with-universal-edge 11 13 1
./check-eight-with-two-anchors 21 11 4 4 3
./check-eight-with-two-anchors 22 11 4 4 3
./check-eight-with-two-anchors 23 11 4 4 2
./nine-hole-types 9 > nine-hole-types-9.txt
./check-nine-with-universal-edge 9 13 7 --types < nine-hole-types-9.txt
```

The [19-hole replay](order19-nineteen-holes-replay.txt) records the additional checks at 29 crossings. Thus a surviving graph in the two-universal-vertex branch has at least 30 crossings in every balanced cut of $W$. These checks enumerate only the two local packing instances.

At 30 crossings, the [proof for ten and eleven holes on the nine-vertex side](ORDER19-CUT30-A10.md) excludes those two hole splits. The [opposite base reservations](ORDER19-CUT30.md) cover the other five splits and bound the minimum balanced cut from above by 36.
