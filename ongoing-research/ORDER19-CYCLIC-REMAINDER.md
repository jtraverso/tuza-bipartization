# Pivot links when the remainder is a cycle

Let $P$ be a maximum packing of triangles, and let $H$ be its triangle-free leave. In the no-double case, each side of a triangle in $P$ has at most one common neighbor in $H$. When two different sides of a packed triangle have witnesses, those witnesses coincide: two distinct witnesses give two edge-disjoint triangles in place of the packed triangle.

Choose an edge $xy$ of $H$ and put $A=N_H(y)$ and $B=N_H(x)$. Thus $x\in A$, $y\in B$, and both neighborhoods are independent. Write $A_0=A\setminus\{x\}$, $B_0=B\setminus\{y\}$, and $R=V(H)\setminus(A\cup B)$. An open vertex is a vertex of $A_0\cup B_0$. Call an open vertex sparse if it has at most one neighbor in $R$.

**Proposition.** Suppose the leave has order 19 and 58 or 59 edges, the packing has size 14, and $|A|,|B|\ge5$. If $H[R]$ is a four-cycle or a pentagon, then at least two open vertices are sparse.

## Restrictions on the packed triangles

Neither pivot has any neighbor in $R$. An open vertex $p\in A_0$ used with $x$ in a packed triangle must have just one neighbor in $B$, namely $y$. In fact every neighbor of $p$ in $B$ is a witness on $xp$. The corresponding restriction for $y$ uses the vertices of $B_0$ that have no neighbor in $A_0$.

Suppose a packed triangle contains $x$ and a vertex $p$ of $R$. Its third vertex is in $A_0$ or $R$, since every vertex of $B$ is adjacent to $x$ in $H$. If the third vertex is in $A_0$, then $y$ witnesses its side with $x$ and cannot witness $xp$. Thus $p$ has no neighbor in $B$. If the third vertex also belongs to $R$, the four-cycle case is impossible, since every pair of its vertices is an edge of $H$ or has two witnesses in $R$. In the pentagon case the pair in $R$ is nonadjacent and has a witness in $R$. Again no witness on $xp$ can coincide with that witness, so $p$ has no neighbor in $B$. The symmetric restriction holds for $y$.

Call a vertex labelled if it is in the cycle or is an open vertex with two neighbors in the cycle. There is no packed triangle on three labelled vertices. For a four-cycle there are just two possible diagonal neighbor sets, so two of the three proposed vertices would share two witnesses. For a pentagon, label each vertex with its position or with the unique position whose two cycle neighbors it sees. A repeated label again gives two witnesses. Three distinct labels must form a three-vertex path of the pentagon: two nonconsecutive label pairs would supply witnesses at distinct cycle vertices. Any consecutive-label pair containing a cycle vertex is already an edge of $H$. Thus all three vertices are open. The two consecutive sides of their path must both cross from $A_0$ to $B_0$, since any side within one of these sets has a pivot witness distinct from the cycle witness on the nonconsecutive side. The endpoints of the path therefore belong to the same pivot neighborhood. They have both a cycle witness and a pivot witness, contrary to the no-double condition.

## Counting the available packing capacity

Assume at most one open vertex is sparse. Write $k=|R|$ and $q=19-k$. Every nonsparse open vertex sends exactly two edges into the cycle, since those neighbors are independent in it. The number $t$ of edges between $A_0$ and $B_0$ satisfies
$$
t\ge 58-k-(q-1)-2(q-2).
$$
The last two subtractions account for the pivot edges and the maximum possible number of edges from open vertices to $R$. This gives $t\ge14$ for $k=4$ and $t\ge16$ for $k=5$. A bipartite graph supported on seven vertices has at most twelve edges. Hence at least eight open vertices are incident with these crossing edges, leaving at most $q-2-8$ open vertices with no such edge.

Both pivot neighborhoods contain a nonsparse open vertex, so at most $k-2$ vertices of $R$ have no neighbor in $A$, and at most $k-2$ have no neighbor in $B$. Together the two pivots have at most
$$
(q-2-8)+2(k-2)
$$
vertices available for their pairs, counting separately the available vertices for each pivot. Each packed triangle through a pivot uses two such vertices, and each vertex can be used at most once at that pivot. The two pivots are adjacent in $H$, so no packed triangle counts for both. The resulting bound on their triangles is four for a four-cycle and five for a pentagon.

Every remaining packed triangle must use the sparse open vertex, if one exists, by the labelled-triangle exclusion. That vertex has a pivot neighbor in $H$ and can belong to at most $\lfloor17/2\rfloor=8$ packed triangles. The two bounds give at most twelve triangles for a four-cycle and thirteen for a pentagon. Both contradict size fourteen.

## Two sparse vertices at a four-cycle remainder

Now assume the pivot edge has maximum degree sum and the four-cycle remainder has exactly two sparse open vertices $u,v$. Put $a=|A|$ and $b=|B|$, with $5\le a\le b$ and $a+b=15$. There are eleven other open vertices, each seeing a diagonal of the cycle. Every edge of the cycle has degree sum at least $4+11=15$, which is the maximum. If either sparse vertex had a neighbor on the cycle, an incident cycle edge would exceed that maximum. Thus both sparse vertices have no cycle neighbors. With $h=e(H)$, the number of edges between $A_0$ and $B_0$ is exactly $t=h-40$.

