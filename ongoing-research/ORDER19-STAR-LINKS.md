# Seven independent neighbors and two changes of pivot

Let $J$ have order 19 and minimum degree at least eight. Write
$r=\nu_3(J)$, $e=e(J)$, and let $b(J)$ be the least number of
internal edges of a bipartition. Assume
$$
(r,e)\in\{(18,110),(18,111),(19,111),(19,112)\},
\qquad b(J)\ge2r+1.
$$

**Theorem.** At each degree-eight vertex the graph induced by its
neighbors has matching number **exactly two**. In particular the
four possible stars, with four through seven leaves, are excluded.

The [previous bounds](ORDER19-THIRD-SPOKE.md) give matching number
at most two and at least four edges. A graph with at least four
pairwise intersecting edges is a star with possible isolated vertices.
We also use the following two facts from the same argument.

* No vertex of degree $d\le15$ has a matching of size $\lfloor d/2\rfloor$
  in its neighborhood. We call such a matching full. Deleting the
  vertex and the matching leaves an order-18 graph with edge count
  minus packing number at least $92-15=77$. The [order-18 bound](ORDER18.md)
  and restoration of the matched edges and spokes would give $b(J)\le2r$.
* At degree eight even three disjoint pairs are impossible, by the
  [three-pair exclusion](ORDER19-THREE-PAIRS.md).

## The cut and its switches

Suppose $v$ has degree eight and its neighborhood $X$ consists of a
star with center $c$, $z$ leaves, and $7-z$ isolates, $4\le z\le7$.
Write $P=X-\{c\}$, $Y=V(J)\setminus X\setminus\{v\}$, and
$$
y=e(Y),\quad w=e(X,Y)=e-8-z-y,\quad L=y+z-2r-1.
$$
The cut separating $X$ has slack $L\ge0$ below the maximum permitted
crossing count $K=e-2r-1\le74$. In particular $y\ge30$ and $w\le66$.
Moving any set $S\subseteq Y$ to the side of $X$ gives
$$
\sum_{s\in S}(d_Y(s)-d_X(s))-2e(S)\le L\le y+z-37. \tag{1}
$$
Here $d_B(s)$ counts neighbors in $B$. At $y=30$ we have $L=0$,
so no vertex of $Y$ can have nine neighbors in $Y$.

For $x\in P$ write $T_x=N(x)\cap Y$, $t_x=|T_x|$. At a leaf $t_x\ge6$,
and at an isolate of the star graph $t_x\ge7$. We have the following
upper bounds on the number of disjoint edges in $T_x$.

| $t_x$ | Leaf | Isolate in $X$ |
|---:|---:|---:|
| 6 | 1 | impossible |
| 7 | 2 | 2 |
| 8 | 3 | 3 |
| 9 | impossible | at most 4 |
| 10 | 4 | 4 |

For a leaf add the pair $vc$ to the matching on $T_x$. For an
isolate use the matching itself. The degree-eight bound is needed
at six for a leaf and at seven for an isolate. A leaf seeing nine
would require matching number at most three on nine vertices, hence
at most 21 edges by the [matching bound](DEGREE-SUPPORT.md). Since
$y\ge30$, equality would force $y=30$ and the omitted vertex would
have nine neighbors in $Y$, impossible.

## What a short matching omits

The table forces at least one of the following configurations in $Y$.
Containment here permits further deletions inside the indicated set.

1. Five independent vertices.
2. Six vertices whose only possible edges lie on a fixed triple.
3. Seven vertices whose only possible edges lie on a fixed five-set.
4. A vertex of degree at most two in $Y$.

Indeed at six we have a star or a triangle with isolates, allowing
subgraphs. At seven, a Tutte–Berge separator of size $s$ leaves at least
$s+3$ odd components. At eight without a perfect matching it leaves
at least $s+2$. Merge even components into odd ones and triples of odd
components into single groups to attain the stated numbers. Between
different groups there are no edges. At seven the most unequal
group sizes for $s=0,1,2$ give $5+1+1$, $3+1+1+1$, and five singletons.
At eight the corresponding partitions for $s=1,2,3$ are the same.
For $5+1+1$ the alternative $3+3+1$ also needs consideration.
It has at most six edges on the seven vertices. It is treated below.
At $s=0$ on eight vertices the possibilities are $7+1$ and $5+3$.

