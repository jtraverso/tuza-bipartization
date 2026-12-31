# An external third spoke and a switch of pivot

Write $e=e(J)$, $r=\nu_3(J)$, and let $b(J)$ be the minimum number
of internal edges of a bipartition. We prove two assertions at order 19.

1. A violation at $(r,e,\delta)=(19,112,10)$ implies a violation
   at $(15,101,3)$ with all other degrees at least eight.
2. Suppose $\delta\ge8$, $b(J)\ge2r+1$, and
   $$(r,e)\in\{(18,110),(18,111),(19,111),(19,112)\}.$$
   Every degree-eight vertex has between **four and thirteen** edges
   in its neighborhood. In particular, if the neighborhood has matching
   number one, its nontrivial component is a star with at least four leaves.

**Correction.** The earlier exclusion of $(19,112,10)$ is withdrawn.
The [previous exclusions](ORDER19-CLOSURE.md#four-more-exclusions-at-packing-numbers-15-and-16)
at packing number 15 concern $(15,101,2)$ and $(15,102,3)$.
The profile $(15,101,3)$ remains open. Assertion 2 is independent
of assertion 1.

We use the [order-18 implication](ORDER18.md)
and the [three-pair lemma](ORDER19-THREE-PAIRS.md). All the deductions
below are by hand. A link is the graph induced by the neighbors of a
vertex. A full matching at degree $d$ has $\lfloor d/2\rfloor$ edges.

Throughout the proof assume $b(J)\ge 2r+1$. A full matching is impossible
at every vertex of degree $d\le15$. Indeed, deleting the vertex and
the matched edges reduces the difference between the edge count and
the packing number by at most $d$, leaving at least $92-15=77$.
Apply the order-18 implication and restore the pairs and spokes at cost
at most twice the matching size.

## The third spoke can leave the neighborhood

Suppose a vertex $v$ has degree $2m+2$ with $m$ even and its link
has matching number $m$. For any maximum matching $M$ write $a,b$
for its exposed vertices and put $H=J-v-M$. Assume $b(H)\le2\nu_3(H)$.
By the [cut extension equality](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-two-spokes),
$\nu_3(H)=r-m$, $b(H)=2(r-m)$, and every optimal cut of $H$
separates $a,b$. Indeed the $m$ pairs must stay together in two parts
of odd size $m+1$.

If **any** third vertex $u$ of $H$ misses both $a,b$, attach a new
vertex to $a,b,u$. It creates no triangle. Every optimal cut now pays
one more edge, and every other cut already costs at least $2(r-m)+1$.
The resulting violation has parameters
$$
(r',e')=(r-m,e-3m+1).
$$
The old vertices lose at most two in degree. The argument allows $u$
to be outside the original link.

Consequently, if this replacement is excluded, every exposed pair
dominates the remaining vertices. The link must be the disjoint union
of two odd cliques. To see this, take a Tutte–Berge set of size $s$
with $s+2$ odd components after deletion. A maximum matching must
match all $s$ vertices to distinct odd components and leave one exposed
vertex in each of the two untouched odd components. A third component
would supply $u$. Thus $s=0$ and there are exactly two components.
Each exposed vertex is universal in its component. By matching it to
the mate of any other vertex we can expose that vertex instead. Hence
both components are complete.

## Applying the replacement at ten

Take $(r,e,\delta)=(19,112,10)$ and suppose no violation of the
kind asserted in part 1 exists at $(15,101,3)$. At any degree-ten
vertex a matching of size four gives the preceding situation with
$m=4$. The order-18 hypothesis holds. Any third-spoke replacement
would have minimum degree three and parameters $(15,101)$ with
all other degrees at least eight. Under our supposition the
link would consist of two odd cliques. No singleton is possible since
there are only eight vertices $Y$ outside the closed neighborhood.

For a clique $A$ of size $a$ in the link and $x\in A$ let
$T_x=N(x)\cap Y$. Then $|T_x|\ge10-a$. In the link at $x$, the
vertex $v$ has just the other $a-1$ members of $A$ as neighbors.
Whenever any of them meets $T_x$, the component of $v$ is not
complete. Thus at degree ten a matching of size four at such an $x$
is already impossible, by the same replacement.

**Sizes three and seven.** The cut separating the link from its
complement gives $e(Y)\ge39-3-21=15$. For $x$ in the triple,
$|T_x|$ is seven or eight. In the first case $T_x$ spans at least
eight edges and admits two disjoint edges. In the second case $Y$
admits three disjoint edges, since matching number at most two allows
at most 13 edges on eight vertices. Each of the other two members of
the triple sees at least $|T_x|-1$ vertices of $T_x$. Match one to
an unused vertex there and the other to $v$. This gives the forbidden
four pairs at degree ten or a full matching at degree eleven.

**Sizes five and five.** Now $e(Y)\ge39-20=19$. If $|T_x|=5$, the
other four members of $A$ each see at least two vertices there.
Three disjoint contacts would give four pairs after using $v$.
Otherwise all four contact sets coincide in the same two vertices,
by the bipartite vertex cover theorem. All four therefore have the
same five neighbors in $Y$, including all three outside $T_x$.
Using one of those four as the pivot gives the three contacts at once.

Hence all ten vertices see at least six vertices of $Y$. Since there
are at most $112-10-20-19=63$ edges between the link and $Y$, some
$x$ sees exactly six. Its six neighbors span at least $19-13=6$
edges. Reserve one of them. Each of the other four members of $A$
sees at least two of the four unused vertices. Three disjoint contacts,
the reserved edge, and a pair through $v$ give five pairs at degree
eleven. If the contacts fail, the same vertex cover argument gives
four identical six-sets in $Y$ (the two common contacts and all
four vertices outside the unused set). At one of those four pivots,
reserve an edge of its six-set and use the three identical partners.

We have excluded four pairs at **every** degree-ten vertex. The
[seven independent neighbors and two independent sets argument](ORDER19-EXPOSED-PAIR.md#how-a-small-matching-forces-seven-independent-neighbors)
applies verbatim. Its hypotheses are minimum degree ten, at most 113
edges, internal cost at least 39, and at most three pairs at every
degree-ten vertex. This proves the reduction in assertion 1. Both profiles remain open.

## Three edges in an eight-vertex link

We now prove assertion 2. Fix a degree-eight vertex $v$, put $X=N(v)$,
and let $Y$ be the other ten vertices. By the [previous bounds](ORDER19-THREE-PAIRS.md#the-sparse-end-of-the-same-interval)
every degree-eight link has matching number at most two and between
three and thirteen edges. Suppose $e(X)=3$. Write
$$
y=e(Y),\quad w=e(X,Y)=e-11-y,\quad L=y+3-(2r+1).
$$
The cut separating $X$ has slack $L\ge0$. Moving $q\in Y$ to $X$ gives
$$
d_Y(q)-d_X(q)\le L\le y-34. \tag{1}
$$
Thus $y\ge34$. At 34 we would have $68=2y\le w\le66$.
Hence $y\ge35$ and $w\le101-y$. At $y=35$ we necessarily have $r=18$
and $w\le65$.

Call $x\in X$ light if $h=d_X(x)\le1$. There are at least five light
vertices since $\sum h=6$. Write $T_x=N(x)\cap Y$ and $t=|T_x|\ge7-h$.

First exclude $J[Y]=K_5\vee\overline K_5$, the join of a five-clique
and an independent five-set. Here $y=35$ and (1) makes all five clique
vertices adjacent to all of $X$. Each independent vertex sees at least
four vertices of $X$. If it sees four, five, or six, matching across
to the clique gives a full matching there. Seven or more at each
vertex would give $w\ge40+35$, also impossible.

### A short list of consequences for the light vertices

* At $t=6$ we have $h=1$. The link at $x$ includes the edge from
  $v$ to its neighbor in $X$, so $T_x$ has matching number at most
  one. Its at least $35-30=5$ edges force a five-edge star.
* At $t=7$ the matching number on $T_x$ is at most two. This follows
  from the degree-eight bound if $h=0$ and from the extra pair through
  $v$ if $h=1$. There are at least $35-24=11$ edges. Equality forces
  $K_2\vee\overline K_5$. Indeed a Tutte–Berge set of size $0,1,2$
  leaves at least $3,4,5$ odd components, giving at most $10,9,11$
  edges respectively.

In either case all pairs outside the induced subgraph, including the
pairs across its boundary, must be present. This gives exactly the
excluded join. Thus every light vertex has $t\ge8$.

At $t=8$ a perfect matching on $T_x$ would be full at $x$, adding the
pair through $v$ when $h=1$. There are at least $35-17=18$ edges.
Without an isolate, the bounds for Tutte–Berge set sizes $0,1,2,3$
are $13,17,16,18$ as in the [earlier proof](ORDER19-THREE-PAIRS.md#the-sparse-end-of-the-same-interval).
Equality at 18 forces $K_3\vee\overline K_5$ and again the excluded
join on $Y$. Thus $t=8$ forces a vertex of degree at most two in $Y$.

At $t=9$, a light vertex with $h=1$ would have a full matching since
$T_x$ spans at least $35-9=26$ edges, more than the maximum 21 for
matching number three on nine vertices. At $t=10$ a perfect matching
of $Y$ would be full, adding the pair through $v$ if needed. Without
an isolate, a ten-vertex graph lacking a perfect matching has at most
30 edges. For separator sizes one through four the bounds are
$9+21,17+10,24+3,30$. With separator size zero and no isolate the
bound is $\binom32+\binom72=24$. These bounds follow by concentrating
the vertices left over after assigning one to each required odd group.

### A vertex with at most two neighbors in its own part

Suppose $u\in Y$ has $a=d_Y(u)\le2$. Put $C=Y\setminus\{u\}$.
The number of missing pairs in $C$ is $g=36-y+a$. At $y=35$,
$$
\sum_{q\in C}(d_Y(q)-d_X(q))
\ge70-a-65+8-a\ge9.
$$
Equality is forced by (1). Moving two nonadjacent vertices of $C$
would gain two crossings, so $C$ is complete. But equality also
requires $a=2$, impossible for a complete $C$ at $y=35$.

Now $36\le y\le38$ and $g\le2$. Call a vertex of $C$ regular here
if it misses $u$ and sees all eight other vertices of $C$. At most
$2g+a$ vertices are irregular. Some regular vertex $q$ has
$d_X(q)\le7$. Otherwise regular vertices contribute zero to the sum
below and
$$
3y-93-2a
\le\sum_{q\in C}(d_Y(q)-d_X(q))
\le(2g+a)(y-34).
$$
Indeed the lower bound is $2y-a-w+d_X(u)$. At $y=37,38$ the lower
bounds 14 and 17 exceed the upper bounds 12 and 8. At 36 the positive lower bound forces $L>0$, so $r=18$
and $w\le64$. The lower bound improves to $72-64+8-2a=16-2a$.
Equality would require $a=g=2$, six irregular vertices, and gain two at
each. The endpoints of a missing pair are both irregular, and moving
them together gains four, exceeding $L$.

Fix this regular $q$ and write $l=d_X(q)$, so $4\le l\le7$. In its
link put $U=C\setminus\{q\}$. Every light neighbor in $X$ sees at
least six vertices of $U$. A neighbor with $h=2$ has $t\ge6$, since
at five its degree is eight and four vertices of $C$ already contain
two disjoint edges (at most two pairs are missing). Adding one pair
through $v$ would give three. Thus it sees at least four vertices
of $U$. A neighbor with $h=3$ sees at least two, and in that case
all others are light.

Hall's theorem now matches any $\min(l,6)$ chosen neighbors in $X$
into $U$. Indeed at most three are not light, and the bounds just
given cover every subset. For $l\le5$ the remaining at least three
vertices of $U$ have a full matching. A complete graph on at least
three vertices still has such a matching after losing at most two
edges, by the three perfect matchings on four vertices and the usual
round-robin matchings at larger orders.

For $l=6,7$ it suffices to leave an adjacent pair in $U$. If the
two remaining vertices are nonadjacent, choose an endpoint $s$ such
that the other endpoint has no further missing edge in $U$. Since
$g\ge1$ we have $y\le37$. Then $d_Y(s)\ge6$ and (1) gives
$d_X(s)\ge3$. For $l=6$ at least one of the six matched neighbors
sees $s$. For $l=7$ at least two of the seven see $s$, and only
one was left out. Rematch one to $s$, freeing its former partner.
The remaining pair is now adjacent. In all cases the matching at
$q$ is full, a contradiction.

### A triangle and five isolated vertices

It remains to consider $\delta(J[Y])\ge3$. By the light-vertex
bounds, each light vertex is isolated in $X$ and sees exactly nine
vertices of $Y$. The three edges in $X$ must therefore be a triangle
$A$ together with five isolates $P$. Each member of $A$ sees at least
five vertices of $Y$.

Suppose all five members of $P$ miss the same $u\in Y$ and
$d_X(u)\le2$. Write $a=d_Y(u)$. Then (1) gives
$$
e(Y-u)=y-a\ge 2r-2-d_X(u)\ge 2r-4.
$$
Each of the five vertices of $P$ can serve in turn as the third
vertex for a matching of still unused edges on $Y-u$. For $r=18$
start with at least 32 edges and take matchings of sizes $4,4,4,3,3$.
For $r=19$ start with at least 34 and take $4,4,4,4,3$.
On nine vertices the edge bounds for matching numbers two and three
are 15 and 21. Thus these choices always exist. Adding the triangle
$A$ contradicts $r$.

We next prove that for every $q\in Y$,
$$
k=d_Y(q)\ge6,\qquad p=d_P(q)\ge3
\quad\Longrightarrow\quad d_J(q)\ge16. \tag{2}
$$
Suppose instead that the degree is at most 15. Put $U=N(q)\cap Y$
and let $h=d_A(q)$. Match the $h$ neighbors in the clique $A$ in
pairs, using one edge to $U$ if $h$ is odd. This last edge exists
since each member of $A$ sees at least $k-5$ vertices in $U$.
There remain $m=k-(h\bmod 2)$ vertices in $U$, with $m\ge5\ge p$.

We want $\lfloor(m-p)/2\rfloor$ disjoint edges there, leaving
$p$ or $p+1$ vertices to receive the $p$ neighbors in $P$. Any five
vertices of $Y$ contain an edge, since an independent five-set would
force the excluded join at $y\ge35$. Any seven span at least eleven
edges, hence contain two disjoint edges. Any nine contain three.
Thus the internal pairs exist, since $p\ge3$.

Each of the $p$ vertices misses at most one possible partner. Hall's
condition can fail only if exactly $p$ partners remain and all $p$
miss the same $s$ among them. Here are the choices that prevent this
obstruction when $m-p$ is even and there is a common missed $s\in U$.

* If $h$ is odd and a neighbor in $A$ sees $s$, use that edge for
  the single contact to $U$. In particular this deals with $m=p$,
  which requires $k=6$, $p=5$, and odd $h$. Otherwise in that equality
  case $d_X(s)\le2$, excluded by the five matching reservations above.
* In the remaining cases $m-p\ge2$. We claim that $s$ has a neighbor
  in $U$. Otherwise $d_Y(s)\le10-k$, whereas $d_Y(s)\ge p$ by
  minimum degree, with the stronger bound $p+h$ for odd $h$ since
  $s$ then misses all $h$ neighbors of $q$ in $A$. For even $h$,
  parity and $k-p\ge2$ leave only $(k,p)=(6,4),(7,3)$. For odd
  $h$ only $(k,p,h)=(6,3,1)$ remains. In all three cases equality
  holds, $s$ has degree eight, and it sees every vertex outside $U$
  in $Y$, both or all three available vertices of $A$, and all
  $5-p$ remaining members of $P$. These last vertices miss $q$ and
  therefore see all of $D=Y\setminus(U\cup\{q\})$. If $p=3$,
  match two of them into $D$ and take a pair in $A$, contradicting
  the degree-eight bound at $s$. If $p=4$, then $D$ has size three
  and contains an edge, since $q$ and $s$ already account for
  $3+5=8$ distinct missing pairs in $Y$. Take that edge, match the
  last vertex of $D$ to the remaining member of $P$, and again use
  a pair in $A$.

  Thus we can reserve an edge from $s$ inside $U$. For odd $h$
  choose the single contact to $U$ disjointly.
  For $k\ge7$ each available vertex in $A$ has at least two choices
  and misses $s$. For $k=6$ we have $p=3$, $m=5$. A conflict would
  require $s$ and every available vertex in $A$ to have just the
  same single neighbor $w_0$ in $U$. Then $d_Y(s)\le5$ and
  $d_Y(s)\ge3+h$ force $h=1$.
  The one available $x\in A$ has exactly five neighbors in $Y$,
  namely $q,w_0$ and the three vertices outside $U\cup\{q\}$.
  Those three must be independent, since an edge there, $qw_0$,
  and a pair through $v$ would give three pairs at degree eight
  at $x$. There are now at least ten missing pairs in $Y$, three
  at $q$, four from $s$ into $U$, and three within the independent
  triple. But $k-d_X(q)=2$ gives $y\ge36$ by (1).

After reserving the edge at $s$, the same five- and seven-vertex
bounds supply any additional internal pairs on the $m-2$ vertices
left. This constructs a full matching at $q$ and proves (2).

### Counting the vertices of large degree

Let $g$ count the vertices of $Y$ with $d_Y\ge6$. The other $10-g$
vertices each miss at least four pairs in $Y$, and there are at most
ten missing pairs, so $g\ge5$. Equality forces the missing pairs to
form a five-clique in the complement, already excluded. At most one
vertex can miss three or more of the five vertices in $P$, since
each of the latter misses just one vertex. Thus at least $g-1$
vertices have degree at least 16 by (2). Call such vertices high.
A high vertex has $d_Y=8$ or 9, and at eight it sees all of $X$.
Since $w\ge45+15=60$ we have $y\le41$, so
$$
\sum_{q\in Y}d_J(q)=2y+w\le y+101\le142.
$$
Eight high vertices would require at least $8\cdot16+2\cdot8=144$.
Thus $6\le g\le8$.

There cannot be three high vertices with $d_Y=8$. Indeed all three
would see every member of $A$. Choose $x\in A$ with $t=|T_x|\le6$,
possible since $w-45\le20$. At $t=5$, two of the high vertices can
be matched into the other three vertices of $T_x$, as each misses
at most one. Add a pair through $v$ to contradict the degree-eight
bound. At $t=6$, match one high vertex to a second member of $A$,
and the third member of $A$ to $v$. The other two high vertices
again match into the three remaining vertices of $T_x$. These four
pairs are full at degree nine.

For $g=7,8$ put $b_0=10-g$. The low group of $b_0$ vertices misses
at least $b_0(5-b_0)=6$ pairs to the group of $g$. At most three
of these can end at the one possible nonhigh vertex in that group.
The other missing pairs force three distinct high vertices of
internal degree eight, a contradiction.

Finally, for $g=6$ the four low vertices require at least
$4\cdot4-\binom42=10$ missing pairs. Thus $y=35$, the four form
an independent set, they each miss one vertex in the six-set, and
the six-set is complete. If all six were high we would already have
four high vertices of internal degree eight. The one exception $q$
has $p\le2$, hence $d_X(q)\le5$. Since $L=1$, (1) forces $k=6$,
$p=2$, and $h=3$. It misses three of the four low vertices, so one
of the other five high vertices has internal degree eight. In the
link at $q$ match two members of $A$ together and the third to that
high vertex. Match the two neighbors in $P$ to two of the other four
high vertices and pair the last two. This is a full matching at
degree eleven.

This proves assertion 2. The star conclusion follows because a family
of pairwise intersecting edges is a star or a triangle. The subsequent [star exclusion](ORDER19-STAR-LINKS.md) eliminates that last
matching-number-one possibility. The four profiles remain open with
matching number two.
