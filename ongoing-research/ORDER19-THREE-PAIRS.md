# Four reserved triangles and the degree-eight links

Let $J$ be a simple graph of order 19, write $r=\nu_3(J)$ and
$e=e(J)$, and suppose $b(J)\ge 2r+1$. Throughout, $b$ is the minimum
number of internal edges of a cut. Thus every cut crosses at most
$K=e-2r-1$ edges.

**Proposition.** Suppose $\delta(J)\ge5$ and
$$
(r,e)\in\{(17,110),(18,110),(18,111),(18,112),(19,111),(19,112)\}.
$$
At every vertex of degree eight the neighborhood has matching number
at most two.

This excludes all three matching-number-three links in the
[independent transversal argument](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-an-independent-transversal).
It does not exclude a degree-eight vertex whose neighborhood has
matching number zero, one, or two. The proof uses the [order-18
theorem](ORDER18.md) and previous exclusions recorded in the
[order-19 list](order19-exposed-pair.txt). No new graph enumeration is needed.

## An extra triangle across three pairs

Here is a general cut extension. Suppose a vertex $v$ has degree $d$
and there are three disjoint edges in its neighborhood, with a triangle
on one endpoint of each edge. Delete $v$, the three edges and the
three edges of this triangle. Call the result $H$. The four reserved
triangles, three through $v$ and the extra triangle, are edge-disjoint.
Hence $\nu_3(H)\le r-4$.

For any cut of $H$, restore the six edges and place $v$ on the cheaper
side. If the extra triangle is split, at most four restored edges are
internal, apart from the spokes. If it is monochromatic and $j$ of the
three matched edges cross, its side contains at least $6-j$ neighbors
of $v$. Thus
$$
b(J)\le b(H)+\max\{4+\lfloor d/2\rfloor,\ d\}.
$$
In the second case the cost is at most $(6-j)+(d-6+j)=d$.
At $d=8$ this proves $b(J)\le2r$ whenever $b(H)\le2\nu_3(H)$.
In particular at order 19 the extension works as soon as $e-r\ge87$,
since $e(H)-\nu_3(H)\ge e-r-10$.

Both $K_1\sqcup K_7$ and $2K_1\sqcup K_6$ contain these six vertices.
In fact any six-clique in the neighborhood suffices.

## What an optimal cut of the child must do

Write $X=N(v)$ with $|X|=8$ and $Y=V(J)\setminus(X\cup\{v\})$.
In the stated range $e-r\ge92$. At any vertex of degree $d\le15$
a matching of size $\lfloor d/2\rfloor$ in its neighborhood is
impossible. Deleting the vertex and the matching leaves an order-18
graph with edge count minus packing number at least $e-r-d\ge77$.
The matching and spokes cost at most $2\lfloor d/2\rfloor$ to restore.

Suppose the link on $X$ has matching number three. For **any** maximum
matching $M$ the child $H_M=J-v-M$ satisfies
$$
\nu_3(H_M)=r-3,\qquad b(H_M)=2(r-3).
$$
Indeed, the order-18 upper bound and the restoration cost of seven
force equality. Every optimal cut of $H_M$ keeps the three pairs
together and splits $X$ four against four. In particular the two
exposed vertices are also together.

Every independent triple of $H_M[X]$ is monochromatic in **some**
optimal cut of $H_M$. Otherwise attaching a new vertex to the triple
would give a counterexample with profile $(r-3,e-8,3)$, by the
[replacement lemma](ORDER19-EXPOSED-PAIR.md). The old degrees are at
least three. The possible new profiles have packing number 14 and
102 edges, packing number 15 and 102 to 104 edges, or packing number
16 and 103 to 104 edges, all with minimum degree three. None occurs
in the previous list. In particular the same link classification applies
also at $(17,110)$. The first section leaves only $K_3\sqcup K_5$.

## Two families of cuts in the remaining link

Write $X=A\sqcup B$ for the two cliques of sizes three and five.
For a cut of $J-v$ having $i$ neighbors of $v$ on its first side, let
$C$ be the number of crossing edges. Placing $v$ gives
$$
C\le K-4-|i-4|. \tag{1}
$$

**Mixed cuts.** Choose any two vertices of $A$ and any two of $B$.
Take the corresponding two pairs in $M$ and complete it with one more
pair of $B$. The chosen two vertices of $A$ and one of the chosen
vertices of $B$ are independent in $H_M$. Make this triple monochromatic
in an optimal child cut. Its side contains the two chosen pairs, and
no other vertex of $X$. Restoring $M$ adds no crossing edges. Thus
every one of the $\binom32\binom52=30$ choices extends to a cut of
$J-v$ with $C=K-4$.