The $3+3+1$ case has at most $6+24=30$ edges on $Y$, and equality
requires a vertex of degree nine in $Y$. The $5+3$ case has at most
$13+17=30$ and gives the same contradiction. The $7+1$ case gives
an isolated vertex in $T_x$. Finally at ten, without an isolate or
a perfect matching the four positive separator sizes give upper bounds
$30,27,27,30$ on the edge count, by concentrating all extra vertices
in one odd group. At zero the bound without an isolate is 24. Equality
at 30 with a positive separator makes every separator vertex universal
in $Y$. Thus $t_x=10$ requires an isolate in $Y$.

We treat configurations 1, 2, and 3 in order, then use their absence
to handle 4. In particular, when none of the first three occurs, every
member of $P$ sees at least eight vertices of $Y$. Each leaf sees
either eight with an isolate among them or ten with an isolate in $Y$.

## Five independent vertices

Let $D\subseteq Y$ be independent of size five, $B=Y-D$, and put
$f=35-y$. At most five pairs are missing in addition to the ten pairs
within $D$, and $L\le5-f$.

First, $Y$ has no isolated vertex. Such a vertex must belong to $D$,
and all five additional missing pairs must go from it to $B$. Then
$y=30$, and (1) forces all five members of $B$ to see all of $X$,
each of the four other vertices of $D$ to see at least five members
of $X$, and the isolate sees eight by minimum degree. This requires
$w\ge40+20+8>66$.

Every leaf sees at most three vertices of $B$. Suppose it sees at
least four. At $t_x=6,7$ the matching bounds require at least ten
missing pairs inside $T_x$, whereas at most $\binom{t_x-4}2+5\le8$
are missing. At eight a graph without a perfect matching either has
an isolate or misses at least ten pairs, by the separator counts above.
If exactly four members of $B$ occur, either alternative requires
at least four additional missing pairs inside $T_x$ (an isolate
in $D$ misses all four members of $B$). The omitted member $q$ of
$B$ then has $d_Y(q)\ge9-(f-4)$ and $d_X(q)\le7$, contradicting
(1). With all five members of $B$ present, at most eight pairs are
missing in $T_x$. An isolate would have to be in $D$ and miss all
of $B$, which we have excluded. This proves the claim.

### Reserving the edges before coloring

Put $C=B\cup\{c\}$. Reserve one triangle through $v$ on a star edge.
In the bipartite graph from $P$ to $C$ discard that base and enough
further edges to make the maximum degree at most five. A leaf has
degree at most four and an isolate at most five. At $c$ the total
number discarded, counting the reservation, is $\max(1,z-5)$.
In $B$ the five degrees are at most seven and sum to at most
$3z+5(7-z)=35-2z$. The sum of their excesses over five is at most
$7,6,6,6$ for $z=4,5,6,7$, respectively. Indeed concentrating the
degree sum in columns of size seven maximizes the excess. Thus at
most eight bases are unavailable in total.

Properly edge-color the remaining graph with the five vertices of
$D$, using the bipartite edge-coloring theorem. Each base and its
color give a triangle unless a required edge to $D$ is absent. Each
missing edge spoils at most one triangle, since the coloring is proper.
On $C$ take a packing of four triangles in the complete six-vertex
graph and lose at most one per missing pair. Such a packing is given
by partitioning into three pairs and taking the four even-parity
transversals. All these triangles use disjoint physical edges.

There are $7\cdot5+6\cdot5+15=80$ possible pairs from $D$ to
$P\cup C$ or within $C$. The remaining edges of $J$ are the eight
spokes and the $P,C$ bases. Therefore
$$
r\ge 1+4+e-8-80-8=e-91>r.
$$
This contradiction excludes configuration 1.

## Six vertices with all edges on a triple

Write $F$ for these six vertices and $B=Y-F$. Relative to the graph
with the triple complete and all pairs meeting $B$ present, there
are $f=33-y\le3$ further missing pairs. Thus $L\le z-4-f$. No
vertex of $Y$ is isolated, since even the three vertices outside
the triple in $F$ start with degree four.

