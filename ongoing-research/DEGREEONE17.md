# A low-degree vertex of a dense leave with an odd cycle

Let $J$ have order $n\ge17$ and $r=\nu_3(J)\ge6$. Suppose some maximum packing has a leave $H$ with a vertex $v$ of degree at most two such that $H-v$ is nonbipartite and
$$
 e(H-v)\ge L:=\left\lfloor(n-2)^2/4\right\rfloor .
$$
Then $b(J)\le2r$. When $e-r>\binom n2/2$, the [bipartite-core theorem](DEGREETWO17.md) covers the case in which $H-v$ is bipartite. In particular, at order seventeen and $r=6$, the density hypothesis ensures that any vertex of leave degree at most one satisfies the required edge count. At $e\ge76$ this also holds for a vertex of leave degree two. The proof uses no enumeration of graphs.

There is a way to find such a packing from the neighborhood in $J$. For any maximum packing, the unused neighbors of $v$ form an independent set in its leave. The bases in any matching of $J[N_H(v)]$ therefore belong to distinct packed triangles, none containing $v$. Replace those triangles by triangles through $v$ using the matched bases and their two free spokes. This keeps the size of the packing and lowers the leave degree of $v$ by twice the matching size. In particular the leave degree at $v$ in a maximum packing chosen to minimize it is at most $\alpha(J[N_J(v)])$, and it has the same parity as $d_J(v)$. Thus, at order seventeen with $r=6$, each of the following suffices:

- A vertex whose neighborhood is a clique.
- A vertex of odd degree whose neighborhood has independence number at most two.
- A maximum packing and a vertex for which the graph on its unused neighbors has a matching missing at most one vertex.

## An exchange through a common center

Suppose two triangles of a maximum packing are $vab,vcd$. Let $H$ be the leave. If $ac\in E(H)$, if $ab$ has a common neighbor $z$ in $H$ outside $\{c,d\}$, and if $cd$ has a common neighbor $w$ in $H$ outside $\{a,b,z\}$, then replace the two triangles by $abz,cdw,vac$. This is an augmentation. The outside conditions ensure distinct arms on the two replacements, and ensure that neither uses the bridge $ac$.

In the applications, the two bases lie on opposite sides of a core cut. The witness for either base is selected from the other side, avoiding the two ends of the other base. The witnesses are therefore distinct automatically.

## The near-extremal core

Fix the packing and vertex from the hypothesis and write $D=H-v$. A shortest odd cycle of length $j$ in $D$ is chordless and each outside vertex sees at most two of its vertices. Thus
$$
 e(D)\le j+2(n-1-j)+\left\lfloor(n-1-j)^2/4\right\rfloor .
$$
The bound decreases with $j$. At $j=5$ it is $L+1$. At $j=7$ it drops by $n-5$, so lengths at least seven are impossible. Fix a pentagon $C$ and number its vertices cyclically by $0,\ldots,4$. Put $p=n-6$, the number of exterior vertices. Their graph has at least $\lfloor p^2/4\rfloor-1$ edges. It is bipartite because the same odd-cycle bound at order $p\ge11$ gives at most $\lfloor(p-1)^2/4\rfloor+1<\lfloor p^2/4\rfloor-1$ edges in the nonbipartite case.

Both exterior parts have size at least five. The sum of their imbalance from the balanced product, the missing cross pairs, and the missing contacts from the maximum $2p$ is at most one. In particular their cross graph is complete if one contact is missing.

Label each exterior vertex with two contacts by $i$ when it sees $i-1,i+1$ on the pentagon. The pentagon vertices have their own labels. Two labeled vertices can be adjacent only if their labels are consecutive. A pair of equal labels has two witnesses on $C$. A pair of distinct nonconsecutive labels has a witness there. Consequently a packed triangle of labeled vertices must use a missing pair of consecutive labels. Indeed otherwise it would have a witness on each side, and all three would have to be the same unique witness by maximality of the packing. Three distinct labels cannot all see one fixed vertex of $C$, and any repeated label supplies two witnesses.

## All vertices of the core are labeled

