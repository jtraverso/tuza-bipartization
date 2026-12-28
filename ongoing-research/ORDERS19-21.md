# From order 18 to three finite ranges

Let $J$ be a simple graph of order $n$ and size $e$. Write $r=\nu_3(J)$ for the maximum number of edge-disjoint triangles, $b(J)$ for the minimum number of edges internal to a bipartition, and $T_n=\lfloor n(n-1)/4\rfloor$.

**Theorem (computer-assisted).** If $e-r>T_n$, then $b(J)\le 2r$ in each of the following ranges.

| Order | Earlier upper range used here | Upper range now covered | Packing sizes still to consider |
|---:|---:|---:|---:|
| 19 | $r\ge27$ | $r\ge26$ | 13–25 |
| 20 | $r\ge33$ | $r\ge30$ | 13–29 |
| 21 | Balanced cut | $r\ge34$ | 15–33 |

**Density corollary.** For arbitrary graphs on 19, 20 and 21 vertices, respectively, $b(J)\le2r$ holds as soon as $e\ge116,136,154$, respectively. Indeed the largest edge counts left under the hypothesis $e-r>T_n$ are 115, 135 and 153. In the complementary case $2r\ge2(e-T_n)$, while the average internal cost of a balanced cut is
$
 e\left(1-\frac{\lfloor n^2/4\rfloor}{\binom n2}\right).
$
Its floor is at most $2(e-T_n)$ at each stated threshold, and increases by at most one per new edge. The thresholds are sufficient. The intermediate range at each order is still open.

The small packing numbers follow from the [twelve-triangle bound](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/TWELVE.md) at orders 19 and 20 and the [fourteen-triangle bound](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/FOURTEEN.md) at 21. The earlier [simultaneous reservations](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/SIMULTANEOUS.md) give the upper ranges at 19 and 20. For 21 the verification below starts directly with the balanced-cut bound. We make no claim about a previous best upper range at 21.

The point of the [order-18 theorem](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/ORDER18.md) is that it can now be applied to **every** child of order 18 satisfying the density condition. We take no corresponding shortcut at 19 or 20. In particular the order-21 bound does not depend on the unproved cases at 19 or 20.

## The reduction

We write $d=\delta(J)$. For a $k$-vertex graph with matching number at most $m$, the matching edge bound is
$
 U(k,m)=\min\left\{\binom k2,\max\left(\binom{2m+1}2,\binom m2+m(k-m)\right)\right\}.
$
A state $(n,e,s,B,d)$ asks if a graph could have packing number at most $s$, minimum degree exactly $d$, and $b>B$. Every cut has size at most $K=e-B-1$. At a root take $s=r$ and $B=2r$. Restricting to $3r\le e$ and $e\ge T_n+1+r$ is therefore legitimate. At order 21 the average balanced cut has size $110e/210$, so $b\le100$ and $r\ge50$ is already harmless.

