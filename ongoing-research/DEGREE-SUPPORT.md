# Degree restrictions from simultaneous reservations

Let $e$ be the edge count of a simple graph $J$, $r=\nu_3(J)$ its maximum number of edge-disjoint triangles, and $b$ the minimum number of internal edges in a bipartition. We study the implication $e-r\ge77\Rightarrow b\le2r$ at order 18. We start with the [64 remaining profiles](order18-twenty-one.txt). A profile fixes $r,e$ and the minimum degree $d$.

The arguments below use the established smaller-order bounds. Sections 1 and 2 are general. Section 3 gives three ways of using a gap in the permitted degrees. In particular the last argument explains why two vertices cannot carry the required edges in the neighborhood of a minimum vertex. The local proofs require only the stated input inequalities. We give exact scripts for their inputs and for the separate simultaneous application of Section 2. There is no new enumeration of graphs.

## 1. What a reservation forces at the other vertices

Suppose a graph of order $n$ has packing number at most $s$, minimum degree $d$ and $b>B$. Its maximum cut has size at most $K=e-B-1$. At a vertex $v$ of degree $k$, reserve $j$ disjoint edges in its neighborhood. Remove $v$ and those edges. The remaining graph has
$$
 n'=n-1,\qquad E=e-k-j,\qquad
 \nu_3'\le s-j,\qquad
 b'> B-\lfloor k/2\rfloor-j+\mathbf1_{\{2j=k,\ j\text{ odd}\}} .
$$
Indeed any packing extends by the $j$ reserved triangles. To extend a cut, restore the $j$ edges and put $v$ on the cheaper side. When the matching covers the neighborhood and $j$ is odd, a balanced split of the neighborhood forces at least one matching edge to cross. An unbalanced split saves at least one at $v$.

