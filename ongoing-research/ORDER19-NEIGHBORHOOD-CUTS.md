# Two-vertex moves at a neighborhood cut

**Proposition.** Let $W$ be a graph on 17 vertices with 74 edges and minimum
degree eight. Suppose every cut of $J=K_2\vee W$ has at most 62 crossing
edges. For **every** vertex $v$ of degree eight, write
$A=N_W(v)$ and $B=V(W)\setminus(A\cup\{v\})$. Then
$$
e_W(A,B)\le 34.
$$
In particular the minimum balanced cut $c$ of $W$ is at most 34. If $c=34$,
any two nonadjacent vertices of degree eight have four or five common
neighbors. The pairs with five common neighbors form a matching.
Moreover, at most four vertices of $W$ have odd degree.

The proof uses only the cut bound and degrees. The [lower bound of 31](ORDER19-CUT30.md)
in the packing problem is a separate input.

## A cut bound for subsets

Write $C(S)=e_W(S,V(W)\setminus S)$. Placing the two universal vertices
apart adds 18 crossing edges. Placing them together on the smaller side
adds twice the size of the larger side. Thus
$$
C(S)\le\min\{44,62-2\max(|S|,17-|S|)\}.
$$
In particular the bounds for smaller sides of size eight and seven are
44 and 42.

Set $E=e_W(A,B)$. The two balanced cuts at $A$ and $A\cup\{v\}$ have
sizes $8+E$ and $E$, respectively. Thus $c\le E\le36$.
Use degrees in $W$ throughout and write
$$
D_U=\sum_{u\in U}(d(u)-8),\qquad D_A+D_B=12.
$$
For $y\in B$ put $t_y=2d_A(y)-d(y)=d_A(y)-d_B(y)$.
Moving $y$ into $A$ reduces $C(A)$ by $t_y$. Moving a set $S\subseteq B$
reduces it by $\sum_{y\in S}t_y+2e_W(S)$, since edges internal to $S$
stay internal. Hence
$$
t_y\ge E-36,\qquad
t_y+t_z+2\mathbf1_{yz\in E(W)}\ge E-34\qquad(y\ne z\text{ in }B).
\tag{1}
$$
The following identity measures the total available degree on the $A$ side.
$$
\sum_{y\in B}(d_A(y)-4)=E-32,\qquad
2(d_A(y)-4)=d(y)-8+t_y.
\tag{2}
$$

## Excluding 36

Suppose $E=36$. Moving any $x\in A$ out of $A$ must decrease the cut by
at least two. Its decrease is $2(1+d_B(x))-d(x)$, so $2d_B(x)\ge d(x)$.
Summing gives $D_A\le8$ and $D_B\ge4$. Consequently
$\sum_{y\in B}t_y=8-D_B\le4$.

All $t_y$ are nonnegative. At least four are zero and at most two are
at least two. By (1) each zero is adjacent to every other vertex of $B$
with value zero or one. It therefore has $d_B(y)\ge5$ and
$d_A(y)=d_B(y)\ge5$. Each zero costs at least one unit in (2).
Every positive value also costs at least one, since $d(y)\ge8$.
This would require eight units where (2) gives four.

## Excluding 35

Suppose $E=35$. The set $L=\{y\in B:t_y\le0\}$ is a clique by (1).
All its values are zero except for at most one value $-1$, since even
two adjacent vertices with value $-1$ would violate (1).
Every $d_A(y)$ is at least four, and a positive $t_y$ requires at least
five. Equation (2) gives just three units, so $|L|\ge5$.

If $|L|\ge6$, at least five zeros have $d_A(y)=d_B(y)\ge5$, already
too costly. Thus $|L|=5$. The three positive vertices use all three
units. Each has $d_A(y)=5$, hence $d_B(y)\ge3$. Each needs at least
one neighbor in $L$. But a zero in $L$ has all four of its $B$-neighbors
inside the clique, and the possible vertex of value $-1$ has only one
neighbor to spare. This contradiction proves $E\le34$.

