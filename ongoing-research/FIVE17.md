# A dense leave and at least five packed triangles

**Theorem.** Let $J$ be a simple graph of order $n\ge17$ with maximum edge-disjoint triangle packing of size $r\ge5$. Put $M=\lfloor(n-1)^2/4\rfloor$. If the leave has at least $M-5$ edges, then $b(J)\le2r$.

In particular, when $r=5$, $2(e-5)>\binom n2$ suffices, since the leave has $e-15\ge\lfloor n(n-1)/4\rfloor-9\ge M-5$ edges. This covers the first case beyond [four triangles](CUATRO.md) at order 17. The proof uses no catalog of graphs.

Fix a maximum packing and write $H$ for the graph of the unused edges. It is triangle-free. Call a common neighbor in $H$ a witness. Two different sides of a packed triangle cannot have distinct witnesses. Otherwise the two corresponding triangles replace one packed triangle, increasing the packing. In particular, if all three sides have witnesses, they have a single common witness and no others.

## Finding a vertex whose deletion makes the leave bipartite

If $H$ is bipartite we can delete any vertex. Otherwise choose a shortest odd cycle $C$, maximizing the sum of the degrees of its vertices among such cycles. As in the [odd-cycle bound](VENTANA20.md), a shortest odd cycle of length $j$ gives
$$
 e(H)\le j+2(n-j)+\lfloor(n-j)^2/4\rfloor.
$$
At $j=7$ this is below $M-5$, and the bound decreases with $j$. Hence $C$ is a pentagon. Number its vertices modulo five. Give a vertex outside $C$ with two contacts on $C$ label $i$ when its contacts are $i-1,i+1$. Cycle vertices have their own labels. Adjacent labeled vertices must have consecutive labels. For two nonconsecutive labels, including equal labels, there is a common witness on $C$. Equal labels give two.

Thus **every packed triangle of labeled vertices must use a missing pair of consecutive labels**. Otherwise its three sides have the same unique witness on $C$, so its three labels belong to the two neighbors of that witness. A repeated label contradicts uniqueness.

### Two disjoint pentagons

Suppose the exterior of $C$ is nonbipartite. It has at least $M-5-5-2(n-5)$ edges. The same odd-cycle bound at order $n-5$ rules out shortest length at least seven. In fact the lower bound is $\lfloor(n-5)^2/4\rfloor-6$, whereas a shortest cycle of length seven would cost at least thirteen edges from this bipartite maximum at order twelve and more thereafter. Choose a second pentagon $C'$. With $k=n-10$ the edge bound is
$$
 20+4k+\lfloor k^2/4\rfloor.
$$
This counts the cycles, the ten possible contacts between them, at most four contacts per remaining vertex, and the remaining graph. It exceeds $M-5$ by at most one for $k\ge7$. The last graph is bipartite by the odd-cycle bound and misses at most one pair across its bipartition. Within a part every pair has a common neighbor, since both parts have size at least three.

If the two cycles have ten contacts, choose as reference a cycle on which every other vertex has two contacts. Such a choice exists because at most one contact is missing. The other pentagon runs once around the labels, since five steps of size one returning modulo five have the same sign. Hence each remaining vertex has exactly two potential neighbors on that pentagon. Within either part of the remaining graph, a common neighbor precludes consecutive labels. Altogether at most one missing pair of consecutive labels exists, insufficient for five packed triangles.

If there are nine contacts, every remaining vertex sees two vertices on each pentagon, and the remaining graph is complete bipartite. On a pentagon, a vertex with two contacts has a witness on the pentagon with **each** noncontact there. A packed triangle with two vertices of one pentagon already has a witness on that pentagon for their side. If the third vertex is on the other pentagon, at least one of the first two has two contacts there, supplying a different witness. If the third vertex is outside both, the label argument on the first pentagon excludes it. A triangle with one vertex on each pentagon and one outside has witnesses on both. Two outside vertices of a packed triangle must lie in the same part. Their common neighbor in the opposite part forces nonconsecutive labels relative to each cycle, so they have at least two witnesses. Any third vertex on a cycle supplies a witness on a different side, and three outside vertices in the same part also violate exchange. This exhausts the possibilities.

### Bipartite exterior