The exterior is a complete bipartite graph with at most one edge deleted. Each exterior part has at most two labels because any two vertices in it share a neighbor, and their labels therefore cannot be consecutive. If one part uses just label 0, the other uses a subset of labels 1 and 4. Cut on
$$
 \{0,2,3\}\mid\{1,4\}
$$
in label notation. The only internal edge of $D$ is the edge $23$ of $C$. The only possible missing consecutive pair is the missing exterior cross pair, which crosses this cut. Thus any packed triangle avoiding $v$ is bichromatic.

If both exterior parts use two labels, the four labels are distinct. In fact, if a label were shared, all pairs between a vertex of that label on one side and vertices of both labels on the other side would be forbidden, since neither label of the other side is consecutive to the shared label. This spends at least two missing edges. Four labels induce a path in the pentagon. The parts of the exterior must therefore use labels $\{0,2\}$ and $\{1,3\}$ after relabeling. The forbidden pair of labels is $0,3$, and there is exactly one missing exterior pair of that type. The graph is a complete blow-up of the pentagon. The classes of labels 0 and 3 each have size two, the class of label 4 has size one, and the classes of labels 1 and 2 have sizes at least five. No packed triangle avoids $v$. We may place the vertex of label 4 on either side of the cut $\{0,2\}\mid\{1,3\}$ at a cost of two leave edges.

For the first cut, failure of the desired inequality would force at least two monochromatic packed triangles through $v$ in each placement of $v$. Indeed the leave cost is at most three and $r\ge6$. Take an $A$ base. It meets label 0 because $23$ is a leave edge. It has a pentagon witness in $B$. Choose a $B$ base avoiding that witness, possible since there are two disjoint bases. The chosen vertex of label 0 can miss at most one contact in $B$, so there is a bridge between the bases. The $B$ base sees at least five vertices of label 0, at least one of which avoids the $A$ base. The exchange applies.

In the second cut, put the vertex of label 4 opposite each part in turn, and place $v$ in the part that does not contain it. Failure forces at least two bases entirely in $\{0,2\}$ and two entirely in $\{1,3\}$. Choose one that meets label 2 and one that meets label 1. Such choices exist because only two vertices of each part have its other label. These two large classes are complete to one another in the leave and witness the opposite bases. The exchange again applies.

## There is one unlabeled vertex

Now $D$ has $L$ edges, the exterior is complete bipartite, and exactly one exterior vertex $x$ sees only one vertex $w$ of the pentagon. The two sets of labels of the remaining vertices in the exterior parts are complete to one another in the pentagon. At least one part has only one label, since a pentagon contains no four-cycle. Call this label 0 and put $A$ on the side with labels $0,2,3$ and $B$ on the side with labels $1,4$. Put $x$ with its exterior part. The only internal leave edge on labeled vertices is $23$. Every packed triangle avoiding $v,x$ is impossible by the labeling rule.

If $x\in B$, then $w$ has one of labels $0,2,3$, since it cannot have a common neighbor with $x$ in the exterior on label 0. The leave cost of the cut on $D$ is one. A packed triangle through $x$ with its other vertices in $B$ would have two different witnessed sides using label 0, which contains the exterior vertices of the first part. So no packed triangle avoiding $v$ is monochromatic.

Suppose $x\in A$. A monochromatic packed triangle through $x$ must use at least one vertex of label 0, since the pair $23$ is a leave edge. It cannot use two vertices of label 0, since $x$ and both vertices see the whole opposite exterior part. If its other vertex is $i=2$ or $3$, then the opposite exterior part must use only the label that is nonconsecutive to $i$. Indeed an exterior neighbor of $i$ would witness the side $xi$, while a pentagon vertex witnesses the side from $i$ to label 0. Thus if such a triangle exists, its vertex $i$ is fixed, and there can be at most one. If $w$ has label 1 or 4, the leave cost is one. Otherwise the exterior part opposite $x$ uses a single label, and $w$ is the one vertex of $\{2,3\}$ that has no exterior contact in that part. In this case the leave cost is two and $xi$ is itself a leave edge, so the monochromatic triangle is impossible.

