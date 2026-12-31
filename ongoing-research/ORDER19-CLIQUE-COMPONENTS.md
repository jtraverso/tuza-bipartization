# Clique components at degree nine for packing number 19

Let $J$ have order 19, $r=\nu_3(J)=19$, $e\in\{111,112\}$,
and $b(J)\ge39$. The minimum internal cost of a bipartition is
denoted by $b$. If $d\le15$, a degree-$d$ vertex cannot have a
matching of size $\lfloor d/2\rfloor$ in its neighborhood.
Deleting the vertex and the matching leaves an order-18 graph with
edge count minus packing number at least $e-r-d\ge77$.
The [order-18 theorem](ORDER18.md) applies and the cost of
restoring the bases and placing the vertex is at most twice the
matching size.

## One singleton, a triangle, and a five-clique

**Proposition.** If $\delta(J)\ge9$, the neighborhood of a
degree-nine vertex cannot be $K_1\sqcup K_3\sqcup K_5$.

Let $v$ have such a neighborhood $X$ and let $Y$ be the nine
vertices outside $X\cup\{v\}$. The cut at $X$ has $13+e(Y)$
internal edges, so $e(Y)\ge26$. The singleton $x$ in $X$ sees
eight or nine vertices of $Y$.

There must be an eight-set in $Y$ lacking a perfect matching.
If $x$ sees eight vertices, take that set, since a perfect
matching there would be full at $x$. If $x$ sees all nine and
every eight-set has a perfect matching, use the [six-triangle
reservation at degree ten](ORDER19-TWO-TRIANGLES.md). Its
nine-vertex lemma applies since $e(Y)\ge25$.

For an eight-set with no perfect matching the Tutte–Berge formula
gives a separator of size $i\in\{0,1,2,3\}$ and at least $i+2$
odd components after deletion. Merge these into exactly $i+2$
odd groups, absorbing any even components into odd groups.
The budget of ten missing pairs in $Y$ allows only $7+1$ for
$i=0$, and five singletons for $i=3$. In fact $5+3$ misses
fifteen pairs, $5+1+1$ misses eleven, and $3+1+1+1$ misses
twelve. The latter two are the most unbalanced possibilities
for $i=1,2$. We treat the resulting alternatives separately.

### A vertex of degree at most one in Y

In the $7+1$ case, the singleton $q$ has degree at most one in
$Y$. Put $Z=Y-\{q\}$. Then $Z$ is missing at most three pairs.
Every member $p$ of the triangle in $X$ sees at least six vertices
of $Y$. Write $T$ for those contacts.

If $q\notin T$ and $|T|$ is even, match $T$ perfectly and add a
pair from $v$ to one of the other triangle vertices. If $q\notin T$
and $|T|$ is odd, choose an exposed member of $T$ adjacent to a
second member of the triangle. Such a member exists since the
second triangle vertex misses at most three of $Y$. Match the rest
of $T$ perfectly, pair the exposed member to the second triangle
vertex, and pair $v$ to the third. The even sets used here have
at least six vertices and at most three missing pairs.

This gives a full matching unless $p$ sees $q$. Thus every member
of the triangle sees $q$. Now pair $q$ to one of the two triangle
neighbors of $p$ and $v$ to the other. The set $T-\{q\}$ has at
least five vertices and at most three missing pairs, so it has a
matching leaving at most one vertex. These matching claims follow
from the decomposition of a complete graph on $k$ vertices into
$k-1$ perfect matchings for even $k$, or $k$ near-perfect matchings
for odd $k$. The two reserved pairs give a full matching at $p$.

### A five-set accounting for all ten missing pairs

Here $Y$ consists of a four-clique $C$ joined to an independent
five-set $I$. In particular $e(Y)=26$, so the cut at $X$ is
optimal. Each vertex of $C$ sees at least eight vertices of $X$,
since it has eight neighbors on the $Y$ side of the cut and
moving it cannot increase the cut.

Fix $u\in I$ and let $R$ be its neighbors in $X$, of size
$l\in\{5,6,7,8,9\}$. The graph on $R$ has independence number
at most three. For odd $l$ reserve a matching of size $(l-5)/2$
on $R$. It exists because the vertices exposed by a maximum
matching are independent. There are five unpaired vertices of
$R$. Each column of the incidence with $C$ sees at least four
of the five. Hall's theorem matches all four vertices of $C$
into those five, giving a full matching at $u$.

For even $l$, reserve $(l-4)/2$ pairs on $R$. If some vertex
of $R$ is missed by all of $C$, require that the reservation
cover it. There is at most one such vertex. It lies in the
five-clique of $X$: the singleton sees eight or nine members
of $Y$, and each triangle vertex sees at least six, so each
sees a member of $C$. As $l\ge6$, the exceptional vertex has
a neighbor in $R$ from its own clique. A matching of the
required size can cover it by exchanging one pair of a maximum
matching before restricting the size. There are now four unused
vertices in $R$. Each column of $C$ misses at most one of
these and no row is missed by all columns. Hall's theorem
gives a perfect matching, again a full matching at $u$.
This proves the proposition.