Use the two diagonal labels for the eleven full-contact open vertices. A vertex of the cycle cannot be in a packed triangle with a full-contact vertex: the pair is either a leave edge or has the two vertices of a diagonal as witnesses. Nor can a packed triangle use two cycle vertices. Therefore a packed triangle containing exactly one sparse vertex either uses two full-contact open vertices of distinct labels or uses a pivot. It cannot use the opposite pivot, which is its neighbor in $H$. So the number of such triangles using a pivot is bounded by $z$, the number of sparse vertices isolated in $H[A_0,B_0]$. At most one triangle uses both sparse vertices. Every triangle avoiding the two sparse vertices must use a pivot and two isolated full-contact open vertices. If $i,j$ are the numbers of isolated open vertices on the two sides, then
$$
t\le (a-1-i)(b-1-j),\qquad \text{packing size}\le 2\min(N_0,N_1)+z+1+\left\lfloor\frac{i+j-z}{2}\right\rfloor,
$$
where $N_0,N_1$ count the full-contact open vertices by label. Since $t\ge18$, there are at least nine nonisolated open vertices. If $\min(N_0,N_1)\le4$, the upper bound is at most twelve, even allowing $z=2$. Hence only label counts five and six need to be checked.

The [aggregate verifier](verify-order19-cyclic-remainder.py) enumerates the full-contact label counts in each pivot neighborhood, the number of neighbors of each sparse vertex in each opposite full-contact class, and the possible edge $uv$. It uses the following two tests.

* The number of edges between full-contact vertices of opposite labels and opposite neighborhoods is bounded by the product of the class sizes. For each vertex of label $i$ on side $A$, its degree to $B_0$ is at most $\min(b-3,10-N_i)$. The first term uses its edge to $y$ and its two cycle neighbors. For the second, each of its two cycle neighbors has degree $2+N_i$, so a degree-sum bound of 15 gives total degree at most $13-N_i$. The same bound holds with $a$ for side $B$. Subtract the contacts contributed by the sparse vertices before applying these caps to the edges between full-contact classes.
* Place the full-contact vertices according to their labels, and the two diagonals of the cycle opposite their respective labels. All edges among these vertices cross. Try all sixteen placements of the pivots and sparse vertices. Their internal cost is determined by the class counts, sparse contact counts, and the possible edge $uv$. The least of these costs must be at least eight.

For each surviving set of counts, maximize the last term in the packing bound over all $i,j$ consistent with $t$ and the $z$ known isolated sparse vertices. The six checks cover 6,542 sets of counts passing the cut test. In each, the packing bound is below fourteen. Therefore a four-cycle remainder at a maximum degree-sum edge must have at least three sparse open vertices.

```sh
python verify-order19-cyclic-remainder.py
```

## Exactly three sparse vertices at a four-cycle remainder

Now there are ten full-contact open vertices. The degree sum of each cycle edge receives ten from these vertices and four from the cycle itself. Thus at most one sparse contact meets the endpoints of any cycle edge. In particular there are at most two sparse contacts in total, and two would be at distinct opposite vertices.

The [four-cycle verifier](check-order19-three-sparse.cpp) generates the side and label counts of the ten full-contact vertices, each sparse vertex's contact in the cycle or its absence, the edges among the three sparse vertices, and their contact counts into each full-contact class. It then applies the two class-pair capacity bounds from the preceding section, now using the actual degrees of the cycle vertices. It does not enumerate the full-contact edges.

For a triangle meeting exactly one sparse vertex and two full-contact open vertices, the full-contact vertices must have opposite labels and must both be nonneighbors of the sparse vertex. This bounds the number of pairs available to each sparse vertex by the smaller of its two full-contact nonneighbor counts by label. If the sparse vertex has a neighbor $p$ in the cycle, one of the two sides from that vertex to the full-contact pair has witness $p$. In that case the full-contact pair must cross between $A_0$ and $B_0$, since a pair inside one pivot neighborhood has a distinct pivot witness. Its capacity is the sum of the two matching bounds between opposite labels in opposite pivot neighborhoods, with a further shared cap from the number of missing full-contact crossing pairs.

All other triangles meeting the sparse vertices contain an available pair of sparse vertices or an available sparse–pivot pair. A sparse pair in the same pivot neighborhood already shares the opposite pivot. The counts of neighbors in each opposite full-contact class give a lower bound on any further common neighbors by inclusion–exclusion, and the third sparse vertex is also a known witness when adjacent to both. Thus the verifier can exclude additional sparse pairs by the no-double condition. It caps triangles meeting sparse vertices by the available bases and also by their total packing capacity. Triangles avoiding sparse vertices are bounded by the same pivot count as before.

For the final cut test, place the full-contact open vertices and the cycle by labels as before and try all 32 placements of the pivots and sparse vertices. Every monochromatic packed triangle must contain an eligible sparse pair or sparse–pivot pair lying inside a side. In fact, two full-contact open vertices in a packed triangle must have opposite labels, a vertex of the cycle cannot occur with a full-contact open vertex, and a triangle cannot use both pivots or two cycle vertices. If there are $m$ eligible pairs inside the sides, a cut of leave cost $c$ gives $b(J)\le14+c+2m$. A placement with $c<8$ or $c+2m\le14$ therefore rules out the counts.

All 143,777 final tests give a contradiction. Thus a four-cycle remainder at a maximum degree-sum edge needs at least four sparse open vertices at either leave size.

```sh
c++ -std=c++20 -O3 -mpopcnt check-order19-three-sparse.cpp -o check-order19-three-sparse
./check-order19-three-sparse
```
