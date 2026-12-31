# Reserving two pairs before choosing the centers

Let $J$ be a graph of order 19 and minimum degree at least eight,
with $e$ edges and packing number $r=\nu_3(J)$. Suppose its minimum
internal cut cost satisfies $b(J)\ge2r+1$, where
$$
(r,e)\in\{(18,110),(18,111),(19,111),(19,112)\}.
$$
Fix a degree-eight vertex $v$, let $X=N(v)$, let $Y$ consist of the
ten vertices outside $X\cup\{v\}$, and write $z=e(X)$ and $y=e(Y)$.

**Theorem.** At all four pairs, if $z\le6$, the following restrictions hold.

* There is no independent five-set in $Y$ and no seven-set
  with two isolated vertices.
* Either $Y$ has a vertex of internal degree at most two, or $X$
  has no vertices of internal degree one and every isolate in $X$
  sees exactly nine vertices of $Y$.

For $r=19$ the first alternative in the second bullet is impossible.
Thus every degree-eight link with at most six edges has no degree-one
vertex and all its isolates see nine vertices of $Y$. At $(19,112)$
a link of this kind without a two-vertex cover forces a counterexample
in the still open profile $(15,101,3)$ with all other degrees at least six.

In fact a six-set in $Y$ with two isolated vertices must consist
of a complete four-set and two isolates.

The [star exclusion](ORDER19-STAR-LINKS.md) and the
[three-pair bound](ORDER19-THREE-PAIRS.md) give $4\le z\le13$ and
matching number exactly two on $X$. At any vertex of degree $d\le15$
a matching of size $\lfloor d/2\rfloor$ in its neighborhood would
contradict the [order-18 implication](ORDER18.md), since $e-r-d\ge77$.
We call such a matching full. We assume $4\le z\le6$ throughout the
argument. The cut separating $X$ and its switches give
$$
w=e(X,Y)=e-8-z-y\le66,\quad L=y+z-2r-1\ge0,\qquad
\sum_{q\in S}(d_Y(q)-d_X(q))-2e(S)\le L\quad(S\subseteq Y). \tag{1}
$$
In particular $y\ge31$.

## Delete the two bases first

There is a two-edge matching $M$ in $X$ such that the graph left on
$X$ after deleting its edges has a vertex cover of size at most two.
In addition we can take the two cover vertices to have distinct
partners among the other six vertices in the **original** graph.

Indeed start with any two disjoint edges. At most four edges remain.
If their graph is bipartite, its matching number is at most two, so
Kőnig's theorem applies. Otherwise it contains a triangle. The only
obstruction is a triangle and a disjoint edge. In this case each edge
of $M$ touches the triangle, or else a third edge from the triangle
could be added to $M$. Neither is internal to the triangle, whose
three edges are still present. Replace $M$ by the disjoint edge and
the edge between the two triangle vertices touched by $M$. Those
two vertices now cover all remaining edges.

For a minimum cover of size two, both vertices have neighbors
outside the cover. If distinct partners cannot be chosen even in
the original graph, all edges would lie on a triangle. For a
one-vertex cover, take an original two-edge matching touching
the center. Such a matching exists by exchanging an edge incident
with a neighbor of the center if necessary. Choose the second
center on the other matching edge. These partners need not use
the bases reserved in $M$.

Let $H=J-v-M$. Its order is 18 and $e(H)=e-10$. Every packing of
$H$ extends by the two reserved triangles, so $\nu_3(H)\le r-2$.
Write $c_1,c_2$ for the centers and $P=X-\{c_1,c_2\}$. In $H$,
$P$ is independent and the centers together send at most four
edges into $P$. All packing constructions below take place in $H$.
The full matching tests take place in $J$.

## Five colors

Suppose $D\subset Y$ is independent of size five. Let $B=Y-D$ and
$C=B\cup\{c_1,c_2\}$. Reduce the bipartite graph from $P$ to $C$
to maximum degree five. The total degree excess above five in $P$
is at most four, since a row can exceed five only by using center
edges. On the other side only the five columns of $B$ can have
degree six. Every such column meets every row, so a single deletion
can pay for one unit of row excess and one full column. Pair as many
of these demands as possible, then handle the remaining ones singly.
The cost $E$ is the larger of the two totals, hence at most five.