**Cuts keeping $A$ together.** Choose any two vertices of $B$ as leaves.
Match them to distinct vertices of the other three, and include one
pair of $A$ in $M$. Reserve the three pivot triangles and the triangle
on the three nonleaves of $B$. Again the child has packing number at
most $r-4$ and satisfies the order-18 hypothesis. In an optimal child
cut the restoration must cost at least nine. A split triangle costs
at most eight in total. With the triangle together, at most one matched
edge can cross. If none crosses, all five vertices of $B$ lie together
and all of $A$ must be opposite to achieve nine. If one crosses, the
split must be four against four, so the crossing pair is a leaf edge.
Consequently $A$ lies together opposite at least four vertices of $B$.
The cut attains (1), since the cost is exactly nine and $b(J)\ge2r+1$.

For every $a\in A$ and $b\in B$ we can put $a,b$ on opposite sides
in this last construction by taking $b$ as a nonleaf. Each vertex of
$A$ has at least three more neighbors across the cut in $Y$ than on
its own side in $Y$. Indeed moving it gains two crossings within $X$,
and (1) requires a net loss of at least one. The same surplus of at
least three holds for $b$. In the four-against-four case it gains two
within $X$ and must lose one overall. In the three-against-five case
it gains four within $X$ and can gain at most one overall.

Put $t_x=|N(x)\cap Y|$, and let $\epsilon_x=1$ if $t_x$ is even and
zero otherwise. The two surpluses are at least $3+\epsilon_a$ and
$3+\epsilon_b$ by parity. Common neighbors in $Y$ cancel in their sum.
Since $|Y|=10$, the symmetric difference of the two neighborhoods in
$Y$ has size at most $20-t_a-t_b$. We have proved
$$
t_a+t_b+\epsilon_a+\epsilon_b\le14
\quad(a\in A,\ b\in B). \tag{2}
$$

## Averaging the mixed cuts

Let $w=e_J(X,Y)$. In a mixed cut the edges in $X$ contribute eight
crossings and those in $Y$ at most 25. Thus at least $K-37\ge35$
edges between $X$ and $Y$ must cross. For a uniform choice of the two
pairs defining the first side, let $D_y$ be the number of neighbors of
$y$ on that side in $X$ minus the number on the other. Even the better
placement of each $y$ contributes only $(d_X(y)+|D_y|)/2$.

We give the small sampling calculation explicitly. Complementing the
neighbor set in $X$ negates $D_y$, so it suffices to consider at most
four neighbors. With $i$ in $A$ and $j$ in $B$, the mean absolute
value is
$$
\frac1{30}\sum_{s,t}|2(s+t)-i-j|
\binom{i}{s}\binom{3-i}{2-s}\binom{j}{t}\binom{5-j}{2-t}.
$$
The maximum for one neighbor is one. For two neighbors the probability
that they lie together is at most $7/15$, by the two independent
choices of pairs. For three neighbors the mean is one plus twice the
probability that they lie together. That probability for $i=0,1,2,3$
is $1/10,1/6,2/15,0$, respectively. For four neighbors the displayed
sum gives $4/5,16/15,16/15,4/5$ for $i=0,1,2,3$. Thus the mean is at
most $4/3$. Averaging over the 30 cuts gives
$$
70\le w+40/3,\qquad w\ge57. \tag{3}
$$

## A full matching at another vertex

Let $t=\max_{b\in B}t_b$. By (2), $w\le3(14-t)+5t=42+2t$.
Hence $t\ge8$. At $t=8$, (2) gives $t_a\le5$ for all $a\in A$,
so $w\le55$. This leaves nine and ten.

* If $t=10$, then $t_a\le3$ and $w\le59$. Since $e(J[Y])=e-21-w$,
  there are at least 30 edges in $Y$. A graph on ten vertices with
  matching number at most three has at most 24 edges by the
  [matching edge bound](DEGREE-SUPPORT.md). Choose four disjoint
  edges in $Y$ and $b$ seeing all ten vertices. At most three pairs
  between $B$ and $Y$ are absent by (3). One of the two unused
  vertices of $Y$ therefore sees a vertex of $B\setminus\{b\}$.
  Use this edge and two more in the clique on $v$ and the other
  three vertices of $B\setminus\{b\}$. These seven edges are a full
  matching in the link of the degree-15 vertex $b$.

