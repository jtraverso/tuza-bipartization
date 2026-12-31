# Two triangles through a common neighbor

**Theorem.** Let $J$ have order 19, minimum degree eight, packing
number $r=19$, and $e=111$ or $112$ edges. If $b(J)\ge39$, then
the neighborhood of **every** degree-eight vertex has between
**seven and thirteen** edges and matching number two.

The lower bound eliminates the entire interval from four to six,
including two disjoint triangles and two isolates. The proof does
not require any exclusion at $(r,e,\delta)=(15,101,3)$.

## A cut extension with six reserved triangles

Suppose more generally that $e-r\ge91$ at order 19. Let $x$ have
degree ten. Suppose its neighborhood contains four disjoint pairs
that are edges, and two triangles that meet in exactly one vertex.
Each triangle uses vertices of three distinct pairs, and together
they meet all four pairs. Then $b(J)\le2r$.

Indeed, reserve the four triangles on the pairs through $x$ and
the two additional triangles. These six triangles are edge-disjoint.
Remove $x$, the four pairs and the six edges of the additional
triangles. The resulting graph $H$ has
$$
e(H)=e-20,\qquad \nu_3(H)\le r-6,\qquad
e(H)-\nu_3(H)\ge e-r-14\ge77.
$$
By the [order-18 theorem](ORDER18.md) take a cut of $H$ with
at most $2(r-6)$ internal edges. Let $j$ of the four pairs cross.
Restore all edges and put $x$ on the cheaper side.

* If both additional triangles are split, the cost is at most
  $(4-j)+2+5\le11$.
* If just one is monochromatic, its side contains at least $6-j$
  neighbors of $x$. The cost is at most $(4-j)+4+(4+j)=12$.
* If both are monochromatic, their common vertex puts them on the
  same side. That side contains at least $8-j$ neighbors of $x$.
  The cost is at most $(4-j)+6+(2+j)=12$.

This proves the extension. The common vertex is essential to the
last count.

## Finding the configuration on nine vertices

**Lemma.** Let $G$ have nine vertices and at least 25 edges. Suppose
deleting any vertex leaves a perfect matching. Then $G$ contains
the four pairs and two triangles required above.

Choose a vertex $w$ of maximum degree $d\ge6$ and a perfect matching
$F$ of $G-w$. Write $D=N_G(w)$, $B=G[D]$. Group the vertices of $D$
by the four pairs of $F$. We will arrange that all four groups are
nonempty. Call a group of two a pair and a group of one a singleton
in the following argument.

It suffices to find a pair $aa'$ and edges $ab,a'c$ of $B$ to two
different other groups. Choose a neighbor $t$ of $w$ in the fourth
group and replace the edge of $F$ in that group by $wt$. The new
matching and the triangles $wab,wa'c$ have precisely the required
incidences. We call these two edges a path through the pair, with
the pair itself as middle edge.

Suppose such a path does not exist. A pair with both ends incident
to edges going to other groups must send all these edges to just
one group. Otherwise we could choose different groups at its two
ends. Call such a pair active. In every other pair at most one
endpoint has any outside contact in $B$.

At $d=8$ or $7$ all four groups are nonempty automatically. If two
active pairs send edges to each other, they form an isolated block
of two groups, contributing at most four edges between groups. The
remaining two groups contribute at most four at $d=8$ or two at
$d=7$. Otherwise each active pair sends at most two edges to a
single vertex in an inactive group (including singletons). With
$k$ active pairs we have at most
$$
2k+\binom{4-k}{2}
$$
edges between groups. This is at most eight at $d=8$ and six at
$d=7$ (where $k\le3$). Counting also the pairs themselves gives
$e(B)\le12$ or $9$, respectively. But $e(B)\ge25-8=17$ at eight
and $e(B)\ge25-7-7=11$ at seven. This proves the lemma whenever
the maximum degree is at least seven.

### Maximum degree six

