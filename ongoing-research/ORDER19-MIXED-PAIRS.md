# A cut separating the two reserved pairs

**Theorem.** Every simple graph $J$ of order 19 with 112 edges and
maximum edge-disjoint triangle packing size 19 has a bipartition
with at most 38 internal edges.

The [preceding inventory](order19-nine-neighbors.txt) leaves only
minimum degree eight. Suppose that $J$ is a counterexample. Thus
its maximum cut has at most 73 edges. Fix a vertex $v$ of degree
eight and put $X=N(v)$ and $Y=V(J)-(X\cup\{v\})$. We call $J[X]$
the link of $v$. We use the following earlier results.

* [The link has matching number two](ORDER19-TWO-TRIANGLES.md).
  [The three link descriptions](ORDER19-THREE-CLIQUE-LINK.md#the-denser-links-at-degree-eight)
  and the [four exposed vertices](ORDER19-FOUR-EXPOSED.md) leave two
  possibilities. Two vertices cover all edges, or deleting one vertex
  leaves a triangle and four isolated vertices. If the edges on the
  triple do not form a triangle, they have a common endpoint and
  the two-vertex cover applies.
* At **any** vertex of degree $d$ between eight and twelve, a matching
  of size $\lfloor d/2\rfloor$ in its link is impossible. Deleting
  the vertex and that matching leaves a graph of order 18 with edge
  count minus packing number at least $112-19-d\ge77$. The
  [order-18 theorem](ORDER18.md) applies, and restoring the matching
  and the vertex costs at most twice the matching size. At degree
  eight even [three disjoint pairs are impossible](ORDER19-THREE-PAIRS.md).

## 1. Changing the four spokes

Take two disjoint edges $M$ in the link. Suppose a four-set $T$ in
$X$ is independent after deleting $M$ and contains exactly one
endpoint of each edge of $M$. Its other two vertices are unmatched.
Then there is a cut of $J-v$ crossing **69 edges** with four
vertices of $X$ on each side. The two edges of $M$ lie on opposite
sides, each with both endpoints together.

To prove this, put $H=J-v-M$. Attach $v$ to just $T$ in $H$ to
obtain $F$. Every packing of $F$ avoids $v$ and extends in $J$ by
both triangles through $v$ on $M$. Hence $\nu_3(F)\le17$. The
graph $F$ has 106 edges and minimum degree four, since the old
vertices have degree at least six. At packing number 17 the
[minimum-degree-four exclusion](ORDER19-CLOSURE.md#minimum-degree-four-at-packing-number-17)
gives a cut of cost at most 34. For a smaller packing number apply
the order-18 theorem to $H$ and restore the four spokes at cost at
most two, again obtaining cost at most 34.

Restrict that cut to $H$. Let $m$ be the smaller side count on $T$,
$i$ the first side count on $X$, and $j$ the number of crossing
edges of $M$. The cost in $H$ is at most $34-m$. Restoring $M$
and placing $v$ on its cheaper side gives
$$
39\le34-m+2-j+4-|i-4|,\qquad m+j+|i-4|\le1. \tag{1}
$$
If $m=0$, the side containing $T$ also contains at least $2-j$
mates outside $T$, forcing $|i-4|\ge2-j$. Thus $m=1$, $j=0$,
and $i=4$. Both pairs cannot be on the same side, since they
would fill that side of $X$ and give $m=2$. The cut has cost
at most 33 in $H$ and at most 35 in $J-v$. It crosses at least
$104-35=69$ edges, and any additional crossing would give more
than 73 after placing $v$.

The distinction from the [previous cut](ORDER19-FOUR-EXPOSED.md)
is the choice of $T$. Keeping the four unmatched vertices puts
both pairs on one side. Keeping one endpoint of each pair and
two unmatched vertices separates the pairs.

## 2. Missing edges and a second pivot

Write the two sides of this cut as $A\cup V$ and $B\cup U$,
where $A,B$ partition $X$ into fours and $U,V$ partition $Y$.
Let $t=e(A,B)$ and $u=|U|$. Let $f$ count the missing edges in
the three rectangles $A\times U$, $B\times V$, and $U\times V$.
Counting crossings gives
$$
69=t+40+25-(u-5)^2-f,\qquad (u-5)^2+f=t-4. \tag{2}
$$
We will have $t\le7$ in both applications. Hence both $U,V$ have
size four through six and $f\le3$.

Consider $x\in A$ with at least one neighbor in $X$ and at most
one in $B$. Write
$$
j_x=d_A(x),\quad k_x=d_B(x),\quad h=d_U(x),\quad l=d_V(x),
\quad m_x=j_x+k_x-1+l.
$$
Switching $x$ must lose at least one crossing in $J-v$, since the
pivot $v$ could then contribute five. Thus
$$
h+k_x\ge l+j_x+1,\qquad
6-h\le m_x\le h+2k_x-2\le h. \tag{3}
$$
The lower bound follows from $d_J(x)=2+h+m_x\ge8$.

Suppose $u\le5$. We claim that $h=u=5$, $m_x\le3$, and that
**an edge in $U$ forces all three missing edges to occur in a
single row or column** of a contact matrix described below.
The same statement holds on interchanging the two sides.

In the link at $x$, pair $v$ with the neighbor in $B$ if present,
and otherwise with a neighbor in $A$. Apart from the $h$ neighbors
in $U$, there remain $m_x$ vertices, all in $A\cup V$. The
rectangle joining these $m_x$ rows to those $h$ columns misses
at most $f-(u-h)$ edges, since the $u-h$ missing contacts of
$x$ are counted separately. In an $m$ by $h$ rectangle with
$1\le m\le h$, failure to match all rows costs at least $h$
missing entries. Indeed Hall's theorem gives $a$ rows missing
at least $a(h-a+1)\ge h$ entries in total.

Here $h\ge3$ by (3). At $h=3$ at most two entries are missing
since $u\ge4$. At $h=4,5$ at most three are missing. Thus all
$m_x$ rows can be matched. At $h=3$ this gives four pairs including
the first one. At $h=4$ it gives three, four, or five pairs at
degrees eight, nine, or ten. All are forbidden. At $h=5$ the
values $m_x=4,5$ likewise give full matchings. This proves the
claim about $h,u,m_x$.

If $U$ contains an edge, use it as well as the first pair. Matching
the $m_x=1,2,3$ rows to the three remaining columns would now give
three, four, or five pairs at degrees eight, nine, or ten. Thus Hall
must fail. It costs at least three missing entries and hence $f=3$.
Equality in $a(4-a)\ge3$ for $1\le a\le3$ requires one row missing
all three columns or three rows missing the same column. These
are all the missing entries in (2). This reasoning applies to
**every** edge of $U$, with the row set fixed by the first pair.

## 3. A triangle after deleting one vertex

Let $c$ be the deleted vertex, $x,y,z$ the triangle, and $P$ the
other four vertices of $X$. Two vertices $p,q\in P$ see $c$,
since otherwise all edges are supported on at most five vertices.
Use $M=\{cp,xy\}$ and take $T$ to consist of $p,x,q$ and one
more member of $P$. It is independent. Label the cut so that
$c,p\in A$ and $x,y\in B$. Since $T$ splits three against one,
$q$ and the fourth member of $T$ lie together.

If $z\in B$, only edges from $c$ can cross, so $t\le4$.
If $z\in A$, the triangle contributes two crossings and $c$
contributes at most four, so $t\le6$. In either case $f\le2$.
On side $A$, vertex $p$ satisfies the hypotheses of Section 2.
On side $B$, if $z\in B$ use $x$, which has at most one neighbor
across in $X$. If $z\in A$, only one place remains in $A$,
so $q$ and the fourth member of $T$ must both lie in $B$.
Use $q$, whose only neighbor in $X$ is $c$.

Apply Section 2 first on the side opposite the smaller of $U,V$.
Both sizes must be five. Applying the same argument on both sides
now shows that $U,V$ are independent, since $f\le2$. But
$e(X)\le10$ and $e(Y)\le25$, contrary to the 39 internal edges
required when separating $X$.

## 4. Two vertices covering the link

Let $c,d$ cover all edges. A matching of size two has the form
$cp,dq$ with $p,q$ among the six independent vertices. Use $p,q$
and any two other independent vertices as $T$. In the resulting
cut each side contains one center and three independent vertices.
Thus $t\le7$. Both $p$ and $q$ satisfy the hypotheses of Section 2.
Applying it first on the side opposite the smaller of $U,V$ shows
that both sizes are five. We can now apply it on both sides.

At least one of $U,V$ contains an edge. Indeed the cut separating
$X$ has $e(X)+e(Y)\ge39$ internal edges, whereas $e(X)\le13$
and $e(U,V)\le25$. Say $U$ contains an edge. Then $f=3$ and
$t=7$. All six independent vertices see the center across the
cut, and $c,d$ are adjacent. An independent vertex need not see
its own center.

Use $x=p$ in Section 2 with $c,p\in A$. Its rows consist of $c$
and at most two vertices of $V$, since the first pair is $vd$.
If $V$ also contained an edge, the argument at $q$ would use
rows consisting of $d$ and at most two vertices of $U$, with
columns in $V$. The three missing contacts would have to lie
in $U\times V$. A three-row failure at $p$ would include $c$,
and at $q$ it would include $d$. Thus all three contacts would
share one endpoint in $V$ by the test at $p$ and one endpoint
in $U$ by the test at $q$, which is impossible. Hence $V$ is
independent.

Write $z=e(X)$, $w=e(X,Y)$, $g=e(U)$, and $a=25-e(U,V)$.
The total edge count gives
$$
w=112-8-z-(25-a+g)=79-z+a-g. \tag{4}
$$
For each of the six independent vertices Section 2 gives five
contacts across in $Y$ and at most $3-j_x$ on its own side,
since $k_x=1$ and $m_x\le3$. Their same-side degrees in $X$
sum to $z-7$. Allowing ten contacts at each center gives
$$
w\le48-(z-7)+20=75-z,\qquad g\ge4+a. \tag{5}
$$

Return to the Hall failure at $p$. If all three missing contacts
are in one row, every edge of $U$ must leave precisely those
three columns unused. Thus there is at most one edge, contrary
to (5). Otherwise all three are in one column. The rows must be
$c$ and two vertices of $V$, so $a=2$ and $c$ misses one vertex
of $U$. No edge of $U$ can contain the missing column, since
using that edge would leave a complete rectangle. Hence $g\le6$.
But the missing contact at $c$ improves (5) by one, giving
$g\ge5+a=7$. This final contradiction proves the theorem.

## Scope

The [updated list](order19-mixed-pairs.txt) drops the last profile
at $(r,e)=(19,112)$. The proof uses the earlier order-18 bound
and the earlier minimum-degree-four exclusion. It requires no new
graph search. At 111 edges the same change of spokes gives 105
edges in $F$, where the profile $(17,105,4)$ is still open.
