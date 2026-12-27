# Reserves on the two sides of a large separator

Continue the [complement decomposition](CUT-SEPARATOR.md) at order 18, with $e=98,99$ and $\delta\ge e-90$. Write $A$ for the separating set in $H=\overline J$, $a=|A|$, $P=V(J)\setminus A$,
$$
 h=e(H[A]),\qquad p=e(H[P]).
$$
We prove that **either $a=7$ or $a=8$, together with $h\le5$, guarantees at least 22 edge-disjoint triangles in $J$**. We also give a sufficient condition at $a=6$. No graph catalogue or earlier finite-order tests are needed.

## A small packing lemma

A complete graph on seven vertices with at most five edges missing has four edge-disjoint triangles. On eight vertices it has six. The bounds are monotone, so for the proof we can suppose exactly five edges are missing. Call their graph $F$.

**Seven vertices.** The translates of $\{0,1,3\}$ modulo seven partition all pairs into seven triples. We can afford to lose three triples. If $F$ contains a triangle, make it one triple. If $F$ contains two paths of length two whose vertex sets meet in exactly one vertex and whose four edges are distinct, make their two vertex sets triples. In each case at most three triples are hit. This works since two lines of the Fano plane meet in a single point, and we may relabel the points.

It remains to explain what happens in the absence of both configurations. There is no path of length four and no vertex of degree four. If the maximum degree is two, a triangle-free graph on seven vertices with five edges and no path of length four consists of paths on four and three vertices, or a four-cycle, a single edge and an isolated vertex. Indeed, without cycles there are two path components counting isolates, each with at most four vertices. If a vertex has degree three, consider the three edges of its star and the two other edges. If the other two meet, their three vertices are disjoint from the star or we could choose two star edges meeting this triple in exactly one vertex. Here the triple cannot contain all three leaves, by triangle-freeness. If the two edges are disjoint, each touches at most one leaf. They cannot both touch leaves, since extending the two corresponding star edges would give a path of length four. They cannot both miss the leaves, since there are only three vertices outside the star. Thus one extends the star and the other is isolated.

For completeness the four residual shapes admit the following elementary constructions. The notation $ab$ denotes an edge and $abc$ a triangle.

* For missing edges $ab,ac,ad,ef,fg$, take $aeg$. On the other six vertices the only unavailable edges are in $efg$.
* For $ab,ac,ad,de,fg$, take $aef$. The remaining unavailable edges are $de,fg,ef$.
* For $ab,bc,cd,ef,fg$, take $bdf$. The remaining unavailable edges are $cd,ef,fg,df$.
* For $ab,bc,cd,da,ef$, take $bde$. The remaining unavailable edges are $cd,da,ef,de$.

In the first construction use a perfect matching pairing the three vertices of $efg$ to the other three. In the second put $de,fg$ in the matching. In the third use $cd,fg,ae$, and in the fourth $cd,ef,ag$. Outside the matching the unavailable edges fit in a single transversal triple, respectively $efg$, a triple through $ef$, $def$, or $ade$. The four triples of one parity across three pairs partition the edges outside the matching. Choose the parity containing that triple and keep the other three.

**Eight vertices.** Deleting one point from the affine plane on $\mathbb F_3^2$ leaves eight triples covering every edge except a perfect matching. We can prescribe the matching, and we can require one specified triple meeting three different matched pairs, by relabeling one surviving line along with its three mates.

If $F$ has a matching of size three, put those edges in the leave. At most two triples are hit. If some vertex has missing degree at least four, omit it and use the seven-point construction with at most one missing edge. If a vertex $x$ has missing degree three, omit it temporarily. On the other seven points two edges are missing. If they meet, put both on a line and retain six lines. If disjoint, call them $ab,cd$ with $a$ adjacent to $x$ in $J$. This choice is possible because $x$ has four neighbors among the seven vertices. Choose a neighbor $t$ of $x$ different from $a,b$. Make $abt$ a line. Deleting the two spoiled lines leaves five triangles and frees $at$, so add $xat$.

In the remaining case $F$ has maximum degree at most two and matching number at most two. A triangle-free union of paths and cycles with five edges and matching number two must be a five-cycle, since paths and even cycles have matching number at least half their edge count. For the cycle $123451$, put $12,34$ in the leave and make $451$ a triple. Only this triple and the triple containing $23$ can be spoiled. If there is a triangle, it is a component. Put one of the other two edges in the leave and match the triangle vertices with three distinct remaining vertices outside the triangle. Use the triangle as a triple. At most two triples are lost, proving the lemma.

## Seven vertices in the separator

