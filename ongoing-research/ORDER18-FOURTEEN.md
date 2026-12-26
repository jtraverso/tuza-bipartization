# Two cases with fourteen triangles at order 18

**Claim.** If $J$ has 18 vertices, $e(J)\in\{91,92\}$, and $\nu_3(J)\le14$, then $b(J)\le28$. In combination with the [previous order-18 result](RESERVE18.md), this gives the residual implication for every $r\le14$ at 18. Indeed, when $r=14$ the density hypothesis gives $e\ge91$, and $e\ge93$ gives $e-3r\ge51$. For $r<14$ we already had the conclusion.

## A matching and a parity correction

Write $(n,e,s,B,d)$ for the assertion that every graph of order $n$, size $e$, exact minimum degree $d$, and packing number at most $s$ satisfies $b\le B$. Assume $b>B$. No cut crosses more than $K=e-B-1$ edges.

Let $v$ have degree $d$. The [order-17 calculation](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17) supplies a lower bound $g$ for the matching number of the neighborhood of $v$ under this cut constraint. We use the routine G2 with arguments $(n,e,d,d,K)$. It combines a minimum-degree bound, a bound based on independent sets, and a Gallai–Edmonds calculation. In the latter calculation, a small matching forces a set whose deletion leaves many odd components. Unions of components then give sparse subsets. A subset with few internal edges and large total degree gives a large cut, contradicting the assumed upper bound on every cut. The cited calculation takes the minimum over admissible component sizes.

Take $j=\min(g,s)$ disjoint edges inside the neighborhood. Remove $v$ and these edges. The remaining graph has $E=e-d-j$ edges and packing number at most $s-j$, since the removed edges give $j$ disjoint triangles through $v$. Its minimum degree $d'$ satisfies
$$
 \max(0,d-1-\mathbf1_{j>0})\le d'\le\lfloor2E/(n-1)\rfloor .
$$
Restore the matching and place $v$ on the cheaper side. This adds at most $j+\lfloor d/2\rfloor$ internal edges. When $d=2j$ and $j$ is odd, equality would require both sides to have $j$ neighbors of $v$ and every matching edge to be internal. Both neighbor counts would then be even. Thus one can save an edge in this case.

It follows that it suffices to prove all children
$$
 (n-1,E,s-j,B-j-\lfloor d/2\rfloor+\mathbf1_{\{d=2j,\ j\ {\rm odd}\}},d').
$$
The bound applies to every order. For the two cases here start with $s=14,B=28$, and all $0\le d\le10$. Stop a branch whenever the known theorem through order 17 applies or the pinned order-17 verifier gives the required bound for the exact minimum degree. Use the extra [118 assertions](o18.15) only at order 15. A line $E,S,B',d'$ proves the needed child at this order if the edge count and minimum degree agree, its packing limit is at most $S$, and its requested cut bound is at least $B'$.

## Verifying the order-15 assertions

The finite search uses [the original source](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/walkg.c) with the new assertion file. It works backward from the assertions to bounds at each intermediate size, then forward from the unlabeled graphs of order ten. Here are the reasons the reductions are safe.

1. Delete a minimum-degree vertex. Among ties choose one with the fewest minimum-degree neighbors, then the fewest incident triangles. Reversing this history recovers the graph. The search enforces these two tie conditions at each extension. A rise of one in minimum degree requires adjacency to all old vertices of minimum degree. A larger rise is impossible. Permuting twins gives equivalent extensions.
2. For a sequence of degrees on insertion, adding a vertex of degree $z$ increases the minimum internal cost by at most $\lfloor z/2\rfloor$. The program enumerates the possible degree sequences, allowing extra sequences. A run of successive rises produces a clique of new vertices. Each new vertex of that run sees the same number $t$ of older vertices outside the run, because it must see all earlier members. To justify this, after each rise the vertices already in the run increase their degree by one and remain at the minimum.
3. Suppose the run has $s'$ vertices and there are $m$ older vertices. Each clique pair has at least $2t-m$ common old neighbors. Assigning such neighbors as colors on a matching, a path, or all clique edges gives lower bounds by ordinary greedy coloring. Alternatively use internal triangles. The bounds for cliques of orders three, five, and six are one, two, and four. For six one can take $123,145,246,356$.
4. There is also a bipartite matching between clique pairs and old vertices seeing both ends. In a minimum vertex cover, remove the selected clique pairs and let $w$ be the clique number of the remaining pairs. For $w=1$ all pairs were selected. Otherwise Turán's theorem forces at least the number of within-part pairs in a balanced $w$-partition among the selected pairs. In a remaining $w$-clique, at least $\lceil(wt-m)/(w-1)\rceil$ old vertices see two or more of its members by counting incidences. Each such old vertex belongs to the cover. Taking the minimum of the sum over $w$ proves the Hall bound used by the search. The triangles from these matchings use distinct old vertices. In the list coloring construction a repeated old vertex is allowed only on disjoint pairs.
5. The best bound on a run replaces the previous bound for its shorter prefix. Distinct runs use disjoint edges, since each uses edges with a new endpoint and at least one vertex of its own run. This gives a packing extension independent of the current packing. For each reachable final assertion with an insufficient cut bound, subtract this extension from the required packing size $S+1$ and take the maximum of the resulting requirements. Meeting that maximum excludes all continuations. The intermediate tables also take maxima over lower degree and cut indices to allow upper estimates of both.
6. A branch ends when an actual packing or cut suffices. A limited search for a packing can only certify a positive witness. In extending a witness through a new vertex, the base matching is taken from unused edges of that same witness. The last step takes the larger of the inherited and newly witnessed sizes. It never adds the new matching to an unrelated packing.

The [replay record](order18-replay.txt) partitions the 12,005,168 roots by zero-based index modulo 32. Each line gives the residue, assigned root count, stream size, failure count, extension count, six visit counts for orders 10 through 15, and six continuation counts. All residues must reach the end of the stream with zero failures. All 32 parts finished with zero failures, covering 15,712,468,510 extensions in all. The raw failure file for each part was also empty. The extension counts include repeated representatives.

## Reproduction

Use the [pinned research tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) at commit 668df37de47b2bfd433785c1ea7880290e867ebb for the prior results and files. Let BASE be the absolute path to its ongoing-research directory. The [transfer checker](check_order18.py) uses the exact tables through order 11, the prior reserve assertions, the four p17 tables, and the theorem through order 17. Reproducing those earlier results is a separate prerequisite described in the pinned tree.

~~~sh
python -B check_order18.py "$BASE"
gcc -O3 -march=native "$BASE/orden17/walkg.c" -o walk15
geng -q 10 roots18.g6
python -B check_order18.py "$BASE" ./walk15 roots18.g6
~~~

The first command checks the transfer and record structure. The last command reruns all 32 parts sequentially and compares every integer count. Use nauty 2.9.3 for the indicated graph6 order. The verifier checks the LF-normalized root stream, the assertion file, and a combined digest of the 19 historical inputs. The [remaining list](order18-fourteen.txt) removes exactly the first two lines of [the preceding list](order18-thirteen.txt). It leaves 44 pairs and 191 minimum-degree profiles starting at $(15,92)$. This computation does not settle all of order 18 or change the unrestricted upper threshold.