The child minimum $u$ is at least $\max(0,d-1-\mathbf1_{j>0})$, at most $\lfloor 2E/(n-1)\rfloor$, and at most $d$ if $k>d$. We use the [earlier minimum-degree transfer](ORDER18-SIXTEEN.md#1-the-minimum-degree-after-a-reservation) to rule out child parameters. A surviving parameter is only a possibility.

**Two restrictions on a neighbor of a minimum vertex.** Fix a vertex $x$ of degree $d$. If $v$ is adjacent to $x$, then deleting $v$ leaves $u\le d-1$. If $vx$ belongs to a triangle, then for every positive feasible $j$ we may arrange $u=d-2$. In fact $x$ has a neighbor $z$ in the neighborhood of $v$. If a matching of size $j$ misses $x$, replace the edge at $z$ by $xz$, or replace any edge if $z$ is free. The resulting matching covers $x$. This argument makes a separate choice for each test.

Write $g_k$ for a guaranteed neighborhood matching size at degree $k$, truncated at $s$. The checker uses the [earlier matching bound](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/ge.py) together with the [elementary degree bounds](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/eng2.py). For clarity, two adjacent vertices of degrees $k,d'$ have at least $k+d'-n$ common neighbors. The stronger bound tests a hypothetical neighborhood matching number by the Gallai–Edmonds decomposition. After a separator of size $a$, the neighborhood has $k-2j+a$ odd components if the matching number is $j$. Inside any union of selected subsets of these components and the even part, count at most all pairs within each part and all pairs touching the selected separator vertices. If this gives a set of size $t$ with at most $z$ internal edges, the cut around it has at least $td-2z$ edges. The earlier bound also moves a uniformly chosen subset of its complement to its side and tests the expected cut. The [previous reduction](ORDER18-REMAINING.md) supplies the smaller-order data.

## 2. Keeping the possible degrees throughout the induction

For fixed parameters let $D$ contain every possible degree of a vertex in a counterexample. Start with all integers from $d$ to $n-1$. A proved child bound gives the empty set. At order 14 we retain the full interval if the earlier tests do not close the case.

Let $F$ be the set of candidate degrees opposite a minimum vertex on an edge and $T$ the analogous set for a triangle. The two restrictions above require a surviving child with $u<d$ for each $0\le j\le g_k$ for membership in $F$. Membership in $T$ also requires a surviving child with $u=d-2$ for every $1\le j\le g_k$.

For each fixed child minimum $u$, let $C$ be its set of possible degrees. Removing $v$ and its reserved matching divides the remaining vertices into three groups.

| Group | Size | Possible original degrees |
|---|---:|---|
| Nonneighbors | $n-1-k$ | $D\cap C$ |
| Unmatched neighbors | $k-2j$ | $D\cap(C+1)$ |
| Matched neighbors | $2j$ | $D\cap(C+2)$ |

Here $C+i=\{c+i:c\in C\}$. When $k=d$, intersect the second set with $F$ and the third with $T$. The three sets must use **the same child minimum**. Every nonempty group needs at least one degree. If $k>d$, one group must allow $d$. Multiplying each group size by the minimum and then the maximum allowed degree gives lower and upper bounds on the required sum $2e-k$. Independently, after setting aside $v$ and, when $k>d$, one minimum vertex, the remaining sum must be attainable with entries from $D$. This is the sum test in the earlier transfer.

Each $j\le g_k$ must pass with some $u$. We also need one possible **maximum** matching size $g_k\le j\le\min(s,\lfloor k/2\rfloor)$. For this test the sum of degrees of the neighbors is at most
$$
 K+2U(k,j),\qquad
 U(k,j)=\min\left\{\binom k2,\max\left(\binom{2j+1}2,\binom j2+j(k-j)\right)\right\}.
$$
The cut around the neighborhood accounts for the first term. For the second, remove a Gallai–Edmonds separator of size $a\le j$ from the neighborhood. At least $k-2j+a$ odd components remain. When this number is positive, concentrating all extra vertices in one component maximizes the sum of the pair counts by convexity. Hence the number of internal edges is at most
$$
 \binom a2+a(k-a)+\binom{2j-2a+1}2 .
$$
This is convex in $a$ and its endpoint values give the claimed maximum. If the matching is perfect the trivial pair count suffices.

Delete each degree failing a necessary test and repeat until $d$ disappears or the set stops changing. This is valid by induction on $n$ and then on the deletion steps. The actual degrees of a counterexample survive every test whenever they were present before it. In particular different tests may use different matchings without needing to combine their edges.

## 3. Three structural consequences

The [local input checker](check_degree_gap.py) uses only Section 1 and the previous transfer. It does not need the recursive degree sets of Section 2. In this section write $m(v)$ for the matching number of the neighborhood of $v$.

### A sparse neighborhood with six neighbors

At $(r,e,d)=(20,100,6)$ a minimum vertex $x$ has $m(x)=0$, and no degree below ten is possible across an edge from $x$. Thus $N(x)$ is independent and its cut has at least $6\cdot10=60$ edges. The ceiling is 59. More generally an independent neighborhood of size $d$ with opposite degrees at least $p$ forces a cut of size at least $dp$.

### Two gaps in the degree sequence

For $r=17,e=97,d\in\{6,7\}$ there are no degrees from 9 through 13, and every vertex of degree at most eight has $m(v)=0$. Hence every packed triangle lies entirely on vertices of degree at least 14. At least eleven such vertices are needed to supply 51 distinct edges. Their contribution gives degree sum at least $11\cdot14+7\cdot6=196>194$.

For $r=18$, $97\le e\le99$ and $d=8$, there are no degrees from 9 through 11. No vertex of degree 12 lies in a triangle with a minimum vertex. Every minimum vertex $x$ has $m(x)\le1$. Thus it has no neighbor of degree 12, since such a neighbor would have at least two common neighbors with $x$. A neighbor of degree at least 13 has degree at least three in $J[N(x)]$. There is at most one such vertex, since any two vertices of degree at least three in a graph supply two disjoint edges.

Let $h$ count the vertices of degree above eight. The degree sum gives $4h\le 2e-144$, so $h\le13$. The edges from these vertices to the others number at least $2e-144+9h-h^2$ and at most $18-h$. For $h\le12$ this is impossible since $32+10h-h^2>0$ throughout that interval. If $h=13$, all thirteen must have degree 12 for the sum to be at most 198. They cannot meet a minimum vertex, and the five minimum vertices cannot supply degree eight among themselves.

The same count works at any order when all degrees above $d$ are at least $p$ and every minimum vertex has at most one higher neighbor. Necessarily
$$
 (p-d)h\le 2e-nd,\qquad 2e-nd+(d+1)h-h^2\le n-h .
$$


For $r=18$ and $(e,d)\in\{(97,6),(98,7)\}$ a wider gap works. Degrees 10 through 12 are absent, every vertex of degree at most nine has neighborhood matching number at most one, and no edge joins degrees six and thirteen. Write $h$ for the number of vertices of degree at least thirteen. The degree sum is at least $108+7h$ and at most $162+8h-(9-d)$, by retaining one minimum vertex. Hence $5\le h\le12$.

Every high neighbor of a low vertex has at least two common neighbors with it, by the degree sum on that edge. There are at most three such neighbors. Indeed a graph of matching number at most one consists of a star or a triangle and isolated vertices. Counting across the two classes now gives
$$
 h(14-h)\le 3(18-h),
$$
which fails throughout $[5,12]$ by concavity of the difference and its positive values at both endpoints.

More generally, if the upper class has minimum degree $p$ and every edge across the classes has degree sum at least $n+2$, the same proof gives $h(p+1-h)\le3(n-h)$ whenever the lower class has neighborhood matching numbers at most one.

### Two vertices cannot carry the neighborhood

**Lemma.** Suppose $n=18$, $e\ge100$, $d=8$, $b\ge41$ and the following local restrictions hold.

* Vertices of degree 8 have $m(v)\le2$. Vertices of degrees 9 and 10 have $m(v)\le3$.
* There is no degree 11, and an edge between degrees 8 and 12 lies in no triangle.

These conditions are incompatible. For $r=20$ the local input checker verifies the restrictions at each of $e=100,101,102$.

**Proof.** Choose a vertex $v$ of degree eight minimizing $z=e(J[N(v)])$ among all such vertices. Write $X=N(v)$ and $Y=V(J)\setminus(X\cup\{v\})$, of sizes eight and nine. Since the cut around $X$ has at most $e-41$ edges, $J[Y]$ has at least $41-z$ edges. Thus the number $f$ of missing pairs in $Y$ satisfies
$$
 f\le z-5\le 8,
$$
where $z\le U(8,2)=13$.

Take $u\in X$ of degree $i\le2$ inside $X$.

Write $k=d_J(u)$. Since $k\le10+i$, only $8,9,10$ are possible. Indeed degree 12 would require $i=2$ and a triangle through $vu$. Inside $Y$ the vertex $u$ has $t=k-1-i$ neighbors. A matching on them has size at most $m(u)-\mathbf1_{i>0}$, since for $i>0$ we can also use an edge from $v$ to an $X$-neighbor of $u$. Consequently
$$
 f\ge \binom t2-U(t,m(u)-\mathbf1_{i>0}).
$$
If $i>0$ then $m(u)\ge1$. The following lower bounds use the upper limits on $m(u)$ from the hypotheses.

| $i$ | $k=8$ | $k=9$ | $k=10$ |
|---:|---:|---:|---:|
| 0 | 10 | 7 | 15 |
| 1 | 10 | 10 | 15 |
| 2 | 6 | 5 | 10 |

For $i=0$ we have $z\le U(7,2)=11$ and hence $f\le6$. This rules out the first row. The second is impossible since $f\le8$. Thus every vertex of $X$ has internal degree at least two. At internal degree two only $k=8,9$ remain.

Suppose $i=2,k=8$, and denote the two neighbors in $X$ by $a,b$. The five neighbors in $Y$ span a graph $F$ with at least two edges since $f\le8$, and with matching number at most one. Hence it has at most four edges. Any neighbor of $a$ in $F$ must meet every edge of $F$. Otherwise we could match that neighbor to $a$, use a disjoint edge of $F$, and use $vb$, contradicting $m(u)\le2$. The same holds for $b$. At most one vertex meets every edge of $F$, since $F$ contains at least two distinct edges. Thus
$$
 e(J[N(u)])\le3+2+4=9.
$$
But $f\ge6$ forces $z\ge11$, contradicting the choice of $v$. Every vertex of internal degree two therefore has degree **nine** in $J$.

Apply the Gallai–Edmonds partition inside $X$. Its separator has size at most two and there are at least four more odd components than separator vertices. If its size is zero or one, some odd component is a singleton, contradicting internal minimum degree two. Thus there are two separator vertices and six singletons. Each singleton is adjacent to both separator vertices, and all six have degree nine in $J$. In particular $z=12$ or $13$.

Take any singleton $u$. Its six neighbors in $Y$ span a graph $F$ with at least seven edges and matching number at most two. Thus $f\ge5$ by the table, so $e(J[Y])\le31$. The two separator degrees in $J$ sum to
$$
 e+z-e(J[Y])-6\cdot9\ge27.
$$
One separator vertex $a$ therefore has degree at least 14. It sees at least six vertices of $Y$, hence at least three vertices of $F$. Each of these three belongs to **every** maximum matching of $F$. Indeed $F$ has matching number exactly two since seven edges exceed $U(6,1)$. A two-edge matching missing one of the three could be extended inside $N(u)$ by pairing that vertex with $a$ and pairing $v$ with the other separator vertex. This would give $m(u)\ge4$.

Finally a graph on six vertices with at least seven edges and matching number two has at most two vertices covered by every maximum matching. To see this, the Gallai–Edmonds separator has size $a'\le2$, with $a'+2$ odd components. Vertices covered by every maximum matching lie in the separator or the even part. For $a'=2$ the even part is empty. For $a'=1$ a nonempty even part leaves just three singletons and an even pair, giving at most six edges including those touching the separator. For $a'=0$ an even part larger than two consists of four vertices with two singletons outside, again giving at most six edges. This proves the contradiction.

The argument uses one pair of separator vertices across six neighborhoods. Choosing a different pair for each neighborhood would lose the degree sum that forces the last augmentation.

### A variant with a larger allowance of missing pairs

At $r=19$, $e=98,99$ and $d=8$, the child tests give $m(u)\le2$ for degrees eight and nine, and $m(u)\le3$ at degree ten. No edge from a minimum vertex to degrees ten through twelve lies in a triangle. We show that even $b\ge39$ is impossible.

Use the same $X,Y,z,f$ around **any** degree-eight vertex. Now $f\le z-3\le10$. At internal degree zero, $z\le11$ implies $f\le8$, whereas degrees eight, nine and ten require respectively at least $10,15,15$ missing pairs in $Y$. Indeed they see seven, eight and nine vertices there with matching numbers at most two, two and three. At internal degree one, deleting that vertex from $X$ gives $z\le1+U(7,2)=12$ and $f\le9$. Only degrees eight and nine can occur, and the six or seven neighbors in $Y$ have matching number at most one, requiring at least ten missing pairs. Thus the neighborhood of every degree-eight vertex induces a graph of minimum degree at least two.

As above, $X$ consists of two separator vertices and six singletons adjacent to both, so $z\ge12$. Each singleton has degree eight or nine. If a singleton $u$ has degree nine, its six neighbors in $Y$ span at most five edges since their matching number is at most one. They must span exactly five, as $f\le10$. Hence $f=10$, $z=13$ and $e(J[Y])=26$. The two separator vertices have degree sum at least $98+13-26-54=31$. Yet each sees at most one of those six vertices by the disjoint-edge argument for $F$ above, giving degree at most $8+1+3=12$.

All six singletons must therefore have degree eight. Fix one of them, and take its five neighbors in $Y$. They span at most four edges. If they span at least two, its neighborhood has at most nine edges as above. If they span one, each separator vertex can only see endpoints of that edge among the five, giving at most $3+4+1=8$ edges in the neighborhood. Both contradict the lower bound of twelve that we have proved for **every** degree-eight vertex. Thus all ten pairs are missing. The separator degrees now sum to at least $98+12-26-48=36$, exceeding $2\cdot17$.


### A neighborhood excluded from the packing

For any order, if $v$ and every neighbor of $v$ belong to no triangle, a packing of size $r$ needs $3r$ edges in the set $Y$ outside the closed neighborhood. Moreover, for every $u\in N(v)$, the other $d_J(u)-1$ neighbors of $u$ lie in $Y$ and form an independent set. Thus
$$
 3r+\binom{d_J(u)-1}2\le\binom{n-1-d_J(v)}2.
$$

At $r=17$, take $(e,d)$ among $(94,6),(95,6),(95,7),(96,6),(96,7)$ and let $v$ have degree $d$. The local input checker excludes a one-edge reservation at $v$. Thus $v$ belongs to no triangle, and every neighbor has degree at most $18-d$ because the endpoints of the edge have disjoint open neighborhoods. Except at $(e,d,k)=(94,6,12)$, where $k$ denotes the neighbor degree, either the edge to a minimum vertex is excluded or a one-edge reservation at its other endpoint is impossible with child minimum below $d$. In the absence of the exceptional edge no neighbor of $v$ belongs to a triangle. The displayed inequality fails since $51+10>55$.

Suppose instead that $e=94,d=6$ and some neighbor $w$ has degree twelve. It sees $v$ and all eleven vertices of $Y$. A five-edge reservation at $w$ is impossible with child minimum below six, so $J[Y]$ has matching number at most four. Thus $e(J[Y])\le U(11,4)=36$. The independent neighborhood of $v$ has degree sum $94-e(J[Y])$, between 58 and the cut ceiling 59. Each neighbor other than those of degree twelve belongs to no triangle, so it has degree at most seven. Indeed degree at least eight would give seven independent vertices in $Y$, leaving at most $55-21=34$ edges there. Four neighbors of degree twelve would give degree sum at least $48+12=60$, while three or fewer give at most $36+21=57$. This rules out the exceptional edge.

For $(r,e,d)=(17,94,7)$ the same tests give $m(v)=0$ and $m(u)=0$ for any neighbor $u$ of degree seven or eight. The independent set $X=N(v)$ has degree sum at most $94-35=59$ by the cut around it, so such a neighbor exists. The ten vertices outside the closed neighborhood span at least 35 edges. Yet the other neighbors of $u$ give an independent set of size at least six there, allowing at most $45-15=30$ edges.

Finally take $(r,e,d)=(17,94,8)$. Vertices of degree eight and nine have neighborhood matching numbers at most one and two, respectively. Neither degree can occur across a triangle edge from a minimum vertex. Write $X=N(v)$ for a minimum vertex $v$, $z=e(J[X])$ and $Y$ for the nine vertices outside its closed neighborhood. Then $z\le7$ and $e(J[Y])\ge35-z\ge28$. A neighbor of degree eight or nine must be isolated in $J[X]$. Its seven or eight neighbors in $Y$ would miss at least 15 pairs, since $U(7,1)=6$ and $U(8,2)=13$. Only eight pairs can be missing. Thus every neighbor has degree at least ten, so the cut around $X$ has size at least $80-2z\ge66>59$.

Together with the earlier reduction this proves $b\le34$ at order 18 whenever $r=17$ and $e-r\ge77$.

## 4. Results and reproduction

The [degree support check](check_degree_support.py) reduces the list from 64 to [41 profiles](order18-support.txt). Apply Section 3 to that list. Section 3 excludes the nine remaining profiles at $r=17$, four at $r=18$, two at $r=19$, and one at $r=20$. The other applications of Section 3 overlap the degree support check.

| Packing number | Before | After Section 2 | After both tests | Remaining edge counts |
|---:|---:|---:|---:|---|
| 17 | 15 | 9 | 0 | None |
| 18 | 20 | 12 | 8 | 95–97 |
| 19 | 19 | 13 | 11 | 96–99 |
| 20 | 10 | 7 | 6 | 97–98 |
| Total | 64 | 41 | 25 | 9 pairs |

Consequently a counterexample at order 18 must have $18\le r\le20$ and $95\le e\le99$. Each line of the [remaining list](order18-gap.txt) gives $r,e$ followed by the surviving minimum degrees. At $r=20$ both edge counts have $d=8,9,10$. These are necessary conditions only.

Use a separate checkout of the [pinned input directory](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) as BASE, exactly as in the [earlier reduction](ORDER18-REMAINING.md#reproduction). Run from the directory containing this note with Python 3 and assertions enabled.

~~~sh
python -B check_degree_support.py "$BASE"
python -B check_degree_gap.py "$BASE"
~~~

Both commands use the earlier transfer and its recorded smaller-order checks. They do not repeat the earlier graph searches. The first verifies the intermediate list. The second checks the local hypotheses and the final subtraction. The mathematical arguments in Section 3 supply the contradictions. No unverified order-14 assumption is used. This is a computer-assisted reduction with written proofs, without a new Lean or Certo certificate. Order 18 remains open.