The [verifier](check_19_21.cjs) first propagates the [possible degrees](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/DEGREE-SUPPORT.md). In the upper bands it then propagates the [neighborhood matching intervals](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/ORDER18.md#tracking-both-ends-through-a-deletion) in both directions along an edge. Here are the counts. A pair is $(r,e)$ and a profile is $(r,e,d)$.

| Order | Degree test, pairs / profiles | First $r$ with interval test | After intervals, pairs / profiles | After written proofs, pairs / profiles |
|---:|---:|---:|---:|---:|
| 19 | 110 / 604 | 23 | 101 / 559 | 91 / 532 |
| 20 | 191 / 1,422 | 29 | 186 / 1,398 | 182 / 1,380 |
| 21 | 251 / 2,269 | 33 | 244 / 2,218 | 242 / 2,211 |

At $n=19,r=26$ the degree test leaves $e=116$ with $d=8,9,10$ and $e=117,118$ with $d=10$. Only $(116,10)$ survives the interval test. At $n=20,r=30$ the interval test excludes all eight profiles with $132\le e\le134$. At $n=21,r=34$ it excludes all nine profiles with $149\le e\le152$. The [intermediate list](intervals19-21.txt) includes the written exclusions at 26 and 25 triangles, before the three-order argument. The [final list](open19-21.txt) also includes the maximum degree transfer below. Its columns are $n,r,e$ followed by the possible minimum degrees. Membership is only a necessary condition.

## A cut around part of a neighborhood

Suppose $W$ consists of $t$ vertices spanning at most $z$ edges. Write $R=n-t$ and let $x$ count the edges crossing from $W$ to its complement. Then $x\ge td-2z$. Move $j$ uniformly chosen outside vertices into $W$, where $1\le j<R/2$. The expected cut is at least
$$
 \frac{R-j}{R}x+\frac{2j(R-j)}{R(R-1)}(e-z-x).
$$
The first term counts old crossing edges. The second counts edges between the moved vertices and those left outside. After multiplication by $R(R-1)$ the coefficient of $x$ is $A=(R-j)(R-1-2j)\ge0$. Put $D=2j(R-j)$. The two lower bounds $x\ge td-2z$ and $x\ge0$ give
$$
 (2A+D)z\ge Atd+De-KR(R-1),\qquad Dz\ge De-KR(R-1).
$$
Also $2z\ge td-K$ and $z\ge e-K-\binom R2$. Together these are the function `need` in the verifier.

At a degree-$k$ vertex $v$, suppose $J[N(v)]$ has matching number $m<\lfloor k/2\rfloor$. A Tutte–Berge separator of size $a\le m$ gives $k-2m+a$ odd groups after merging even components into one odd group. There are no edges between groups. Each group of size $p$ must satisfy $p-1+a\ge k+d-n$. To get an upper bound on the edges in a suitably chosen $t$-set, take the $t$ smallest marginal costs from the lists $0,1,\ldots,p-1$ of the groups, then add separator vertices if needed, at cost equal to the current set size. This constructs a set of the given size with at most the indicated sum of costs. Compare each such upper bound to the preceding lower bounds. This is the [odd-group argument](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/SIMULTANEOUS.md#what-survives-the-first-reservation). It can be used without a computation in the last profile.

## Why the last profile at 26 is impossible

Suppose $n=19$, $r=26$, $e=116$, $d=10$ and $b\ge53$, so $K=63$. Any vertex of degree ten must have neighborhood matching number at most four. Indeed, reserving five edges and deleting their center gives a graph on 18 vertices with 101 edges and packing number at most 21. Since $101-21\ge77$, its internal cost is at most 42. Restoring the five edges and placing the center on the cheaper side gives cost at most 52.

Fix a vertex $v$ of degree ten, $X=N(v)$ and $Y=V(J)\setminus(X\cup\{v\})$. The cut around $X$ gives
$$
 e(X)+e(Y)\ge53,\qquad |Y|=8,\qquad e(X)\ge25.
$$
Every vertex of $X$ has at least one neighbor there since $10+10-19=1$. A matching number of at most three permits at most $U(10,3)=24$ edges by the [matching edge bound](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/DEGREE-SUPPORT.md#2-keeping-the-possible-degrees-throughout-the-induction). Thus the matching number is four. Remove a separator of size $a\le4$ as above. There are $a+2$ odd groups.

* For $a=4$, the six remaining vertices are independent, with at least 60 edges leaving. Moving two of the other thirteen vertices to their side gives expected cut at least $11\cdot60/13+44\cdot56/156>63$.
* For $a=3$, seven vertices span at most three edges, giving a cut of size at least $70-6=64$.
* For $a=2$, eight vertices span at most ten edges. Moving two of the other eleven vertices gives expected cut at least $9\cdot60/11+36\cdot46/110>63$.
* For $a=1$, the three odd groups on nine vertices include a singleton unless they are three triples. Three triples allow at most $9+9=18$ edges. In the singleton case $e(X)\le9+\binom72=30$, so $e(Y)\ge23$. A singleton has at most one neighbor in $X$. It must see that neighbor, $v$, and all eight vertices of $Y$ to reach degree ten. In its neighborhood, match $v$ to the separator vertex. A further four disjoint edges exist in $Y$, since $e(Y)>U(8,3)=21$. This contradicts the bound of four at degree ten.
* For $a=0$, neither of the two odd groups can be a singleton. They allow at most $\binom72+\binom32=24$ edges in total.

This proves the required contradiction. The three upper ranges follow.

## Four more exclusions at 25 triangles

At order 19 the same argument rules out **every** profile with $r=25$, $112\le e\le115$ and $d=10$. Here $K=e-51\le64$. We give the details since two useful restrictions on the degrees are invisible in the edge count alone.

First, at order 19, any vertex of degree $k\le e-r-77$ has neighborhood matching number strictly below $\lfloor k/2\rfloor$. Otherwise, reserving that many edges at the vertex gives a child with edge count minus packing number at least 77. The order-18 bound then lifts at cost at most $2\lfloor k/2\rfloor$. In particular degree ten has matching number at most four throughout this range. The same holds for degree eleven when $e\ge113$.

Second, given a cut with $x$ crossing edges and a vertex with $i$ neighbors on its own side, moving that vertex changes the cut by $2i-\deg(u)$. Hence
$$
 \deg(u)\ge 2i-(K-x).
$$
This holds at every vertex for the **same** slack $K-x$.

Take $v,X,Y$ as before, and put $z=e(X)$, $y=e(Y)$. Now $z+y\ge51$, so $z\ge23$. We first rule out matching number at most three in $X$. A matching number at most two gives $z\le17$. For three, a separator of size zero leaves four odd groups, each of size at least three, which is impossible. Sizes one and two allow at most $9+10=19$ and $17+3=20$ edges, respectively. Size three leaves seven independent vertices, giving a cut of size at least 70. The matching number must therefore be four.

We will use the following observation twice. If a degree-ten vertex $u$ has one neighbor in $X$ and $y\ge24$, its neighborhood contains a matching of size five, using $v$ and that neighbor and a perfect matching in $Y$. If instead $u$ has two neighbors $p,q$ in $X$, it sees seven vertices $F$ in $Y$. Neither $p$ nor $q$ may see a vertex of $F$ when $y\ge24$. For example, given $pw$ with $w\in F$, use $pw,vq$ and three disjoint edges of $F\setminus\{w\}$. The latter exist since at most four pairs are missing, so these six vertices span at least $11>U(6,2)=10$ edges. Again there would be a matching of size five.

Consider the separator size $a$ in $X$.

* If $a=4$, the bound from moving two vertices is at least $11\cdot60/13+44\cdot52/156>64$. If $a=3$, seven vertices span at most three edges, giving at least 64 crossing edges. In the only possible equality case $e=115$, moving one of the other twelve vertices gains at least $(2\cdot48-64)/12>0$ in expectation.
* If $a=2$, write $W$ for the remaining eight vertices. The four odd groups must have sizes $5,1,1,1$, since any other sizes give at most six edges and a cut of size at least 68. Hence $z\le27$, so $y\ge24$. The cut around $W$ has size at least 60. For $e\le113$ moving two outside vertices gives expected size at least $9\cdot60/11+36(e-70)/110>e-51$. At $e=114,115$ some singleton has degree ten. Otherwise the cut has size at least $83-20=63$, and the same expectation is at least $9\cdot63/11+36(e-73)/110>64$. A degree-ten singleton must see both separator vertices, by the observation above and the internal minimum degree one. Neither separator vertex sees any of its seven neighbors in $Y$. Thus each separator degree is at most $1+9+1=11$. The total degree on $X$ is at most $K+20+22\le106$, whereas $e+z-y\ge114+23-28=109$.
* If $a=1$, the three odd groups must have sizes $7,1,1$ to reach $z\ge23$ (sizes $5,3,1$ give at most 22). Each singleton has degree ten and sees the separator vertex and all of $Y$. Matching $v$ to the separator forces $y\le21$. Consequently $z=30,y=21$ and the cut around $X$ is maximum. Inside $X$ the separator has degree nine and the seven vertices of the large group each have degree seven. By the single-vertex move the degree sum on $X$ is at least $18+7\cdot14+20=136$, exceeding $K+60$.
* If $a=0$, the groups have sizes three and seven. Then $z\le24$ and $y\ge27$. A degree-ten vertex of the triple cannot have just one internal neighbor, by the observation. With two internal neighbors each of its partners sees at least seven vertices in $Y$, again contradicting the observation. Thus all three have degree eleven. Each sees both partners and all of $Y$, so its neighborhood has a five-edge matching. This leaves only $e=112$. Now the cut around $X$ has slack $z+y-51\le1$. If the slack is zero, the seven-vertex group spans at least 20 edges, so the degree sum on $X$ is at least $33+4\cdot20=113$. If the slack is one, $z=24$ and the seven-vertex group is complete, giving at least $33+7\cdot11=110$. Both bounds exceed $K+2z\le109$.

This excludes the four profiles. In particular the largest edge count still under consideration at $n=19,r=25$ is 114.

## Passing a degree obstruction through three orders

We give a second, independent use of the order-18 theorem. Here $s$ may exceed the true packing number. Suppose $\nu_3(J)\le s$ and $b(J)>2s$. At a vertex of degree $k$ with a matching of size $j=\lfloor k/2\rfloor$ in its neighborhood, the child after reservation satisfies
$$
 e'=e-k-j,\quad \nu_3'\le s-j,\quad b'>2(s-j),\quad d'\ge d-2.
$$
All four inequalities concern one child. The proof at 19 below does not use the computed lists for 19–21.

In the following arguments, to rule out matching number **at most** $m<\lfloor k/2\rfloor$, we can always use exactly $k-2m+a$ odd groups. If the matching number is smaller, keep its separator of size $a\le m$ and merge triples of odd groups until the count is right. All intergroup edges are still absent. Each group has size at least the smallest positive odd integer at least $k+d-n+1-a$. For quick reference, the total number of vertices left after the separator is $k-a$, and their internal edge count is at most $\binom{2m-2a+1}2$.

### A ceiling on the degrees at 19

**Lemma.** At order 19 the four conditions
$$
 d\ge10,\quad e\ge112,\quad e-s\ge95,\quad e-2s-1\le79
$$
are incompatible with $\nu_3(J)\le s$ and $b(J)>2s$.

**Proof.** A matching covering all but at most one neighbor at any vertex would leave a child with $e'-\nu_3'\ge95-18=77$, contrary to the order-18 theorem. Thus take $m=\lfloor k/2\rfloor-1$ in the odd-group bound. Degrees 17 and 18 are immediately impossible by the minimum degree $k-9$ in the neighborhood.

For degrees 13 through 16 the following table applies the group size lower bound with $d=10$. In each row, the listed separator sizes are the only ones for which the required groups fit. For example, at $k=13$ the first four separator sizes require at least $3\cdot5,4\cdot5,5\cdot3,6\cdot3$ vertices, respectively, all exceeding $13-a$.

| $k$ | $m$ | Possible $a$ | Lower bounds on the cut around the $k-a$ vertices in the same order |
|---:|---:|---|---|
| 13 | 5 | 4, 5 | 84, 80 |
| 14 | 6 | 0, 5, 6 | treated below, 84, 80 |
| 15 | 6 | 6 | 90 |
| 16 | 7 | 7 | 90 |

The cut bounds are $10(k-a)-2\binom{2m-2a+1}2$. At $k=14,a=0$ we have two groups of size seven. Thus $z=e(X)\le42$, where $X$ is the neighborhood. The four outside vertices $Y$ have degree sum $e-14-z+e(Y)$. Since degrees above 14 are already excluded, this sum is at most 56. But $e\ge112$, so equality holds, $e=112$, $z=42$, and $Y$ is independent. Each member of $Y$ sees all of $X$.

We now have two complete seven-vertex groups and five independent vertices adjacent to both. In each group label the vertices modulo seven. For $i=0,\ldots,4$ give independent vertex $i$ the three pairs $\{i-j,i+j\}$ for $j=1,2,3$ in each group. The pair sums $2i$ distinguish the five matchings. The resulting 30 edge-disjoint triangles contradict $s\le112-95=17$.

All degrees are therefore at most 12. The total deficit from 12 is $228-2e\le4$, so a degree-12 vertex exists. Its neighborhood has $m\le5$. For $a=0$ the two groups have sizes five and seven. Each member of the five has degree at most $1+4+6=11$, already costing five units of deficit. For $a=1$ the three odd groups have sizes $3,3,5$. Six vertices have degree at most $1+3+6=10$. For $a=2$, four groups of size at least three cannot fit on ten vertices. For $a=3,4,5$ the cut around the remaining vertices has size at least
$$
 12(12-a)-4-2\binom{11-2a}2,
$$
giving $84,86,80$, respectively. This proves the lemma.

### A maximum degree test at 19

We can lower the minimum degree requirement from ten to eight near the upper edge of the list. Suppose
$$
 d\ge8,\quad e\ge115,\quad e-s\ge95,\quad K=e-2s-1\le75.
$$
We again exclude $\nu_3(J)\le s$ and $b(J)>2s$. Let $k$ now be the **maximum** degree. Since $2e>12\cdot19$, we have $k\ge13$. For any $t$ vertices spanning at most $z$ edges, their total degree is at most $K+2z$. The remaining vertices contribute at most $(19-t)k$. Hence
$$
 155\le 2e-K\le 2z+(19-t)k.
$$

As before a full neighborhood matching is impossible. Use $m=\lfloor k/2\rfloor-1$ at a vertex of degree $k$. Write $X$ for the neighborhood and $Y$ for the other $18-k$ vertices outside the center. For small separators the group sizes alone give a bound on $e(X)$. For larger separators apply the degree inequality to the $t=k-a$ vertices left after removing the separator, with $z=\binom{2m-2a+1}2$. The table gives every separator size that fits the minimum group size condition with internal minimum degree $k-11$.

| $k$ | Small $a$ | Corresponding upper bounds on $e(X)$ | Larger $a$ | Corresponding bounds on $2z+(19-t)k$ |
|---:|---|---|---|---|
| 13 | 0, 1 | 27, 24 | 2, 3, 4, 5 | 146, 137, 136, 143 |
| 14 | 0, 1, 2 | 46, 40, 37 | 3, 4, 5, 6 | 154, 146, 146, 154 |
| 15 | 0 | 30 | 4, 5, 6 | 140, 141, 150 |
| 16 | 0, 1 | 57, 45 | 5, 6, 7 | 148, 150, 160 |
| 17 | none | — | 6, 7 | 142, 153 |
| 18 | 0 | 72 | 7, 8 | 150, 162 |

For instance, for $k=14,a=1$ the three groups on thirteen vertices have size at least three, so the largest edge count comes from $3,3,7$, with at most thirteen additional edges incident with the separator. The two exceptions in the last column are independent sets of sizes nine and ten. Ten independent vertices have cut size at least 80. For nine independent vertices, factor the complete graph on the other ten into nine perfect matchings and assign one to each independent vertex. This gives 45 disjoint triangles in the complete join. Each missing edge destroys at most one, so at least $45-(135-e)=e-90>s$ remain. A factorization is obtained on $\{\infty\}\cup\mathbb Z_9$ by pairing $\infty$ with $i$ and $i-j$ with $i+j$ for $1\le j\le4$ in matching $i$.

For the small separators use $e\le k+e(X)+k(18-k)$ by summing degrees on $Y$. Only $k=14,a=0$ can reach 115 edges. The groups have sizes five and nine, since two sevens give at most 42 edges. We have $e+e(Y)\le116$, so $e(Y)\le1$. The complete graph within each group together with all edges from the five outside vertices to the groups has $46+70=116$ edges. At most $116-e+e(Y)\le2$ of these are missing. The cyclic construction used above on seven vertices works separately on five and nine vertices, with five distinct centers in each group. This gives $5(2+4)=30$ triangles before the missing edges are removed, hence at least 28 afterward, while $s\le116-95=21$. This completes the proof.

### Six simultaneous reservations at 20

Suppose $d=12$, $r\ge23$, $e\ge130$, $e-r\ge107$ and $K=e-2r-1\le85$. A degree-12 vertex with a perfect neighborhood matching gives a child of order 19 with $e'=e-18\ge112$, $s'=r-6$, $e'-s'\ge95$, $d'\ge10$ and $e'-2s'-1=K-6\le79$. The lemma forbids this.

Take a degree-12 vertex and use $m=5$. The internal minimum degree is at least four. For $a=1,2,3$, the required groups need at least $15,12,15$ vertices, respectively, more than $12-a$. For $a=4$ eight vertices span at most three edges, giving a cut of at least 90. For $a=0$ the groups have sizes five and seven. Every member of the five must see the center, the other four members and all seven outside vertices to reach degree twelve. Since $e(X)\le31$, we have $e(Y)\ge47-31=16>U(7,1)$. In a five-group member's neighborhood, match the center to one partner, take two disjoint edges in $Y$ and match the other three partners to the remaining three outside vertices. This is the forbidden perfect matching.

Finally $a=5$ leaves seven independent vertices, giving a cut of size $x\ge84$. If $x=85$, moving one of the thirteen outside vertices gains $(2e-3x)/13>0$ in expectation. If $x=84$, the same expectation is positive. We therefore need $K=85$, whence $e=86+2r\ge132$. The thirteen individual gains have sum $2e-252\ge12$ and each is at most one. At least twelve vertices have gain one. They must form a clique, since moving two nonadjacent ones gains two. Twelve vertices need 66 edges, but outside the cut only $e-84$ edges remain. In fact $2e-252\le13$ already gives $e\le132$. This proves the exclusion.

### Lifting the exclusions to 21

First, at order 20 no pair with $e\ge136$ remains after the preceding arguments. At $e=135$ no remaining minimum degree exceeds ten. At $e=134$ and $r\le25$ the same holds. At $e=132$ and $r\le24$ no minimum degree reaches twelve. These four statements are checked directly against the reduced order-20 list.

Consider the following order-21 profiles.

| $e$ | $r$ | $d$ | Child $(e',s',d'\text{ lower bound})$ after a maximum possible reservation |
|---:|---:|---:|---|
| 154 | 31, 32 | 12 | $(136,r-6,10)$ |
| 154 | 32 | 13 | $(135,26,11)$ |
| 153 | 30, 31 | 13 | $(134,r-6,11)$ |
| 153 | 30, 31 | 14 | $(132,r-7,12)$ |

Each child has $e'-s'\ge96$, so the preceding list would exclude it. It remains to force the reservation.

For $d=13$ take $m=5$ at a minimum vertex. The internal minimum degree is five. For $a=0,\ldots,4$ the minimum group sizes require at least $21,20,25,18,21$ vertices, respectively. For $a=5$ eight independent vertices have cut size at least 104. For $d=14$ the neighborhood of a minimum vertex has minimum degree at least $2\cdot14-21=7$. It therefore has a perfect matching by the elementary matching argument in the [order-18 proof](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/ORDER18.md#a-consequence-above-order-18).

For $d=12$ we have $e=154$, $K\le91$, $m=5$, internal minimum degree at least three and $|Y|=8$. We need $z=e(X)\ge63-28=35$. At $a=0$ the two groups have sizes five and seven, allowing only 31 edges. At $a=1$ three groups of sizes $3,3,5$ allow at most $11+16=27$ edges. At $a=2$ four groups of size at least three cannot fit. At $a=4$ eight vertices span at most three edges and give a cut of size at least 90. Moving one of the other thirteen vertices gives at least $90+(2\cdot61-90)/13>91$ in expectation. At $a=5$ seven independent vertices give at least 84 crossing edges. Moving three of the other fourteen gives at least $11\cdot84/14+66\cdot70/182>91$.

At $a=3$ the remaining nine vertices $W$ span at most ten edges. Five odd groups include a singleton $u$, which must see the three separator vertices and all of $Y$ as well as the center. Thus $u$ has degree twelve. We have $z\le30+10=40$, so $y=e(Y)\ge23$ and $Y$ has a perfect matching. The separator degree sum is at least
$$
 e+z-y-(K+20)\ge154+35-28-111=50.
$$
Since each separator vertex has at most twelve neighbors outside $Y$, their three degrees into $Y$ sum to at least fourteen. Two of them have combined degree into $Y$ greater than eight. Under the involution exchanging the two ends of every matched pair of $Y$, the image of the first neighbor set must meet the second. Match these two separator vertices to opposite ends of that pair, keep the other three matching edges and match the last separator vertex to the center. This gives a perfect matching in the neighborhood of $u$, as required.

## What remains and how to use it

The small end of each remaining interval is especially narrow. The first two edge counts at $r=13$ are 99 and 100 at order 19, and 109 and 110 at order 20. At order 21 only 121 and 122 survive at $r=15$. In each pair the leave has one of two consecutive sizes. Any uniform improvement of the [three-witness argument](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/TWELVE.md) from $T_n-23$ to $T_n-25$ at 19 and 20 would remove both low layers at once.

There is a direct way to use the lists at the next order. Suppose a vertex of degree $k$ admits a neighborhood matching of size $j=\lfloor k/2\rfloor$. If $e-r-k>T_{n-1}$, its child has
$$
 E=e-k-j,\qquad r'\le r-j,\qquad E-r'>T_{n-1}.
$$
In a counterexample its internal cost must exceed $2(r-j)$, since restoring the matching and the center costs at most $2j$. Thus some **actual** packing size $r'\le r-j$ at edge count $E$ must occur on the preceding open list. Checking only $r'=r-j$ would be invalid.

### A joint test at a minimum and a maximum vertex

Write $H=\Delta(J)$. For a set of $t$ vertices spanning at most $z$ edges, the previous cut argument improves to
$$
 x\ge\max(0,td-2z,2e-(n-t)H-2z).
$$
The last term uses the degree sum outside the set. Use this same lower bound in the expectation for moving vertices. If the set is a whole neighborhood of size $k$, summing degrees on its exterior also gives $e-k-z\le(n-1-k)H$.

The nine-matchings argument has a general form. Put $R=n-t$ and
$$
 P=\min(t,R-1+(R\bmod2))\lfloor R/2\rfloor .
$$
Factor the complete graph on the outside vertices into near-perfect matchings for odd $R$ and perfect matchings for even $R$. For odd $R$ use the pairs $i-j,i+j$ modulo $R$ for each $i$ and $1\le j\le\lfloor R/2\rfloor$. For even $R$ adjoin a vertex paired to $i$ in the construction on $R-1$ vertices. Assign distinct matchings to distinct vertices of the set until one supply runs out. In the complete join these give $P$ edge-disjoint triangles. At most $\binom R2+tR-e+z$ relevant edges are missing. It follows that
$$
 z\ge e-r-\binom R2-tR+P .
$$

The [second verifier](check_dense_links.cjs) uses a common value of $H$ at the two degrees $d,H$. At either degree $k$ it permits a full reservation whenever the child is outside the density hypothesis or survives the preceding list test, with minimum degree at least $d-2$ and at most $d$ if $k>d$. Otherwise it applies the odd-group test with $m=\lfloor k/2\rfloor-1$ and all the preceding bounds for each $t$. If $k<2$ the empty reservation is automatic. The test needs at least one common $H$ from $\lceil2e/n\rceil$ to $n-1$. The list at order 18 is empty. We finish each order before using it at the next.

| Order | Pairs left | Profiles left | Largest remaining $e$ |
|---:|---:|---:|---:|
| 19 | 91 | 532 | 115 |
| 20 | 177 | 1,339 | 135 |
| 21 | 241 | 2,184 | 153 |

The resulting 509 pairs and 4,055 profiles are arithmetic possibilities. A profile need not have any graph realizing it.

## What the verifier checks

For the degree test the function `solve` computes a set of possible degrees for each state. It uses the average balanced cut, the inequality $e\le\lfloor n^2/4\rfloor+2s$ from an edge-and-triangle partition, and the [dense leave bounds](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/VENTANA20.md). For the last of these set $M=\lfloor(n-1)^2/4\rfloor$. If $e-3s\ge M+1$ at $n\ge16$, the bound is $s+1$ at equality and $s$ above. These estimates are valid with an upper bound $s$ on the true packing number. When the state itself has $e-s>T_n$, the proved orders through 18 and the stated small-packing leave ranges may also give $b\le2s$. All calls use $s\le\lfloor e/3\rfloor$ after truncation, and any negative integer $B$ can be replaced by $-1$.

At degree $k$, let $g$ be the guaranteed matching size from the odd groups, starting at $\min(\lfloor k/2\rfloor,\max(0,k+d-n))$ by the minimum degree in the neighborhood. For each $j$ up to the possible maximum, deleting the center and $j$ matching edges gives parameters
$$
 (n-1,e-k-j,s-j,B-\lfloor k/2\rfloor-j+\mathbf1_{2j=k,\ j\ {\rm odd}}).
$$
The parity saving holds because splitting an odd number of matched pairs into equal sides forces a crossing pair or a cheaper placement of the center. The minimum degree of the child is at least $\max(0,d-1-\mathbf1_{j>0})$, at most the average degree, and at most $d$ if $k>d$. For an edge to a minimum vertex the last bound improves to $d-1$. On a triangle through that edge, for $j>0$ we may insist on $d-2$ by covering the minimum vertex. These are the [degree restrictions](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/DEGREE-SUPPORT.md).

For a fixed child degree set $D'$, the outside, uncovered and covered groups have sizes $n-1-k,k-2j,2j$, and original degrees in $D',D'+1,D'+2$ intersected with the current set. At a minimum center apply the additional restrictions on its neighbors just described. Require the remaining sum $2e-k$ between the two extreme group sums, and some group allowing $d$ when $k>d$. Require this test for every $j\le g$ and for some possible maximum $m\ge g$. At $j=m$ also require that the neighbor sum can be at most $K+2U(k,m)$, using both the neighbor minima and the outside maximum. Delete unsupported degrees to stability.

For the interval test, `refine` starts from these degree sets. Below order 17 it keeps the full interval from zero to half the degree rounded down. From order 17 up it applies the [loss lemma and common-child conditions](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/ORDER18.md#tracking-both-ends-through-a-deletion). In particular a covered neighbor can lose **two** vertices from its own neighborhood and at most $j-1$ further matching edges. Its matching number may drop by $j+1$. The four role bits 1, 2, 4 and 8 represent a nonneighbor, an isolated neighbor, an exposed nonisolated neighbor and a covered neighbor, respectively. One fixed maximum matching is used for the group sizes, while the separate tests of possible roles may exchange edges as in the order-18 proof.

All comparisons use integer arithmetic, or floors and ceilings of small integer quotients. The numerators are below $2^{24}$ in absolute value and the positive denominators below $2^{16}$. Thus a noninteger quotient is separated from the nearest integer by much more than the rounding error of binary64 division. The degree masks use at most 21 bits. The state keys are mixed-radix encodings with radices 256, 80, 24 and 128 for $e,s,d+1,B+1$ respectively. They fit exactly in binary64.

## Reproduction

Use Node.js and a separate checkout of the [pinned base](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research). Set BASE to that checkout's `ongoing-research` directory. Run from the directory of this note.

~~~sh
node check_19_21.cjs "$BASE"
node check_dense_links.cjs
~~~

The base supplies the order-11 table, the 152 bounds in the order-13 boundary, and the four tables of earlier results at 13–16. The other inputs are the same seven local tables of bounds at 14 and 15 used in the [order-18 reduction](https://github.com/jtraverso/tuza-bipartization/blob/808c398c19c29c567ffff6145571c32cf26b0a3b/ongoing-research/ORDER18-REMAINING.md). The two rejected cases at $(e,d)=(51,5),(50,5)$ are omitted from their respective tables. The unverified 139 proposals at order 14 are not used. The check binds these inputs by a normalized digest and compares the complete list. It does not repeat earlier graph searches. The new computation works on integer parameters and odd group sizes. The arguments at minimum degree ten are written proofs. This is not a Lean formalization or a new Certo certificate.
