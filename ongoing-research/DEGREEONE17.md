# A low-degree vertex of a dense leave with an odd cycle

Let $J$ have order $n\ge17$ and $r=\nu_3(J)\ge6$. Suppose some maximum packing has a leave $H$ with a vertex $v$ of degree at most one such that $H-v$ is nonbipartite and
$$
 e(H-v)\ge L:=\left\lfloor(n-2)^2/4\right\rfloor .
$$
Then $b(J)\le2r$. When $e-r>\binom n2/2$, the [bipartite-core theorem](DEGREETWO17.md) covers the case in which $H-v$ is bipartite. In particular, at order seventeen and $r=6$, the density hypothesis ensures that any vertex of leave degree at most one satisfies the required edge count. The proof uses no enumeration of graphs.

There is a way to find such a packing from the neighborhood in $J$. For any maximum packing, the unused neighbors of $v$ form an independent set in its leave. The bases in any matching of $J[N_H(v)]$ therefore belong to distinct packed triangles, none containing $v$. Replace those triangles by triangles through $v$ using the matched bases and their two free spokes. This keeps the size of the packing and lowers the leave degree of $v$ by twice the matching size. In particular the leave degree at $v$ in a maximum packing chosen to minimize it is at most $\alpha(J[N_J(v)])$, and it has the same parity as $d_J(v)$. Thus, for $r=6$, each of the following suffices:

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

For the first cut, failure of the desired inequality would force three monochromatic packed triangles through $v$ in each placement of $v$. Indeed the leave cost is at most two, and the internal cost of the packed triangles is $r+2s$ when $s$ are monochromatic. On the side with labels $0,2,3$, the three disjoint bases must include one with both vertices of label 0, since there are just two other vertices there. Choose any of the three bases on the opposite side. Every vertex of label 0 sees the entire opposite side except possibly one missing exterior pair, so there is a bridge between these bases. The first base has at least six witnesses on the opposite side and the second has at least five on the first side. The exchange applies.

In the second cut, put the vertex of label 4 opposite each part in turn, and place $v$ in the part that does not contain it. Failure forces at least two bases entirely in $\{0,2\}$ and two entirely in $\{1,3\}$. Choose one that meets label 2 and one that meets label 1. Such choices exist because only two vertices of each part have its other label. These two large classes are complete to one another in the leave and witness the opposite bases. The exchange again applies.

## There is one unlabeled vertex

Now $D$ has $L$ edges, the exterior is complete bipartite, and exactly one exterior vertex $x$ sees only one vertex $w$ of the pentagon. The two sets of labels of the remaining vertices in the exterior parts are complete to one another in the pentagon. At least one part has only one label, since a pentagon contains no four-cycle. Call this label 0 and put $A$ on the side with labels $0,2,3$ and $B$ on the side with labels $1,4$. Put $x$ with its exterior part. The only internal leave edge on labeled vertices is $23$. Every packed triangle avoiding $v,x$ is impossible by the labeling rule.

If $x\in B$, then $w$ has one of labels $0,2,3$, since it cannot have a common neighbor with $x$ in the exterior on label 0. The leave cost of the cut on $D$ is one. A packed triangle through $x$ with its other vertices in $B$ would have two different witnessed sides using label 0, which contains the exterior vertices of the first part. So no packed triangle avoiding $v$ is monochromatic.

Suppose $x\in A$. A monochromatic packed triangle through $x$ must use at least one vertex of label 0, since the pair $23$ is a leave edge. It cannot use two vertices of label 0, since $x$ and both vertices see the whole opposite exterior part. If its other vertex is $i=2$ or $3$, then the opposite exterior part must use only the label that is nonconsecutive to $i$. Indeed an exterior neighbor of $i$ would witness the side $xi$, while a pentagon vertex witnesses the side from $i$ to label 0. Thus if such a triangle exists, its vertex $i$ is fixed, and there can be at most one. If $w$ has label 1 or 4, the leave cost is one. Otherwise the exterior part opposite $x$ uses a single label, and $w$ is the one vertex of $\{2,3\}$ that has no exterior contact in that part. In this case the leave cost is two and $xi$ is itself a leave edge, so the monochromatic triangle is impossible.