The total deficit $\sum_s(6-d_G(s))$ is at most four. For any
degree-six vertex $w$ write $u,v$ for its two nonneighbors. We can
choose $F$ avoiding $uv$. Indeed, if $uv\in F$, the two vertices
send at least $12-4-2=6$ edges to $D$. If more than six, some
pair of $F$ in $D$ receives three or more, and the two matching
edges can be replaced by two contacts. In the equality case the
whole deficit is on $u,v$, so every vertex of $D$ has degree six.
Thus each vertex of $D$ misses at most two others in $D$, and
it misses exactly as many as it has neighbors in $\{u,v\}$.

In this equality case match $u,v$ to distinct neighbors in $D$,
using a common neighbor if one exists. This is possible since each
has degree at least two in $G$ (otherwise a vertex deletion prevents
a perfect matching), and the two send six contacts in all.
The four remaining vertices of $D$ have no isolate. If they lack
a perfect matching they must form a star. Its three leaves each
miss two vertices in $D$, so all three see both $u,v$. This would
use all six contacts, yet we already used two. This contradiction
finishes the choice of $F$.

There are now two pairs and two singletons. Writing $h=e(B)$, we have
$$
h\ge25-6-12+\mathbf1_{uv\in E(G)}=7+\mathbf1_{uv\in E(G)}.
$$
We need at least five edges between groups. With two mutually
adjacent active pairs there are at most five, and equality gives
$K_4\sqcup K_2$. Otherwise the bound above for $k=0,1,2$ gives
respectively six, five, five. In particular $h\le8$.

If neither pair is active, each has an endpoint of degree one in
$B$. These endpoints have degree at most four in $G$, so they use
the whole deficit and both see $u,v$. Pair these two pendant
vertices to $u,v$. The four remaining vertices span at least five
edges. Pair the two supports of the pendant edges to the two
original singletons, which is possible with at most one missing
edge. Through either new internal pair we have the required path.
At the support use its pendant edge, and at the other endpoint use
an edge to the other internal pair.

This handles $h=8$ completely. In particular we are done if **any**
degree-six vertex has adjacent nonneighbors, by taking it as $w$.
Assume otherwise. At $h=7$ equality in the count of edges forces
$u,v$ to see all of $D$. Hence $\Delta(B)\le3$. The graph
$K_4\sqcup K_2$ is impossible since each vertex of the four-clique
would have degree six in $G$ with adjacent nonneighbors.

If just one pair is active, all five possible edges between groups
are needed. One vertex receives both contacts from the active pair
and also sees the representatives of the other two inactive groups.
This exceeds degree three in $B$. With two active pairs that do
not meet each other, each sends both contacts to a singleton and
the singletons are adjacent. They must be different targets by
the same degree bound. Thus $B$ consists of two triangles joined
by the edge between the singletons. Pair the two vertices of one
original pair to $u,v$, keep the other pair, and match the two
singletons to each other. The joining edge now serves as middle
edge, with one edge into each of the two triangles. This proves
the lemma.

## Application to the two degree-eight profiles

Let $v$ have degree eight, $X=N(v)$ and $Y$ the other ten vertices.
Suppose $e(X)\le6$. The [two-pair reservation](ORDER19-RESERVE-FIRST.md)
gives an isolate $x$ in $X$ seeing nine vertices of $Y$, and every
eight vertices of $Y$ have a perfect matching. These conclusions
precede the conditional reduction to $(15,101,3)$.

The cut separating $X$ gives $e(Y)\ge39-e(X)\ge33$. At equality
$e(Y)=33$ we must have $e(X)=6$ and the cut is optimal. Moving a
single vertex of $Y$ gives $d_Y(q)\le d_X(q)$ for every $q\in Y$,
which would require at least 66 edges between $X$ and $Y$.
There are at most $112-8-6-33=65$. Thus $e(Y)\ge34$.

The nine neighbors of $x$ in $Y$ span at least $34-9=25$ edges.
Apply the lemma on these nine vertices. The tenth neighbor of $x$
is $v$. The cut extension applies since $e-r\ge92$, contradicting
$b(J)\ge39$. This proves the lower bound. The upper bound and
matching number follow from the [earlier link results](ORDER19-STAR-LINKS.md).

Both profiles remain open for links with seven through thirteen
edges. The argument makes no assumption on any order above 19.
