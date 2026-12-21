# Bipartite leaves with 55 edges at order seventeen

Suppose $J$ has 17 vertices, $e-r\ge69$, and a maximum triangle packing of size $r$ whose leave $H$ is bipartite with at least 55 edges. Then $b\le2r$. In particular the bipartite-leave cases at $r=7$ throughout the density range follow without a graph search.

Only $h\in\{55,56\}$ remains after the [57-edge bound](BIPARTITE-LEAVE.md). Here $r\ge7$ by density. Fix the bipartition of $H$ with part sizes $a,b$. A counterexample has at least four monochromatic packed triangles. Whenever a side of such a triangle has a witness, the exchange rule from that note applies.

## An opposite vertex sees a full triangle

Suppose $w$ sees all of a monochromatic triangle $T$ in the first part. Each other vertex of the opposite part misses at least two of its vertices. Hence $(a-2)b+2\ge55$. Directly $a-2,b\ge6$, and the only possibilities for $(a,b)$ are $(8,9),(9,8),(10,7),(11,6)$. Let $j=(a-2)b+2-h$. There are at most $j\le3$ missing pairs outside the rows of $T$, and in each of the four possibilities $a-3-j\ge2$. Thus any monochromatic triangle on the opposite side has at least two full witnesses among the $a-3$ rows outside $T$, impossible.

Every second triangle in the first part must share exactly one vertex with $T$. Its two vertices outside $T$ have at least $b-j\ge3$ common witnesses, while three vertices outside $T$ would give more than one witnessed side. To prevent an additional witnessed side, both outside rows of the second triangle must miss $w$. If there were at least three such triangles beyond $T$, their distinct pairs would require exactly three rows outside $T$ missing $w$. The three pairs would have one vertex in common pairwise, so their corresponding vertices of $T$ must be distinct to avoid reusing an edge. All three of those vertices would have only $w$ as a leave neighbor, since every column other than $w$ sees the three outside rows. Then $h\le(a-3)b+3<55$. Thus there are at most three monochromatic triangles.

We may therefore assume that no opposite vertex sees a full monochromatic triangle. If a column sees two vertices of such a triangle, the remaining vertex is uniquely determined across all columns that see two. Call it the center of the triangle. A column that sees its center must miss both other vertices. These statements also apply with the two parts reversed.

## All monochromatic triangles are on one side

