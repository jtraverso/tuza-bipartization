# Separating the complement at order eighteen

**Theorem.** Let $98\le e\le100$ and let $J$ be a simple graph of order 18 with $e$ edges and minimum degree $\delta\ge e-90$. If $\delta\ge10$, then $J$ has a cut of size at least $e-42$ or 22 edge-disjoint triangles. At the lower minimum degrees the same conclusion holds except possibly for the large separating sets described at the end.

Set $C=e-43$, and suppose all cuts have size at most $C$. Write $H=\overline J$. We use the [two-free-vertex proof](FREE-PAIR.md) and [parity bound](CUT-PARITY.md). Together they handle perfect matchings except at $e=98,\delta=8$. There the sum of degrees in a lightest pair is at most 21. A degree-eight endpoint has loss $L(8)=8$. If its partner has degree nine through thirteen, the loss sum is less than 14. Two eights have loss 16, leaving a mean deficit at most $1/7$, less than the parity penalty $3/7$ for two even free degrees at odd ceiling 55. Other pairs work as before.

## One or two almost universal vertices

Suppose $H$ has a maximum matching with eight pairs and exposed vertices $u,v$. We treat two situations:

* $u$ is universal in $J$.
* $u$ has just one nonneighbor $q$ in $J$, and $q$ is paired with a vertex of degree at least 14 in $J$.

Free a lightest matched pair $x,y$ of degree sum $D$. Then $D\le21$ because $8D\le2e-16-\delta$. In the second situation the pair containing $q$ has sum at least 22, so it stays intact. Use $\{u,v\}$ as the eighth block with the seven intact pairs. Split the blocks evenly, with $u,v$ on the plus side. The original cut on these blocks contributes $4(e-1-D)/7$ in expectation.

For $z=x,y$ let $B_z$ be its number of neighbors on the plus side. After placing these vertices we may also flip $u$. If $j$ of the two vertices are placed on the plus side, the gain from flipping a universal $u$ is $2j-1$. If $q$ exists, it is $2j$ when $q$ is on the minus side and $2j-2$ otherwise. These formulas count only the edges incident with $u$.

When $q$ exists the gain after optimization is at least $2j$ times the indicator $I$ that $q$ is on the minus side. Thus we can add to the original cut, for each free vertex of degree $d$, at least
$$
 \max(B_z,d-B_z+2I)= I+\max(B_z-I,d-(B_z-I)).
$$
Here $B_z-I$ is the sum of four block counts with one unit transferred from the $u,v$ block to the block containing $q$. The absolute imbalance has the same expectation when we condition on the first block being plus, by reversal. Thus the lower bound in (1) of the two-free-vertex proof applies with $e-1$ instead of $e$ and an additional $8/7$ from the two indicators. This is better than the perfect-matching estimate by $4/7$. At $e=98,99,100$ the losses in the two free degrees sum to at most $16,8,8$, respectively, giving a strict contradiction in each case.

For universal $u$, the gain is at least $j$, with an extra unit for $j=2$. Thus each free vertex can contribute at least
$$
 f_z=\max(B_z,d-B_z+1).
$$
For $d=8,9,10,11,12,13$ respective lower bounds for $\mathbb E f_z$ are
$$
 5,\quad5,\quad6,\quad6+3/7,\quad7,\quad7.
$$
All except 11 follow from integrality. For 11, $f_z=6+|B_z-6|$. The first block count is one or two. Given this count, balancing the seven other counts minimizes the expectation of this convex function of a three-position sum. With first count two we have five ones and two twos among the other counts. The probability of selecting both or neither of the twos is $15/35=3/7$. With first count one, $\mathbb E B_z=1+30/7$, so the mean absolute deviation is at least $5/7$.

Equivalently the upper bounds for $8d-14\mathbb E f_z$ are $-6,2,-4,-2,-2,6$. The sum must be at least $6,0,-6$ at the three successive edge counts under our cut ceiling. Since $D\le21$, the only possibilities are $9+9,9+11,9+12$ at 99 and $10+11$ at 100.

