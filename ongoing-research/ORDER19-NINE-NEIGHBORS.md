# Comparing nine-vertex neighborhoods at order 19

**Theorem.** Suppose $J$ has order 19, minimum degree at least nine,
$e\in\{111,112\}$ edges, and maximum edge-disjoint triangle packing
size 19. Then some bipartition has at most 38 internal edges.

The [degree-ten proof](ORDER19-DEGREE-GAP.md) handles minimum degree
at least ten. Assume throughout that the minimum degree is nine and
every cut has at least 39 internal edges. Hence every cut has at most
$K=e-39\le73$ crossing edges. For a vertex $v$ of degree $k$ put
$X=N(v)$ and $Y=V(J)\setminus(X\cup\{v\})$. Write $e(S)$ for the
edge count on a set $S$. Separating $X$ gives
$$
e(X)+e(Y)\ge39. \tag{1}
$$

We use the two reservations in the [degree-ten proof](ORDER19-DEGREE-GAP.md).
They require no minimum degree. For $k\le D=e-96$ the link $J[X]$
cannot have a matching of size $\lfloor k/2\rfloor$, called a full
matching below. Indeed deleting the pivot and the matching leaves
edge count minus packing number at least $e-19-k\ge77$, so the
[order-18 theorem](ORDER18.md) applies. At degree ten we may also
forbid four disjoint pairs and two triangles with exactly one common
vertex, each triangle meeting three pairs and together meeting all
four. Here and below the pairs must be edges. See the
[six reserved triangles](ORDER19-TWO-TRIANGLES.md#a-cut-extension-with-six-reserved-triangles)
for the cut calculation.

## 1. Two bounds on links

For $k\le D$, Tutte–Berge supplies a separator of size $s$ in the
link. Outside it we can form $s+2$ odd groups for even $k$ and
$s+3$ for odd $k$, with no edges between groups. Absorb even
components into odd groups and merge any excess odd groups in threes.
The minimum degree within the link is at least $k-10$, so each
group has size at least $k-9-s$. In particular a group of size
one has no contacts in the link outside the separator.

At degree nine the link spans at most 21 edges. For $s=0,1,2,3$
the upper bounds are $21,18,18,21$, obtained by giving the separator
all possible edges and concentrating the vertices beyond one per
group in a single group. At $s=0$ reaching 18 requires two
singletons and a seven-set. At $s=1,2$ equality requires a complete
separator joined respectively to a five-clique and three singletons,
or a triple and four singletons. At $s=3$ there are six independent
vertices. In particular, at 21 edges the link is either two isolates
and a seven-clique or a three-clique joined to six independent vertices.

At degree ten the link spans at most 26 edges. If there is no isolate
the [ten-neighbor argument](ORDER19-DEGREE-GAP.md#ten-neighbors-span-at-most-26-edges)
applies directly. Otherwise, suppose the other nine vertices span
at least 27 edges. If every eight of them have a perfect matching,
the [nine-vertex lemma](ORDER19-TWO-TRIANGLES.md#finding-the-configuration-on-nine-vertices)
gives the forbidden reservation. Otherwise some eight lack a perfect
matching and span at least 19 edges. Without an isolate the bounds
for separator sizes zero through three are $13,17,16,18$. Thus one
of the nine has degree at most one there. Deleting it leaves eight
vertices with at most two missing pairs. Choose a five-clique by
discarding one endpoint of each missing pair and trimming if needed.
Match the other three vertices to distinct clique members $C,F,E$,
possible since each sees at least three. Pair the remaining clique
members $A,B$ and use the triangles $EAC,EBF$. This proves the bound.

## 2. A packing on three parts

Let $I$ be an independent seven-set. No degree-nine member $x$ of
$I$ can see an independent six-set $P$. Indeed $x$ sees three of
the remaining six vertices $R=V(J)\setminus(I\cup P)$. Write
$f=e(R)$. Between $I-\{x\},P,R$ there are $e-f-9$ edges.
Decompose the complete tripartite graph on those three six-sets
into 36 triangles using addition modulo six. Each absent cross
edge spoils at most one triangle, so there are at least
$$
36-(108-e+f+9)=e-81-f\ge30-f
$$
surviving triangles. If $f<15$, pack four triangles on the complete
six-set leaving a perfect matching that contains a prescribed
missing edge. For instance partition the vertices into the three
pairs of that matching and take the four even-parity transversals.
At most $14-f$ further triangles are lost, giving at least twenty
in total. If $f=15$, retain fifteen tripartite triangles. At least
$e-15-42-30\ge24$ edges from $I\cup P$ to $R$ remain unused.
Some vertex of $I\cup P$ has two unused contacts. Put their pair
in the perfect matching left on $R$ and form one additional triangle.
Again we have twenty.

Two disjoint independent seven-sets are impossible as well. The
[seven-set packing calculation](ORDER19-DEGREE-GAP.md#two-independent-seven-sets)
uses degree sums $70+i,70+j$ only through $i+j\le2(K-70)$.
It holds also for negative $i,j$ and gives
$7\cdot19\ge9e-770-4(K-70)-76\ge145$, a contradiction.

## 3. Small groups in larger links

Let $P$ be the union of the groups outside a link separator at
degree $11\le k\le D$, and write $p=k-s$. A singleton $x$ in $P$
can see only the $19-p$ vertices outside $P$. We give exclusions
that will be used at several degrees.

**Ten vertices.** If $p=10$ and there is a singleton, it sees all
nine outside vertices. By (1) the other nine vertices of $P$ span
at least 18 edges. Thus only group sizes $7,1,1,1$ are possible
among partitions with at least four groups. Indeed the next largest
count is $\binom52+\binom32=13$.

**Nine or eight vertices.** If $p=9$ with at least five groups,
then $e(P)\le10$ and there are at least three singletons. If $p=8$
with at least six groups, then $e(P)\le3$ and there are at least
five singletons. In either case a singleton of degree ten is
impossible. For nine vertices (1) would give at most $26+10$,
and for eight it gives at most $26+3+7$ since the one missed
outside vertex sees at most seven members of $P$. We treat degree
eleven separately below.

For a degree-nine singleton let $M_x$ consist of its missed vertices
outside $P$. The complement of its closed neighborhood is
$(P-\{x\})\cup M_x$. At nine vertices it spans at most $10+8=18$
edges and at eight at most $3+14+1=18$. Thus (1) forces equality
and a 21-edge link at $x$. Every missed vertex sees all of
$P-\{x\}$, so the miss sets at distinct degree-nine singletons
are disjoint. The cut around $N(x)$ has exactly 39 internal edges.
Each member of $M_x$ sees all eight others on its own side,
apart from the isolated pivot $x$ of that side, so it must see at
least eight vertices of $N(x)$ as well.

At $p=8$, a singleton $z$ of degree eleven sees all eleven outside
vertices. Its link has at least $39-3=36$ edges. With separator size
zero the three odd groups must have size at least three, giving
at most 16 edges. For sizes one through four the bounds are
$10+21,19+10,27+3,34$. This excludes degree eleven. Consequently
all the singletons in either case have degree nine.

In the link at $x$ the original pivot $v$ has degree between
$k-10$ and $s$. For $p=9$ the possible $(k,s)$ are
$(11,2),(12,3),(13,4),(14,5)$ or larger with at least nine groups.
At $k\ge13$ at least seven groups give $e(P)\le3$, contradicting
equality. For $p=8$ any $k\ge13$ gives eight singletons and again
violates equality. In the remaining cases the only possible
degree of $v$ in a 21-edge link is three. Thus the link is a
three-clique joined to an independent six-set containing $v$.
All of $Y\setminus M_x$ lies in this independent set, since $v$
misses $Y$. Exactly three of the separator vertices survive in the
link, so $M_x$ contains at least one member $u$ of $Y$. Indeed
$|Y\setminus M_x|=5$ and $|Y|\ge6$. As $u$ misses $v$, it sees
all five vertices of $Y\setminus M_x$. At another singleton $x'$
the disjoint miss sets imply that $Y\setminus M_{x'}$ contains
$u$ and at least one of those five vertices. This contradicts
independence.

## 4. Degrees thirteen through the reservation limit

The following are the possible group sizes before using the preceding
exclusions. The entries follow by giving each group at least the
smallest positive odd integer at least $k-9-s$.

| Degree | Cases with $p>10$ | Cases with $p\le10$ |
|---:|---|---|
| 13 | $s=1$, four triples | $s=3,4,5$ |
| 14 | $s=0$, sizes $5,9$ or $7,7$, or $s=2$, four triples | $s=4,5,6$ |
| 15 | none | $s=5,6$ |
| 16 | $s=0$, sizes $7,9$ | $s=6,7$ |

For $p\le10$ there are at least six groups and a singleton, so
Section 3 applies. At degree thirteen the four triples allow at
most $12+12=24$ edges, and $Y$ at most ten. At degree fourteen
with four triples we have $e(Y)\ge39-25-12=2$. Each triple
member sees both peers, both separator vertices, $v$, and all
four vertices of $Y$. In its link pair $v$ to one separator
vertex and its other separator vertex to a peer. This last
edge exists since every triple member must see both separator
vertices. Use an edge of $Y$ and match the second peer into
the unused part of $Y$. These are four pairs at degree nine.

In the $5,9$ case each member of the five-set sees all four
peers and all four of $Y$. Match three of each to one another
and the last peer to $v$. In the $7,7$ case there are at least
$111-14-42-6=49$ contacts to $Y$ out of 56. Some seven-set
misses at most three contacts, so choose a member seeing all
four of $Y$. It sees four, five, or six peers. With five peers
match four of them to $Y$ and the last to $v$. Three omissions
cannot prevent this by Hall. With six peers choose an edge on
them first and reserve it. Such an edge exists since each
member sees at least four peers. With four peers skip this
reservation. Of the four available peers three can be matched
into $Y$ since there
are at most three omissions in a four-by-four array.
Pair the fourth with $v$. This supplies a full matching in
each case. Finally, at degree sixteen a member of the seven-set sees
all six peers and both vertices of $Y$. Match one peer to $Y$
and pair the other five and $v$ internally. This excludes every
degree from thirteen through $D$.

## 5. Three vertices with the same nine neighbors

The case $p=10$ left by Section 3 occurs at $(k,s)=(11,1)$ or
$(12,2)$. Let $T$ be the three singletons, $C$ the seven-set,
and $B$ the nine vertices outside $P$. Every member of $T$ sees
exactly $B$. Write $B'=B-\{v\}$, $a=e(B)$, and $g=21-e(C)$.
Applying (1) at a member of $T$ gives
$$
18+g\le a\le21,\qquad L=a-18-g\ge0.
$$
Here $L$ is the slack above 39 for the cut separating $B$.
Since $v$ has just $s$ neighbors in $B$, the classification in
Section 1 leaves the following possibilities.

* Two isolates and a seven-set cannot occur. A vertex of degree
  one or two in the seven-set would leave at most $15+2$ edges.
* With a separator of size one or two, $a=18$ and $v$ is one of
  the singleton groups. Thus $B'$ contains a six-clique or is
  the join of a two-clique with a triangle and three isolated vertices.
* Otherwise $B$ is a subgraph of a three-clique joined to six
  independent vertices. At most three edges are missing, so $v$
  belongs to the independent part. Hence $a\le20$, and at most
  $21-a-(3-s)$ edges are missing in $B'$.

In each case we can use three edge-disjoint matchings of size
three on $B'$, one for each anchor in $T$. On a six-clique use
three perfect matchings from a one-factorization. In the second
join with two separator vertices, match them to two of the three
isolates by cyclic shifts and add a different triangle edge each
time. In the last case choose three contacts from each separator
vertex to the five independent vertices. The resulting bipartite
graph has maximum degree three and splits into three matchings by
König's edge-coloring theorem.

When $a\ge19$ we can reserve a triangle on $B'$ first. Use the
separator triangle if present. If an edge of it is missing, all
fifteen contacts are present, so extend a surviving separator edge
to a triangle using one independent vertex. Each separator vertex
still has at least three available contacts. At $a=20$ the join
on $B'$ is complete, so besides the separator triangle we can
reserve any one prescribed contact for a triangle anchored in $C$.

It remains to pack on $C\cup\{v\}$ and between $C$ and $B'$.
Each $z\in C$ has $d_{B'}(z)\ge d_C(z)-L-1$ by switching it across
the cut at $B$. Also
$$
e(C,B')=e-27-a-(21-g)-7\ge56-a+g. \tag{2}
$$
On eight vertices we can pack eight triangles leaving any prescribed
perfect matching. Delete a point of the affine plane over the field
of three elements and relabel the four pairs through that point.
Include as many of the $g$ missing edges as possible in this matching.
Each missing edge outside the matching destroys at most one triangle.
A surviving pair within $C$ in the matching contributes another
triangle if its endpoints have a common neighbor in $B'$. Disjoint
pairs may use the same neighbor.

* For $a=18$ we have $g=0$. Every vertex of $C$ sees at least
  five in $B'$. All three pairs within $C$ work, giving $9+8+3=20$.
* For $a=19$ we need two such pairs in addition to the reserved
  triangle. If $g=1$, leave the missing edge and choose two pairs
  on the five unaffected vertices, which each see at least five
  in $B'$. If $g=0$, all seven see at least four, and at least
  two see five or more by (2), since $8+6\cdot4<37$. Pair each of
  these two to a different one of the other five. We get $9+1+8+2=20$.
* For $a=20$ choose $q\in C$ seeing at least six in $B'$ by (2).
  This gives a further triangle through $q$ on a reserved contact
  of the join. We need one pair within $C$ if all missing
  edges can be left in the matching. We need two pairs
  if the two missing edges meet, since then we retain only seven
  of the eight triangles in the guaranteed count.

  For $g=0$, the six vertices other than $q$ send at least 28
  contacts to $B'$, so some two share a neighbor. For $g=1$, the
  five unaffected vertices send at least $37-16=21$ contacts and
  each sends at least four. Choose a pair with a common neighbor,
  including $q$ if it is unaffected. For $g=2$, each unaffected
  vertex sends at least five contacts. With disjoint missing
  edges use two of the three unaffected vertices. With adjacent
  missing edges leave one of them and pair the four unaffected
  vertices among themselves. All prescribed disjoint pairs extend
  to a perfect matching.

  Whenever a chosen pair contains $q$, it has at least two common
  neighbors in $B'$. Choose one so that $q$ still sees a separator
  vertex by an unused edge. It also still sees an independent vertex
  by an unused edge, since it saw at least three. Their contact
  supplies the reserved triangle through $q$. Thus the count is
  at least $9+1+1+8+1=20$ or $9+1+1+7+2=20$.

These constructions use disjoint physical edges and contradict $r=19$.

## 6. Degrees eleven and twelve

We show that a vertex of either degree must see seven independent
vertices. For eleven, $s=0$ gives sizes $3,3,5$ and at most $16+21$
internal edges in (1). Sections 3 and 5 exclude $s=1,2,3$, leaving
seven singletons at $s=4$.

For twelve, Sections 3 and 5 exclude $s=2,3,4$, and $s=5$ gives
seven singletons. At $s=1$ the sizes are $3,3,5$, so $e(Y)\ge12$.
A triple member sees $v$, at least two of its two peers and the
separator vertex, and at least five of $Y$. If it sees just two
of the three, it sees all six of $Y$. Match $v$ to one of the two
and take a perfect matching on $Y$. Otherwise all three members
see both peers and the separator. Match $v$ to the separator,
the peers together, and take a full matching on the five or six
neighbors in $Y$. In each case at most three missing edges on five
or six vertices cannot prevent a full matching, by Tutte–Berge.

At $s=0$ the sizes are $3,9$ or $5,7$. In the first case every
triple member sees both peers and all six of $Y$. If $y=e(Y)\ge6$,
there are two disjoint edges on $Y$ since a star has at most five
edges. Use both, join one unused vertex of $Y$ to a peer and pair
the other peer with $v$. Thus $y\le5$. The nine-set spans
$z\ge39-3-y\ge31$ edges. Its degree sum is
$$
9+2z+(e-12-3-18-z-y)=e-24+z-y\ge113.
$$
Some member has degree at least thirteen and at most fifteen since
it misses the triple, contradicting Section 4.

In the $5,7$ case $e(Y)\ge8$. Each member of the five-set sees
$v$, at least two peers, and at least four of $Y$.

1. If $x$ sees four of $Y$, it sees all four peers. Match three
   of those contacts to peers and pair the fourth peer with $v$.
   Failure would give a cover of size two in the contact graph.
   Each peer sees at least two of the four, so all four peers
   would see the same two and both vertices outside the four.
   They then have degree nine and see all their peers. At one
   of them use the three others with the identical four contacts
   and match $v$ to $x$.
2. We can now assume each member sees at least five of $Y$.
   If $x$ sees three peers and five of $Y$, those five span at
   least three edges. Use one and match two of the remaining
   three vertices to peers, possible since each peer sees at
   least two of the three. Pair $v$ with the last peer. If $x$
   sees two peers and all of $Y$, the two missing peer edges
   force $e(Y)\ge10$. Match one peer into $Y$, the other to $v$,
   and take two disjoint edges on the remaining five vertices
   of $Y$, which span at least five edges.
3. If $x$ sees four peers and five of $Y$, use an edge among those
   five and match the remaining three to peers, leaving one peer
   for $v$. Failure by Hall requires all four peers to miss the
   same remaining contact. They then all see the same five in
   $Y$ and, by step 2, all four peers each. Changing the pivot
   to one of them gives three peers with identical contacts,
   as in step 1.
4. If all five see all of $Y$, the missing pairs on the five-set
   form a matching by step 2. Choose a member seeing all four
   peers. Use an edge of $Y$, three pairs from the unused vertices
   of $Y$ to peers, and the last peer paired to $v$.

All these matchings are full at their chosen pivots. This proves
the assertion about seven independent neighbors.

## 7. A seven-set would force too many private nonneighbors

Suppose $I$ is an independent seven-set and put $W=V(J)-I$.
Every member has degree at most twelve. Degrees eleven and twelve
would give a disjoint independent seven-set by Section 6, contrary
to Section 2. A degree-ten member misses a pair in $W$. Its link
has at most 26 edges and the other eight vertices span at most
$12+1=13$. Equality in (1) forces both missed vertices to see
every other member of $I$. Thus each missed pair is private.
There are at least two degree-nine members, since six private pairs
would exhaust $W$ and leave no possible misses for a seventh member.

For a degree-nine member $x$, put $X=N(x)$ and $Z=W-X$. Write
$a=e(X)$ and $c=e(Y)$, where $Y=(I-\{x\})\cup Z$. Then $c\le21$,
so $18\le a\le21$. No independent six-set occurs in $X$ by
Section 2. For $z\in Z$, at most $21-c$ of its eight possible
neighbors in $Y$ are missing. Switching $z$ in the cut separating
$X$ gives
$$
d_X(z)\ge8-(21-c)-(a+c-39)=26-a.
$$

If $a=18$, then $c=21$, and another degree-nine member sees
all three vertices of $Z$. In its link each of them sees the
other two and at least five of the six retained vertices of $X$.
Three degrees at least seven are impossible in the degree-nine
classification of Section 1 without an independent six-set.

Thus at **every** degree-nine member the link consists of two
isolates and a seven-set missing at most two edges. If a second
degree-nine member sees at least two of $Z$, its link has no
isolate. Indeed each retained vertex of the seven-set had at
least four neighbors there and loses at most three. Each new
vertex from $Z$ saw at least five of $X$. Each retained old
isolate sees at least two of $Z$ by minimum degree nine, since
it sees at most seven vertices of $I$. This proves that each
other degree-nine member misses at least two of $Z$. Only
$21-c\le3$ misses are available, so at most one other such
member exists. The five degree-ten members now need ten private
misses in $W-Z$, which has size nine. This contradiction excludes
$I$, and with it degrees eleven and twelve.

## 8. Counting the missing contacts of the high vertices

Call degrees above $D$ high. Let $h$ count the high vertices and
$t\ge1$ the degree-nine vertices. All other vertices have degree
ten. The total number $M$ of nonneighbors of high vertices,
counting a missing pair of high vertices twice, satisfies
$$
0\le M=8h-(2e-190)-t\le(17-D)h.
$$
In particular $5\le h\le7$, since $t\le19-h$ and $2e-190\ge32$.

A degree-nine vertex sees at most three high vertices. Otherwise
four vertices of its link have degree at least six. By Section 1
the only possible shape consists of a seven-set and two isolates.
Those four high vertices see the whole seven-set apart from
themselves and miss just the two isolates in the entire graph.
The isolates are low since each misses at least four. Every low
vertex other than the isolates sees the same four high vertices.
If it has degree ten, in its link match the four high vertices
$A,B,C,F$ to four distinct common neighbors $a,b,c,f$ out of the
six others. There are at most two exceptions. The triangles
$ABc,ACf$ give the forbidden six-triangle reservation. Thus all
these low vertices have degree nine. At each of them the two
isolates in the link must be precisely the same two vertices,
since the four high vertices have no other misses. Hence these
at least $19-7-2=10$ low vertices are independent. An edge between
two of them would contradict isolation in the link of one endpoint,
since both see the isolates. Their degree sum exceeds $K$.

It follows that $(h-3)t\le M$. For $h=7$ we have $t\ge8$ and
$M\le14$, impossible. For $h=6$ the inequalities $3t\le M\le16-t$
give $t\le4$. The upper bound $(17-D)h$ forces $e=111$, $t=4$,
and $M=12$. All misses are used at degree-nine vertices. A
degree-ten vertex sees six high vertices, each of degree at least
seven in its link. The link then has at least $42-15=27$ edges.

Finally $h=5$ gives $M\le8-t\le7$. At least $14-t-M\ge6$
degree-ten vertices see all five high vertices. At any such pivot
match the five high vertices to the other five neighbors. Each
high vertex sees at least three of them. Failure by Hall requires
four high vertices missing at least two each, or a vertex $u$
missed by all five. Only the latter fits the budget. This same
$u$ must occur at every such pivot since two would require ten
misses. At least $14-1-(M-5)\ge11$ low vertices see all five high
vertices and therefore have degree ten. All must see $u$, which
has degree at most ten. This proves the theorem.

The [updated profile list](order19-nine-neighbors.txt) retains
minimum degrees six and eight at $(r,e)=(19,111)$ and only eight
at $(19,112)$. The theorem does not assume the other open cases.