If two of them are disjoint, every opposite vertex misses at least two vertices in their union. At most one loss exceeds this budget, since $(a-2)b\le56$. All but at most one column have two contacts to each triangle, so both centers are fixed. Seeing a center costs an extra loss and hence the two centers have at most one leave edge between them and the opposite part. Removing them leaves a bipartite core missing at most two pairs. The cut on this graph has no monochromatic packed triangle by exchange. Apply the [random placement inequality](BIPARTITE-LEAVE.md#a-cut-extension-with-a-prescribed-core).

Otherwise the monochromatic triangles meet pairwise, and any two meet in just one vertex. Suppose first that some opposite vertex misses at most one vertex in their union. Then that vertex is a common center $x$, and every neighbor of $x$ misses the other $2s$ vertices of the $s$ monochromatic triangles. With $d=d_H(x)$ the bound $55\le64-(2s-1)d$ forces $d\le1$. Use the random placement inequality with $X=\{x\}$.

In the remaining case, every column misses at least two contacts in the union. At most one column loses more than two pairs, and it loses at most three. Take a column with exactly two losses with missing pair $x,y$. Each monochromatic triangle contains $x$ or $y$, and at most one contains both. Every triangle containing exactly one of them has that vertex as its center. Since there are at least four triangles, interchange $x,y$ if needed so that at least two have center $x$ and avoid $y$. Then every opposite vertex must miss $x$, since otherwise it would miss four distinct vertices in those two triangles. If there is a triangle containing $y$ and avoiding $x$, every column with exactly two losses must miss $y$ as well, and hence $d_H(y)\le1$. Otherwise $x$ is the common center. In both cases the established core cut and random placement finish the proof.

## There are monochromatic triangles on both sides

Choose two on opposite sides. Their cross rectangle of size three by three has at most five edges, as in the [57-edge bound](BIPARTITE-LEAVE.md). Outside this rectangle let $k$ count the missing pairs beyond the one required for each of the $n-6$ exterior vertices in its contacts to the opposite triangle. If the rectangle has $u$ edges, then
$$
 (5-u)+k\le ab-(n-2)-h\le2.
$$
In particular $ab\ge70$, so the part sizes are $(7,10)$ or $(8,9)$ in either order. In each orientation at least two outside columns have exactly two contacts in the opposite triangle. This fixes the centers $x,y$. Seeing a center outside the rectangle spends one unit of $k$.

### Centers adjacent in the leave

If $xy$ is present, it is the only edge of the rectangle incident to either center. The core after removing $x,y$ has at least $h-1-k\ge52$ leave edges, so at most four pairs are missing there. Every packed triangle avoiding the two centers is bichromatic by exchange. In fact a monochromatic triangle would force at least one missing pair per opposite vertex in total, even if it had a triple witness. This exceeds the deficit, since the smaller core part has at least six vertices.

If $k\le1$, choose the two placements of $x,y$ on opposite sides with equal probability. Their edge crosses and the other incident leave edges cost at most one half in expectation. No packed triangle uses both centers, since $xy$ lies in the leave. The cut costs at most $2r+1/2$ in expectation.

We may thus assume $k=2$, and $u=5$. If there is a packed triangle with a fixed cost of one under every placement of the centers, independent placements already give an expected cost at most $2r+1/2$ by counting this triangle in (1) with zero probability of becoming monochromatic. Otherwise every triangle uses one center and its other two vertices lie on the same side of the core.

Every neighbor of a center outside the rectangle has exactly two missing contacts on the opposite triangle, and no further missing pairs at that row or column. Thus if a center has such a neighbor, that center can occur in only one monochromatic triangle in the original cut. Indeed the other two vertices of any monochromatic triangle through it must miss that neighbor by exchange, since they have a common witness in the core. The only available pair is the one in the original triangle. In particular, if each center has an outside neighbor there are at most two monochromatic triangles.

In the remaining case let $x\in A$ have both outside neighbors $w_1,w_2\in B$ and let $y\in B$ have none. Let $X'$ count the triangles through $x$ that become monochromatic if $x$ flips. Let $Y,Y'$ count the triangles through $y$ that are monochromatic before and after its flip. We have $r=1+X'+Y+Y'$. The extra costs above $r$ using the original placement, flipping $y$ alone, or flipping both are respectively
$$
 2+2Y,\qquad 3+2Y',\qquad 2+2X'+2Y'.
$$
The first two give a cost at most $2r$ when $X'\ge1$ by averaging and rounding down. When $X'=0$, the first and last suffice unless $Y=Y'$. In that case $Y=Y'\ge3$. None of the $2Y$ vertices paired with $y$ on $B$ is $w_1$ or $w_2$. Otherwise $x$ would witness a side through $y$ while the other two vertices have a witness in the core. Thus $b\ge9$ and $a-1\le7$. There are also at least six vertices of $A-\{x\}$ paired with $y$. They include some vertex $v$ paired with $x$ in its original monochromatic triangle in $A$. Replace these two packed triangles by triangles using their respective core bases, with distinct witnesses in the opposite core part. Each base has at least two such witnesses, since the core has at most four missing pairs and each part has at least six vertices. The replacements free $xv,yv$ and allow us to add $xyv$. This contradicts maximal size.

### Centers nonadjacent in the leave

Write $\alpha,\beta$ for the numbers of contacts of $x,y$ inside the rectangle. Each contact excludes the two entries in its row or column of the two-by-two block avoiding the centers. Therefore
$$
 u\le\alpha+\beta+(2-\alpha)(2-\beta).
$$
If $\alpha=\beta=0$, then $k\le1$ and the core has at most two missing pairs. Apply (1) with the two centers. If just one of $\alpha,\beta$ is positive, then $u\ge3$ forces that contact number to be one and $k=0$. Again there is at most one leave edge meeting the centers and the core has at most two missing pairs.

If both contact numbers are positive and not both two, we have $u=3$, $k=0$. Each center then has a neighbor in the rectangle. Every row outside the rectangle has two contacts in the opposite triangle and must use the witnessed pair. Thus any monochromatic packed triangle through a center must use both of the other vertices of its original triangle. To see this, its pair on the core has a witness there, and both vertices must miss the center's neighbor in the rectangle. No outside vertex of its side misses that neighbor. The core has at most four missing pairs and cannot contain a monochromatic packed triangle. Hence $s\le2$.

Finally if $\alpha=\beta=2$, then $u=4$, $k\le1$. The core again has no monochromatic triangle. It misses at most six pairs when the sides originally have sizes eight and nine, and at most four pairs when they have sizes seven and ten. In each case the deficit is smaller than either core part. Also every same-side pair in the core has a common neighbor, since the deficit is smaller than the opposite part. Thus the other two vertices of a monochromatic triangle through $x$ must miss both of its contacts in the rectangle. At most one row outside the rectangle can do this, as it would spend a unit of $k$. A second monochromatic triangle through $x$ would require two such rows, since its other two vertices are disjoint from the other vertices of its original triangle. The same holds at $y$. This again leaves only two monochromatic triangles.

This proves the 55-edge result. Under the density hypothesis it includes all $r\le7$ at order 17 whenever a maximum packing has a bipartite leave.
