# Degree constraints on neighborhood matchings

Let $J$ be a simple graph of order $n$, with $e$ edges, maximum
edge-disjoint triangle packing size $r$, and minimum internal cut cost
$b(J)$. Write $T(n)=\lfloor n(n-1)/4\rfloor$.

**Proposition.** Suppose $e-r>T(n)$. Then $b(J)\le 2r$ in each
of the following ranges.

| Order | Sufficient packing size | Initial profiles | Excluded by the test | Retained |
|---:|---:|---:|---:|---:|
| 17 | $r\ge20$ | 250 | 143 | 107 |
| 18 | $r\ge24$ | 336 | 118 | 218 |
| 19 | $r\ge29$ | 422 | 96 | 326 |
| 20 | $r\ge35$ | 527 | 100 | 427 |

A further argument below settles $r=19$ at order 17 and reduces the list to **105** profiles.

The same induction works at all four orders. It uses the previously
verified assertions at orders 13 through 16. In particular, the
order-18 conclusion does not assume the missing cases at 17.
The profile counts refer to pairs $(r,e)$ after the [initial bounds](VENTANA20.md)
and the [dense-leave test](FIVE17.md). Some exclusions overlap earlier
arguments. A retained pair need not be realizable by a counterexample.

## A cut with one set fixed

Suppose $b(J)\ge B$ and the minimum degree is $\delta$. Let $S$ be any
$h$-set. Write $a=e(J[S])$, $c=e(S,V\setminus S)$, and $m=n-h$.
Keep $S$ together and place a uniformly random $t$-subset of its
complement on the opposite side. For $m\ge2$ the expected number of
crossing edges is
$$
 c\frac{t}{m}+(e-a-c)\frac{2t(m-t)}{m(m-1)}\le e-B.
$$
Put $u=t(2t-m-1)$ and $w=2t(m-t)$. For $2t\ge m+1$ the coefficient
of $c$ is nonnegative. Since $c\ge h\delta-2a$, we obtain
$$
 a\ge L(h):=\max\left(0,\max_{\lceil(m+1)/2\rceil\le t\le m}
 \left\lceil\frac{h\delta u+ew-(e-B)m(m-1)}{2u+w}\right\rceil\right).
 \tag{1}
$$
For $m<2$ use $L(h)=\max(0,\lceil(h\delta-e+B)/2\rceil)$ by cutting
$S$ from its complement.

In the complement of $J$, consider a pair whose adjacency indicator
is $i\in\{0,1\}$. If it has at least $p$ common neighbors, the pair
and any $p$ of them span at least $2p+i$ complementary edges. Therefore
$$
 L(p+2)\le\binom{p+2}{2}-2p-i.
$$
The first failure gives the upper bound $c_i=p-1$ on the codegree.
Use $n-2$ if there is no failure. Let $f=\binom n2-e$ and $2f=na+z$
with $0\le z<n$. Counting paths of length two in the complement and
balancing its degrees gives
$$
 n\binom a2+za\le e c_0+f c_1. \tag{2}
$$

**Example at 17.** For $r=20$, $e=89$, and $B=41$, the degree test
below rules out $\delta\le9$, and averaging gives $\delta\le10$.
If four vertices span at most two edges, take $t=9$. The expected
cut has size at least $36\cdot9/13+51\cdot72/(13\cdot12)=630/13>48$.
Thus the complement has no four-cycle, even with chords. Every pair
has codegree at most one, whereas its 47 edges give at least
$17\binom52+9\cdot5=215$ paths with distinct ends, exceeding
$\binom{17}2=136$.

## The obstruction in a neighborhood

Consider a vertex $v$ of degree $d$. Let $k$ be the maximum matching
size in its neighborhood. If $k<\lfloor d/2\rfloor$, two unmatched
vertices have at most two incidences in total with each matched pair,
since otherwise the matching can be enlarged. Each neighbor of $v$
has at least $\delta+d-n$ neighbors there. Hence $k\ge\delta+d-n$.