The eleven vertices of $P$ form at least nine odd components in $H[P]$. Thus all missing edges there are confined to a set $T$ of three vertices. We use sixteen triangles in $P$, leaving the three pairs inside $T$ and a four-cycle disjoint **in edges** from those three pairs. Any such four-cycle is possible. Indeed, partition an eleven-clique into six and five vertices. Use five perfect matchings of the six with distinct anchors among the five. Two triangles on the five sharing one vertex leave a four-cycle. Remove a chosen triangle from the packing of seventeen. A matching triangle anchored off or on the cycle meets the cycle in zero or one vertex. A triangle from the five meets it in two opposite vertices. Relabel the removed triangle as $T$. These are all the possible intersections.

By the small packing lemma $J[A]$ supplies at least four triangles. It suffices to find two mixed triangles whose bases in $P$ can lie on the cycle. There are $22+(e-98)+h+p$ crossing edges, more than $3\cdot7$. Some $x\in A$ has at least four neighbors in $P$. If at least two lie outside $T$, select four with at most two in $T$. Arrange them on a cycle with the two possible members of $T$ opposite. Use two opposite edges at $x$.

Otherwise $x$ sees all of $T$ and one vertex $s$ outside it. If $h=0$, the seven-clique alone supplies seven triangles, and we are done. If $h>0$, there are at least 23 crossing edges, so another vertex $y$ of $A$ sees a vertex outside $T$. It sees at least two vertices of $P$ by the minimum degree. Choose a base for $y$ with an endpoint outside $T$. Choose $st$ for $x$ with $t\in T$ outside the base for $y$. These bases extend to a four-cycle with no edge inside $T$: for disjoint bases put any two vertices of $T$ opposite, and for adjacent bases their shared endpoint is $s$, so use a fresh fourth vertex outside $T$. The total is at least $16+4+2=22$.

## Eight vertices in the separator

Here $P$ is a ten-clique. As in the [large-separator construction](CUT-SEPARATOR.md), it has thirteen triangles leaving a three-edge star and a disjoint three-edge matching. The small packing lemma gives six triangles in $A$. We need three additional bases in the leave of the ten-clique, each supplied by a vertex of $A$. Bases supplied by the same vertex must be disjoint.

There are at least $25+h$ crossing edges. Thus some $x\in A$ sees four vertices in $P$. If another $y\in A$ sees at least two, including one outside a chosen four-set of neighbors of $x$, take a pair at $y$ using that outside vertex and two disjoint pairs on the four-set at $x$. Their union is a matching or a two-edge path and a disjoint edge. Either embeds in the prescribed leave.

Otherwise choose the four-set first. All other vertices with at least two neighbors in $P$ have their neighborhoods there contained in that four-set. At least one such vertex exists, since $10+7<25$. If $x$ has more than four neighbors, change the four-set to omit a neighbor of one such vertex and apply the preceding construction. The same reasoning can be used with any other vertex of crossing degree at least four. Thus the vertices of crossing degree at least two see only the same four points. The total of the eight crossing degrees is at least 25, so at least one degree is four. If at least three are four, use them with the three edges of a star on these four points. If exactly two are four, choose a third vertex with at least two neighbors and use any of its pairs as one star edge. The two full neighborhoods complete the star. If exactly one is four, all seven others have degree three, since $4+7\cdot3=25$. At least two of the triples agree. On their common three points take two incident edges with distinct anchors and extend the star to the fourth point with the full neighborhood. This gives at least $13+6+3=22$ triangles.

## A further reduction when the separator has six vertices

If $H[P]$ has two components of order three and $h=0$, we can work with a twelve-clique with two disjoint triples unavailable. The translates of $\{0,1,4\}$ and $\{0,2,7\}$ modulo 13 partition all pairs, since the six unsigned differences are $1,3,4,2,5,6$. Deleting a point leaves twenty triples. Some two are disjoint, since each point is now on five triples and hence a triple meets only twelve others. Relabel two disjoint triples as the two forbidden sets and retain eighteen. A six-clique gives four more.

## Consequences

The identity $e(H)=153-e$ and the maximum degree $17-\delta$ imply
$$
 h\le a(17-\delta)-(153-e)+p.
$$
At $(e,\delta)=(99,9)$ we have $h\le5$ for $a=7$, and the preceding proof closes that separator size. At $a=6$ we need $p\ge6+h$. Two three-vertex components would force $p=6,h=0$, already excluded. The remaining shapes there are a five-vertex component with seven singletons or an even four-clique with eight singletons. The latter shape was omitted in the earlier description. Both are handled in the [subsequent proof](ORDER18-TWENTY-ONE.md). At $a=8$ only $6\le h\le10$ remains.

At $(98,8)$, the same arguments leave only $h\ge6$ for $a=7,8$. If $a=6$, then $p\ge1+h$. The conditions in this section are necessary for a remaining counterexample, not existence claims.