In either placement of $v$ the leave cost is at most four. In the cases with no fixed monochromatic triangle, failure therefore forces at least two monochromatic triangles through $v$ in each placement. Choose an $A$ base meeting label 0. This is possible since two disjoint bases cannot both use only the at most three vertices outside label 0. Choose a labeled witness in $B$ for this base. If the other vertex of the base is $2$ or $3$, take the pentagon witness of label 1 or 4 respectively. If it has label 0 or is $x\in A$, take a witness in the exterior part opposite it. One of the two disjoint $B$ bases avoids the chosen witness. This base sees every exterior vertex of label 0 on side $A$, including when one endpoint is $x\in B$. The label-0 endpoint of the $A$ base gives a bridge to a labeled endpoint of the $B$ base. Choose a witness for the $B$ base off the $A$ base, and apply the exchange.

It remains that one monochromatic triangle avoiding $v$ uses $x$, and that one placement of $v$ yields just one monochromatic triangle through $v$. The former requires $x\in A$ and the leave cost of the cut on $D$ to be one. The latter is possible only at $r=6$ when both leave neighbors of $v$ lie in that placement's side. In the other placement the leave cost is then just one, so there are at least two monochromatic triangles through $v$. By reflecting the pentagon if needed, the fixed monochromatic triangle uses $x$, vertex 2, and a vertex of label 0, while $w=1$ and the exterior on side $B$ has just label 4.

If there is one $A$ base and there are at least two $B$ bases, the $A$ base either meets label 0 or is $x3$. In fact $23$ belongs to the leave and $x2$ belongs to the fixed monochromatic triangle. For a base meeting label 0, the preceding choice of a labeled witness in $B$ works. For $x3$, use an exterior witness of label 4. In both cases choose a $B$ base avoiding the witness. There is a bridge from any label-0 vertex to $B$, and the pair $x3$ together sees all of $B$. The $B$ base sees all exterior vertices of label 0, so a witness avoiding the $A$ base is available.

If there is one $B$ base and there are at least two $A$ bases, take an $A$ base avoiding vertex 2. Such a base has at least five exterior witnesses of label 4. This leaves a witness off the $B$ base. Also it contains a vertex of label 0 or is $x3$, so there is a bridge to the $B$ base. This again gives the exchange and finishes the proof.

## Forcing a small leave degree by alternating paths

The leave vertex required above can also be found without knowing a maximum packing. This uses a bound valid at any order. Let $d=d_J(v)$ and let $\Delta$ be the maximum degree of the complement of $J[N_J(v)]$. Among maximum packings, minimize the leave degree $t$ at $v$. Then, if $t\ge2$,
$$
 t(d-2\Delta+t-3)\le 2r-d.
 \tag{1}
$$

To prove this, fix the triangles of the chosen packing that avoid $v$. On $N_J(v)$ let $L$ have the edges of $J$ that these fixed triangles do not use. The triangles through $v$ give a maximum matching of $L$, of size $(d-t)/2$. Let $S$ be its unmatched set. The set $S$ is independent in $J$, since any edge of $J[S]$ either augments the matching directly or permits replacing one triangle outside $v$ by one through $v$. The latter would preserve the size of the packing and lower $t$.

Fix distinct $u,w\in S$. Each neighbor $y$ of $u$ in $L$ is matched, say to $y'$. Exchange $yy'$ for $uy$ to expose $y'$ alongside $w$ without changing $t$. By the same argument $w$ is nonadjacent in $J$ to the newly exposed partner. The partners are distinct as $y$ varies and lie outside $S$. In addition $w$ has the $t-1$ nonneighbors in $S-\{w\}$. Hence $d_L(u)\le\Delta-t+1$. Since $d_{J[N_J(v)]}(u)\ge d-1-\Delta$, each member of $S$ is incident with at least $d-2\Delta+t-2$ edges used by triangles outside $v$.

No triangle can meet two members of $S$, so each triangle outside $v$ covers at most two of those incidences. Summing yields
$$
 t(d-2\Delta+t-2)\le 2\left(r-\frac{d-t}{2}\right),