By the [Tutte–Berge formula](https://users.eecs.northwestern.edu/~nickle/combOpt/lec2.pdf),
deleting some $t$ vertices from the neighborhood leaves $d-2k+t$
odd components. Merge all even components into one of the odd ones,
which exists since $d-2k>0$. The resulting groups have positive odd
sizes $v_i$ summing to $d-t$, with no edges between groups. In
particular $0\le t\le k$. All tests below use the same grouping.

* Put $o=n-1-d$ and let $D$ be an upper bound on degrees. A vertex of
  group $i$ has degree at most $U_i=\min(D,n-d+t+v_i-1)$, which must
  reach $\delta$. The $o$ nonneighbors of the pivot have degree at
  most $\min(D,n-2)$. Summing gives
  $2e\le d+tD+o\min(D,n-2)+\sum_i v_i U_i$.
* The cut with one side $N(v)$ has at most
  $\binom o2+\binom t2+t(d-t)+\sum_i\binom{v_i}2$ internal edges.
  This quantity must reach $B$.
* Among the groups, choose $h$ vertices to minimize the sum of
  $\binom{x_i}2$ for occupancies $0\le x_i\le v_i$ summing to $h$.
  Each successive vertex in group $i$ costs $0,1,\ldots,v_i-1$.
  The $h$ smallest entries of the combined lists give the minimum,
  since entries in each list are strictly increasing. This is an
  upper bound on the number of edges induced by that choice, so
  it must reach $L(h)$ for every $2\le h\le d-t$.

For $k=\lfloor d/2\rfloor$ the verifier skips all three grouping
tests and still applies the following reservation rule.

## Keeping the degree information in the induction

A state requires $n$ vertices, $e$ edges, packing number at most $s$,
internal cost at least $B$, and minimum degree at least $\ell$.
At the root take $s=r$, $B=2r+1$, and $\ell=0$.

For **every** $0\le j\le k$, remove the pivot and $j$ matching edges
of its neighborhood. Any child packing extends by $j$ triangles. Each
remaining vertex loses at most one edge to the pivot and at most one
matching edge. Restoring the edges and placing the pivot on the cheaper
side costs at most
$$
 P(d,j)=j+\lfloor d/2\rfloor-
 {\bf1}_{\{d=2j,\ j\ {\rm odd}\}}.
$$
Indeed, in the exceptional case a balanced split of the neighbors
forces at least one matching edge to cross, and an unbalanced split
saves a unit at the pivot. Thus every such child must admit the state
$$
 (n-1,e-d-j,s-j,B-P(d,j),\max(0,\delta-1-{\bf1}_{j>0})).
 \tag{3}
$$
If one child is excluded, every larger matching would also contain
the same number of pairs and is impossible. Different pivots are
tested separately, so no assumption of disjoint reservations at
different pivots is needed.

Try every actual minimum degree $\delta$ between
$\max(\ell,e-\operatorname{cap}(n-1,s))$ and $\lfloor 2e/n\rfloor$.
The second lower bound follows by deleting a minimum-degree vertex.
For each $\delta$ test (2), then try all actual maximum degrees $D$
with $\delta+(n-1)D\ge2e\ge D+(n-1)\delta$ and $D<n$.
Both extremal degrees must pass the pivot test. Moreover $2e-\delta-D$
must be a sum of $n-2$ passing degrees between $\delta$ and $D$,
with repetitions allowed. For $D-\delta\le1$ the two displayed
bounds already imply this. If every choice fails, the state is
impossible. Each recursive call reduces $n$.

## Closing the last two profiles at nineteen triangles

**Corollary.** At order 17 the implication holds for every $r\ge19$.

The preceding test leaves only $e=88,89$ when $r=19$. Suppose
$b(J)\ge39$, so every cut crosses at most $e-39$. Running the
minimum-degree pivot test with degree upper bound 16 excludes
$\delta<9$ at 88 edges and $\delta<10$ at 89 edges.
The [short check](check_nineteen.py) repeats these exclusions.

### Eight pairs in the complement

First suppose the complement has a matching of size eight. Keep
each pair together and put four of the eight pairs on each side,
uniformly at random. Place the remaining vertex $x$ on the cheaper
side. If $d=d_J(x)$ and $w_i$ counts its neighbors in pair $i$,
the expected number of crossing edges is
$$
 \frac47(e-d)+\frac1{70}\sum_{|A|=4}
 \max\left(\sum_{i\in A} w_i,d-\sum_{i\in A} w_i\right).
$$
Indeed, the endpoints of every edge avoiding $x$ belong to
different pairs. For $e=88$ even the lower bound
$(704-d)/14$ exceeds 49. For $e=89$ the analogous lower bound
$(712-d)/14$ exceeds 50 for $d<12$. At $d=12$ equality would
require all four-term sums to be six, forcing eight equal
nonintegral weights. At odd $d$ the rounding gain is at least
one half. At $d=14$ either one pair has no neighbor or two
pairs have a single neighbor each. The gain is respectively one
or $3/7$, the probability that the two exceptional pairs stay
on the same side. This leaves only $e=89,d=16$.

In this last case put weight $w_{ij}$ on a pair of blocks equal
to the number of edges between them, and put $q_i=\sum_{j\ne i}w_{ij}$.
The weights total 73 and every balanced block cut has weight at
most 42 since $x$ contributes eight. Each $q_i\ge18$ by minimum
degree, and $\sum q_i=146$, so each $q_i\le20$ and some $q_i=18$.
Fix $i,j$, write $S=q_i+q_j$, and condition on the blocks being
together or apart. The two expected weights are
$$
 \frac23(S-2w_{ij})+\frac8{15}(73-S+w_{ij}),\qquad
 \frac S2+\frac35(73-S+w_{ij}).
$$
The other six blocks split two against four or three against
three, respectively. Both expectations are at most 42, whence
$18\le S-6w_{ij}\le23$. For $q_i=18$ and every partner $j$,
$36\le S\le38$ forces $w_{ij}=3$. This gives $q_i=21$, a contradiction.

### When eight pairs are unavailable

By Tutte–Berge, after removing $t$ vertices from the complement
there are at least $t+3$ odd components. Merge even components
into odd ones and merge triples of odd groups until exactly
$t+3$ odd groups remain. Write their sizes as $v_i$. In $J$
every pair between different groups is present. Take $\delta_0=9$
at 88 edges and $\delta_0=10$ at 89 edges, and set $D=16-\delta_0$.
Every grouping must satisfy
$$
\begin{aligned}
136-e&\le tD+\sum_i\min\{\tbinom{v_i}2,\lfloor v_iD/2\rfloor\},\\
2e-17\delta_0&\ge\sum_i v_i(17-t-v_i-\delta_0)_+,\\
e-39&\ge\max_{A}\left(\sum_{i\in A}v_i\right)
 \left(17-t-\sum_{i\in A}v_i\right)
 +\left\lceil\frac{\delta_0t-\binom t2}{2}\right\rceil .
\end{aligned}
$$
The first counts missing edges. The second counts excess degrees
forced by other groups. For the third, cut whole groups and
place the $t$ removed vertices independently at random. At least
$\delta_0t-\binom t2$ edges meet them, each crossing with
probability one half.

Enumerating positive odd sizes summing to $17-t$ for $0\le t\le7$
leaves no case at 89 edges. At 88 edges the possibilities are
$(0;1,1,15)$, $(1;1,1,1,13)$, and $(7;1^{10})$.
In the last case the ten vertices form a clique in $J$.
The seven removed vertices meet all 48 complementary edges and
their complementary degrees sum to at most 49. They therefore span at
most one complementary edge. The [explicit clique packings](testigos20.json)
give 13 triangles in the ten-clique and at least six in the
seven-set (discard the triangle using the missing edge if needed).
A vertex of the seven-set has at least three neighbors in the
ten-clique. Relabel the 13 triangles so that one of their six
unused edges joins two such neighbors. Adding the triangle through
that vertex gives 20, a contradiction.

In the first two cases let $X$ consist of the two or three singleton
groups and put $Y=V\setminus X$. Now $J[Y]$ can be partitioned
into eight independent blocks, each a singleton or a pair. Indeed,
in the first case the complement on 15 vertices has 48 edges
and maximum degree at most seven. A matching of size below seven
would give $t+3$ odd groups, with the first bound above at most
45. In the second case the complement on 14 vertices has at
least 45 edges. A matching of size below six would give $t+4$
odd groups, with that bound at most 38. These two small maxima
are checked by the same odd-size enumeration. Take seven or six
pairs, respectively, and keep the remaining vertices as singletons.

Keep $X$ together and place five of the eight blocks opposite
$X$, uniformly at random. Each edge from $X$ to $Y$ crosses with
probability $5/8$, and each edge of $J[Y]$ with probability $15/28$.
For two singletons the expectation is
$30\cdot5/8+57\cdot15/28>49$.
For three singletons let $a$ count their edges to the one removed
vertex. The expectation is
$(39+a)5/8+(46-a)15/28>49$ even at $a=0$.
This contradicts the cut cap and proves the corollary.

Thus the degree test and this additional argument together leave
105 of the initial 250 profiles at order 17. The upper end now
consists of $r=18$, $87\le e\le92$. A possible refinement would
track all changes to the degrees of matched neighbors. For instance,
reserving five edges at a degree-ten pivot lowers exactly ten degrees
by two and leaves the other six unchanged. The current recursion
keeps only the resulting minimum-degree bound.

## Input bounds and exact replay

Use the edge capacity and cut bounds in [the small-order argument](VENTANA20.md).
For $n\le16$ use the [proved implication](RESERVES16.md) when $e-s>T(n)$.
At 15, the triples (minimum edge count, packing capacity, upper bound on internal cost)
are [$(58,5,6),(59,6,8),(60,7,10)$](CINCO16.md),
[$(61,8,12)$](OCHO16.md), and [$(62,10,16)$](LAYER62.md).
At 13 use all 152 exact-edge assertions of [the previous search](RESERVES16.md).

For an input of capacity $p<s$, delete up to $s-p$ triangles of a
maximum packing until the remaining capacity is at most $p$. Each
deletion reduces the packing number by exactly one. At order 15 charge
at most $3(s-p)$ edges for restoration and require the edge threshold
even after that loss. At 13 an assertion at exactly $f$ edges with
cut bound $A$ applies if $f+3\max(0,s-p)\le e$. Delete additional
arbitrary edges to reach $f$ and restore all removed edges at cost
at most $e-f$. This gives $b(J)\le A+e-f$.

The [replay](degree-barriers-replay.txt) lists all retained edge
counts by packing size at each order. The [first implementation](degree_barriers.py)
uses sorted marginal costs and bit sets. The [second](audit_degree_barriers.py)
uses a separate enumeration of odd groups, minimizes by distributing
vertices between groups, checks the cut inequality before division,
and uses ordinary sets for degree sums. Both use the same historical
bounds. Run in this directory with Python 3.10 or later.

~~~console
python -B reserve16.py
python -B degree_barriers.py
python -B audit_degree_barriers.py
python -B check_nineteen.py
~~~

The computation concerns integer profiles. It does not repeat the
historical graph searches, assert that a surviving profile has a
realization, or give a Lean verification. The universal cutoff remains 74.