* If $t=9$, then $t_a\le5$, $w\le60$ and
  $\sum_{b\in B}(9-t_b)\le3$. In particular at least two vertices
  of $B$ see nine vertices in $Y$.

  If some $b$ has $t_b=8$, its eight neighbors in $Y$ span at least
  $110-21-60-17=12$ edges, since deleting two vertices loses at most
  17. Choose two disjoint edges there. Of the four vertices left,
  three can be matched to distinct members of $B\setminus\{b\}$.
  Indeed at least two of those four potential partners see nine
  vertices of $Y$, and every partner sees at least seven. Thus any
  two or three of the four vertices have at least two partners
  collectively, and all four have four partners. Hall's theorem with
  one extra universal partner gives the desired three matches.
  Pair $v$ with the remaining member of $B\setminus\{b\}$. This gives
  six edges at degree 13.

  Otherwise at most one vertex of $B$ sees fewer than nine vertices
  of $Y$. Choose $b$ with $t_b=9$ so that each of its neighbors in
  $Y$ sees another vertex of $B$. If a vertex of $Y$ has at most one
  neighbor in $B$, at least three of the vertices with nine neighbors
  miss it. There cannot be two such vertices of $Y$, since the sets
  of at least three would intersect. Choose $b$ among those missing
  the exceptional vertex if it exists. Its nine neighbors span at
  least $110-21-60-9=20$ edges, so contain three disjoint edges
  (matching number two permits at most 15). The three vertices left
  can be matched to distinct members of $B\setminus\{b\}$. Each has
  a partner by construction, and every two collectively see the at
  least three other vertices having nine neighbors in $Y$. Pair $v$
  with the last member of $B\setminus\{b\}$. This gives seven edges
  at degree 14.

Each full matching contradicts the order-18 argument. This proves the
proposition. In particular the link has at most 13 edges by the matching
edge bound, and has an independent set of size at least four, given by
the vertices left uncovered by a maximum matching.

## The sparse end of the same interval

For $(18,110),(18,111),(19,111),(19,112)$ assume in addition that
$\delta(J)\ge8$. We show that **every** degree-eight vertex satisfies
$$
3\le e(J[X])\le13.
$$
Only the lower bound remains. Put $z=e(J[X])$, $y=e(J[Y])$, and
$w=e_J(X,Y)=e-8-y-z$. Suppose $z\le2$. The cut isolating $X$ has
slack $L=y+z-2r-1\ge0$ below the crossing cap. Therefore
$$
y\ge35,\qquad w\le K-8\le66,\qquad
d_Y(u)-d_X(u)\le L\quad(u\in Y).
\tag{4}
$$
The last inequality moves $u$ into $X$. If $y=35$, then $L=0$,
so summation gives $70\le w$, impossible.

At least seven vertices $x$ in $X$ have at most one neighbor in $X$.
For each such vertex write $t=d_Y(x)$. We first show $t\ge8$.

* With no neighbor in $X$, $t\ge7$. At seven, $x$ has degree eight.
  Its seven neighbors in $Y$ span at least $36-24=12$ edges, giving
  three disjoint edges, contrary to the proposition just proved.
* With one neighbor in $X$, $t\ge6$. At six, the six neighbors in $Y$
  span at least $36-30=6$ edges, giving two disjoint edges. Add the edge
  from $v$ to the neighbor in $X$ to contradict the proposition at $x$.
  At seven, the same extra edge completes a full matching of size four
  at the degree-nine vertex $x$.

Here the bounds on the induced edges subtract the number of pairs lost
on deleting three or four vertices of $Y$. The matching bounds are
11 edges for matching number at most two on seven vertices and five
edges for matching number at most one on six vertices.

Suppose $t=8$ for one of these vertices. The eight neighbors in $Y$
cannot have a perfect matching. Such a matching, extended by the edge
from $v$ when $x$ has a neighbor in $X$, would be full at $x$.
Yet the eight neighbors span at least $36-17=19$ edges. They must have
an isolated vertex $u$. Indeed a Tutte–Berge separator of size $s$
leaves at least $s+2$ odd components. For $s=1,2,3$, the edge bounds
obtained by concentrating all extra vertices in one odd group are
$7+10,13+3,18+0$, respectively. For $s=0$ without an isolate, the
two odd components have at least three vertices each, giving at most
$\binom32+\binom52=13$ edges even after absorbing any even components.

Thus $d_Y(u)\le2$. At $y=36$ we have $L\le1$, and summing (4) over
$Y\setminus\{u\}$ gives
$$
70\le 72-d_Y(u)\le w-d_X(u)+9\le66-6+9=69.
$$
For $y\ge37$, there is at most one vertex of degree at most two in
$J[Y]$, since two would leave at most $\binom82+4=32$ edges in total.
Also $u$ must have a neighbor $q$ in $Y$, since $\binom92=36$.
Every eight-neighbor set considered above must contain $u$ and miss
this same $q$. Since at most $\binom82+1$ edges of $J[Y]$ avoid $q$,
(4) gives
$$
d_X(q)\ge y-29-L=2r-28-z\ge6.
$$
At most two of the seven vertices under consideration can therefore
have $t=8$. The remaining eighth vertex of $X$ has at least five
neighbors in $Y$, by minimum degree and $z\le2$. We conclude
$$
w\ge 7\cdot9-2+5=66.
$$
If $w=66$ then $K=74$, forcing $(r,e)=(18,111)$ and $y+z=37$.
Equality in the lower bound requires two vertices with $t=8$, so
$y\ge37$ and $z=0$. But now the eighth vertex has at least seven
neighbors in $Y$, a contradiction. This finishes the lower bound.