## Equality and common neighbors

Suppose $c=34$. We have $E=34$ at every degree-eight vertex. For
$x\in A$ put $s_x=d(x)-2d_B(x)$. Moving $x$ out of $A\cup\{v\}$
keeps the cut balanced and changes its size by $s_x$. Moving it out
of $A$ changes the size by $s_x-2$, with upper bound 42 on the new cut.
Therefore
$$
0\le s_x\le2,\qquad \sum_{x\in A}s_x=8-D_B.
\tag{3}
$$
Moving two vertices out of $A$ gives a cut with smaller side six and
upper bound 40. Its size is $42+s_x+s_{x'}-4-2\mathbf1_{xx'\in E(W)}$.
Thus the vertices with $s_x=2$ form a clique. Swapping $x,y$ in the
minimum cut at $A\cup\{v\}$ gives
$$
t_y\le s_x+2\mathbf1_{xy\in E(W)}.
\tag{4}
$$

No $t_y$ exceeds two. Otherwise (4) makes $y$ adjacent to all of $A$,
so $D_B\ge d(y)-8=8-t_y$. By (3) and (4) we get
$8(t_y-2)\le\sum s_x\le t_y$, impossible for an integer $t_y\ge3$.

Suppose two distinct vertices $y_1,y_2$ have value two. Let
$P_i=A\setminus N_W(y_i)$ and $k_i=|P_i|$, with $k_1\ge k_2$.
Then $d(y_i)=14-2k_i$, so $k_i\le3$. By (4) both sets lie in the
clique $P=\{x:s_x=2\}$. The degree excess of the two vertices gives
$$
2|P|\le8-D_B\le 2(k_1+k_2)-4.
$$
Hence $|P_1\cap P_2|\ge2$. Choose $x,x'$ in the intersection.
Exchange $x,x'$ for $y_1,y_2$ in the minimum cut. The four individual
changes sum to $2+2-2-2=0$. There are no edges between the exchanged
pairs, and $xx'$ stays internal, reducing the sum by two. An edge
$y_1y_2$ would reduce it by another two. This contradicts minimality.
At most one vertex of $B$ has value two.

Finally, if $y\in B$ has degree eight, (1) and parity leave
$t_y\in\{-2,0,2\}$. Value $-2$ gives $d_B(y)=5$ and hence two
nonneighbors in $B\setminus\{y\}$. By (1) both would have value at
least two. Thus $d_A(y)=4$ or $5$, and at most one such $y$ has five
neighbors in $A$. Since $v$ was arbitrary, this proves the matching
assertion.

For adjacent degree-eight vertices the same argument gives three or
four common neighbors, since $d_A(x)=3+s_x/2$ for $x\in A$ of degree
eight. In the four-neighbor case all such partners of a fixed $v$ form
a clique by (3) and the two-vertex move.

## Parity in the equality case

Continue to assume $c=34$. Write $p=|\{x\in A:s_x=2\}|$ and let $q,k$
count the odd degrees of $W$ in $A,B$, respectively. By (3),
$$
2p+q+k+(D_B-k)=8.
\tag{5}
$$
The last term is nonnegative and even. Also $q$ and $k$ are even since
the sum of the degrees in $B$ is $2e_W(B)+34$.

We need a restriction on a vertex $y\in B$ of degree nine with $t_y=1$.
It misses three vertices in $A$, all with $s_x\ge1$ by (4). At least one
has $s_x=2$. Indeed, if all three had value one, they would be independent.
For any adjacent two of them, moving both out of $A\cup\{v\}$ and $y$
in would change the minimum cut by $1+1-1-2=-1$. But removing an
independent triple of value one from $A$ gives a cut of size $42-3=39$
whose smaller side has five vertices, exceeding the bound 38.

