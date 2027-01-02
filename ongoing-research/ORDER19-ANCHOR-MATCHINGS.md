# Disjoint matchings with two or three anchors at order 19

We use the [complement partition](ORDER19-COMPLEMENT-LOWEST-PAIRS.md)
for the pairs $(r,e)=(19,105)$ and $(20,106)$ at minimum degree
at least ten. Here $r=\nu_3(J)$ and $e=e(J)$. A counterexample
has maximum cut at most $e-2r-1$.

## Three anchors and fifteen vertices

**Lemma.** A graph $W$ on fifteen vertices with at least
47 edges, minimum degree at least six, and
$$
\sum_{v\in V(W)}(d_W(v)-7)_+\le1
$$
contains three pairwise edge-disjoint matchings of size seven.
Here $x_+=\max(x,0)$.

After deleting $t$ such matchings in succession, where
$t\in\{0,1,2\}$, the remaining graph has minimum degree
at least $6-t$ and at least $47-7t$ edges. The degree sum
on any set of $a$ vertices is at most
$$
(7-t)a+1+t.
$$
In fact each removed matching misses just one vertex,
so there are at most $t$ incidences of missing degree
drops in the set, in addition to the initial surplus
of one above degree seven.

If there is no matching of size seven, Tutte–Berge supplies
a separator of size $a\le6$ and $a+3$ odd groups after
merging components. Distinct groups have no edges between
them. In a group of size $p$, each vertex has at least
$\max(0,6-t-(p-1))$ neighbors in the separator. In particular
$p$ is at least the smallest positive odd integer not less
than $7-t-a$. Use this bound on group sizes first, then
compare the edges into the separator with its degree budget.

* At $t=0$, sizes $a\le5$ leave too few vertices to have the
  required odd groups. At $a=6$, nine singletons send at
  least 54 edges to a separator whose total degree is at
  most 43.
* At $t=1$, sizes $a\le4$ are impossible by the group sizes.
  At $a=5$, the sizes are $3,1^7$. The seven singletons
  send at least 35 edges into a set of degree sum at most
  32. At $a=6$ the nine singletons send at least 45 edges
  into a set of degree sum at most 38.
* At $t=2$, the case $a=0$ would have three groups of
  size five and at most 30 remaining edges, whereas there
  are at least 33. Sizes $a=1,2,3$ are impossible by the
  odd group sizes. For $a=4$, the partition $5,1^6$ sends
  at least 24 edges to the separator. The alternative
  $3,3,1^5$ sends at least $20+12=32$. Both exceed its
  degree budget of 23. For $a=5$, the partition $3,1^7$
  sends at least $28+6=34$, exceeding 28. For $a=6$ the
  nine singletons send at least 36, exceeding 33.

Thus every deletion stage supplies the next matching.

Apply the lemma to the separator branch at $(r,e)=(20,106)$.
There are three vertices $U$ complete to a set $W$ of fifteen
vertices, and a remaining vertex $z$ of degree $d$ with
$t=d_J(z,U)$ and $d+t\le11$. There are $58-d\in\{47,48\}$
edges in $W$. At a neighbor of $z$ the minimum degree in $W$
is at least six, and elsewhere it is at least seven. The
sum of these lower bounds is $105-(d-t)$. The actual degree
sum exceeds it by $11-d-t$, at most one. This proves the
hypotheses of the lemma. Anchor the three matchings at the
three distinct vertices of $U$. This gives 21 edge-disjoint
triangles and excludes the separator branch.

## Two anchors and seventeen vertices

**Lemma.** Let $W$ have seventeen vertices and minimum degree
at least eight, and join two new adjacent vertices to all of
$W$ to form $J$. If $\operatorname{MaxCut}(J)\le66$, every
collection of four vertex-disjoint triangles of $W$ extends
to a packing of at least 20 triangles in $J$.