A leaf sees at most three members of $B$. Indeed, if it sees all four
then $T_x$ misses at most $\binom42+3=9$ pairs, and an isolate there
would require at least four further missing pairs. If it sees exactly
three, it must have $t_x=8$, since at six or seven at most nine pairs
would be missing. Five vertices of $F$ miss at most nine pairs in
the template. Thus at least one further pair inside $T_x$ must be
missing, whether $T_x$ has an isolate or misses ten pairs. The
omitted $q\in B$ satisfies $d_Y(q)\ge10-f$, so $d_X(q)\ge14-z\ge7$.
It can be omitted by at most one leaf. There are at most four such
leaves, and the leaves together omit at least $2z-4$ contacts to $B$.

On the other hand (1) bounds all omissions from $X$ to $B$ by
$$
\sum_{q\in B}(8-d_X(q))\le4(L-1)+2f\le4z-20-2f<2z-4,
$$
since $z\le7$. This excludes configuration 2.

## Two vertices with few neighbors in the ten-set

We record a change of pivot that also applies without a star.
Suppose $Y$ consists of an eight-set $A$ missing at most one pair
and two other vertices. Suppose some $q\in A$ sees precisely
$U=A-\{q\}$ in $Y$, all members of $A$ see at least five vertices
of $X$, and every member of $P$ sees at least five of $A$.
If $q$ sees $c$, assume that it also sees a neighbor of $c$ in $P$.

If $q$ sees $c$, pair $c$ with such a neighbor. There remain $n$
neighbors in $P$, with $3\le n\le7$. Each sees at least four of $U$.
Any five of them see all of $U$ collectively since each vertex of $U$
misses at most three members of $X$. Hall's theorem matches
all $n$ of them into $U$. For $n=3,4,6,7$ the remaining vertices
of $U$ supply a full matching, leaving at most one vertex unmatched
in the entire link. At $n=5$ the remaining two might be the missing
pair. One endpoint sees a matched member of $P$, so rematch it to
that endpoint and use the freed vertex with the other endpoint.
This is a full matching at degree at most 15, impossible.

In particular, there cannot be two vertices in $Y$ of internal degree
at most two. At $y=30$, summing (1) on the other eight vertices gives
a contradiction, since the left side summed over singletons is at
least $60-4-66+12>0$. Thus $y\ge31$. Let $A$ be those other eight
vertices, missing $h$ pairs. Then $y\le32-h$, so $h\le1$ and
$L\le2-h$. Every vertex of $A$ sees at least $7-h-L\ge5$ members of
$X$. At most four vertices of $A$ see either low-degree vertex and
at most two meet a missing pair. Choose $q$ avoiding both. Every
member of $P$ sees at least seven vertices of $Y$, since at six
the four neighbors in $A$ would supply two pairs. Thus it sees at
least five in $A$. If $q$ sees $c$ but no leaf, it sees at most
$8-z$ vertices of $X$. In fact it sees at least $7-L\ge12-z$,
since $y\le32$. This verifies the change of pivot.

## Seven vertices with all edges on a five-set

Here $Y$ consists of an eight-set $A$, missing $h$ pairs, and
two nonadjacent vertices $u_1,u_2$ whose neighbors belong to the
same three-set $B\subset A$. Write $a$ for the number of missing
contacts from $\{u_1,u_2\}$ to $B$. Then
$$
y=34-a-h,\qquad L\le z-3-a-h.
$$
At $y=30$ we have $L=0$. The sum of the singleton gains on $A$
is at least $60-(6-a)-66+(10+a)=2a-2$, so $a\le1$.

If $a\ge2$ we therefore have $h\le1$ and $y\le32$. The preceding
pivot argument applies since $L\le2-h$, $q$ may be chosen outside
$B$ and off the missing pair, and the same degree bounds apply.

Assume $a\le1$. In particular $Y$ has no isolate and no leaf sees
ten vertices. Choose two distinct $b_1,b_2\in B$ both adjacent to
both $u_i$. Each sees at least $9-h-L\ge12-z$ vertices in $X$.
Thus each misses at most $z-4$ vertices of $X$, so some leaf sees
both, as $2(z-4)<z$. Call it $x$.

For $h\le2$, if $T_x$ contains both $u_i$, the two contacts $u_i b_i$
give two pairs. At seven or eight, add a full matching on the
remaining three or four vertices of $A$, respectively. At six the
two pairs suffice. If only one $u_i$ occurs, use its contact and
a full matching on the remaining $t_x-2$ vertices of $A$. If neither
occurs, use a full matching in $A[T_x]$. This contradicts the table.

