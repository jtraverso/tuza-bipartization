# A gap in the degree sequence at order 19

**Theorem.** Let $J$ be a simple graph on 19 vertices with minimum
degree at least ten. Write $e=e(J)$, $r=\nu_3(J)$, and let $b(J)$
denote the minimum number of internal edges in a bipartition. Then
$b(J)\le 2r$ for
$$
r=18,\quad 109\le e\le112,\qquad\text{or}\qquad
r=19,\quad 111\le e\le112.
$$
In particular the proof at $(19,112,10)$ does not depend on the
open degree-three profile at $(15,101)$. It also settles the last
minimum degree at $(18,112)$ in the [previous list](order19-third-spoke.txt).

Suppose otherwise. Put $B=2r+1$ and $K=e-B$. Every cut crosses at
most $K\le75$ edges. Write $L_v=J[N(v)]$ for the link of $v$.
Two facts about reservations will be used.

1. If $d(v)\le D=e-r-77$, the link has no matching of size
   $\lfloor d(v)/2\rfloor$. Such a matching of size $m$ would
   reserve $m$ triangles through $v$. Delete $v$ and the matching
   edges. The remaining edge count minus packing number is at least
   $e-r-d(v)\ge77$. The [order-18 theorem](ORDER18.md) applies.
   Restoring the matching and placing $v$ on its cheaper side costs
   at most $2m$ internal edges. Here $14\le D\le17$.