Delete just the twelve edges of those triangles. The graph
on $W$ then has minimum degree at least six. We show it has
two edge-disjoint matchings of size eight, which can be
anchored at the two new vertices. At the first stage or after
removing one such matching, the minimum degree is at least
five. A failure to have eight disjoint pairs supplies a
separator of size $a\le7$ and $a+3$ odd groups. If $a\le4$,
the smallest allowed odd group size is at least the smallest
positive odd integer not less than $6-a$. The product of
this lower bound and $a+3$ exceeds $17-a$ in each case.

If $a=5$, the patterns $5,1^7$ and $3,3,1^6$ require
at least $35+5=40$ and $30+18=48$ edges into the separator,
respectively.

For a separator $S$ of size $a$, placing both new vertices
with $S$ gives
$$
e_W(S,V(W)\setminus S)\le66-2(17-a)=32+2a.
$$
Thus the second pattern at $a=5$ is impossible. In the
first pattern write $I$ for the seven singletons and $B$
for the five-vertex group. Every singleton is complete to
$S$ in the remaining graph, since its degree is at least
five and it has no other possible neighbors there. In
particular $e_W(I,S)=35$.

Any edge of $W$ from $I$ to $B$ belongs to a deleted triangle
or the removed matching, if present. Each of the four deleted
triangles gives at most two such edges. The matching supplies
at most five, so $e_W(I,B)\le13$. The degree sum on $B$ gives
$$
e_W(B,S)\ge 5\cdot8-2\binom52-13=7.
$$
It follows that the cut isolating $S$ has size at least 42.
Its capacity is exactly 42, so there are exactly seven edges
from $B$ to $S$. Choose $x\in B$ with at most one neighbor in
$S$. Moving $x$ into $S$ increases the cut in $W$ by at least
$d_W(x)-2d_W(x,S)\ge6$. The two new vertices remain on the
side of $S$, so their contribution falls by two. The resulting
cut of $J$ exceeds 66.

For $a=6$, the groups have sizes $3,1^8$ and send at least
$15-6+40=49$ edges into the separator, exceeding its
capacity of 44. For $a=7$ the ten singletons send at least
50 and the capacity is 46. This exhausts the partitions
at either matching stage. Both matchings therefore exist
and give sixteen new triangles with the two anchors.

At $(r,e)=(19,105)$ with minimum degree at least ten, the
two-universal branch has $W$ of order seventeen and
minimum degree at least eight. The Corrádi–Hajnal theorem
gives four vertex-disjoint triangles because $17\ge3\cdot4$
and $\delta(W)\ge2\cdot4$. The lemma gives 20 edge-disjoint
triangles in $J$, whereas $r=19$. Combined with the preceding
complement partition, this forces a nine-edge complement
matching at both minimum degrees ten and eleven for this pair.

## What remains with two anchors at 106 edges

At $(r,e)=(20,106)$, suppose the two universal vertices
remain. Then $W$ has 71 edges and minimum degree eight.
Again fix four vertex-disjoint triangles. Splitting the
universal vertices gives $\operatorname{MaxCut}(W)\le47$.
Hence $b(W)\ge24$. Deleting the twelve edges of the four
triangles leaves a graph $F$ with 59 edges, minimum degree
at least six and $b(F)\ge12$.

Choose any vertex $v$ outside the four triangles. Its degree
in $F$ is at least eight. If it belongs to no triangle in
$F$, its neighborhood is independent. The cut isolating
that neighborhood crosses at least $8\cdot6=48$ edges, so
$b(F)\le11$, a contradiction. We can therefore take a fifth
triangle through $v$ in $F$. It overlaps the original
four triangles at at most two vertices.

### Two matchings after reserving the fifth triangle

Delete the edges of the five reserved triangles. Before
choosing an eight-edge matching, or after removing one, the
graph on seventeen vertices has minimum degree at least five
except at a set $D$ of at most two vertices, where it has
degree at least three. Indeed only vertices lying on two
reserved triangles can lose four edges before the matching
stage. Write $G$ for the current graph.

