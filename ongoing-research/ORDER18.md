# A bipartization bound at order 18

**Theorem.** If a simple graph $J$ has 18 vertices and $e(J)-\nu_3(J)\ge77$, then $b(J)\le2\nu_3(J)$.

The previous reduction leaves [25 minimum-degree profiles](order18-gap.txt). Write $e=e(J)$, $r=\nu_3(J)$ and $d=\delta(J)$. A counterexample would have $e-r\ge77$ and $b(J)>2r$. Here $b(J)$ counts the fewest internal edges in any bipartition. The earlier [degree argument](DEGREE-SUPPORT.md) supplies the inputs. The following restrictions work at arbitrary orders.

## Missing pairs on the other side of a neighborhood

Assume more generally that $b(J)>B$ for an integer $B$, so every cut has size at most $K=e-B-1$. Write $m(v)$ for the matching number of the graph on the neighbors of $v$. Fix $v$ of degree $k$ and set
$$
 X=N(v),\quad Y=V(J)\setminus (X\cup\{v\}),\quad L=|Y|=n-1-k.
$$
Let $z,y$ count edges inside $X,Y$, respectively. The cut around $X$ and the sum of degrees there give
$$
 z+y\ge B+1,\qquad S_X=e+z-y\le K+2z.
$$
Write $U(t,h)$ for the [upper bound](DEGREE-SUPPORT.md#2-keeping-the-possible-degrees-throughout-the-induction) on the number of edges on $t$ vertices with matching number at most $h$,
$$
 U(t,h)=\min\left\{\binom t2,\max\left(\binom{2h+1}2,\binom h2+h(t-h)\right)\right\}.
$$

Take $u\in X$ of degree $\ell$ with $i$ common neighbors with $v$. Its $t=\ell-1-i$ neighbors in $Y$ support a matching of size at most $h=m(u)-\mathbf1_{i>0}$. Indeed, when $i>0$, the edge from $v$ to a common neighbor extends any such matching in the neighborhood of $u$. Consequently the number $f$ of missing pairs in $Y$ satisfies
$$
 \binom t2-U(t,h)\le f=\binom L2-e-z+S_X
 \le \binom L2+z-B-1,\qquad z\le U(k,m(v)).
$$
This tests the two ends of an edge together. The same $i$ must work in both directions.

For the numerical applications we use the [neighborhood bounds](order18-links.txt). Each line starts with $r,e,d$. For each possible degree $k$ the four entries after the colon give a lower and an upper bound on $m(v)$, an upper bound when $v$ has a neighbor of degree $d$, and an upper bound when such an edge belongs to a triangle. An X excludes the condition. To get the lower bound use the earlier neighborhood matching estimate. To get the three upper bounds apply [the reservation lemma](DEGREE-SUPPORT.md#1-what-a-reservation-forces-at-the-other-vertices) for each $j$ from zero through $\lfloor k/2\rfloor$. The first impossible reservation gives the upper bound $j-1$. Require a child minimum below $d$ for the third entry, and exactly $d-2$ for the fourth when $j>0$. This uses the fact that a matching of any feasible positive size can cover any specified nonisolated vertex of the neighborhood.

## Tracking both ends through a deletion

Here is the part of the argument that passes from one order to the next. Suppose $\nu_3(J)\le s$. Give a vertex $v$ the pair $(k,m)$ where $k=d_J(v)$ and $m=m(v)$. Fix a maximum matching $P$ on $X$ and reserve any $j$ of its edges, $0\le j\le m$. Delete $v$ and the $j$ edges. The child parameters are
$$
 n'=n-1,\quad e'=e-k-j,\quad s'=s-j,\quad
 B'=B-\lfloor k/2\rfloor-j+\mathbf1_{\{k=2j,\ j\text{ odd}\}}.
$$
Indeed a child packing extends by the reserved triangles. For a cut we can restore the edges and place $v$ on the cheaper side. When $k=2j$ with $j$ odd, either the cheaper side saves one or some restored edge crosses. The minimum degree $u$ in the child lies between $\max(0,d-1-\mathbf1_{j>0})$ and $\lfloor 2e'/(n-1)\rfloor$, with the additional bound $u\le d$ if $k>d$.

**Loss lemma.** Let $w\ne v$ have pair $(\ell,M)$ and write $M'$ for its neighborhood matching number in the child. We always have $M'\le M$. The following bounds hold simultaneously for one reservation.

| Position of $w$ | Degree drop | Upper bound on $M-M'$ |
|---|---:|---:|
| Outside $X$ | 0 | $j$ |
| Isolated in $J[X]$ | 1 | 0 |
| Nonisolated in $J[X]$, not covered by the reservation | 1 | $j+1$ |
| Covered by the reservation | 2 | $j+1$ |

**Proof.** Keep a fixed maximum matching in the neighborhood of $w$. Outside $X$ only the deleted edges can affect it. For an isolated neighbor, $v$ is isolated in the neighborhood of $w$, and no reserved edge lies there. For any other uncovered neighbor, $v$ costs at most one matching edge and the deletions cost at most $j$ more. For a covered neighbor $w$, let $wx$ be the reserved edge. The two vertices $v,x$ can cost two matching edges, but $wx$ itself is not in the neighborhood graph of $w$. Only $j-1$ further edges were deleted. This gives the last entry.

The distinction between an edge of the graph and a vertex of a neighborhood matters here. The two lost vertices need not be paired to each other.

### How to use the lemma

Suppose a child allows a neighborhood matching interval $[g,h]$ at degree $\ell'$. With degree drop $a$ and loss bound $c$ from the table we must have
$$
 \ell'=\ell-a,\qquad g\le M\le h+c.
$$
An absent degree never passes. We impose three necessary conditions.

1. **Choice of reservation.** For each $j$ check this inequality for at least one child minimum. A vertex covered by $P$ can be covered for any $j>0$ and left out for any $j<m$. Require both tests when both are possible. A nonisolated neighbor left out of $P$ also admits a different maximum matching covering it, by exchanging one edge. Thus it must pass the covered tests as well as all the uncovered tests.
2. **Reversing an edge.** The relation of being outside, being adjacent without a common neighbor, or being adjacent with a common neighbor is symmetric. Require the corresponding test also with the vertices interchanged. In the last case the reverse test only needs the possibility of covering the specified vertex. For a triangle edge the common-neighbor count satisfies
$$
 \max(1,k+\ell-n)\le i\le
 \min(k-1,\ell-1,U(k,m)-m+1,U(\ell,M)-M+1).
$$
Indeed the $i$ incident edges in $J[X]$ use at most one edge of $P$, leaving at least $m-1$ other edges. Apply the same count at $w$. The missing-pair test above is weakest at the largest allowed $i$, since $\binom t2-U(t,h)$ is nondecreasing in $t$ for fixed $h$. For example, this follows by taking the positive part of the minimum of $\binom t2-\binom{2h+1}2$ and $\binom{t-h}2$ for $t\ge h$, with zero below $h$. For an edge without a triangle use $i=0$, requiring $k+\ell\le n$.
3. **A common child.** For each $j$ fix a single possible child minimum. Split the other vertices into the $L$ outside vertices, the $k-2m$ neighbors missed by $P$, the $2(m-j)$ endpoints of unreserved edges of $P$, and the $2j$ reserved endpoints. Each nonempty group needs a possible degree passing the corresponding test for this child. If $k>d$, some group must allow $d$. The sum $2e-k$ must lie between the sums formed with the group minima and maxima. Also, the neighbor sum is at most $K+2U(k,m)$. It must be at least both the sum of the neighbor minima with multiplicities and $2e-k$ minus the upper bound on the outside sum. For every $j$ some common child must pass all these tests.

Start with the [earlier degree support](DEGREE-SUPPORT.md#2-keeping-the-possible-degrees-throughout-the-induction). At order 15 allow the full matching interval $[0,\lfloor k/2\rfloor]$ for each surviving degree. At larger orders keep $m$ between the earlier matching lower bound and $\min(s,\lfloor k/2\rfloor)$. Discard a pair if some $j\le m$ has no surviving child, or if $U(k,m)+\binom L2\le B$. Apply the three conditions repeatedly, deleting failing pairs. If degree $d$ disappears, there is no counterexample. Otherwise pass up the interval between the smallest and largest surviving matching numbers for each degree.

This induction is valid even if some integers inside a reported interval cannot occur. The actual pair at every vertex survives initially by the child bounds. If all actual pairs are still available, the choices furnished by the graph pass the three conditions, so no actual pair is the first one removed. The tests involve only individual degree and matching bounds. They never list graphs, matchings or degree sequences.

### A direct inequality for a whole range of degrees

Suppose $k>2m$. If the child at $j=m$ has minimum degree at least $u_0$, every neighbor had degree at least $u_0+1$, and every endpoint of $P$ had degree at least $u_0+2$. Raise these two lower bounds to $p\le q$, respectively, whenever the degree restrictions allow that improvement.

A Gallai–Edmonds separator of size $a\le m$ in $J[X]$ leaves $k-2m+a$ odd components and possibly an even part. Among the $k-a$ remaining vertices at least $2m-a$ were covered by $P$. Concentrating all excess vertices in one odd component gives at most $\binom{2m-2a+1}2$ internal edges, by convexity. The cut around those $k-a$ vertices therefore gives
$$
 K\ge (k-a)p+(2m-a)(q-p)-2\binom{2m-2a+1}2 .
$$
In particular one always has
$$
 K\ge\min\{kp+2m(q-p)-2\binom{2m+1}2,\ (k-m)p+m(q-p)\},
$$
since the expression is concave in $a$. This eliminates a range of parameters without listing any separators. For example, with $q=p\ge4m+2$ this simplifies to
$
 \boxed{K\ge(k-m)p.}
$
This applies at every order. In particular, if $k>4$, $m\le2$ and all neighbors have degree at least ten, a cut of size at least $10(k-2)$ is forced. The estimate is useful even when the cut around the entire neighborhood is too small.

One can first exclude small $a$ using $S_X\le K+2z$ and
$$
 z\le\binom k2-\binom{k-a}2+\binom{2m-2a+1}2 .
$$

## The four remaining profiles

At order 18 the [interval transfer](check_link_transfer.py) gives the following reduction. We use $s=r$ and $B=2r$.

| $r$ | Input profiles | Excluded by the transfer | Remaining $(e,d)$ |
|---:|---:|---:|---|
| 18 | 8 | 8 | None |
| 19 | 11 | 10 | $(96,10)$ |
| 20 | 6 | 3 | $(97,8),(97,9),(97,10)$ |

### Minimum degree eight

Here $K=56$. At any vertex of degree eight the matching number is two. The child after reserving both edges has $(n',e',s',B')=(17,87,18,34)$ and cannot have minimum six or seven. Therefore every neighbor originally had degree at least nine. Degree nine is absent, so $p=q=10$.

The boxed inequality gives $K\ge(8-2)10=60$, a contradiction.

### Minimum degree nine

Again $K=56$. At a minimum vertex $v$ we have $k=9$, $m=3$ and $z\ge13$. Degree ten has neighborhood matching number at most four.

If $a=3$, six independent vertices have a cut of size $x\ge54$. Move two of the other twelve vertices, chosen uniformly, to their side. The expected cut is
$$
 \frac56 x+\frac{20}{66}(97-x)\ge45+\frac{20}{66}\cdot43>56.
$$
Indeed an old crossing edge survives with probability $5/6$ and exactly 20 of the 66 choices separate the ends of an edge among the twelve. If $a=2$, the cut inequality gives $K\ge7\cdot9-6=57$.

For $a=1$, four odd components on eight vertices include a singleton, and $z\le18$. Thus $y\ge23$ and $f\le5$. A singleton has $i=0$ or $1$. At $i=0$ its degree is nine and it sees all of $Y$, forcing $y\le U(8,3)=21$. At $i=1$ it has degree nine or ten. The missing-pair inequality requires at least $\binom72-U(7,2)=10$ or $\binom82-U(8,3)=7$ missing pairs, respectively.

Only $a=0$ remains. The three odd components must include a singleton, since three triples give at most nine edges. The singleton sees all eight vertices in $Y$ and has degree nine, so $J[Y]$ has matching number at most three. Both $z$ and $y$ are at most 21 and their sum is at least 41. Thus $X$ has a seven-vertex component and two singletons. Indeed without a component of size seven, parts of size at most five with total size nine give at most $\binom52+\binom42=16$ edges. In $Y$ the matching number is exactly three since $U(8,2)=13$. A separator of size one, two or three allows at most 17, 16 or 18 edges, respectively. Hence $Y$ also has a seven-vertex component and one singleton. That singleton must see all of $X$ to have degree nine.

Pair the seven-vertex component of $X$ with $v$ and the singleton of $Y$. Pair the seven-vertex component of $Y$ with both singletons of $X$. The resulting two disjoint sets of nine vertices miss in total at most
$$
 2+(21-z)+(21-y)\le3
$$
internal pairs. Each complete graph on nine vertices decomposes into twelve triangles. For instance, take the lines on $\mathbb F_3^2$, where each pair determines exactly one line. Deleting a missing pair costs at most one triangle. We obtain at least $24-3=21$ edge-disjoint triangles, contradicting $r=20$.

### Minimum degree ten

For both remaining profiles with $d=10$, we have $m(v)=4$ at degree ten, $K\le58$ and $B\ge36$. Choose such a vertex. Then $z\ge21$ and each vertex in $X$ has at least two neighbors there. By Gallai–Edmonds a separator of size $a\le4$ leaves $2+a$ odd components. With $a=4,3,2$, the remaining $10-a$ vertices span at most $0,3,10$ edges respectively. The cuts around these sets have sizes at least $60,64,60$, all impossible.

If $a=1$, each odd component has at least three vertices. The three triples and the separator allow at most $9+9=18$ edges. If $a=0$, both odd components have size at least three. Only sizes three and seven allow $z\ge21$, since two fives allow 20 and two triples with four vertices left allow at most 12.

The triple is complete. Each member sees $v$, its two partners and all seven vertices of $Y$, and so has degree ten. As $z\le24$, we have $y\ge13>U(7,2)=11$. In the neighborhood of a triple member take a three-edge matching in $Y$, match its uncovered vertex to one partner, and match the other partner to $v$. This contradicts the bound of four. The argument also works directly for the two other input profiles of minimum degree ten, using the neighborhood bounds above.

This exhausts the [25 profiles](order18-gap.txt). Combined with the earlier reduction, it proves the theorem.

## A consequence above order 18

The last loss estimate can be used in the other direction. Here is a sufficient condition on the original graph for applying the order-18 theorem repeatedly, without any further numerical checks.

**Proposition.** In a graph of order $n>18$ choose $t=n-18$ distinct vertices in order, $v_1,\ldots,v_t$. Let $H_i$ be the graph induced after removing the first $i-1$ vertices, with all remaining edges still present. Put $X_i=N_{H_i}(v_i)$ and $k_i=|X_i|$. Assume
$$
 \sum_i k_i\le e(J)-\nu_3(J)-77 .
$$
Define $A_i$ as the number of earlier vertices adjacent to $v_i$ and to at least one member of $X_i$. Define $D_i$ as the largest, over $x\in X_i$, of the number of earlier vertices adjacent to $x$ and to another member of $X_i$. Suppose that whenever $k_i\ge2$,
$$
 \delta(J[X_i])\ge \left\lfloor\frac{k_i+A_i}{2}\right\rfloor+D_i .
$$
Then $b(J)\le2\nu_3(J)$.

**Proof.** At step $i$ we also lack the edges reserved at earlier steps. At most $A_i$ vertices have disappeared from the current neighborhood of $v_i$, since each earlier matching can use at most one edge at $v_i$. Write $a$ for the actual loss. At each surviving neighbor the earlier matchings have removed at most $D_i$ edges inside that neighborhood. If at least two neighbors survive, the internal minimum degree of their graph is at least
$$
 \left\lfloor\frac{k_i+A_i}{2}\right\rfloor+D_i-a-D_i
 \ge\left\lfloor\frac{k_i-a}{2}\right\rfloor .
$$
A graph on $h$ vertices of minimum degree at least $\lfloor h/2\rfloor$ has a matching of that size. Otherwise two uncovered vertices of a maximum matching have combined degree at least $2\lfloor h/2\rfloor$, yet they send at most two edges to each matched pair by the absence of an augmenting path. The unmatched vertices form an independent set, giving a contradiction.

Reserve such a matching of size $j_i=\lfloor(k_i-a)/2\rfloor$ and remove $v_i$ and the reserved edges. For a neighborhood of size at most one take the empty matching. Write $R=\sum_i j_i$ and let $H$ be the final graph of order 18. Restoring the steps in reverse gives
$$
 \nu_3(H)+R\le\nu_3(J),\qquad b(J)\le b(H)+2R .
$$
Indeed the matching pays for the incident edges of the restored vertex on the cheaper side, and restoring the matching itself costs at most as much again. Also $e(H)\ge e(J)-\sum_i k_i-R$, so $e(H)-\nu_3(H)\ge77$. The order-18 theorem applies.

For example, at order 19 the original density hypothesis gives $e-r\ge86$. Thus every vertex of degree at most nine in a counterexample must have neighborhood matching number strictly below half its degree rounded down. Indeed with one vertex to remove, a matching of that size suffices directly in the proof. More generally, at any order the degree hypothesis simplifies to $\delta(J[X_i])\ge\lfloor k_i/2\rfloor$ when the chosen vertices are independent and their neighborhoods intersect pairwise in at most one vertex. In fact the edge budget is automatic under the original density hypothesis whenever
$
 k_i\le\left\lfloor\frac{n+17}{4}\right\rfloor\quad\text{for every }i.
$
To see this, $e-r\ge\lfloor n(n-1)/4\rfloor+1$ and
$
 \sum_i k_i\le\left\lfloor\frac{(n-18)(n+17)}4\right\rfloor
 \le \left\lfloor\frac{n(n-1)}4\right\rfloor-76.
$
In particular the same sufficient condition with $k_i\le9$ works throughout orders 19 to 49. The proposition does not assert that every graph admits such an ordering.

## Reproduction and scope

Use the same [pinned base directory](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) as in the [previous verification](ORDER18-REMAINING.md#reproduction). Set BASE to the absolute path of that directory in a separate checkout. Run from the directory containing this note with Python 3 and assertions enabled.

~~~sh
python -B check_link_bounds.py "$BASE"
python -B check_link_transfer.py "$BASE"
~~~

The [first check](check_link_bounds.py) reproduces the local table, including the independent inputs for the degree-ten argument. The [second check](check_link_transfer.py) computes intervals directly from the earlier degree support. It verifies the remaining set and the hypotheses used in the last three proofs. Those arguments are written proofs. The earlier finite computations remain inputs, as described in the [degree reduction](DEGREE-SUPPORT.md). This step adds no enumeration of graphs and no new Lean or Certo certification. The general implication is still open in this investigation at orders 19 through 49.