2. At degree ten we may also forbid four disjoint edges and two
   triangles sharing exactly one vertex, each triangle meeting three
   different edges of the matching and together meeting all four.
   This is the [six-triangle reservation](ORDER19-TWO-TRIANGLES.md#a-cut-extension-with-six-reserved-triangles).
   In brief, deleting the pivot and the ten reserved link edges
   leaves edge count minus packing number at least $e-r-14\ge77$.
   If $j$ matching edges cross in the resulting cut, the cost of
   restoration is at most $4-j+2+5$ when both triangles split.
   With one monochromatic triangle its side has at least $6-j$
   neighbors of the pivot, giving cost at most $4-j+4+4+j$.
   With two, their common side has at least $8-j$ neighbors, giving
   cost at most $4-j+6+2+j$. Each bound is at most twelve.

When a link of order $k$ has no full matching, Tutte–Berge gives a
separator of size $s$ leaving at least $s+2$ odd components for even
$k$ and $s+3$ for odd $k$. Merge even components into an odd one,
and merge odd groups in threes until exactly that many groups remain.
There are no edges between groups. Each vertex in a group of size
$p$ has at most $s+p-1$ neighbors in the link and at least $k-9$,
by minimum degree ten in $J$.

## Ten neighbors span at most 26 edges

Assume a ten-vertex link has at least 27 edges. Its minimum degree
is at least one. With $s=0$ the two groups have sizes at least three
and span at most 24 edges. For $s=1,2,3,4$ the largest possible edge
counts are respectively $30,27,27,30$. These follow by making the
separator complete to all vertices and putting all excess group
vertices into one group. In each case we find the second reservation.

* At $s=1$ only sizes $7,1,1$ can reach 27. Write $c$ for the
  separator. If the seven-set lacks $k$ edges, then $k\le3$ and $c$
  has at least $4+k$ neighbors in it. Discard one endpoint per
  missing edge to find a four-clique of neighbors. Two of the
  other three vertices can be matched to distinct clique vertices,
  since at most three of the twelve contacts are missing. Pair the
  two remaining clique vertices together and match $c$ to a singleton.
  The two triangles use $c$ and one endpoint of each kind in the
  clique, pairing each internally matched vertex with a different
  externally matched one.
* At $s=2$ equality forces the full join of the separator $A,B$
  to a five-clique $a,b,c,d,f$ and three singletons. Match $A,B$
  to different singletons and use $ab,cd$. Take $aAc,aBd$.
* At $s=3$ equality forces a triple $a,b,c$ and four singletons,
  with a complete separator $A,B,C$ joined to all seven vertices.
  Match the separator to three singletons, add $ab$, and take
  $ABa,ACb$.
* At $s=4$ the separator and its contacts to the independent six-set
  lack at most three edges in all. At least three separator edges
  remain, so two of them share a vertex, say $AB,AC$. Call the
  fourth vertex $D'$. Choose two distinct common neighbors $c,d$
  of all four in the six-set. Use $Cc,D'd$ and match $A,B$ to two
  of the other four vertices. At most three missing contacts cannot
  prevent this. Take $ABc,ACd$.

This proves the bound. In particular four independent degree-ten
vertices cannot have the same neighborhood. Separating their ten
neighbors leaves at most $26+\binom52=36$ internal edges.

## Two independent seven-sets

Suppose two disjoint independent seven-sets have degree sums
$70+i,70+j$. Put $u=i+j\le2(K-70)$ and let $f$ be the number of
edges on the remaining five vertices. The number of edges between
the seven-sets is $w=140+u+f-e$. Their contacts with the five-set
have $70-(140+u-2w)=210+u+2f-2e$ missing pairs.

Decompose the complete bipartite graph between the seven-sets into
seven perfect matchings by cyclic shifts. Assign the five largest
surviving matchings to distinct vertices of the five-set. Each
missing contact spoils at most one triangle. We can also pack
$\max(0,f-8)$ triangles inside the five-set, using a two-triangle
packing of the complete graph and losing at most one per missing edge.
Consequently
$$
7r\ge9e-770-2u-9f+7\max(0,f-8)
\ge9e-770-4(K-70)-76.
$$
The last expression is at least 127 for $r=18$ and 145 for $r=19$,
contradicting $7r$. Thus two such sets are impossible.

## The possible links between degrees eleven and seventeen

Consider only degrees $k\le D$. Let $X=N(v)$ and let $Y$ be the
$18-k$ vertices outside the closed neighborhood. Separating $X$
gives $e(Y)\ge B-e(X)$. We show that a vertex of degree eleven or
twelve must see an independent seven-set and that no degree from
thirteen through $D$ is possible.

First record three common exclusions for the groups outside the
separator.

* Nine vertices in groups of sizes $5,1,1,1,1$ at $(k,s)=(11,2)$
  or $(12,3)$ give four singletons. Each must see the pivot,
  the whole separator, and all of $Y$ to reach ten, contrary to
  the common-neighborhood bound. Sizes $3,3,1,1,1$ give a cut
  of size at least $90-12=78$.
* Eight vertices with at most three edges and at least five isolates
  give a cut of size at least 74. At most one of the eight can have
  degree above ten. An isolate of degree ten misses one of the other
  eleven vertices. Put that missed vertex on the side of the eight.
  It has at most seven neighbors among them, so the internal cost
  is at most $3+7+26=36$.
* Eight or more independent vertices give at least 80 crossings.

At $k=11$ and $s=0$ the groups must have sizes $3,3,5$. This gives
$e(Y)\ge37-16=21$, so $Y$ is complete. A triple member sees both
partners, the pivot, and all seven vertices of $Y$. Pair the pivot
to one partner, the other to a vertex of $Y$, and pair the remaining
six. At $s=1$ four groups of size at least three cannot fit.
The common exclusions cover $s=2,3$. At $s=4$ we have seven
independent vertices.

At $k=12$ and $s=0$ the groups have sizes five and seven. Here
$e(Y)\ge37-31=6$. Each vertex of the five-set sees at least
five of $Y$ and at least three of its four peers. If some vertex
$x$ sees exactly five of $Y$, it sees all four peers. Its five
contacts span an edge since removing a vertex of $Y$ costs at most
five edges. Reserve that edge. Match the three remaining contacts
to three peers and the fourth peer to $v$. By Hall's theorem the
only obstruction is that all four peers miss the same remaining
contact, since each misses at most one. In that case take one of
these peers as the new $x$. Three of its peers now have the very
same five contacts as it does, so the construction succeeds.
If all five see all six vertices of $Y$, the five-set lacks at
most a matching. Some member sees all four peers. In its link use
one edge of $Y$, three pairs from the four unused vertices of $Y$
to the peers, and the pair from $v$ to the last peer. These five
pairs are full at degree eleven.

At $k=12,s=1$ the sizes must be $3,3,5$ and $e(Y)\ge37-27=10$.
Each triple member sees the pivot, the separator, both peers, and
all six vertices of $Y$. Reserve two disjoint edges of $Y$,
match its two remaining vertices to the peers, and pair the pivot
with the separator. At $s=2$ four groups of size at least three
cannot fit. The common exclusions cover $s=3,4$. Only $s=5$
remains, giving seven independent vertices.

For $13\le k\le17$ each group has odd size at least $k-8-s$.
When $s<k-9$, multiplying the least admissible odd size by the
number of groups rules out all cases except $k=14,s=0$.
For clarity the smallest products over this range of $s$ are
15, 14, 21, 18, and 27, respectively. At $s\ge k-9$ the
remaining groups either occupy nine vertices and span at most
three edges, or consist of eight singletons. These alternatives
give at least 84 and 80 crossings, respectively.

At $k=14,s=0$ the two groups have size seven and each lacks at most
a matching. Each member sees at least three of the four vertices
of $Y$.

Choose a member $x$ with five adjacent peers if one exists.
It sees all four vertices of $Y$. Match those four to its peers
and pair the remaining peer to $v$. By Hall, four pairs to its five
peers fail only if all five miss a common vertex of $Y$. Each of
those five must then see all six peers in its own group, since
it has only three contacts. At one of the five use its three
contacts against three of the other four with identical contacts.
The remaining three peers and $v$ have a perfect matching. If no
member has just five peers, the group is complete. At a member with
four contacts use three pairs to peers and pair the other three
peers and $v$ internally. With three contacts at every member,
matching all three to peers fails only if one contact is private
to that member. Seven different private contacts cannot fit in
$Y$. This completes the degree restrictions.

## Ruling out the seven independent neighbors

Suppose $I$ is such a seven-set and $W=V(J)-I$. Write
$e(I,W)=70+i$, so $0\le i\le K-70$. For $a\in W$ let
$m_a=7-d_I(a)$. Moving $a$ across the cut at $I$ gives
$$
d_W(a)\le 7-m_a+K-70-i.
$$
In particular, a vertex missing a member of $I$ has degree at
most $K-58-i\le D$. Here $K-58\le D$ follows from $r\ge18$.
The degree restrictions just proved give $d_J(a)\le12$ there.

Every member of $I$ has degree ten, eleven, or twelve. Either
of the last two would give another independent seven-set in
$W$, which we have excluded. Thus $i=0$. Choose $x\in I$ and
let $a,b$ be its two nonneighbors in $W$. Its ten neighbors
span at most 26 edges. Hence
$$
d_W(a)+d_W(b)\ge e-70-26+\mathbf1_{ab\in E(J)}.
$$
Since $d_I(q)\le12-d_W(q)$ for $q=a,b$, moving both to $I$
increases the cut by at least $2(e-96)-24=2e-216$.
This exceeds $K-70$ except at $(18,109)$, where both expressions
equal two. In that case equality forces $d_J(a)=d_J(b)=12$.
Since $x$ was arbitrary, **every** vertex of $W$ missing any
member of $I$ has degree twelve.

Now $a$ must have an independent seven-set in its neighborhood.
All members of any independent seven-set have degree ten, by
the preceding disjointness argument. Each eligible vertex in $W$
therefore sees all of $I$. The new set cannot mix $W$ and $I$.
It cannot lie in $W$ by disjointness and cannot equal $I$ because
$a$ misses $x$. This rules out equality. It follows that all
degrees are ten or greater than $D$.

## The high degrees

Call a vertex high if its degree exceeds $D$. Let $h$ be their
number. They account for all $2e-190$ units above degree ten.
Each accounts for between $D-9$ and eight. Thus the possibilities
are as follows, with the last column giving the sum of the numbers
of nonneighbors of the high vertices.

| $(r,e)$ | $D$ | $h$ | $8h-(2e-190)$ |
|---|---:|---:|---:|
| $(18,109)$ | 14 | 4 or 5 | 4 or 12 |
| $(18,110)$ | 15 | 4 or 5 | 2 or 10 |
| $(18,111)$ | 16 | 4 | 0 |
| $(18,112)$ | 17 | none | |
| $(19,111)$ | 15 | 4 or 5 | 0 or 8 |
| $(19,112)$ | 16 | none | |

When $h=4$, some degree-ten pivot sees all four. The high vertices
span at least four edges, so choose $AB,AC$ there and name the
fourth vertex $D'$. At most four contacts to the six other
neighbors of the pivot are absent. Choose two common neighbors
$c,d$ of all four among the six. Match $Cc,D'd$ and match $A,B$
to distinct unused neighbors among the six. Each has at least one
choice since a high vertex misses at most three vertices in all,
and a common unique choice would require six misses. Now use the
two triangles $ABc,ACd$.

### Five high vertices

Let $f$ count the edges on the five high vertices. Call a degree-ten
vertex good if it sees all five. For each degree-ten vertex $z$
let $m_z$ count the high vertices it misses. As each missing pair
among high vertices spends two units of the last column,
$$
M=\sum_z m_z\le12-2(10-f)=2f-8.
$$
There are at least $14-M\ge2$ good vertices. For a good pivot $v$
let $P$ be its five degree-ten neighbors. Every high vertex sees
at least two of $P$. Also
$$
26\ge e(L_v)\ge f+25-\sum_{z\in P}m_z,
\qquad\sum_{z\in P}m_z\ge f-1. \tag{1}
$$

For $f=10$ at least thirteen contacts from $P$ to the high
vertices survive. These give three disjoint contacts by König's
theorem, since two vertices cover at most ten. Match the two
remaining high vertices $A,B$ together. With $C,D',E$ the three
high vertices matched into $P$, take $EAC,EBD'$.

For $f=9$ some good pivot has four disjoint contacts. Otherwise
at each such pivot a cover of size three exists. If it contains
$j=1,2,3$ high vertices, it forces at least $(5-j)(2+j)$ missing
contacts. These numbers are $12,12,10$. In the last case the other
two high vertices have no contact with $P$, impossible. As $M\le10$,
the cover must consist of three vertices of $P$. The other two
miss all five high vertices. They use up the whole budget, so all
twelve other degree-ten vertices are good and must see both of them.
Their degree ten makes that impossible.

Take four contacts at the resulting pivot. Pair the unpaired high
vertex to one of the four matched high vertices along an edge $AB$,
dropping that contact. Of the three high vertices still matched into
$P$, at least one, $E$, sees all the other high vertices. Label the
other two $C,D'$ so that $AC,BD'$ are present, possible with only
one missing edge. Again use $EAC,EBD'$.

For $f\le8$ we have $M\le8$. At every good pivot a perfect contact
matching is impossible. Hall gives $j$ high vertices seeing at most
$j-1$ of $P$. Since $j\ge3$, the missing count is at least
$j(6-j)$, excluding $j=3$. At $j=4$ two vertices miss at least
four high vertices each. This spends all eight misses, so both
would have to see every one of the twelve good vertices. Hence
only $j=5$ remains. A unique vertex $u$ misses all five and sees
every good vertex. There are at least ten good vertices since only
three further misses are available. Thus there are exactly ten,
$M=8$, $f=8$, and the other three degree-ten vertices miss one
high vertex each. By (1) every good vertex sees at least two of
these three. This requires twenty contacts, whereas the three
vertices have just six degree-ten neighbors apiece. This last
contradiction proves the theorem.

## A separate deletion at minimum degree six

At $(r,e,\delta)=(19,111,6)$ every degree-six vertex has an
independent neighborhood. Indeed the
[two-spoke argument](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-an-independent-transversal)
gives matching number at most one in that neighborhood. If it
contains an edge, the nontrivial component is a star or triangle.
Delete one base edge $f$ and one spoke from the pivot to a vertex
covering all remaining link edges. The pivot is now in no triangle.
Every packing of the new graph extends in the original by the
triangle on $f$ through the pivot. Its packing number is therefore
at most 18. It is at least 17 by the two deletions, and its internal
cost is at least 37.

The pivot now has degree five. If the base and spoke meet at a
degree-six vertex, the new minimum degree can be four, otherwise
it is five. At 109 edges the [previous inventory](order19-third-spoke.txt)
excludes both degrees for packing numbers 17 and 18. This proves
the restriction. An independent neighborhood remains open.