Write $A,B$ for the exterior parts, $a\ge b$ for their sizes, and $p=n-5$. The imbalance $\lfloor p^2/4\rfloor-ab$, the missing cross pairs, and the contacts missing from $2p$ sum to at most six. A vertex is full if it sees the other part completely and has two cycle contacts. If each part contains a full vertex, their contact pairs are disjoint. Place each pair opposite its vertex and delete the fifth cycle vertex. The two pairs are independent. Since the chosen vertices are full, a contact on the wrong side would make a triangle in the leave.

If a part has no full vertex, its size plus the imbalance is at most six. Since $p\ge12$, this is possible only on the smaller side (either side in a tie), with $(a,b)=(6,6),(7,5),(7,6)$. Indeed $b+\lfloor p^2/4\rfloor-b(p-b)$ is minimized at the balanced sizes. In each case the budget is exhausted. Every vertex of $B$ loses exactly one incidence and every vertex of $A$ has two cycle contacts.

If neither part has a full vertex then the missing pairs are a perfect matching between parts of size six. Within each part every two vertices have a common neighbor, so their labels cannot be consecutive. Each part therefore uses at most two labels. One label occurs only on the cycle. Deleting its cycle vertex leaves a graph mapped to a four-vertex path, hence bipartite.

Otherwise a full vertex in $A$ has contacts 0 and 2 after relabeling. Replacing cycle vertex 1 by that vertex gives another pentagon. Maximality of the degree sum implies that vertex 1 sees at least $b$ exterior vertices.

If every vertex of $B$ has one contact then the cross graph is complete. The labels on $A$ include 1 and can include at most one of 3 and 4, since vertices in $A$ have a common neighbor. If label 3 occurs, all contacts of $B$ lie in $\{1,3\}$ and deleting 4 works. For label 4 delete 3. With only label 1, delete 3. In each case put the surviving cycle vertices 0 and 2 with $B$ and the other two with $A$.

Now some vertex of $B$ has two contacts. They must be 1 and one of 3 and 4. Thus at most one vertex of $A$ can see 1. If there is such a vertex $X$, every two-contact member of $B$ misses exactly $X$ and the degree bound on vertex 1 leaves at most one singleton in $B$. If there is no singleton, the labels of $B$ and $X$ are in $\{0,2\}$ and those of the remaining full vertices of $A$ occupy at most two labels. Delete a label used only on the cycle.

If there is one singleton $W$, let $Y$ be a two-contact vertex of $B$ seeing 4, interchanging 0 with 2 and 3 with 4 if necessary. Choose distinct full vertices $U,V$ seeing 0 and 2 respectively. This is possible because one full vertex sees both, all other full vertices avoid 1 and 4, and hence see at least one of 0 and 2. Then
$$
 X,1,0,U,W\qquad\text{and}\qquad 2,3,4,Y,V
$$
are disjoint pentagons. The preceding argument applies to any two disjoint pentagons.

It remains that no vertex of $A$ sees 1. All of $B$ now sees 1. The possible labels on $A$ are 1, 3 and 4. If 3 is absent, delete 3 and put 0 and 2 with $B$, and 1 and 4 with $A$. If 4 is absent use the reflected construction. If both occur, their representatives have disjoint contact pairs on the cycle, so cannot have a common neighbor in $B$. Thus every member of $B$ misses exactly one of these two representatives and has two contacts. Each of labels 3 and 4 occurs just once in $A$, since neither representative is full and all losses have been spent. Every missing cross pair involves nonconsecutive labels, since the member of $B$ sees 1 and either 3 or 4 and must miss the representative sharing that contact. Inside $B$ the labels are 0 and 2. Inside $A$ only the two exceptional representatives have consecutive labels. This leaves just one missing consecutive pair, again impossible.

## Putting back the deleted vertex

Write $x$ for the deleted vertex and let the bipartition of $H-x$ have sizes $a,b$. Write $p\le q$ for the numbers of neighbors of $x$ in the respective parts, interchanging the parts if necessary. Set $\Delta=M-ab$. The number $D$ of missing pairs across the rectangle satisfies
$$
 pq\le D\le5+p+q-\Delta.
$$
The lower bound counts the forbidden rectangle between neighbors of $x$. Therefore $(p-1)(q-1)\le6$ and $p\le3$. Also $a+\Delta,b+\Delta\ge\lfloor(n-1)/2\rfloor\ge8$, by minimizing over the part sizes.

