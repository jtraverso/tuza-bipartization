# Restrictions at 110 edges and packing number 24

Let $J$ be a remaining graph with order 19, 110 edges, packing number 24, and $b(J)\ge49$. Thus every cut has at most 61 crossing edges. The [independent-set bound](ORDER19-INDEPENDENCE.md) gives $\alpha(J)\le4$. The nine-pair argument from the [complement matching proof](ORDER19-COMPLEMENT-RESERVES.md) shows that $\overline J$ has matching number at most eight.

At minimum degree ten, only the Tutte–Berge partitions with two universal vertices, or with three vertices universal off a one-vertex separator, need further checks. The [weighted color-cut argument](ORDER19-110-DEGREE10.md) excludes both. At minimum degree nine, the partition yielding an eleven-vertex clique is the last case to check. The cut and link comparisons on its eight outside vertices exclude it. The [degree-eight argument](ORDER19-110-DEGREE8.md) closes the last profile at this edge count and packing number.

## Which Tutte–Berge partitions remain

Use the [odd-group construction](ORDER19-COMPLEMENT-RESERVES.md#finding-nine-pairs-in-the-complement). For separator size $s$, the cut requirement is $2C+s\delta(J)-\binom{s}{2}\le122$, with $C$ the largest product realized by a union of groups against the other groups. In the two degree bounds on the complement use $18-\delta(J)$ in place of seven. Retaining the shapes compatible with 61 complement edges gives the following list, reproduced in the verifier.

| Separator size | Odd group sizes | Minimum degrees retained |
|---:|---|---|
| 0 | $1,1,17$ | 9, 10 |
| 0 | $1,3,15$ | 9, 10 |
| 1 | $1,1,1,15$ | 9, 10 |
| 2 | $1,1,1,1,13$ | 9 |
| 7 | Nine singletons and a triple | 9 |
| 8 | Eleven singletons | 9, 10 |

For sizes $1,3,15$, the large group against the other four gives 60 crossing edges. Two nonadjacent vertices exist in the large group. Each has at least five neighbors in that group and four across, so moving both gives at least 62.

For the separator of size two, put the group $W$ of size 13 opposite the four singletons and the separator $S$. This gives $52+e(S,W)$ crossing edges. Both vertices of $S$ have at least four neighbors in $W$ by minimum degree nine. There is a vertex of $W$ with no neighbor in $S$, since $8\le e(S,W)\le9$. Flipping that vertex improves the cut by at least one. If $e(S,W)=8$, either separator vertex also improves the cut by at least one when flipped. The two flips are additive because the flipped vertices are nonadjacent. The resulting cut has at least 62 edges in either case.

### Using a perfect or near-perfect link

In the degree-nine profile a matching of size four in the link of any degree-nine vertex suffices. Delete the vertex and the four bases. The order-18 child has 97 edges and packing number at most 20, so $e-\nu_3\ge77$ and its cut has cost at most 40 by the [order-18 theorem](ORDER18.md). Restoring the bases and putting the vertex on the cheaper side costs at most eight.

For sizes $1,1,17$, let $U$ be the two universal vertices. At a minimum-degree-nine vertex, the seven neighbors outside $U$ must have a matching of size two because their independence number is at most four. Indeed, a graph of matching size at most one has its edges in a star or in a triangle. Match two of the remaining three link vertices to $U$ to complete the four bases.

For $s=1$, write $z$ for the separator, $U$ for the three singletons, and $W$ for the group of size 15. If a vertex of degree nine lies in $W$, it has six neighbors outside $U$. Two of those neighbors are adjacent by the independence bound. After reserving that pair, choose three of the four unused vertices in $W$ and match them to $U$. This gives four bases. Thus only $z$ can have degree nine, and $e(J[W])=110-48-9=53$.

Let $t=d_U(z)$, $X=N_W(z)$, and $Y=W\setminus X$. For $t=3$, an edge among the six vertices of $X$ extends by matching three other vertices to $U$. For $t=2$, a matching of size two among the seven vertices of $X$ extends by matching two other vertices to the two neighbors in $U$. The independence bound supplies the indicated matchings in both cases.

If $t=1$, then $|X|=8$ and $J[X]$ has matching number at most two, since a matching of size three extends with the one neighbor in $U$. The [matching edge bound](DEGREE-SUPPORT.md#2-keeping-the-possible-degrees-throughout-the-induction) gives $e(J[X])\le13$. Start with $X$ opposite $U\cup\{z\}\cup Y$ and put three uniform vertices of $Y$ on the side of $X$. The expected crossing count is
$$
32+9+\frac47\bigl(e(X,Y)+e(J[Y])\bigr)\ ≥\ 41+\frac47(53-13)>61.
$$

If $t=0$, then $|X|=9$ and its matching number is at most three. The same edge bound gives $e(J[X])\le21$. The initial cut around $X$ has $36+E$ crossings for $E=e(X,Y)$, so $E\le25$. Move three uniform vertices of $Y$ to the side of $X$. The expected crossing count is at least
$$
45+\frac E2+\frac35 e(J[Y])\ ≥\ 45+\frac E2+\frac35(32-E)\ ≥\ \frac{617}{10}>61.
$$

## Nine singletons and a triple off the separator

Let $U$ be the nine singletons, $W$ the triple, and $S$ the seven separator vertices. The graph on $Q=U\cup W$ is complete except for possible holes within $W$. Write $z=e(J[W])$ and $s=e(J[S])$. Since the edges meeting $S$ number $47-z$, minimum degree nine gives $s\ge16+z$.

There is a packing of 20 triangles in $K_{12}$ with a perfect matching as its leave. For instance, translate $\{0,1,4\}$ and $\{0,2,7\}$ modulo thirteen to get a triangle decomposition of $K_{13}$, and then delete one vertex. Relabel a packed triangle to occupy $W$ and discard it. The remaining 19 triangles in $Q$ avoid every hole. Two disjoint pairs of $Q$, neither wholly in $W$, can be aligned with the perfect matching leave while still aligning the discarded triangle with $W$. Indeed, its three vertices have distinct partners outside it in the leave; the six other vertices occupy three further leave pairs.

On seven vertices, 16 edges guarantee at least four edge-disjoint triangles, and 18 edges guarantee at least five. Here are short constructions. For the first bound, enlarge the missing-edge graph to five edges if needed. If it contains a triangle, align that triangle with a block of a Fano plane and discard the at most three affected blocks. Otherwise, two wedges of missing edges whose triples meet in exactly one vertex can be aligned with two Fano blocks, again discarding at most three blocks. A missing-edge vertex of degree at least four supplies two such wedges. At degree three, an extra missing edge touching one of its neighbors supplies a second wedge together with that neighbor and the degree-three vertex. The first wedge uses the two other neighbors. If the two extra edges touch none of the three neighbors, the missing-edge graph is a three-edge star and a disjoint two-edge path. At maximum degree two, a five-cycle or a path of length at least four supplies the two wedges. The remaining shapes are a four-cycle and a disjoint edge, or disjoint paths of lengths three and two. The verifier lists four packed triangles for each of the three exceptional shapes.

For the 18-edge bound, enlarge the missing-edge set to three edges. If two share a vertex, align their wedge with a single Fano block. Otherwise label the three holes $01,23,45$, use triangles $024,135$, and use vertex 6 as anchor on bases $03,14,25$.

If $s\ge18$, the five triangles in $S$ and the 19 triangles in $Q$ need one additional triangle. There are $47-z-s\ge23$ edges from $S$ to $Q$, so some vertex of $S$ sees a vertex of $U$. It has at least three neighbors in $Q$ by minimum degree, so it can use a base pair not wholly in $W$. Align that base with the leave.

If $s\le17$, then $z\le1$ and there are at least 29 edges from $S$ to $Q$. Some vertex of $S$ has at least five neighbors in $Q$ and hence at least two in $U$. A second vertex of $S$ sees $U$: otherwise the six remaining vertices all have exactly three neighbors in $Q$, namely $W$, forcing each to be adjacent to every other vertex of $S$. The second vertex has at least two possible bases not wholly in $W$. At most one of those bases contains all of the first vertex's neighbors in $U$. Choose a base that avoids this obstruction. The first vertex can still choose a disjoint base using a neighbor in $U$ and one of its other neighbors in $Q$. Align the two bases with the leave. This gives at least $19+4+2=25$ triangles.

## The eleven-vertex clique

Let $A$ be the clique of eleven singletons and $B$ the other eight vertices. Put $z=e(J[B])$, so $e(A,B)=55-z$ and the degree sum on $B$ is $55+z$. In the degree-ten profile $z\ge25$; in the degree-nine profile $z\ge17$.

If $z\ge24$, the [eight-vertex packing construction](ORDER19-111-EDGES.md#eleven-clique-vertices) gives six triangles in $B$. There are at least 27 edges between $A$ and $B$. Hence two different vertices in $B$ can choose distinct pairs of neighbors in $A$. If at most one vertex could choose a base, there would be at most $11+7=18$ edges between the parts. If two or more could choose a base but all admissible bases were the same, there would be at most $2\cdot8=16$. Put the two chosen bases in the four-cycle leave of a seventeen-triangle packing in $A$. The two extra triangles give 25 in total.

For $21\le z\le23$, the [eight-vertex check](check-order19-core8.cpp) gives five edge-disjoint triangles in $B$. In the bipartite graph of edges between $A$ and $B$, a path of length six with both endpoints in $A$ reserves three physical bases forming a path of length three in $A$. Place that path in a four-cycle leave of the clique packing. The three triangles, one through each of the three distinct vertices of $B$ on the path, extend the two packings to size 25.

### The case with no such path

Each vertex of $B$ has at least two neighbors in $A$ by minimum degree nine. We use an integer upper bound on the number of bipartite edges if there is no six-edge path with endpoints in $A$. Pick a vertex $x\in B$ of maximum degree $d\ge4$ and set $C=N(x)$. A vertex of $B\setminus\{x\}$ touches $C$ if it has a neighbor there. Let $m$ be the number of touching vertices, $j$ the number of other vertices, and $r$ the number of vertices outside $C$ adjacent to the touching vertices. We use three restrictions.

- The $j$ vertices have no neighbor in those $r$ vertices. Otherwise if a touching vertex $u$ and a nontouching vertex $v$ shared such a neighbor, the two vertices would give a four-edge path starting in $C$ with its other two vertices in $A\setminus C$. Prepend $x$ and another vertex of $C$ to extend it to six edges.
- If $m\ge2$ and $r=0$, all touching vertices have degree two. For two whose sets have union of size at least four, choose disjoint incident pairs and connect their inner endpoints through $x$. If their union has size at most three and one set has size three, they give a four-edge path entirely in $C\cup B$. Its endpoint in $C$ extends through $x$ to a fourth vertex of $C$.
- If $m\ge2$ and $r>0$, any touching vertex with outside neighbors has exactly one neighbor in $C$, and all such vertices have the same neighbor there. To see this, two vertices with outside neighbors, distinct contacts in $C$, and distinct outside endpoints give the required path through $x$. If the outside endpoints must coincide, the two vertices instead give a four-edge path from one contact in $C$ to the other, which extends through $x$. A vertex whose neighbors are all inside $C$ has degree two in this case. Three contacts would give two choices away from the contact of the outside vertex and thus a path through $x$. For an inside vertex with two contacts, they must contain every contact of the outside vertex in $C$, since otherwise two disjoint pairs give a path through $x$. If the outside vertex has both contacts, there is again a four-edge path using the two vertices that extends through $x$. Finally, if two of the outside-touching vertices share an outside neighbor, both must have degree two. An additional outside neighbor would make a four-edge path from their common contact through the shared outside neighbor. Thus the outside neighbor sets are disjoint apart from repetitions of singleton sets.

It follows that the total degree of the $m$ touching vertices is at most $2m$ when $m\ge2,r=0$, and $2m+r-1$ when $m\ge2,r>0$. In the latter case, if $t$ of them have outside neighbors, they account for $t$ contacts to $C$ and at most $r+t-1$ outside contacts. The other $m-t$ vertices account for two contacts each. When $m=1$ the degree is at most $d$ and $r\le d-1$.

Remove $C$, the $r$ outside neighbors, $x$, and the touching vertices. The remaining $j$ vertices keep all their neighbors, and still have minimum degree two and maximum degree at most $d$ on that side. The verifier recursively applies the above degree bounds, using $3|B|$ when the maximum degree is at most three. When $|A|=11$, $|B|=8$, and the edge count is at least 32, the only surviving possibilities for $d,m,r$ are $(7,1,0)$, $(7,1,1)$, and $(8,1,0)$. The remaining six vertices of $B$ have at least 16 neighbors counted with multiplicity and are supported on at most four vertices of $A$. Their maximum degree there is at most three. For support size three this is immediate. With four available vertices, a vertex of degree four would touch all the others, forcing them to have degree two by the inside case above. The remaining edge count would be at most 14.

There are now at least three of those six vertices that each have three neighbors on the support. Choose a triple of support vertices and use its three pairs as distinct bases for three such vertices in $B$. For support size three all three choices are available to each vertex. For size four, start with the neighbor triple of one of the vertices. Each of the other two supplies a pair of that triple. If their only choices coincide, their neighbor triples are identical. Use their common triple instead, letting the first vertex use a pair in its intersection with that triple.

The two removed vertices of $B$ can choose disjoint bases in their own part of $A$, outside the support just used. Indeed, their total degree is at least 14 and each has degree at most eight, so both have at least six neighbors. A seventeen-triangle packing of $K_{11}$ has a packed triangle disjoint from its four-cycle leave: the four vertices of the leave have a total of only sixteen incidences with packed triangles. Relabel that packed triangle as the support triple and the two disjoint bases as edges of the leave. Discard the one packed triangle. The five new triangles extend the 16 remaining clique triangles and five triangles in $B$ to a packing of 26.

Thus the clique case at minimum degree nine reduces to $17\le z\le20$. At minimum degree ten it was already excluded by $z\ge25$.

### Closing the four remaining edge counts

Write $w=55-z$ for the number of edges from $A$ to $B$. If $z=20$ and a cut of $J[B]$ has at least 14 crossing edges, keep that division and split the clique into five and six vertices. Randomly interchange the two parts of the clique. The expected total crossing count is at least $30+14+35/2>61$. The check at $z=20$ verifies that every graph on eight vertices with 20 edges has such a cut or has five packed triangles. In the latter case, the bipartite graph from $A$ to $B$ has 35 edges, so it has the six-edge path described above. The path adds three triangles to the two clique and outside packings, giving at least 25.

For $17\le z\le19$, put $d_i=d_{J[B]}(i)$ for each $i\in B$ and write $a_i=d_A(i)$. Minimum degree nine gives $a_i=9-d_i+s_i$, where $s_i$ is a nonnegative integer. Summing these degrees shows $\sum_{i\in B}s_i=z-17$. Only zero, one, or two units have to be assigned among the eight vertices.

If $s_i=0$, vertex $i$ has degree nine. Its link contains the clique on its $a_i$ neighbors in $A$ and the graph induced by its neighbors in $B$. Matchings in those two disjoint vertex sets can be combined. Consequently
$$
\left\lfloor\frac{a_i}{2}\right\rfloor+
\nu_2\bigl(J[N_{J[B]}(i)]\bigr)\le3,
$$
since a fourth matching base would yield the forbidden link reservation proved above.

For a cut $S\sqcup(B\setminus S)$ of $J[B]$ with crossing count $c$, let
$$
\ell_x=d_S(x)-d_{B\setminus S}(x)\quad(x\in A),
\qquad
\eta=\sum_{x\in A}\ell_x=2\sum_{i\in S}a_i-w.
$$
Sort the eleven values $\ell_x$ and let $m$ be their median. If five or six clique vertices are placed on the side of $S$, the optimal choice uses the five or six smallest values. Taking the better of these two cuts gives crossing count
$$
30+c+\frac{w+|m|+\sum_{x\in A}|\ell_x-m|}{2}.
$$
In particular, any viable allocation of the $s_i$ must satisfy, for every cut of $B$,
$$
w+2c+
\min_{-8\le m\le8,\ m\in\mathbb Z}\bigl(|m|+|\eta-11m|\bigr)
\le62.
$$
Here the absolute-value term follows by summing the signed deviations from the median, and the allowed integers include every possible median of the eleven differences.

The eight-vertex verifier lists every labelled graph with $z=17,18,19$. It checks every allocation of the $z-17$ units by the link and cut inequalities. If an allocation survives, it would need a packing of five in $B$ to pass, since at least 36 edges from $A$ to $B$ again give a six-edge path and its three extra triangles. In the verified runs every graph at these three edge counts was excluded by the cut or link comparisons. This exhausts the degree-nine profile.

The integer comparisons and the eight-vertex packing check can be replayed with

    python verify-order19-110-edges.py
    c++ -O3 -std=c++20 check-order19-core8.cpp -o check-order19-core8
    for e in 17 18 19 20 21; do ./check-order19-core8 "$e" || exit 1; done