For degree nine, $f_z=5+|B_z-5|$. For $9+9$ the needed excess over ten is more than $2/7$. Pointwise either one contribution exceeds five or both equal five, in which case both vertices may be placed on the plus side and the extra unit gained. For $9+11$ or $9+12$, equality is needed in both bounds. The nine can then always be placed on the plus side. The other can join it with positive probability since $\mathbb E B_z\le2+3(d-2)/7<(d+1)/2$. This gives the extra unit.

For $10+11$ equality requires $B_x\in\{5,6\}$ at degree ten. Since $\mathbb E B_x\le2+24/7$, we have $\Pr(B_x=5)\ge4/7$. At degree eleven $\mathbb E|B_y-6|=3/7$, so $\Pr(B_y>6)\le3/7$. Both can therefore be put on the plus side simultaneously with positive probability. Again we gain the extra unit.

## The component cut

Use the Gallai–Edmonds decomposition in its [standard matching form, Theorem 3.1](https://web.eecs.umich.edu/~pettie/matching/Cheriyan-matrix-mult-algs-for-Edmonds-Galai-decomp.pdf#page=7). For the set $A$ of neighbors of exposable vertices outside the exposable set, write $a=|A|$, $m=18-a$. Then $H-A$ has $a$ plus the matching deficiency in odd components, at least $a+2$. They are factor-critical, so any one vertex of each may be left out of an internal matching. Even components have perfect matchings. Each maximum matching sends $A$ to distinct odd components, and any odd component may be left untargeted by such a matching. In particular $a\le8$.

If some union of components has size $5\le y\le m-5$, put it opposite all other components and place $A$ by fair independent signs. The mean is at least
$$
 y(m-y)+(a\delta-\tbinom a2)/2.
$$
For $a\le4$ this exceeds $C$ by substitution of $\delta\ge e-90$ and $y(m-y)\ge5(13-a)$. For $a=5$, use a union of size six or seven. There are at least seven odd components on thirteen vertices. If at least six are singletons we are done. Otherwise there is a component of size three or five and enough singletons to reach six or seven. Indeed there are at least four singletons, and with fewer than six the largest odd component has size at most five. The displayed mean now also exceeds $C$.

Suppose $a\le4$ and there is no such union. A component $P$ has size at least $m-4$, since otherwise all sizes are at most four and one can accumulate five to eight vertices. Write $S$ for the remaining vertices outside $A\cup P$, with $s=|S|\le4$. Necessarily $s\ge a+1$. All $S,P$ pairs are edges of $J$.

### Four vertices outside the large component

The same mean at $s=4$ is $56+a(\delta-8)/2-a(a-1)/4$. This suffices except possibly at $a=0,1$ or $e=98$ with $a=3$.

For $a=0,1$ put two random vertices of $P$ with $S$ and assign $A$ by a fair sign. Let $p=14-a$ and $D_A$ count the edges touching $A$. The expectation is at least
$$
 4(p-2)+\frac{4(p-2)}{p(p-1)}(e-4p-6-D_A)+D_A/2 .
$$
At $a=0$ the only additional need is $e=100$. At $a=1$ it is also $e=100$, where $D_A\ge10$. Substitution gives more than 57 in each instance.

At $a=3$ all four vertices of $S$ are singletons in $H-A$ and the deficiency is two. If one has no neighbor in $H$, invoke the universal case. Otherwise there are at most eight edges of $J$ between $A,S$. Split $A$ uniformly one against two. Its additional mean contribution is at least $3\cdot8/2-e(J[A])/3\ge11$, giving 55. Equality would require all six placements to agree. Comparing each placement and its reversal shows that every vertex of $A$ sees equally many vertices in $P$ and $S$ (the three sign vectors with a single plus span three-space). Thus there would be at least $(24-6)/2=9$ edges to $S$, a contradiction.

### Three or fewer vertices

When $s=3,a=0$, the fifteen vertices of $P$ have seven matched pairs in $H$ and one singleton. Place two uniform pairs with $S$. Edges within $P$ cross with probability at least $10/21$, including those incident with the singleton. The mean is at least $33+10(e-48)/21>C$.

When $s=3,a=1$, all three vertices of $S$ are singletons in $H-A$ and the deficiency is two. Unless there is a universal vertex, the one vertex of $A$ has all its $J$-neighbors in $P$. Put $A$ with $S$ and two uniform pairs from the seven in $P$. With $d$ the degree at $A$, the mean is at least $30+10(e-45-d)/21+5d/7>C$.

When $s=3,a=2$, the three singletons in $S$ and $P$ are the four odd components. Unless the universal case applies, there are at most three $J$-edges from $S$ to $A$. In case of three, each singleton has exactly one neighbor in $H$. A maximum matching leaving $P$ untargeted pairs both vertices of $A$ with singletons, so the remaining singleton satisfies the almost universal case. We may assume there are at most two such $J$-edges. Put $c=e_J(A,P)$ and $b=e(J[P])$. Then
$$
 c\ge2\delta-4,\qquad b+c\ge e-45,\qquad b\le e-42-(2\delta-1).
$$
Take a vertex of minimum internal degree $k$ in $J[P]$. We have $k\le\lfloor2b/13\rfloor\le6$. Leave it out of an internal matching of six pairs in $H[P]$. Place one random pair with $A\cup S$ opposite the other eleven vertices. The mean is at least
$$
 33+(b-k)/3+k/6+5c/6
 \ge33+(e-45)/3+(\delta-2)-1>C .
$$

For $s=1$ the singleton is universal. For $s=2$ and $a=0$ there are two universal vertices. For $s=2,a=1$ there are two singletons. Unless one is universal, both have the same unique neighbor in $H$. Match that neighbor to one of them and leave the other and one vertex of $P$ exposed. This completes all the small-separator cases.

## Large separating sets

For $a\ge6$ at most $(17-\delta)a$ edges of $H$ touch $A$. Its other $18-a$ vertices occupy at least $a+2$ components, spanning at most $\binom{17-2a}2$ edges in total. At minimum degree ten this gives at most 52 edges for $a=6,7$, too few.

At $a=8$ the remaining ten vertices form a clique $K$ in $J$. Let $h$ count missing edges within $A$. Since every edge of $H$ touches $A$, we have $h\le56-(153-e)\le3$ at minimum degree ten. Each vertex of $A$ sees at least three vertices of $K$. We show how to reserve mixed triangles whose bases in $K$ lie within either a three-edge star or a matching of size three.

The ten-clique supports thirteen triangles leaving exactly such a star and a disjoint three-edge matching. Split it into six and four vertices. Use four perfect matchings of the six with distinct anchors among the four, as in the [eleven-clique construction](FREE-PAIR.md), and take one triangle within the four. Relabel the leave as needed. On $A$ we may pack eight triangles in the complete graph leaving a perfect matching, by deleting a point of the affine plane of order three. Put one missing edge in the leave if possible. We retain at least $8-\max(0,h-1)$ triangles.

For $h\le2$ two mixed triangles suffice. Some vertex of $K$ sees two vertices of $A$ by counting incidences. These have distinct representatives among their other neighbors in $K$, so two star edges work.

When $h=3$ we need three mixed triangles. Suppose no three-edge star works. For every vertex of $K$ with at least three neighbors in $A$, all these neighbors must have the same three-element neighborhood in $K$ by Hall's theorem, since each remaining list has size at least two. Consequently every vertex of $A$ with at least four neighbors in $K$ sees only vertices with at most two neighbors in $A$. At least three such vertices of $A$ exist, namely three endpoints of missing edges, since each missing edge raises the required crossing degree at both ends. Choose three. Each has at least four choices and their union has size at least six by incidence counting. Hall's theorem with two copies of each vertex gives three disjoint pairs, as desired. The resulting packing has at least 22 triangles.

This proves the theorem. For smaller minimum degrees the remaining large-separator possibilities have $a=6,7,8$. No order-14 searches are used in these arguments.