## Two singletons and a seven-clique

**Proposition.** If $\delta(J)\ge9$ and $\alpha(J[Y])\le2$,
a degree-nine vertex $v$ cannot have a neighborhood $X$ equal
to $2K_1\sqcup K_7$. Here $Y$ is again the nine vertices outside
$X\cup\{v\}$.

Write $B$ for the seven-clique. For $p\in B$ put $T=N(p)\cap Y$
and $t=|T|\ge2$. In the neighborhood of $p$ there is a
seven-clique on $v$ and $B-\{p\}$. If $t\le8$, we show that
some member of $T$ belongs to no other neighborhood from $B$.

If $t$ is even, a perfect matching on $T$ and three pairs on
the seven-clique would be full. Otherwise take a maximum matching
on $T$. Tutte–Berge and $\alpha(J[Y])\le2$ give deficiency
exactly two. For odd $t$, the same bound gives deficiency one.
Choose an exposed vertex $y$ in either case. If another member
$p'$ of $B$ sees $y$, use $yp'$ and a perfect matching on the
six clique vertices other than $p'$. Together with the matching
on $T$ this would be full. The degree $t+7$ is at most fifteen,
so the full matching is forbidden. Therefore $y$ sees only $p$
in $B$.

If every $p\in B$ has $t\le8$, this supplies seven distinct
vertices in $Y$ with exactly one neighbor in $B$. It follows that
$e(B,Y)\le7+2\cdot7=21$. But
$$
e(B,Y)\ge e-9-21-\binom92-18\ge27.
$$
Here the last subtraction allows the contacts to $Y$ from the
two singleton vertices. If some member of $B$ sees all of $Y$,
then any other member with at most eight contacts would have a
private neighbor in $Y$, impossible. Hence all seven see all
nine. This would give $e(X,Y)\ge63+16=79$, whereas the cut at
$X$ requires $e(Y)\ge39-21=18$ and therefore
$e(X,Y)\le112-9-21-18=64$.

## Effect on the descending induction

At $e=111$ with minimum degree nine, the [previous reduction
from order 20](ORDER19-THREE-CLIQUE-LINK.md#reduction-under-the-upper-induction-hypothesis)
assumes the order-20 implication for packing number 19. This
gives $\alpha(J)\le3$ and shows that every degree-nine link is
the union of three odd cliques. Three triangles were already
excluded. The two propositions here exclude the other two
partitions, since $v$ is nonadjacent to all of $Y$ and thus
$\alpha(J[Y])\le2$. The degree-nine profile is now excluded
under that same order-20 hypothesis. The first proposition
itself has no upper-order hypothesis.

## What deletion at minimum degree six must preserve

Let $(r,e,\delta)=(19,111,6)$ and let $v$ be any minimum-degree
vertex. Its neighborhood has matching number at most one by the
[earlier two-spoke replacement](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-an-independent-transversal).
It therefore contains an independent four-set $S$.

Put $H=J-v$. Then $\nu_3(H)=19$. Indeed if $\nu_3(H)\le18$,
the order-18 theorem gives $b(H)\le36$, and placing $v$ on the
cheaper side costs at most three. The violation in $J$ forces
$\nu_3(H)=18$, $b(H)=36$, and the six neighbors to split three
against three in every optimal cut of $H$. Restore $v$ with just
the four spokes to $S$. The new graph has 109 edges, packing
number 18, and minimum degree four, since each old vertex lost
at most one edge. Every optimal cut of $H$ pays at least one additional
edge, so the restored graph has internal cost at least 37.
That contradicts the [direct profile list](order19-third-spoke.txt)
at $(18,109,4)$. Thus a maximum packing can avoid $v$. Every
edge in the original neighborhood of $v$ must be used by every
maximum packing of $H$, or a triangle through $v$ could be added.

Every physical edge $f$ of $J$ can be avoided by a maximum
packing of $J$. Otherwise $J-f$ would have 110 edges, packing
number 18, internal cost at least 38 and minimum degree at most
six. All such degree profiles are absent from the same direct
list. It now follows that $b(J)=39$ and every edge is internal
in some optimum cut of $J$: at $(r,e)=(19,110)$ every minimum
degree through six is excluded, so $J-f$ has a cut of cost at
most 38. Restoring $f$ must incur a cost of one in that cut.

In particular the link at $v$ cannot have exactly one edge. Such
an edge would be needed by every maximum packing of $H$ and by
every triangle through $v$, contradicting avoidance in $J$.
When the link is nonempty, removing any one of its edges from
$H$ lowers the packing number to 18. The order-18 theorem then
gives internal cost at most 36 after that removal, so
$36le b(H)le37$.

These conditions reduce the configurations at degree six. The
direct inventory retains the original twelve minimum-degree
profiles at packing number 19.
