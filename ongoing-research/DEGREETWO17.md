# Dense bipartite cores after one vertex deletion

Let $J$ have order $n\ge17$, $r=\nu_3(J)$, and $e-r>T=\lfloor n(n-1)/4\rfloor$. Write $M=\lfloor(n-1)^2/4\rfloor$ and $L=\lfloor(n-2)^2/4\rfloor$. Suppose a maximum packing has a leave $H$ and a vertex $v$ such that $H-v$ is bipartite with at least $L-1$ edges. Put $d_v=d_H(v)$. If
$$
 3d_v\le T-M+2,\qquad r\ge d_v+4,
$$
then $b(J)\le2r$.

At order seventeen this includes every case at $r=6$ in which deletion of a vertex of leave degree at most two makes the leave bipartite. Indeed the leave has at least 57 edges by density. The cases of degree zero and one also admit a [separate argument](DEGREEONE17.md) when the remaining leave is nonbipartite.

Fix a bipartition $A,B$ of $H-v$. Two sides of a packed triangle cannot have distinct common neighbors in the leave, by replacing one triangle by two. We also use the [common-center exchange](DEGREEONE17.md#an-exchange-through-a-common-center): if two triangles through a vertex have bases on opposite sides of a core cut, one can use a leave edge between their bases and choose replacement witnesses avoiding the opposite base.

## No monochromatic packed triangle avoids the deleted vertex

Suppose the given core cut has no monochromatic packed triangle avoiding $v$. If both placements of $v$ fail, each gives at least $s=\lceil(r+1-d_v)/2\rceil\ge3$ monochromatic packed triangles, since its leave cost is at most $d_v$. Thus there are $s$ disjoint packed bases through $v$ in each of $A,B$.

Let $D$ be the number of missing cross pairs in the core cut. Since $e(H-v)=e-3r-d_v$,
$$
 D\le M-T+2r+d_v-1<2(r+1-d_v)\le4s.
$$
Among the $s$ bases in each side choose one whose endpoints together miss at most three cross contacts. There is a leave edge between these two chosen bases, since otherwise the first misses at least four contacts to the second. Each base has a witness in the opposite part outside the other base: the part has at least six vertices by the three disjoint bases, and at most three of them miss a contact to the chosen pair. The witnesses lie in opposite parts. The exchange through $v$ now increases the packing, a contradiction. This case does not use the lower bound $L-1$ on the number of core edges.

## A vertex shared by all remaining monochromatic triangles

Suppose there are monochromatic packed triangles avoiding $v$. An opposite vertex cannot see a full monochromatic triangle, because then every other opposite vertex sees at most one of its vertices. This would bound the core edges by $\lfloor(n-3)^2/4\rfloor+2<L-1$. Two disjoint monochromatic triangles on the same side would bound the core edges by $\lfloor(n-3)^2/4\rfloor<L-1$. Two monochromatic triangles on opposite sides would miss at least $n-7$ pairs outside their three-by-three rectangle and at least four inside. Indeed with only three missing pairs inside, they are a perfect matching between the two triangles, producing distinct witnesses on different sides of one triangle. This leaves at most $(|A|-1)(|B|-1)+1\le\lfloor(n-3)^2/4\rfloor+1<L-1$ edges.

It follows that all the monochromatic triangles are on the same side and meet pairwise. For any two of them, some opposite vertex sees four vertices of their five-vertex union. Otherwise each opposite vertex misses at least two, again bounding the core edges by $\lfloor(n-3)^2/4\rfloor$. That vertex misses their common vertex and witnesses the edge opposite it in each triangle. This identifies the common vertex uniquely in either triangle. Two different witnessed sides would violate exchange unless witnessed by the same vertex, which would then see all three vertices. Thus all the monochromatic triangles share one vertex $x$.

If there is just one monochromatic triangle, some opposite vertex sees two of its vertices, since otherwise at most $\lfloor(n-3)^2/4\rfloor$ core edges are present. Choose $x$ to be the other vertex. In all cases, each neighbor of $x$ in the opposite part misses the other two vertices of any of these monochromatic triangles. With $d=d_{H-v}(x)$, the core has at most
$$
 \left\lfloor(n-2)^2/4\right\rfloor-d=L-d
$$
edges. It has at least $L-1$, hence $d\le1$.

Remove $x$ also. The resulting bipartite core on $n-2$ vertices has at least $L-2$ leave edges, so it misses at most two pairs across its rectangle. Both part sizes are at least six, since $5(n-7)<L-2$ for $n\ge17$. Every packed triangle in this core is bichromatic. Consider either center $v$ or $x$. If triangles through that center alone have bases in both parts, one from each part gives an augmentation through their common center. Indeed any pair in the same part has at least four common witnesses across the rectangle, and two opposite bases have at least two leave edges between them. Therefore for each center all the same-side bases of triangles using that center alone lie in just one part. Place the center in the other part, making all those triangles bichromatic. Packed triangles with one vertex in each core part are already bichromatic. At most one packed triangle uses both centers, as it would use their common edge. It can cost at most two above its charge of one, and at most $d_v+1$ leave edges meet the centers. The resulting cost is at most $r+d_v+3\le2r$.

This proves the theorem by exchanges and cut counting alone.