It remains to treat $h=3,4$. At $y=30$ necessarily $z=7$ and
$w\ge65$, so at least six leaves see eight vertices of $Y$.
If $a=1$, the chosen two $b_i$ together miss at most $2h-2=4$
vertices of $X$, counting omissions with multiplicity, by (1).
If $a=0$, the omissions over all three members of $B$ total at most
$2h-3=5$. Some eight-contact leaf therefore sees two common neighbors
of the $u_i$. At $y=31$ we have $a=0,h=3$. For $z=6$ we have
$L=0,w\ge65$, so at least three leaves have eight contacts (the
center and isolate contribute at most twenty). The total omissions
on $B$ are at most three. For $z=7$ we have $L\le1,w\ge64$, so at
least five leaves have eight contacts and the omissions total at most
six. In either case an eight-contact leaf sees two members of $B$,
as otherwise each such leaf would contribute at least two omissions.

Use those two common neighbors as $b_1,b_2$. An eight-contact leaf
seeing them must contain both $u_i$ in its neighborhood. Otherwise
match the one present to a $b_i$ if necessary and use a perfect
matching on six or eight vertices missing at most four pairs.
After using both contacts, the four remaining vertices of $A$ must
miss at least three pairs, or they admit a perfect matching.
For $h=3$ this leaves neither $b_i$ incident to a missing pair,
forcing $L=1$ and $d_X(b_i)=8$. For $h=4$ we have $L=0$, so
each $b_i$ must meet a missing pair. Only the pair $b_1b_2$ is
available, and again $d_X(b_i)=8$.

Consequently every eight-contact leaf sees both chosen vertices and
omits two members of $A$ untouched by any missing pair. Each untouched
vertex sees at least $7-L\ge6$ vertices of $X$. There are at most
five untouched vertices, since three distinct missing pairs already
touch at least three vertices. At $y=30$ each can be omitted at most
once, insufficient for six leaves. At $y=31$ we are in the case
$L=1,z=7$. At least five leaves would require exactly five untouched
vertices, each omitted twice. But the two chosen vertices are untouched
and cannot be omitted at all. This finishes configuration 3.

## One low-degree vertex

Only configuration 4 remains. Let $u$ be the unique vertex with
$a=d_Y(u)\le2$. All seven members of $P$ see at least eight vertices
of $Y$, and each leaf sees eight with an isolate or ten with an
isolate in $Y$.

If $a>0$, each leaf sees eight including $u$, and misses every
neighbor $q$ of $u$ in $Y$. The edges avoiding $q$ in $Y$ number
at most $28+a-1\le29$. Hence
$$
8-z\ge d_X(q)\ge y-29-L=2r-28-z\ge8-z.
$$
Equality requires $r=18$, $a=2$, and the eight vertices other than
$u,q$ in $Y$ form a clique. In particular the seven vertices of
$Y$ outside $u$ and its two neighbors form a clique seen by every
leaf. All nonleaves of $P$ see both neighbors of $u$, so they cannot
have eight contacts and see at least six vertices of this clique.
Partition its edges into seven matchings by the sum of endpoint
labels modulo seven. Assign these matchings uniformly bijectively
to the seven members of $P$, retaining edges seen by their assigned
vertex. This gives a packing of expected size at least
$$
\frac{21z+15(7-z)}7>18
$$
for $z\ge4$, a contradiction.

### Moving two vertices together

We have $a=0$. Put $A=Y-\{u\}$, and let $g=36-y$ count missing
pairs of $A$. We have $L\le z-1-g\le6-g$. Since $d_X(u)=8$,
at $y=30$ the sum of the singleton gains on $A$ would be at least
$60-66+8>0$ with $L=0$. Hence $g\le5$.

If $s,t\in A$ are both missed by the same $p$ vertices of $X$,
write $i=1$ if $st$ is an edge and zero otherwise. Summing their
degrees in $A$ gives at least $16-g-(1-i)$, since the missing pair
$st$, if present in the complement, counts twice. Moving both in
(1) gives
$$
2p-1-g-i\le L\le6-g,\qquad 2p\le7+i. \tag{2}
$$
In particular no five rows of contacts from $X$ miss the same two
vertices of $A$.

### Choosing a pivot

