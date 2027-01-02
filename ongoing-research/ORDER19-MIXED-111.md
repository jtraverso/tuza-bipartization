# What a fourth missing contact permits at 111 edges

**Proposition.** Suppose $J$ has order 19, 111 edges, minimum degree
eight, packing number 19, and $b(J)\ge39$. For a degree-eight pivot
$v$ put $X=N(v)$ and $Y=V(J)-N[v]$. Suppose the link on $X$ has a
two-vertex cover, or deleting a vertex $c$ leaves a triangle and
four isolated vertices with at least two of the four adjacent to
$c$ in the link.

Use the matching $M$ and independent four-set $T$ in the corresponding
case of the [112-edge proof](ORDER19-MIXED-PAIRS.md). Put
$H=J-v-M$ and attach $v$ to just $T$ in $H$, obtaining $F$. Then
$$
e(F)=105,\qquad \delta(F)=4,\qquad \nu_3(F)=17,\qquad b(F)=35.
$$
Every vertex other than $v$ has degree at least six. The conclusion
holds for **every** choice specified in those two constructions.
Thus a counterexample in either family requires a counterexample at
$(r,e,\delta)=(17,105,4)$ with these extra properties.

## 1. Assuming a cheaper cut

Suppose $b(F)\le34$. The argument of
[Section 1](ORDER19-MIXED-PAIRS.md#1-changing-the-four-spokes)
uses only the cost bound, $b(J)\ge39$, and the two pairs. It gives
a cut $A\cup V,B\cup U$ of $J-v$ with $|A|=|B|=4$ and the two
pairs on opposite sides, with each pair together. Here $A,B$
partition $X$ and $U,V$ partition $Y$. The cut crosses exactly
$103-35=68$ edges since placing $v$ adds four and the ceiling is 72.
With $u=|U|$, $t=e(A,B)$ and $f$ missing contacts in
$A\times U,B\times V,U\times V$, we have
$$
(u-5)^2+f=t-3. \tag{1}
$$
The two applications still give $t\le7$. Call a vertex of $X$
eligible if it has a neighbor in $X$ and at most one neighbor in
the opposite half of $X$. As in the 112-edge proof, there is an
eligible vertex on each side. At these parameters a full matching
at a degree from eight through twelve is still forbidden by order
18, and [three pairs at degree eight](ORDER19-THREE-PAIRS.md)
are still forbidden.

For an eligible $x\in A$, put $j=d_A(x)$, $k=d_B(x)$, $h=d_U(x)$,
$l=d_V(x)$, and $m=j+k-1+l$. Switching $x$ must lose at least one
crossing. As before,
$$
6-h\le m\le h+2k-2\le h,\qquad d_J(x)=2+h+m.
$$
Pair $v$ to the neighbor in $B$ if present, otherwise to one in
$A$. The remaining $m$ neighbors outside $U$ are the rows of a
rectangle into the $h$ neighbors in $U$. There are at most
$f-(u-h)$ missing entries.

Start with $u\le5$. Now $3\le u\le5$ and $h\ge3$. At $u=3,4,5$
the maximum budgets $f$ are respectively $0,3,4$. Thus for each
$h$ the rectangle misses fewer than $h$ entries, even at $h=3$
or 4. Hall matches all rows. The same pair counts as in
[Section 2](ORDER19-MIXED-PAIRS.md#2-missing-edges-and-a-second-pivot)
force $u=h=5$ and $1\le m\le3$. Applying this first opposite the
smaller part of $Y$ shows both sizes are five. The conclusions hold
at every eligible vertex on both sides.

## 2. The equality patterns in the rectangle

For each edge of $U$, deleting its two columns must prevent a matching
of all $m$ rows into the three remaining columns, or we could use
that edge as an extra pair. Hall requires one of three patterns.

| Obstruction | Missing entries needed | Consequence for $e(U)$ |
|---|---:|---:|
| One row misses all remaining columns | 3 | At most 1 for a row with three misses, at most 4 for a row with four |
| Two rows miss the same two remaining columns | 4 | At most 3 |
| Three rows miss the same remaining column | 3 | At most 6 |

Indeed the two deleted columns in the first case must include every
column seen by the row. In the other two cases they must avoid the
two specified columns or the single specified column. These bounds
hold simultaneously for all edges of $U$ at a fixed pivot. Different
patterns cannot coexist within four misses. A row and a column
of three misses intersect in at most one entry, and either shares at
most two entries with a missing two-by-two rectangle. Two different
rows or columns of three misses in the same direction are impossible
as well. The same bounds apply to $V$ with the sides exchanged.

## 3. The triangle case

Let $c$ be the center, $x,y,z$ the triangle, and $P$ the four other
vertices. Use $M=\{cp,xy\}$ and $T=\{p,x,q,s\}$, with $p,q,s$
distinct in $P$ and $cp,cq$ present. Label $c,p\in A$, $x,y\in B$.
If $z\in B$, then $t\le4$ and $x$ is eligible. If $z\in A$, then
$t\le6$ and $q,s$ lie together in $B$ by the three-to-one split of
$T$. Thus $q$ is eligible. In either case $p$ is eligible.

We have $f\le3$. Some edge within $U$ or $V$ is necessary because
$e(X)+e(Y)\ge39$ and $e(X)\le10$. Hence $f=3$, $t=6$, and $z\in A$.
At $p,q$ the first pair uses $c$, so the rows are all in $Y$.
All three misses therefore lie between $U,V$. It follows that
$$
e(U)+e(V)\ge39-10-22=7.
$$
Both sides contain an edge. The three misses are in one row in
one orientation and one column in the other. Consequently the
two counts are 6 and 1, and $e(X)=10$. In particular $c$ sees all
seven other vertices of $X$.

Call the side with six edges $D$, the other $E$. In $D$ the four
vertices other than the missing column $a$ form a clique. The sole
edge $ww'$ in $E$ joins the two neighbors of $a$ there. Each half
of $X$ consists of two adjacent vertices outside $P$ and two
members of $P$. All four members of $P$ are eligible. Those on the
side of $D$ see all of $E$. Those on the side of $E$ must use
all three missed rows of the column obstruction into $D$, so they
miss $w,w'$.

Thus $w$ sees $D$, $w'$, the four vertices of $X$ across the cut
and possibly one or both of the other two vertices outside $P$
in $X$. Its degree is ten through twelve. Pair the four-clique
internally twice. Match $a$ and $w'$ to the two members of $P$
across from $w$, and pair the other two vertices of that half of
$X$ together. Indeed at either of those members of $P$ the row
obstruction into $E$ requires $a$ among the rows. If both optional
neighbors occur, pair them together as well. This full matching
is impossible.

## 4. The two-center case

Use centers $c,d$ with $cp,dq$ the matched pairs and $c,p\in A$.
Take $T$ to consist of $p,q$ and any two of the four other
independent vertices. Each side has one center and three independent
vertices. All nonisolated independent vertices are eligible.
At least one side of $Y$ contains an edge, since $e(X)\le13$.
Thus $f\ge3$ and $t\ge6$. An isolated independent vertex would
force $t\le6$. At $t=6$ a vertex missing the opposite center
need not be isolated, so we account separately for this possibility.

Write $z=e(X)$, $\epsilon=\mathbf1_{cd\in E(J)}$, $a=25-e(U,V)$,
$g=e(U)+e(V)$ and $w=e(X,Y)$. Then
$$
w=78-z+a-g. \tag{2}
$$
Each eligible independent vertex sends at most $9-d_X(x)$ edges
to $Y$ by $m\le3$. An isolate in the link sends at most nine as
well, since otherwise its degree is eleven and the five crossing
pairs between $U,V$ are full by Hall. The $f-a$ missing contacts
outside $U\times V$ must be at the centers. Indeed at $t=7$ all
six vertices are eligible and see all five vertices opposite in
$Y$. At $t=6$ all three misses are used at $p$ or $q$ by the
Hall obstruction on the side containing an edge. The only possible
row outside $Y$ in that test is the same-side center. Hence
$$
w\le54-z+\epsilon+20-(f-a),\qquad g\ge4+f-\epsilon. \tag{3}
$$

### Six crossing edges in the link

Here $f=3$ and $g\ge6$. If both sides of $Y$ contain edges, all
three misses lie between them and form a column for one test and
a row for the other.

Call the side with the column obstruction $U$, interchanging
the names of the two sides if necessary. The other side $V$
has at most one edge. If only one side has edges it must have
the column obstruction by $g\ge6$, and we again call it $U$.
Write $a_0$ for the missed column. Each eligible independent
vertex in $A$ must have all three rows of the obstruction.

If the three rows are in $V$, no independent vertex in $A$ sees
both centers. In particular $p$ misses $d$. Since $t=6$, this
is the only absent crossing edge among the seven possible ones.
Thus $c,d$ are adjacent and every other independent vertex sees
the opposite center. The other two in $A$ miss $c$, so all
three in $A$ have the same three neighbors in $V$. On the other
side every independent vertex sees $c$. The two vertices of $V$
outside the three rows see all five in $U$ and none of the three
independent vertices in $A$.

If the rows include $c$, the other two lie in $V$. There can be
no obstruction on the other side, so $V$ is independent and
$e(U)=6$ by (3). Every eligible independent vertex in $A$ sees
both centers and has just those two contacts to $V$. At most one
isolate in $A$ could have other contacts to $V$.

### Seven crossing edges in the link

Here $f=4$, $g\ge7$, and all six independent vertices see the
opposite center. For $p$ the rows include $c$ and at most two
vertices of $V$, and likewise for $q$. Both sides of $Y$ must
have an edge. Two column obstructions would use at least five
misses, since their triples share at most one contact. A missing
two-by-two rectangle cannot accompany a column obstruction on the
other side, since it would spend all four misses without using
the other center. Without a column obstruction, two bounds of
three suffice unless one row has four misses. In the latter case
the opposite test cannot fail, as it has at most one missing
entry per row and none at its center. Thus we have a column into $U$ and a row into
$V$, after exchanging sides if needed. Their triples must share
two contacts. Hence the missing column $a_0$ has three misses
in $V$ and one at $c$. Necessarily $e(U)=6$ and $e(V)=1$.
The sole edge of $V$ joins the two vertices outside those three
misses. No independent vertex in $A$ sees either of these two,
since its column obstruction uses only rows missing $a_0$.

### The final matching in both cases

First suppose $V$ contains an edge $ww'$. In both cases $a_0$
is isolated in $U$ and the other four vertices of $U$ span at
least five edges, so they have a perfect matching. Vertex $w$
sees $U$, $w'$, all four vertices of $B$, and possibly $c$.
It has no other neighbors. All three independent vertices in
$B$ see $a_0$, since the row obstruction into $V$ at each of
them must use $a_0$. Use the two pairs on the four-set,
reserve $dq$, and match $a_0,w'$ to the other two independent
vertices of $B$. These five pairs are full at degree ten or eleven.

Finally suppose $V$ is independent. Then $t=6$ and $g=6$.
Equality in (3) forces $cd$ present, both centers seeing all of
$V$, and each independent vertex in $B$ seeing at least two
vertices of $U$. Also $d$ sees all of $U$. Take $w\in V$ outside
the missed rows. It sees all of $U$, both centers and all three
independent vertices of $B$. It sees at most one further vertex,
the possible isolate in $A$. Thus five pairs suffice.

If all three independent vertices of $B$ see $a_0$, use $dq$,
match $c$ to one of the other two and $a_0$ to the last, and
pair the four-clique internally. This works since $c$ sees at
least two independent vertices in $B$ by $t=6$. Otherwise choose
one of the three that misses $a_0$. Match $a_0$ to $d$ and $c$ to a
different independent vertex, leaving the chosen one available.
Of the two remaining independent vertices one sees at least two
vertices of the four-clique and the other sees at least one.
Match them into the clique and pair the last two vertices.
This is the required contradiction.

## 5. Consequences for the smaller profile

We have contradicted $b(F)\le34$. Since $\nu_3(F)\le17$ and
the order-18 theorem on $H$ would give $b(F)\le34$ at smaller
packing number, $\nu_3(F)=17$. Deleting any spoke gives 104 edges
and minimum degree three, without changing the packing number.
The [earlier exclusions](order19-mixed-pairs.txt) give cost at
most 34 there, so $b(F)=35$ and every spoke is internal in some
optimal cut of $F$.

Moreover, for every missing pair $ab$ of $H$ not contained in
$T$, adding $ab$ to $F$ gives 106 edges and minimum degree four.
Its cost is at least 35. Hence its packing number must increase
to 18 by the [minimum-degree-four exclusion](ORDER19-CLOSURE.md#minimum-degree-four-at-packing-number-17).
The pivot still lies in no triangle. Consequently $H$ has a
maximum packing leaving a two-edge path from $a$ to $b$ unused,
obtained by dropping the triangle on $ab$.

This reduction leaves the numerical inventory unchanged. It does
not include links supported on five vertices at 111 edges.