Color the remaining edges properly with the five vertices of $D$.
Use the corresponding triangles and the seven triples of a Fano
plane on $C$. The latter can be obtained by translating $\{0,1,3\}$
modulo seven. Each missing pair to $D$ or inside $C$ costs at most
one triangle. There are $65+21=86$ possible pairs in these categories.
Thus
$$
r\ge2+7+e(H)-86-E=e-87-E.
$$
This is impossible unless $e-r=92$, $E=5$, and equality holds.
Then all six vertices of $P$ see all five of $B$. The equality
argument of the [two-pair inequality](ORDER19-STAR-LINKS.md#the-equality-case-and-a-second-change-of-pivot)
applies here as well. We give the details to account for the change
in the order of reservation.

For a missing pair from $P$ to $D$, assign a spare full column
to the corresponding row after paying all row excesses. The row
then has degree at most four and we may permute the colors to avoid
that loss, impossible. Hence $P$ sees all of $Y$. For the same
reason both centers see all of $D$ (each has degree at most four
into $P$ in $H$). The missing pairs within $C$ form a matching,
or two could lie on one Fano triple.

At $q\in Y$ let $k$ count its neighbors in $Y$ and the two centers.
The degree in $J$ is $6+k$. At $5\le k\le7$, match as many of those
neighbors as possible into $P$, giving the centers priority on their
distinct original partners. This matching is full. Thus $k\le4$ on
$D$. At $q\in B$, $k\ge5$, and for $k=8,9$ one first matches two
neighbors in $B$ together, then six into $P$. There are at least
three neighbors in $B$ and they contain an edge. So $k\ge10$ on
$B$. This requires at least twenty edges to $D$, yet the five
vertices there have at most twenty contacts including both centers.
This contradiction excludes the independent five-set.

## Six colors and five additional triangles

Suppose $D\subset Y$ has six vertices, with edges supported on
at most four of them. Set $B=Y-D$ and $C=B\cup\{c_1,c_2\}$.
Here $P,C,D$ have six vertices each. Color **all** pairs of the
complete bipartite graph from $P$ to $C$ by addition modulo six,
using the six labels of $D$. Keep only the bases present in $H$.

We may assign the labels to realize the following array. The six numbered
positions in the body of the array are absent bases. The numbers in the
cells denote colors, not additional edges.
$$
\begin{array}{c|cc}
 & c_1\ (0)& c_2\ (1)\\ \hline
p\ (0)&0&1\\
p'\ (3)&3&4\\
p''\ (5)& *&0\\
p'''\ (2)& *&3
\end{array}
$$
The stars impose no condition. Indeed each center misses at least
two rows, and the two columns together miss at least eight positions.
There are at least two common missed rows. Choose them first, and
use as the second column one missing at least four rows.

For a missing cell of color $d$, both edges from its endpoints to
$d$ are unused by the colored bases. Use these free edges to support
the following five pairs of $D$, taking the third vertex as indicated.
$$
\begin{array}{c|ccccc}
\text{pair}&01&34&03&04&13\\ \hline
\text{third vertex}&p&p'&c_1&c_2&c_2
\end{array}
$$
These triangles are pairwise edge-disjoint. In particular the two
pairs using $c_2$ use four distinct colors. The only pair on
$\{0,1,3,4\}$ not represented is $14$. Label the support of $D$
so this pair is absent whenever possible. We can therefore use
$e(D)-\epsilon$ pairs, where $\epsilon=1$ for a complete four-set
with two isolates and zero otherwise. In this count first suppose
all pairs from $D$ to $P\cup C$ are present. Restoring the actual
graph loses at most one triangle per missing pair, including in
these five additional triangles.

Put $g_C=e(H[C])-\nu_3(H[C])$. We have $g_C\le11$, with equality
only for a complete six-set. In fact the complete graph packs four
triangles by the parity construction on three pairs. The three
uncovered pairs can be any perfect matching, so one prescribed
missing pair costs no triangle, and each further missing pair costs
at most one. Counting the 72 possible pairs from $D$ to $P\cup C$
gives
$$
r\ge 2+e(H)-72-g_C-\epsilon=e-80-g_C-\epsilon. \tag{2}
$$
Thus the only possible case has $e-r=92$, $D$ containing a complete
four-set, and $C$ complete in $H$.

## Why two isolates on seven vertices are impossible

Suppose $Y$ contains two vertices $u_1,u_2$ and a five-set $Q$
such that each $u_i$ is isolated within those seven vertices.
Apply (2) to the two isolates and **any four** vertices of $Q$,
keeping the centers and $M$ fixed. It follows that $Q$ is a clique.
Moreover both centers see every vertex of $A=Y-\{u_1,u_2\}$,
and $A$ itself is an eight-clique, since for each omitted vertex
of $Q$ the other three vertices of $A-Q$ and the omitted vertex
lie together in $C$.

Now $y\le34$, so $L\le3$. Each $s\in A$ sees at least $7-L\ge4$
vertices of $X$ by (1). Fix $q\in Q$. Its neighborhood consists
of $U=A-\{q\}$, both centers, and some members of $P$. Pair the
centers, which are adjacent in $H$. We claim that the remaining
neighbors in $P$ can all be matched to $U$.

For $x\in P$ let $h=d_X(x)$ in $J$. Since the centers are adjacent
in $H$, at most three edges remain from them to $P$ in $H$. Restoring
$M$ adds at most one at each vertex, so $h\le3$. At most three
members of $P$ have $h\ge2$, and at most one has $h=3$.
At $h=0,1$ the vertex sees at least seven of $Y$, since at six
the four neighbors in $A$ give two pairs in addition to one through
$v$ at degree eight. At $h=2$ it sees at least six of $Y$. Otherwise
it has degree eight, sees at least three vertices of $A$, and has
a center among its two neighbors in $X$. Match that center to one
of the three, pair the other two, and pair $v$ with the other
neighbor in $X$. At $h=3$ it sees at least four of $Y$.

Thus neighbors of $q$ in $P$ see at least four, three, or one
vertices of $U$ in these respective cases. These bounds give Hall's
condition through size four. Any five collectively see all of $U$
because its vertices miss at most four of $X$. Match the remaining
clique vertices in pairs. This gives a full matching at $q$ of
degree at most 15, a contradiction.

## Consequences for the light neighbors

Call $x\in X$ light when $h_x=d_X(x)\le1$, and put
$T_x=N(x)\cap Y$. At least two vertices are light, since
$\sum h_x=2z\le12$. The bounds in the [short matching analysis](ORDER19-STAR-LINKS.md#what-a-short-matching-omits)
use only the degree of $x$ in $X$, the degree-eight matching bound,
and the cut inequality. To recall the argument, $|T_x|\ge7-h_x$.
At six the matching number on $T_x$ is at most one, which gives an
independent five-set or six vertices supported on a triple. At seven
it is at most two. At eight there is no perfect matching. These tests
use the pair through $v$ to the unique neighbor in $X$ when $h_x=1$.

The Tutte–Berge partitions at seven and eight now leave only eight
with an isolate. Indeed the other partitions give the excluded
independent five-set, six vertices supported on a triple, seven with
two isolates, or at most 30 edges in $Y$ as in the cited analysis.
At nine a vertex with $h_x=1$ would require matching number at most
three on nine vertices, allowing at most 21 edges there and 30 in $Y$.
At ten the lack of a perfect matching forces an isolate in $Y$,
since without one the edge bound is 30. Consequently every light
vertex sees at least eight in $Y$. Unless some vertex has degree at
most two in $Y$, every light vertex is an isolate in $X$ seeing nine.

## A pivot with eight neighbors in the nine-set

Now take $r=19$ and suppose $u\in Y$ has $a=d_Y(u)\le2$. We prove
this impossible at both edge counts. Put $A=Y-\{u\}$ and let $g$
be the number of missing pairs in $A$. Since $L\ge0$, we have
$y\ge33$. At $y=33$ necessarily $L=0$ and
$$
\sum_{q\in A}(d_Y(q)-d_X(q))\ge66-a-66+8-a>0,
$$
impossible. Hence $y\ge34$, $g=36+a-y\le4$, and
$L\le z-3+a-g\le5-g$.

There exists $q\in A$ adjacent to all other members of $A$, missing
$u$, and missing at least one member of $X$. To prove this, count
the missing contacts between $A$ and $X$:
$$
72-w+d_X(u)\ge 124-e+z-g.
$$
Here $w=e-8-z-y$ and $d_X(u)\ge8-a$.
For $s\in A$ let $f_s$ be its number of missing neighbors in $A$,
and $m_s=8-d_X(s)$. The set $W$ of endpoints of missing pairs in
$A$ has
$$
\sum_{s\in W}m_s\le gL+2g.
$$
Indeed $m_s\le f_s+d_Y(s)-d_X(s)$. For each missing pair the two
singleton gains sum to at most $L$ by (1). To avoid double counting
negative gains, use only their positive parts. Their sum on a missing
pair is still at most $L$, by the singleton bound if one is negative.
Summing these bounds over all missing pairs proves the inequality.

Outside $W$ each of the $a$ possible neighbors of $u$ misses at
most $\max(0,L-1)$ contacts to $X$. If the desired $q$ did not
exist, this would imply
$$
12+z-g\le g(L+2)+2\max(0,L-1).
$$
For $g=0$ this is impossible since $L\le5$. For $g\ge1$ substitute
$L\le z-1-g$. The right side minus the left is nondecreasing in
$z$, hence is at most its value at six. There the inequality requires
$18-g\le g(7-g)+2(4-g)$, or $(g-3)^2+1\le0$.

Write $U=A-\{q\}$ and $l=d_X(q)$, so $8-L\le l\le7$. There is
one precaution in choosing $q$. No $h_x$ exceeds five, since one
link edge must avoid each vertex. At most one $x$ has $h_x=5$
(two would require nine edges). If this $x$ sees only two members
of $Y$ and one is $u$, it might see $q$ but none of $U$. We need
to avoid this only when $x$ would have no partner in $X\cap N(q)$.
This would require $l\le3$, hence $L=5$, $z=6$, $a=2$, $g=0$.
In that situation the two neighbors of $u$ account for at most
eight omissions, leaving at least ten elsewhere. No one vertex
accounts for ten, so we can choose $q$ avoiding the unique contact
of $x$ in $A$.

## Matching at the new pivot

Take a maximum matching of size $m$ on the $l$ neighbors in $X$,
covering the possible exceptional vertex just discussed if it is
present. This is possible by exchanging one matching edge. The $n=l-2m$
unmatched vertices form an independent set $R$. Since $X$ contains
two disjoint edges, $n\le6$. Also
$$
\sum_{x\in R} h_x\le z-m\le6,
$$
because the matched edges avoid $R$. We must match $R$ into $U$
and pair the remaining vertices of $U$ up to parity.

Every light row in $R$ sees at least six members of $U$. Each other
row sees at least $5-h_x$ by minimum degree, and at least one by
the precaution above. These nonlight rows can be matched first.
There are at most three. If three, all have $h_x=2$ and at least
three choices. If two, at most one has $h_x\ge4$, so match it first
if present. The light rows then have enough choices in any order.

We give details on leaving a full matching inside $U$. Initially at
most $g\le4$ pairs of $U$ are missing. A complete graph on $k$ vertices
has $k-1$ edge-disjoint perfect matchings for even $k$ and $k$ full
matchings for odd $k$, by the round-robin construction. Thus at
$n\le2$ the remaining at least six vertices suffice.

For $3\le n\le5$ we can remove a missing pair with each light choice
while at least two missing pairs remain. Indeed their endpoints then
number at least three, and a light row misses at most two vertices of
$U$. We need at most three missing pairs left at $n=3$,
and at most two at $n=4,5$. At $n=3$ a light row is needed only
if $g=4$. Then $L\le1$, $l=7$, $m=2$, and the bound on the degree
sum in $R$ ensures a light row. At $n=4,5$ at least one row is
light, and if $g=4$ then $l=7$, $n=5$, $m=1$, and at least three
rows are light. This proves the required bounds.

At $n=6$ we have $l=6$ and $m=0$. If the two unused vertices $s,t$
are nonadjacent, (1) gives
$$
d_X(s)+d_X(t)\ge16-g-1-L\ge10.
$$
At least six of these contacts go to $R$. Each contact $xs$ with
$x\in R$ allows us to rematch $x$ to $s$ and pair its old partner
with $t$, unless that last pair is missing. The same holds with
$s,t$ interchanged. The six obstructions would be distinct missing
pairs inside $U$, which has at most four. Thus a full matching
exists at $q$ in every case. Its degree $8+l$ is at most 15, a
contradiction.

## When the isolates see nine vertices

**Subsequent result.** The [six-triangle reservation](ORDER19-TWO-TRIANGLES.md) uses
the next paragraph to exclude this case at both edge counts for
$r=19$. It bypasses the conditional degree-three reduction below.

For $r=19$, the last argument leaves no degree-one vertex of $X$.
Every isolate in $X$ sees exactly nine vertices of $Y$. In addition,
**every eight vertices of $Y$ have a perfect matching**, by the same
Tutte–Berge alternatives used for the light rows. This conclusion
uses the absence of a vertex of degree at most two in $Y$.

Here is a more precise dependency at $(r,e)=(19,112)$. If $J[X]$
has no two-vertex cover, we can produce an order-19 counterexample
with $(r',e',\delta')=(15,101,3)$ in which all other degrees are
at least six. This is an implication to an open profile.

First, the nonisolated vertices of $X$ have independence number at
most two. Otherwise an independent triple among them consumes all
six edges, having two neighbors apiece. The rest of the nonisolated
vertices also have degree at least two, so there are at most three
of them. Three would give a 2-regular bipartite graph on six vertices,
with a perfect matching. At most two would give a two-vertex cover.
Both are impossible. There are at least two isolates by the sum of
degrees, and at most four since the matching number is two.

Each isolate $x$ misses a unique $q_x$ in $Y$. We claim that some
$q_x$ is not universal in $Y$. Suppose all are universal. Fix one
of them, $q$. As $q$ misses at least one vertex of $X$, its degree
is at most 16. A full matching is still forbidden at 16 in this
particular profile because $112-19-16=77$.

In the neighborhood of $q$, pair off as many of its nonisolated
neighbors from $X$ as possible, using edges of $X$. At most two
such neighbors remain. Each has at least two neighbors in $Y-\{q\}$:
its degree within $X$ is at most four, since the other endpoint
degrees are at least two wherever positive. More explicitly, degree
five would require at least $5+5\cdot2>12$ in the degree sum.
Match the remaining one or two vertices, if present, to distinct
members of $Y-\{q\}$.

The remaining subset of $Y$ has size seven, eight, or nine and a
full matching, by extending a seven-set to eight or restricting a
nine-set to eight. It remains to absorb at most three isolates of
$X$ seen by $q$. Each misses at most one vertex of this remaining
set, and any missed vertex is universal in $Y$.

* At even size, break one matching edge for one or two isolates
  and two edges for three isolates. Match them into the freed
  endpoints. For two isolates with a common miss, choose an edge
  avoiding it. The other cases follow from Hall's theorem.
* At odd size leave the matching intact for one isolate, and break
  one edge for two or three. For one or three isolates with a
  common miss, arrange that the exposed vertex is different from
  it and choose any required broken edge avoiding it. This is
  possible because if the exposed vertex is the common miss, it
  is universal and can replace either end of a matched edge.
  Hall's theorem again applies.

This constructs a full matching at $q$, proving the claim.

Now fix $x$ with $q_x$ nonuniversal and choose $a\in Y-\{q_x\}$
nonadjacent to $q_x$. The degree-ten neighborhood of $x$ consists
of $v$ and $Y-\{q_x\}$, with $v$ isolated there. Take a perfect
matching on $Y-\{q_x,a\}$. Its four pairs expose $v,a$ and the
third vertex $q_x$ misses both. The [external spoke lemma](ORDER19-THIRD-SPOKE.md#the-third-spoke-can-leave-the-neighborhood)
applies since $112-19-10\ge77$. Its child has 98 edges, packing
number 15, and minimum internal cost 30. Reattaching $x$ just to
$v,a,q_x$ gives the asserted graph with 101 edges and minimum
internal cost 31. Every other vertex lost at most two edges.
In particular the only degree-three vertex has an independent
neighborhood.

The implication is useful for both the low-degree and the
degree-eight questions. It does not close the target profile.