If $p=0$ and $q+k\ge6$, all vertices in $B$ have degree eight or nine
with at most one exception of degree ten or eleven by (5). No vertex of
value two is possible, since it must miss some vertex of $A$ and (4)
would require value two there. The preceding triple argument excludes
positive values at degree nine. Thus only the exception could be positive,
and then only with value one. A vertex of degree nine with value $-1$
has five neighbors in $B$, so both its nonneighbors there must have
positive values by (1). Hence there is no degree nine in $B$. Parity
now gives $k=0$, so $D_B\le2$. This contradicts
$\sum_{y\in B}t_y=4-D_B\ge2$.

Consequently if there are at least six odd degrees, (5) forces exactly
six, with $p=1$ and $D_B=k$ at **every** degree-eight vertex $v$.
All degrees in $B$ are eight or nine. Vertices of degree eight have
value zero, since value two would require three vertices of value two in
$A$. The $k$ odd vertices have values $\pm1$ summing to $4-k$, so
exactly two are positive. Each misses the unique vertex of value two
in $A$ and two vertices of value one. In particular $q\ge2$, so
$k=2$ or $4$.

If $k=4$, the two positive vertices miss the same two vertices of value
one in $A$. They cannot be adjacent. Exchanging them for these two
vertices would give four individual changes summing to zero and a saving
of at least two from the internal edge. Each of the two negative vertices
misses both positive vertices by (1) and its degree five within $B$.
Thus each positive vertex has all four of its $B$-neighbors among the
four zeros, and each negative vertex also sees all four zeros. This
uses the full internal degrees of the zeros, making them independent.
Moving three zeros into $A$ gives a cut of size 42 with smaller side
six, exceeding 40.

It follows that $k=2$ at every degree-eight vertex. Let $U$ be the set
of all degree-eight vertices and $F=\overline W$. There are six odd
degrees and at most three even degrees above eight, by the total excess
of twelve. Hence $|U|\ge8$. Each $v\in U$ has six neighbors in $F[U]$
and two odd-degree neighbors in $F$, both of degree nine in $W$.

Let $O$ consist of the vertices of degree nine in $W$. An odd degree
above nine puts its vertex in $A$ for every $v\in U$. It therefore sees
all six vertices of $B\cap U$ in $W$. Since its $s$-value is one, its
degree is at least thirteen. This costs at least four extra units beyond
the one already counted for that odd degree. Thus $|O|$ is six or five,
and in the latter case $|U|\ge10$.

For $w\in O$ put $k_w=|N_F(w)\cap U|$. Then
$$
\sum_{w\in O}k_w=2|U|,\qquad
6k_w\ge 2|U|+\sum_{z\in O\cap N_W(w)}k_z.
\tag{6}
$$
For the inequality count common neighbors of $w$ and $v$ in $F$ that
belong to $U$, summed over $v\in U$. Each neighbor of $w$ in $F[U\cup\{w\}]$
contributes six. For a fixed $v$, the two vertices of $B\cap O$ have
value one. If $w\in A$, it has four neighbors in $B$ in $W$ and misses
four. If $w\in B$, it has four neighbors there and misses three other
vertices. In either case it misses two vertices of $B\cap U$ plus one
more for each vertex of $B\cap O$ adjacent to $w$ in $W$. This gives (6).

If $|O|=6$, the first bound $k_w\ge |U|/3$ must be tight everywhere.
Hence $O$ is independent in $W$. But $w$ then has at least five
neighbors in $O$ and at least three in $U$ in the complement, exceeding
its degree seven there.

If $|O|=5$, every $k_w\ge4$. Each $w$ has a neighbor in $W[O]$ since
at most three of its seven complement neighbors are outside $U$.
For $|U|\ge11$, (6) gives $6k_w\ge26$, so all $k_w\ge5$, impossible
since $|U|\le11$ and their sum is $2|U|$. For $|U|=10$ all $k_w=4$,
and (6) permits only one neighbor in $W[O]$ at each vertex. A graph on
five vertices cannot have all degrees one. This proves the parity bound.

The equality case is still open. Its degree restrictions leave at most
four odd degrees and hence at most eight degrees above eight, by the
total excess of twelve. In particular at least nine vertices must attain
a neighborhood cut of size 34.