$$
which is (1). In particular, if $d>2\Delta+1$ and $3d>2r+4\Delta+2$, a maximum packing can be chosen with leave degree at most one at $v$. For $r=6$ this settles order seventeen whenever there is a vertex of degree at least eight whose neighborhood omits at most two neighbors per vertex. The criterion on the neighborhood does not require a simplicial vertex or odd degree.

One can replace $2\Delta$ by the largest sum of complement degrees on a nonedge of $J[N_J(v)]$. Indeed for $u,w\in S$ the bound on $d_L(u)$ uses only the complement degree at $w$, while the lower bound on $d_{J[N_J(v)]}(u)$ uses only the one at $u$. These two vertices are nonadjacent in $J$.

The same inequality forces $t\le2$ when $d>2\Delta$ and $4d>2r+6\Delta$. Thus for six packed triangles at order seventeen with at least 76 edges, it also suffices to find a vertex of degree at least eight whose neighborhood omits at most three neighbors per vertex.

## One more edge of deficit when all pentagon contacts are present

With the same notation, suppose $d_H(v)\le2$, $r\ge6$, and $e(D)\ge L-1$. If $D$ contains a pentagon on which every outside vertex has two contacts, the conclusion still holds. This includes the 75-edge layer at order seventeen with six packed triangles and such a core.

The exterior of the chosen pentagon is bipartite as before, because it has at least $\lfloor p^2/4\rfloor-2$ edges with $p\ge11$. Both parts have size at least four, and only two exterior pairs can be missing from their rectangle. The labeling rule applies to all vertices of $D$. Any two vertices in the same exterior part have a common exterior neighbor, since at most two pairs are missing. Thus each part uses at most two nonconsecutive labels.

If one exterior part uses just label 0, the other uses labels 1 and 4: any vertex with another label would miss a whole exterior part of size at least four. The cut $\{0,2,3\}\mid\{1,4\}$ costs one edge in $D$. Any packed triangle avoiding $v$ is bichromatic because every missing consecutive pair crosses the cut. If both placements of $v$ fail there are at least two disjoint monochromatic bases through $v$ in each part. Each of the two bases in the first part meets label 0, since $23$ is a leave edge. Choose one with a label-0 vertex missing at most one contact in the opposite part. This is possible because at most two pairs are missing in total and the two bases are disjoint. This base has a pentagon witness across the cut. Choose one of the two opposite bases avoiding that witness. Its two ends cannot both miss a contact with the selected label-0 vertex. They have at least three common witnesses of label 0, since that class has at least five vertices and at most two contacts are missing. Use one off the first base and apply the common-center exchange.

If both exterior parts use two labels, the label sets are disjoint. Otherwise a vertex at a shared label misses every vertex of the other part, since the labels of that part are nonconsecutive. The four labels form a path, with parts $\{0,2\}$ and $\{1,3\}$ and a forbidden exterior pair of labels $0,3$. The product of the exterior multiplicities of 0 and 3 is at most two. Thus their full sizes are either $(2,2)$ or $(2,3)$ in some order. All missing consecutive pairs cross the cut on $\{0,2\}$ and $\{1,3\}$, irrespective of the placement of the singleton of label 4. Any packed triangle avoiding $v$ is therefore bichromatic in both such cuts.

Place $v$ in the part under consideration and put the vertex of label 4 in the other part. If the internal cost of $D$ is two, failure forces at least two bases through $v$ in the part under consideration. If the internal cost of $D$ is three, one such base is forced. Thus there is at least one base in each part, and at least two in one of the parts. Among two bases in a part, one meets its large label (label 2 in the first part or label 1 in the second), since the other class has at most three vertices. Between the bases there is a bridge from that endpoint, since at most one consecutive pair is missing in the exterior. Each base has at least three common witnesses in the opposite large class. In fact, if one consecutive pair is missing, the small classes both have size two and the large classes have size at least four, so the loss of one contact leaves at least three witnesses. If none is missing, the large classes have size at least three. Choose witnesses avoiding the opposite bases and apply the exchange.
