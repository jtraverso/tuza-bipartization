# Four cases with fifteen triangles at order 18

**Theorem (computer-assisted).** Let $J$ be a simple graph of order 18 with $e$ edges and triangle packing number $r$. If $e-r\ge77$ and $r\le15$, then the minimum internal cut cost satisfies $b(J)\le2r$.

The [previous transfer](ORDER18-FOURTEEN.md) covers $r\le14$. At $r=15$ the hypothesis gives $e\ge92$. When $e\ge96$, the leave has at least 51 edges and the [compatible reservation argument](RESERVE18.md) applies. Here we prove the remaining four assertions
$$
 e\in\{92,93,94,95\},\qquad \nu_3(J)\le15\quad\Longrightarrow\quad b(J)\le30.
$$

## 1. Transferring all four edge counts

Use the [matching and parity argument](ORDER18-FOURTEEN.md#a-matching-and-a-parity-correction). Write $(n,e,s,B,d)$ for the claim $b\le B$ at exact minimum degree $d$ and packing number at most $s$. Under the contrary assumption every cut crosses at most $e-B-1$ edges. The pinned neighborhood calculation gives a guaranteed matching size $g$ at a minimum-degree vertex. Reserve $j=\min(s,g)$ pairs in its neighborhood. Deleting the vertex and those pairs gives the children
$$
 (n-1,E,s-j,B-\lfloor d/2\rfloor-j+\epsilon,d'),
 \qquad E=e-d-j,\qquad
 \epsilon=\mathbf1_{\{d=2j,\ j\ \mathrm{odd}\}}.
$$
Here $\max(0,d-1-\mathbf1_{j>0})\le d'\le\lfloor2E/(n-1)\rfloor$. The packing bound follows by restoring the $j$ triangles. For the cut bound, restore the $j$ edges and put the deleted vertex on its cheaper side. If $d=2j$ and $j$ is odd, equality would require $j$ neighbors on each side and every pair internal. Each side would then have an even number of neighbors, a contradiction.

Start with $(18,e,15,30,d)$ for every $d=0,\ldots,10$ at each of the four edge counts, beginning with 92. These are all possibilities by the degree sum. The [transfer checker](check_order18_fifteen.py) uses the same order-17 theorem, recurrence, and facts as before, augmented by the [118 verified assertions](o18.15) from the preceding calculation. At order 15 we also allow [66 new assertions](order18-fifteen.15). Each line gives $e,s,B,d$. A statement for a larger packing limit and a smaller cut bound at the same edge count and minimum degree implies the requested one. The same file serves all four cases.

## 2. Reusing a packing across neighborhoods

Let $H$ be a fixed graph and add a vertex $x$ with neighborhood $S$. Suppose we have a family of packings $\mathcal P_i$ of $H$, with leaves $L_i=H-E(\mathcal P_i)$. Choose a matching $M_i$ in $L_i[S]$ separately for each $i$. Then
$$
 \nu_3(H+x)\ge\max_i\bigl(|\mathcal P_i|+|M_i|\bigr).
$$
Indeed the edges of $M_i$ are unused by $\mathcal P_i$, and the matching property makes the new edges at $x$ distinct. Each sum uses a single packing and its own leave. A matching in the union of the leaves could violate this requirement.

Suppose an earlier neighborhood $S_0$ at this same parent gave a packing of size $t$, with $a$ triangles through $x$. Remove just those $a$ triangles. The result has size $t-a$ in $H$. Its available edges include the unused edges inside $H$ and the $a$ released bases. This construction remains valid if the search omitted some unused edges. For any later neighborhood $S$ of $x$ the same packing of size $t-a$ is still present. The new matching need only use vertices of $S$.

The [order-15 search](reusable_leaves.c) retains up to 24 such choices at one parent. Each successful recursive packing records the bases through the last vertex as it unwinds. A fresh parent clears the list before considering any extensions. Each estimate uses a greedy matching, which suffices for a lower bound. The number 24 limits memory and has no bearing on correctness. A failed attempt to find a witness leaves the branch available for the usual search.

The [earlier completeness argument](ORDER18-FOURTEEN.md#verifying-the-order-15-assertions) applies to the order-10 roots, canonical minimum-degree histories, tie rule, Hall bound on successive rises, cut estimates, and packing forecasts. The new pruning step uses actual packings at one fixed parent. It never transfers a witness from a different parent of the same size.

## 3. Verification and remaining scope

The [replay table](order18-fifteen-replay.txt) records 32 disjoint residue classes of the order-10 graph6 stream. Each class scans the entire stream and processes its assigned indices. Together they cover 12,005,168 unlabeled roots and 32,736,382,269 extensions with no failures. The extension counts may include repeated representatives. For each part the checker requires the full stream length, the correct number of assigned indices, and zero failures. Full replay also requires an empty exception file and reproduces all integer counters.

As a separate regression test, [the small-graph audit](audit_reusable_leaves.c) considers all 32,768 labeled graphs on six vertices. It pads the first five vertices with five isolated vertices to reach the storage threshold, then adds the sixth active vertex. It computes the optimum independently by enumerating disjoint triangle subsets. For every successful search size it checks that the stored edges leave room for the stated packing in the parent. All 2,410,976 comparisons across replacement neighborhoods passed. This small test checks the implementation. The full enumeration supplies the order-15 assertions.

The [remaining list](order18-fifteen.txt) is the [previous list](order18-fourteen.txt) with its four initial lines removed. It contains 40 candidate pairs and 162 minimum-degree profiles, beginning with $(r,e)=(16,93)$. They are open in this calculation. The order-18 result alone does not lower the unrestricted threshold.

## 4. Reproduction

Use the [same pinned tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) and nauty 2.9.3 as in the [previous check](ORDER18-FOURTEEN.md#reproduction). Let BASE point to its ongoing-research directory. Run the previous checks first. From this directory run

~~~sh
python -B check_order18_fifteen.py "$BASE"
gcc -O2 audit_reusable_leaves.c -o audit_leaves
./audit_leaves
gcc -O3 -march=native reusable_leaves.c -o reusable
geng -q 10 roots18.g6
python -B check_order18_fifteen.py "$BASE" ./reusable roots18.g6
~~~

The first command checks the digests, the transfer, and the saved record structure. The last command performs the full enumeration sequentially. The recorded run used independent workers on disjoint classes. The proof uses exact integer verification. It has not been formalized in Lean.