Write $k=d_A(q)$ and $l=d_X(q)$ for a vertex $q\in A$.
We can choose $q$ with $k=7$ or with $k=8$ and $l\le7$.
Otherwise the vertices touching missing pairs
each touch at least two, so there are at most $g$ such vertices.
Only these can miss contacts to $X$. By (1),
$$
124-e+z-g=80-w\le gL+2g.
$$
The left equality counts all missing contacts between $X$ and $Y$.
For $r=18$, using $e\le111$ and $L\le z-1-g$, this requires
$13+z-g\le g(z+1-g)$. For $g=0,1$ this is impossible. For $g\ge2$
it is easiest to satisfy at $z=7$, where it requires
$(g-4)(g-5)\le0$. Thus only equality at $g=4,5$ is possible.
For $r=19$ the left side decreases by at most one and the upper
bound decreases by $2g$, impossible (at zero the right side vanishes).
Equality for $r=18$ requires every endpoint of a missing pair to have
singleton gain $L=6-g>0$. Moving both endpoints of that missing pair
would gain $2L$, contradicting (1).

### Matching at the new pivot

Write $U=N(q)\cap A$. We have $l\ge k-L$. If $q$ sees $c$ it
also sees a leaf, since $k-L\ge k+1+g-z>8-z$ (at $k=7$ there is a
missing pair). Match $c$ to one such leaf. Let $n$ count the remaining
neighbors of $q$ in $P$, so $n=l$ or $l-2$ and $0\le n\le7$.
Each misses at most two vertices of $U$. The number of missing
pairs of $U$ is at most $g-(8-k)$. It suffices to find a full
matching on these $n$ neighbors and $U$. The degree of $q$ is at
most 15.

Here is the Hall argument used below. When matching $j\ge3$ chosen
rows into exactly $j$ available vertices, each row sees at least
$j-2$. Only two obstructions are possible. All rows might miss
one common vertex, or $j-1$ rows might miss the same two. To
prevent them, reserve internal pairs in $U$ before matching the
rows. For $j\ge3$ at most one pair of columns is missed by
$j-1$ rows, because two such row sets intersect and each row
misses at most two. If that pair exists it contains every common
miss of all $j$ rows. Thus prescribing at most two vertices to be
covered by the internal pairs suffices. When $j\ge5$ there is at
most one common miss by (2), and it suffices to prescribe at most
one vertex (one of the pair if needed). With $j+1$ vertices available,
only two common misses of all $j$ rows can obstruct Hall.

* Let $k=7$. For $n=6,7$ match all $n$ rows to $U$. Every five see
  at least six vertices collectively by (2), and every row sees
  at least five. All seven together see all of $U$ since every
  $s\in U$ satisfies $d_X(s)\ge8-g-L\ge2$ by (1).
  For $n=5,4$ reserve one internal edge, leaving
  five vertices. At five rows prescribe at most one endpoint as
  above. At four rows cover one of any two common misses. Such an
  edge exists since $U$ misses at most four pairs. For $n=3$
  reserve two edges covering at most two prescribed vertices.
  Every vertex has at least two neighbors in $U$. Two nonadjacent
  prescribed vertices can take distinct partners. If adjacent,
  pair them and take an edge on the other five vertices. For
  $n\le2$, the inequality $n\ge k-L-2\ge g-1$ gives $g\le3$.
  Match the rows first. At most two pairs are missing on the
  remaining at least five vertices, which admit a full matching.
* Let $k=8$. For $n=6,7$ choose six rows and reserve one edge
  covering any common miss. No five rows miss the same two by
  (2). For $n=5$ reserve any edge, since six available vertices
  suffice. For $n=4$ reserve two edges covering at most two
  prescribed vertices. Again minimum degree in $U$ is at least
  two, and six vertices left after a prescribed pair contain
  an edge. For $n\le3$ we have $n\ge g$. Match the rows first.
  At most three pairs are missing among at least five vertices,
  which admit a full matching.

The elementary matching claims in the last two cases follow by
partitioning the complete graph into full matchings (add a dummy
vertex at odd order). Thus $q$ has a full matching, the final
contradiction. This proves the theorem.

## Two reserved pairs

Here is a separate consequence for the links that survive the theorem.
Return to $|X|=8$, $|Y|=10$, and fix **any** two disjoint edges
of $J[X]$. Choose one end of each as a center $c_i$, and write
$p_i$ for the other end. Put $P=X-\{c_1,c_2\}$. This six-set need
not be independent. Let $b$ be the number of
edges from the two centers to $P$. The possible edge between the
centers is separate.

