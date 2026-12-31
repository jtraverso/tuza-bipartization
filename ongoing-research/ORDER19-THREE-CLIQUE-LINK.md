# Packing number 19 and three triangles in a link

Let $J$ have 19 vertices and write $r=\nu_3(J)$ and $e=e(J)$.
Suppose $r=19$ and $b(J)\ge39$, where $b(J)$ counts the fewest
internal edges of a bipartition. The following arguments use the
order-18 theorem and the previously established profile reductions.

## Exclusion at a degree-nine pivot

**Proposition.** If $e\in\{111,112\}$ and $\delta(J)\ge9$, no
degree-nine vertex has a neighborhood consisting of three disjoint
triangles with no edges between them.

Let $v$ be such a vertex, $X=N_J(v)$, and $Y=V(J)-(X\cup\{v\})$.
The cut with $X$ on one side has $9+e(Y)$ internal edges. Therefore
$y=e(Y)\ge30$ and at most six pairs of $Y$ are missing. Each
$x\in X$ has two neighbors $a,b$ in its own triangle and a
set $T_x\subseteq Y$ of size $t_x\ge6$. Its degree in $J$ is
$t_x+3\le12$.

At every vertex of degree $d\le15$ the neighborhood has no matching
of size $\lfloor d/2\rfloor$. Indeed, deleting that vertex and the
matching leaves an order-18 graph whose edge count minus packing
number is at least $e-r-d\ge77$. The [order-18 theorem](ORDER18.md)
gives a cut in this graph. Restoring the bases and placing the pivot
on its cheaper side costs at most twice the matching size. This
would give $b(J)\le2r$.

If $t_x$ is even, a perfect matching in $T_x$ would give the
forbidden matching by adding the pair $va$. If $t_x$ is odd,
it suffices to expose some $s\in T_x$ adjacent to $a$ and match the
rest of $T_x$ perfectly. The two additional pairs $sa,vb$ give the
forbidden matching. Since $a$ misses at most three vertices of $Y$,
it sees at least $t_x-3$ vertices of $T_x$.

### When an even set lacks a perfect matching

For a six- or eight-set $T\subseteq Y$ without a perfect matching,
the Tutte–Berge formula gives a set of size $j$ whose removal leaves
at least $j+2$ odd components. We may absorb any even components
into odd groups and merge odd groups in threes to get exactly
$j+2$ groups with odd sizes. There are no edges between these groups.

At $j=0$, the only partitions within the budget of six missing
pairs are $5+1$ and $7+1$. At $j=1$, even the most unbalanced
partitions $3+1+1$ and $5+1+1$ miss at least seven and eleven
pairs, respectively. At $j=2$, four singletons miss six pairs
on a six-set, whereas $3+1+1+1$ misses twelve pairs on an eight-set.
The remaining possible size $j=3$ on an eight-set gives five
singletons and ten missing pairs. Thus either some vertex of $T$
is isolated in $T$, or $|T|=6$ and all six missing pairs of $Y$
lie on an independent four-set. In the first case the isolated
vertex has degree at most three in $Y$.

### A vertex with at most three neighbors in the nine-set

Suppose such a vertex $q$ exists. Because $y\ge30$, the other
eight vertices miss at most one pair and $d_Y(q)\ge2$. If $T_x$
omits $q$, it has a perfect matching when even and can expose each of
its vertices when odd. These claims use the fact that an even
complete graph on at least four vertices retains a perfect matching
after the removal of one edge.

If $T_x$ contains $q$ and some neighbor $u$ of $q$, reserve $qu$.
When $t_x$ is even, at least four vertices remain and give the rest
of a perfect matching. When $t_x$ is odd, choose an exposed vertex
adjacent to $a$ outside $\{q,u\}$. This is possible since $a$ has
at least $t_x-3\ge4$ contacts to $T_x$. The even set left after
the choice and the reservation again has at least four vertices.

Both possibilities give a full matching at $x$. Consequently
every vertex of $X$ sees $q$ and misses all neighbors of $q$ in $Y$.
Such a neighbor has degree at most eight in $J$, since it also misses
$v$. This contradicts $\delta(J)\ge9$.

### All vertices of the nine-set have degree at least four there

If there is no independent four-set accounting for all six
absent pairs, the matching argument applies to every even
six- and eight-set, and hence also to odd seven- and nine-sets
with any designated exposure. This gives a full matching at $x$.

In the remaining case $Y$ is a five-clique joined to an independent
four-set $I$. Every eight-set has a perfect matching. A seven-set
with at most three vertices of $I$ can expose any prescribed vertex.
One containing all four can expose any vertex of $I$. The vertex
$a$ sees some vertex of $I$, since it has at least six neighbors
in $Y$. Every nine-set can expose any prescribed vertex by the
eight-set property. Thus only $t_x=6$ can survive at any $x\in X$.
But then the total edge count is $9+9+30+9\cdot6=102$,
a contradiction. This proves the proposition.