Place $x$ with its $p$ neighbors. If $s$ packed triangles are monochromatic, the cost is $p+r+2s$. Suppose every cut costs at least $2r+1$.

### At least two neighbors on each side

Here $2\le p\le3$, $\Delta\le5$, and both part sizes are at least six. A monochromatic triangle within the first part, avoiding $x$, forces at least $b-q$ more missing pairs outside the forbidden rectangle. Indeed each column outside the $q$ columns misses a contact unless it sees all three vertices. In the latter case all other columns miss at least two. If the exceptional column lies outside the $q$ columns, at most one triangle vertex can be adjacent to $x$ in $H$, by exchange. Thus the $q$ columns each supply at least one extra loss, covering the exception. The same reasoning with the parts reversed applies to the other side. But
$$
 pq+b-q+\Delta-(5+p+q)\ge (p-2)q+3-p>0,
$$
and $pq+a-p+\Delta-(5+p+q)\ge(q-2)p+3-q>0$. Thus every monochromatic triangle uses $x$.

Each such triangle forces at least $\min(b,2q)$ additional missing pairs on its two other rows, which are outside the forbidden rectangle. If the two rows have no common neighbor, this costs $b$. If they have a witness but no column sees the whole triangle, all $q$ columns must miss both rows by exchange. If one sees the whole triangle, the others lose at least $2(q-1)+b-q\ge b$ contacts. Two such triangles use disjoint rows, costing at least eight extra pairs, whereas $D-pq\le5$. Thus $s\le1$, a contradiction.

### At most one neighbor on the cheaper side

At least three packed triangles must be monochromatic and at least $M-6$ edges of $H$ cross. Put $L=\lfloor(n-2)^2/4\rfloor\le M-8$. The two parts have size at least six, since $5(n-5)<M-6$ for $n\ge18$. At order 17 a part of size five would give at most 60 crossing edges, and a monochromatic triangle costs at least the size of the opposite part in missing pairs, already impossible. The same test works whenever a part has size at most five.

If an opposite vertex sees all three vertices of a monochromatic triangle, the other opposite vertices see at most one each. At most $L+2$ edges cross. Equality is necessary, so all rows outside the triangle are full and each triangle row has a neighbor. Another monochromatic triangle on that side would have two full rows and a third row with a neighbor, contrary to exchange. One on the opposite side has at least two full witnesses, also impossible.

Without such a triple witness, two disjoint monochromatic triangles on the same side leave at most $L$ crossing edges. Two on opposite sides lose at least $n-6$ pairs outside their common three-by-three rectangle and at least four inside it. Three losses there would give three different witnessed pairs. This leaves at most $L+1$ edges. Thus all monochromatic triangles are on the same side and any two meet in one vertex.

For each pair some opposite vertex misses just one contact in their union, since otherwise at most $L$ edges cross. It must miss the shared vertex and sees the other two vertices of each triangle. By exchange this identifies the shared vertex uniquely in either triangle. Hence all $s$ triangles have the same center $y$. Every opposite neighbor of $y$ misses the $2s$ other vertices. With $d$ such neighbors this gives
$$
 M-6\le e_{\rm cross}(H)\le M-(2s-1)d,
$$
so $d\le1$. Removing $y$ leaves at least $M-7>L$ crossing edges. An internal edge would force disjoint cross neighborhoods, leaving at most $L$ crossing edges. A monochromatic triangle would also leave at most $L$, by losing at least one contact per opposite vertex in total. Both are impossible.

The two placements of $y$ now cost at most one leave edge each. Both would require at least $\lceil r/2\rceil$ monochromatic triangles through $y$, and the two families are disjoint. This is impossible for odd $r$, in particular for five. For even $r$, both placements must cost one leave edge, with exactly $r/2\ge3$ monochromatic triangles each. The center then has one free neighbor on each side. In each placement its opposite neighbor must miss all the $r$ other vertices of the monochromatic triangles, by the same shared-center argument. These two sets of missing pairs are disjoint because a free neighbor cannot be a packed partner of $y$. But the rectangle without $y$ misses at most $M-(M-5-2)=7$ pairs, less than $2r$. This proves the theorem.