In either case, if every cut obtained by placing $v$ has cost at least $2r+1$, there are at least two monochromatic triangles through $v$ in each placement. When the leave cost on $D$ is one, the total leave cost is at most two, so at least three triangles are monochromatic and at most one avoids $v$. When the leave cost on $D$ is two, no monochromatic triangle avoids $v$ and at least two are needed.

Among the two disjoint bases in $A$ choose one that meets label 0. This is possible since at most three vertices of $A$ lie outside label 0. It has a witness in labeled $B$. If its other vertex is $2$ or $3$, take the pentagon witness of label 1 or 4 respectively. If its other vertex has label 0 or is $x\in A$, take a witness in the exterior part opposite it. In the latter case it has at least five such choices. Fix such a witness $z$. Choose one of the two disjoint bases in $B$ avoiding $z$. Both vertices of this base see every exterior vertex of label 0 on side $A$, even if one of them is $x\in B$. At least one of its vertices is labeled.

In all cases the $B$ base has at least four witnesses of label 0 in the exterior on side $A$, and the chosen vertex of label 0 on the $A$ base gives a bridge to at least one labeled vertex of the $B$ base. Choose a witness for the $B$ base off the $A$ base. The exchange contradicts maximality and proves the result.

## Forcing a small leave degree by alternating paths

The leave vertex required above can also be found without knowing a maximum packing. This uses a bound valid at any order. Let $d=d_J(v)$ and let $\Delta$ be the maximum degree of the complement of $J[N_J(v)]$. Among maximum packings, minimize the leave degree $t$ at $v$. Then, if $t\ge2$,
$$
 t(d-2\Delta-1)\le 2r-d.
 \tag{1}
$$

To prove this, fix the triangles of the chosen packing that avoid $v$. On $N_J(v)$ let $L$ have the edges of $J$ that these fixed triangles do not use. The triangles through $v$ give a maximum matching of $L$, of size $(d-t)/2$. Let $S$ be its unmatched set. The set $S$ is independent in $J$, since any edge of $J[S]$ either augments the matching directly or permits replacing one triangle outside $v$ by one through $v$. The latter would preserve the size of the packing and lower $t$.

Fix distinct $u,w\in S$. Each neighbor $y$ of $u$ in $L$ is matched, say to $y'$. Exchange $yy'$ for $uy$ to expose $y'$ alongside $w$ without changing $t$. By the same argument $w$ is nonadjacent in $J$ both to $y'$ and to $u$. The partners $y'$ are distinct as $y$ varies. Hence $d_L(u)\le\Delta-1$. Since $d_{J[N_J(v)]}(u)\ge d-1-\Delta$, each member of $S$ is incident with at least $d-2\Delta$ edges used by triangles outside $v$.

No triangle can meet two members of $S$, so each triangle outside $v$ covers at most two of those incidences. Summing yields
$$
 t(d-2\Delta)\le 2\left(r-\frac{d-t}{2}\right),
$$
which is (1). In particular, if $d>2\Delta+1$ and $3d>2r+4\Delta+2$, a maximum packing can be chosen with leave degree at most one at $v$. For $r=6$ this settles order seventeen whenever there is a vertex of degree at least eight whose neighborhood omits at most two neighbors per vertex. The criterion on the neighborhood does not require a simplicial vertex or odd degree.

One can replace $2\Delta$ by the largest sum of complement degrees on a nonedge of $J[N_J(v)]$. Indeed for $u,w\in S$ the bound on $d_L(u)$ uses only the complement degree at $w$, while the lower bound on $d_{J[N_J(v)]}(u)$ uses only the one at $u$. These two vertices are nonadjacent in $J$.