**Proposition.** If $b\le6$, then for every five-set $D\subseteq Y$,
$$
e(P)+e(D)\ge e-r-91.
$$
In particular, for a two-vertex cover of the link with at most six
contacts to the other vertices of $X$, the ten-set has no independent
five-set. At $e-r=93$ this last exclusion also holds for $b=7$.
A two-vertex cover necessarily has distinct partners outside it,
since a matching of size two must use both cover vertices separately.

In fact let $D$ be any five-set in $Y$, $B=Y-D$, and
$C=B\cup\{c_1,c_2\}$. Reserve the two triangles through $v$ on
the fixed pairs. In the remaining $P,C$ incidence graph put
$$
R=\sum_{p\in P}(d_C(p)-5)_+,\qquad
F=|\{q\in B:d_P(q)=6\}|.
$$
Here the degrees exclude the two reserved bases. Necessarily
$$
e(P)+e(D)+\max(R,F)\ \ge\ e-r-87. \tag{3}
$$

Indeed each center has degree at most five after the reservations.
We can reduce all degrees to at most five with exactly $\max(R,F)$
further deletions. List each row as many times as its excess, and
pair as many entries as possible to distinct full columns of $B$.
Each paired entry deletes one incidence meeting both requirements.
Delete any remaining row excesses or one incidence per remaining
full column. Repeated occurrences in a row used distinct columns.

Use the five-color construction on $P,C$ with colors in $D$, and
pack seven triples on $C$ before accounting for missing pairs. The
translates of $\{0,1,3\}$ modulo seven partition the pairs. The
potential pairs from $D$ to $P\cup C$ or inside $C$ now number
$30+35+21=86$. Thus
$$
r\ge 2+7+e-8-e(P)-e(D)-86-2-\max(R,F)
=e-87-e(P)-e(D)-\max(R,F).
$$
This proves (3). The argument is valid for **every** five-set, and
$R\le b-2$ since the five columns of $B$ alone cannot cause row
excess.

At $e-r=93$ and $b\le7$, independent $P,D$ would give
$\max(R,F)\le5$, contrary to (3). If $b\le6$ and the proposed
bound fails, then $R\le4$, $F=5$, $e(P)+e(D)=e-r-92\le1$, and
we have equality throughout. All six vertices of
$P$ see all of $B$.

### The equality case and a second change of pivot

If a pair from $P$ to $D$ is absent, we may leave its endpoint in
$P$ with degree at most four after the deletions. Indeed use the
row excesses first and assign one of the at least $5-R$ remaining
full columns to that row. Permute the five colors so that the
missing pair spoils nothing. This improves the bound by one, which
is impossible. Thus $P$ sees all of $Y$. The same permutation
argument implies that any center with at most four remaining
contacts in $P$ sees all of $D$.

Also the missing pairs inside $C$ form a matching. Otherwise label
the seven points so that two incident missing pairs lie in a common
triple, again saving at least one. In particular each member of $B$
has at least five neighbors in $C$.

For any $q\in Y$ write $k=d_Y(q)+d_{\{c_1,c_2\}}(q)$, so
$d_J(q)=6+k$. If $5\le k\le7$, match as many of these $k$ neighbors
as possible to the six vertices of $P$, giving priority to the
centers with their distinct partners $p_1,p_2$. All neighbors in
$Y$ see all six vertices. This gives a full matching. At $q\in D$ we have $k\le8$ since $e(D)\le1$. Equality at eight
would require all five neighbors in $B$. Pair two of them together
and match the other six neighbors outside $P$ into $P$ as before.
Consequently $k\le4$ throughout $D$.

For $q\in B$ we have $k\ge5$. At eight or nine, first pair two
neighbors in $B$ to each other. There are at least three such
neighbors and their missing pairs form a matching. Match six of
the remaining neighbors into $P$ as before, obtaining a full
matching at degree 14 or 15. Hence $k\ge10$ on $B$. Each of the
five vertices in $B$ therefore sees at least four members of $D$.
But the total of $k$ on $D$ is at most twenty. Equality leaves
neither center any contact in $D$. At least one center has at most
four remaining contacts in $P$, since together they have at most
$b-2\le4$. This contradicts the permutation argument.

The theorem and (3) restrict all four profiles without removing an
entire minimum-degree profile. A link with two disjoint edges need
not have a two-vertex cover. Even when it does, the ten-set need
not have an independent five-set. The inequality alone does not
exclude all these configurations.