If there is no matching of size eight in $G$, choose a
Tutte–Berge separator $S$ of size $a\le7$ with $a+3$ odd
groups after merging. For a group of size $p$, a vertex
outside $D$ needs at least $5-(p-1)$ neighbors in $S$,
and one in $D$ needs at least $3-(p-1)$. The cut bound
in $J$ gives
$$
e_W(S,V(W)\setminus S)\le65-2(17-a)=31+2a.
$$

For $a=0,1,2$, a group with only vertices of $D$ is
impossible, since even with the separator each such group
would need at least three vertices. A group containing a
vertex outside $D$ has size at least seven when $a=0$,
and at least five when $a=1,2$. This requires too many
vertices outside the separator.

For $a=3$, at least two of the six groups are singletons,
since one singleton and five groups of size at least three
would require sixteen vertices outside $S$. There are
exactly two singletons because each lies in $D$. The other
groups are all triples and all their vertices are outside
$D$. The required contacts to $S$ are at least
$2\cdot3+12\cdot3=42>37$. For $a=4$, at least four of the
seven groups are singletons, more than $|D|$.

For $a=5$, the partition $3,3,1^6$ requires at least
$18+30-4=44>41$ contacts to the separator. In the remaining
partition $5,1^7$, use $I$ for the singletons and $B$ for
the five-vertex group. Then $e_W(I,S)\ge31$, since the seven
singletons need five neighbors each, allowing a deficit
of two at up to two vertices of $D$. As before, edges from
$I$ to $B$ were deleted. The first four triangles contribute
at most eight, the fifth at most two, and the matching at
most five. Thus
$$
e_W(B,S)\ge 5\cdot8-2\binom52-15=5.
$$
Put $c=e_W(S,V(W)\setminus S)$, so $36\le c\le41$ and
$e_W(B,S)\le c-31$. We give a cut exceeding 65 in each case.
The starting cut places both universal vertices with $S$
and crosses $24+c$ edges.

- If $c\le37$, two vertices of $B$ have a sum of degrees into
  $S$ of at most two. Indeed five nonnegative integers with
  sum at most six have two smallest entries summing to at most
  two. Move the two vertices to $S$. This increases the cut in
  $W$ by at least $16-4-2=10$. The term two pays for a possible
  edge between the moved vertices. The two anchors lose four
  crossing edges, leaving a gain of at least six.
- If $38\le c\le40$, move one vertex of $B$ with at most one
  neighbor in $S$. Such a vertex exists since $e_W(B,S)\le9$.
  The net gain is at least $8-2-2=4$ after paying for the
  crossing edges at the anchors.
- If $c=41$, move a vertex of $B$ with at most two neighbors
  in $S$, which exists since $e_W(B,S)\le10$. The net gain
  is at least two.

For $a=6$, the eleven vertices outside $S$ lie in groups
$3,1^8$, so they have at most three edges in $G$. At most
ten edges inside this eleven-set belong to the four
vertex-disjoint triangles, since the largest allocation
of eleven vertices to those triangles has sizes $3,3,3,2$.
The fifth triangle contributes at most three edges and the
removed matching at most five. Thus at most 21 edges of $W$
lie in this eleven-set, giving a cut of size at least
$11\cdot8-2\cdot21=46>43$. For $a=7$, the ten vertices
outside $S$ are independent in $G$. The four disjoint
triangles supply at most nine edges there, the fifth at most
three, and the removed matching at most five. The cut has
size at least $10\cdot8-2\cdot17=46>45$.

These contradictions supply the two eight-edge matchings
after reserving five triangles. The anchors give sixteen
more triangles, contradicting $r=20$.

## Result for the complement

Together with the [separator reduction](ORDER19-COMPLEMENT-LOWEST-PAIRS.md),
the proofs force nine disjoint complement pairs at
$(r,e)=(19,105)$ and $(20,106)$ whenever $\delta(J)\ge10$.
The case of minimum degree eleven was already covered.
This adds the degree-ten profiles at both pairs and uses
no assumption higher in the order-19 inventory. The case
where the complement already has nine disjoint pairs
remains open at these profiles.