## The denser links at degree eight

In the two minimum-degree-eight profiles at 111 and 112 edges,
the [previous reservation theorem](ORDER19-TWO-TRIANGLES.md)
confines each degree-eight link to seven through thirteen edges
and matching number two. Tutte–Berge further gives one of the
following three descriptions.

1. All edges are supported on at most five vertices.
2. After deleting one vertex, all remaining edges lie on a
   single triple.
3. Two vertices cover every edge.

Indeed the separator has size $j\le2$ and leaves at least $j+4$
odd components. Merge groups as in the proof above. At $j=0$ the
group sizes are $5+1+1+1$ or $3+3+1+1$. The latter permits at most
six edges. At $j=1$ the seven remaining vertices are split as
$3+1+1+1+1$. At $j=2$ the six remaining vertices are singletons.
In the first two descriptions there are at most ten edges, so
**every link with eleven through thirteen edges has a two-vertex
cover**.

## Reduction under the upper induction hypothesis

The [subsequent pivot proofs](ORDER19-CLIQUE-COMPONENTS.md) exclude both remaining
degree-nine link types in the descending induction. In particular,
the degree-nine profile at 111 edges is excluded under the same
order-20 hypothesis.

Suppose the residual implication is available at order 20 for
packing number 19. Adding a vertex joined to an independent set of
$J$ creates no triangle. It preserves $r$ and cannot lower $b$.
At order 20 the required edge count is $95+19+1=115$. Hence a
counterexample on 19 vertices must have $\alpha(J)\le114-e$.
The same restriction holds if $J$ is a counterexample of largest
order in the full finite window.

**At 112 edges all three remaining minimum degrees are excluded
under this hypothesis.** Here $\alpha(J)\le2$.

* At minimum degree eight a link has matching number at most two
  by the [three-pair result](ORDER19-THREE-PAIRS.md). The four or
  more exposed vertices would be independent.
* At minimum degree nine a link without a full matching has at
  least three independent exposed vertices.
* At minimum degree ten, every degree-ten link must have matching
  number four. The Tutte–Berge formula and $\alpha(J)\le2$ force the
  link to consist of two odd cliques. In detail, a separator of
  size $s$ would leave at least $s+2$ odd components, so $s=0$.
  A third component or a nonadjacent pair in either component
  would yield an independent triple. Minimum degree ten excludes
  a singleton component. The [two-clique pivot computation](ORDER19-THIRD-SPOKE.md#applying-the-replacement-at-ten)
  excludes the splits $3+7$ and $5+5$. That computation needs only
  the two-clique structure at every degree-ten pivot with matching
  number four. The independent-set bound supplies this structure
  directly.

**At 111 edges the same hypothesis excludes minimum degrees six and
eight and restricts the degree-nine case to two link types.**
Here $\alpha(J)\le3$. Minimum degree six gives a link matching of
size at most one by the [two-spoke replacement](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-an-independent-transversal).
Minimum degree eight gives a matching of size at most two. Either
link would have at least four exposed independent vertices.

A degree-nine link then has matching number exactly three.
Tutte–Berge forces the link to consist of exactly three odd
cliques, as a nonempty separator or a noncomplete component
would give at least four independent vertices. The proposition
above excludes three triangles, leaving only the splits $1+1+7$
and $1+3+5$. Minimum degree ten at 111 edges remains open.

There is a further restriction on both surviving splits. Let $x$
be a singleton of the link and keep the notation $Y$ for the nine
vertices outside $N[v]$. Since $v$ misses $Y$ and $\alpha(J)\le3$,
we have $\alpha(J[Y])\le2$. If $e(Y)\ge25$ and $\delta(J[Y])\ge2$,
every eight-set of $Y$ has a perfect matching. In fact a failure
would force two odd cliques, by the same Tutte–Berge reasoning
with independence number two. Their sizes cannot be $3+5$,
which would require fifteen absent pairs, or $1+7$, which would
give a vertex of degree at most one in $Y$.

The singleton $x$ sees at least eight vertices of $Y$ in addition
to $v$. With eight contacts a perfect matching gives a full
matching at its degree-nine pivot. With nine contacts, the
[nine-vertex lemma and cut extension](ORDER19-TWO-TRIANGLES.md#finding-the-configuration-on-nine-vertices)
give the six reserved triangles at its degree-ten pivot. Both
lead to a contradiction. Consequently the $1+3+5$ split, which
has $e(Y)\ge39-13=26$, requires $\delta(J[Y])\le1$. The $1+1+7$
split requires either $e(Y)\le24$ or $\delta(J[Y])\le1$.

The upper-induction exclusions only reduce the work in the full
finite window. The proposition itself needs no result above
order 19. The list of direct numerical profiles retains the four
edge counts $105,110,111,112$ and all twelve minimum-degree profiles
at packing number 19.
