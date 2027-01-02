# What remains at order 19

The statement to close is $b(J)\le2r$ for every simple graph $J$ of order 19 with $e(J)-r\ge86$. Here $r=\nu_3(J)$ and $b(J)$ is the minimum number of internal edges of a cut. The [current list](order19-mixed-pairs.txt) gives every surviving necessary profile $(19,r,e,\delta(J))$. It contains **38 edge-count and packing pairs and 179 minimum-degree profiles**. Every remaining graph has at most 111 edges. Orders through 18 supply the smaller-order induction inputs. The order-19 result is independent of any assumed result at orders 20 through 49.

The [four-vertex restriction](ORDER19-FOUR-BLOCK-FREE.md) shows that any counterexample contains an induced four-vertex path, four-cycle, or claw. It uses only component-size signatures in the class excluded by this test.

## 1. Packing number 14

These two pairs have an additional case analysis. The 17 degree profiles for them are still counted in the numerical list.

| Pair and subcase | Completed coverage | Remaining obligation |
| --- | --- | --- |
| $(14,100)$, 58 unused edges and no double | Low-cost cuts, maximum edge degree sum at most 13, and remainder sizes at most three for larger sums | Exclude high-cost leaves with four or five vertices outside the two pivot neighborhoods. Every pentagon has at least two outside vertices with at most one neighbor on it |
| $(14,100)$, 60 edges after a compatible single opening | Closed. The low-cost proof covers every cut of cost at most seven. For high cost, the two-witness argument handles the light triples. A three-witness side permits a [second opening](ORDER19-SECOND-OPENING.md), reducing to the verified 62-edge layer. | â€” |
| $(14,100)$, choice of opening | Closed for a compatible collection with at least two openings. The high-cost checks cover the resulting leaves of size at least 62. The [low-cost check](ORDER19-100-CUT-BRIDGE.md#checking-the-cut-before-completing-the-leave) covers all 216 omission budgets of the final three-against-one pattern, and the other low-cost configurations were excluded earlier. | â€” |
| $(14,101)$, 59 unused edges and no double | Low-cost cuts, maximum edge degree sum at most 13, and remainder sizes at most three for larger sums | Exclude high-cost leaves with four or five vertices outside the two pivot neighborhoods. Every pentagon has at least two outside vertices with at most one neighbor on it |
| $(14,101)$, at least one double | Closed for the maximum packing minimizing the squared degrees in the leave. Use the one- or two-opening proof for at most two exceptional doubles and the simultaneous opening lemma otherwise | â€” |

The only remaining packing-size-14 branches are the high-cost no-double leaves with 58 and 59 edges. The [checked exclusions for fixed remainders](ORDER19-NO-DOUBLES-SAT.md) cover the $K_{2,3}$ remainder at pivot sizes $(5,9)$ and the four-cycle remainder at pivot sizes $(6,9)$ for both leave sizes.

The [degree-sum and DRAT checks](ORDER19-NO-DOUBLES-SAT.md) require both pivot neighborhoods to have at least five vertices when the remainder has size four or five. For the smaller neighborhood of size five, they exclude a four-cycle remainder at both leave sizes. They also exclude a pentagon remainder at both leave sizes, by a checked certificate at 58 edges and by the degree bound at 59 edges. Other remainder shapes and larger neighborhoods remain in the two rows.

The [pivot-link argument and aggregate verifier for cyclic remainders](ORDER19-CYCLIC-REMAINDER.md) apply at both leave sizes and for every admissible size of the two neighborhoods. A pentagon remainder needs at least two open vertices with at most one neighbor in that cycle. A four-cycle remainder at a maximum degree-sum edge needs at least four.

The sources are the [standard low-cost closure](ORDER19-100-RENEWABLE-BASES.md), the [compatible-opening proof](ORDER19-OPENING-BRIDGE.md), the [degree argument at 60 edges](ORDER19-60-DEGREE-13.md), the [no-double degree bounds](ORDER19-NO-DOUBLES.md), and the [no-double proof at 58 edges and degree sum 13](ORDER19-SIX-REMAINDER.md). The [inverse-opening verifier](one-opening-three.cpp) uses the same necessary conditions at 60 and 61 edges. The 60-edge [replay](one-opening-three-60-small.txt) records remainder sizes one through three. The [no-double source](no-double-leave.cpp) and [replay](no-double-small.txt) treat remainder sizes one through three at both 58 and 59 edges. In all three checks, a remainder of size zero gives a bipartite graph.

At 101 edges the [simultaneous opening lemma](ORDER19-EXCEPTIONAL-OPENINGS.md) covers all collections of exceptional doubles, including intersecting weak bases. The two cost ranges use the same enlargement when all exceptional doubles are opened. With nine openings the dense leave bound applies directly. Thus only the high-cost no-double case still needs a proof at 101 edges. In the two no-double rows, the [pentagon contact bound](ORDER19-PENTAGON-CONTACTS.md) excludes every high-cost leaf admitting a pentagon with at most one outside vertex having fewer than two cycle neighbors. This is a counting proof and applies for every remainder size in those two rows.

For the no-double replay, take an edge maximizing the sum of its endpoint degrees in the triangle-free leave. Its neighborhoods are disjoint independent sets. The source enumerates the triangle-free graph on their remainder, the independent sets of contacts into it, and missing pairs between the neighborhoods. It tests the high-cost condition on actual cuts and tests the necessary packing and witness conditions in the resulting leave. For these rows the number of candidates reaching the packing test is zero. The arbitrary original side with two witnesses is the definition of a double here. The same source cannot be used for that branch without changing its witness cap.

If a pentagon has exactly two unlabelled outside vertices, they must send at least eleven edges to the labelled part in the minimum-square leave. The [eight-, nine-, and ten-contact exclusions](ORDER19-PENTAGON-CONTACTS.md#eight-cross-contacts) establish this restriction for every remainder size. Choosing a [pentagon that maximizes the number of labels](ORDER19-PENTAGON-CONTACTS.md#choosing-the-pentagon) confines every unlabelled vertex's intact neighbors to one class and bounds the number of fully labelled packed triangles. The [labelled-triangle opening argument](ORDER19-PENTAGON-CONTACTS.md#opening-fully-labelled-triangles) gives two ways to identify simultaneously openable triangles.

The [two-center opening proof](ORDER19-CENTER-OPENINGS.md) shows that at every pentagon of a remaining no-double leave, at most one fully labelled packed triangle has a center missing the unlabelled set. Two such triangles would give a compatible double opening and the previously excluded 62- or 63-edge layer.

The [comparison of center neighborhoods](ORDER19-CENTER-NEIGHBORHOODS.md) broadens the simultaneous opening to centers whose contacts in the unlabelled set are contained in those of their pentagon witnesses. Two such triangles are excluded. For a pentagon with two unlabelled vertices and $g$ cross contacts, the centers of the fully labelled packed triangles must contribute at least $\lceil(g+2\eta)/2\rceil-5$ contacts not shared with their respective pentagon witnesses, where $\eta$ indicates the edge between the unlabelled vertices.

## 2. Packing numbers 15 through 23

The table lists all remaining pairs, also displaying the two packing-number-14 pairs so that the totals can be checked. For exact minimum degrees at each pair use the refined list. An interval in the table includes both endpoints.

| $r$ | $e(J)$ | Pairs | Minimum-degree profiles |
|---:|---|---:|---:|
| 14 | 100, 101 | 2 | 17 |
| 15 | 101â€“104 | 4 | 29 |
| 16 | 102â€“107 | 6 | 40 |
| 17 | 103â€“110 | 8 | 44 |
| 18 | 104–111 | 8 | 25 |
| 19 | 105, 110, 111 | 3 | 7 |
| 20 | 106, 107 | 2 | 4 |
| 21 | 107 | 1 | 4 |
| 22 | 108, 109 | 2 | 4 |
| 23 | 109, 110 | 2 | 5 |
| **Total** | | **38** | **179** |

The earlier degree and packing arguments exclude all packing numbers outside this table. For $r\ge15$, the remaining 36 pairs have 162 profiles. The [two-edge avoidance lemma](ORDER19-EDGE-RESERVES.md) supplies restrictions on some of the surviving profiles without removing the profiles by itself.

The [independent-set cut bound](ORDER19-INDEPENDENCE.md) gives an independence bound below eight for 68 of the profiles in its input list. In the surviving profile with $r=24$, it gives $\alpha(J)\le4$.

### Refining the two-pivot child

In the [previous two-pivot check](ORDER19-TWO-PIVOTS.md), each reserved pair of matchings supplies a child with 17 vertices and exact parameters $(E,r_{\mathrm{upper}},b_{\mathrm{lower}},d_{\mathrm{child}})$. The new check evaluates that child using the one-pivot matching-and-degree refinement already used elsewhere in the verifier. It tests the same range of possible child minimum degrees and keeps a parent type only when a refined child can survive for every guaranteed reservation. The two-pivot cut lift and reservation bounds are unchanged. This excludes the six profiles $(r,e,d)$ below.

$$
 (18,106,6),\ (18,106,7),\ (18,106,9),\ (18,107,5),\
 (19,106,6),\ (20,107,6).
$$

The [verifier](check_19_21.cjs) checks the hash of the 251-profile input and compares its exact output with the 245-profile list. Use the same [pinned small-order input](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research).

    node check_19_21.cjs "$BASE" --order19-deeper-pivots

### Combining the two-pivot and joint neighborhood tests

The two-pivot test eliminates a relation between degree and link-matching types when none of the admissible overlaps can support the required smaller graphs. The [joint neighborhood test](ORDER19-JOINT.md) then uses these reduced type relations in its degree-sum calculation. Fix a pivot $v$ and the size $j$ of a chosen subset of its maximum link matching. A necessary child profile gives a set of possible degree sums on $N_J(v)$, computed with the coloring bound on the link and the two minimum-degree flags. Taking the union over possible children is valid for that $j$. The graph $J$ and its neighborhood of $v$ are fixed across $j$, so the sets must have a common degree sum. This intersection is recomputed as types are eliminated. Both tests are necessary for the same graph. Their combination removes the following profiles from the 245-profile list.

$$
(17,103,4),\quad(17,110,6),\quad(19,108,10),\quad(20,113,8).
$$

The third profile was the only one still available at $(r,e)=(19,108)$, closing that pair. The verifier checks the hash of the 245-profile input and the exact 241-profile output. Use the same pinned small-order input.

    node check_19_21.cjs "$BASE" --order19-combined

### More exclusions from the children and the links

For packing numbers 21 through 24, apply the joint neighborhood test inside the order-18 children as well. This tests their neighborhood degree sums and both minimum degrees simultaneously over all reservation sizes in each link. For packing numbers 16 through 20, use the [matching bound after reserving bases](ORDER19-TWO-PIVOTS.md#matching-guarantees-after-reserving-bases) to certify more simultaneous reservations. Its induced-edge bound accounts for the fact that the first reservation deletes a matching, so it destroys at most one edge per two vertices in every subset of the second link. Both checks start with the exact 241-profile input. They use the same cut transfer and the same smaller-order inputs. Packing numbers 14 and 15 are carried over from that input.

The two tests exclude 19 minimum-degree profiles.

| $r$ | Excluded values of $(e,d)$ |
|---:|---|
| 18 | $(105,10),(106,10)$ |
| 19 | $(110,10)$ |
| 20 | $(114,10)$ |
| 21 | $(107,9),(108,7),(108,8)$ |
| 22 | $(108,9),(109,6),(109,10),(109,11),(110,8)$ |
| 23 | $(109,6),(110,9),(110,10),(111,10)$ |
| 24 | $(110,6),(111,7),(112,10)$ |

Consequently the five pairs $(20,114)$, $(21,108)$, $(22,110)$, $(23,111)$, and $(24,112)$ have no remaining profile.

    node check_19_21.cjs "$BASE" --order19-refined-children

### Further exclusions at packing number 19

Apply the order-18 joint neighborhood test also at packing number 19 and edge counts 109 through 111. It excludes $(r,e,d)=(19,109,8)$, $(19,110,6)$, and $(19,111,7)$. The first was the only profile at 109 edges. At 110 edges only minimum degree eight remains, since the preceding matching bound excluded degree ten. The verifier takes the 222-profile list as its input and preserves every other pair.

    node check_19_21.cjs "$BASE" --order19-refined-19

### Minimum degree four at packing number 18

The same order-18 test at $(r,e)=(18,107)$ excludes minimum degree four. The other five degrees at that pair survive. The verifier takes the 219-profile list as input and preserves all other pairs.

    node check_19_21.cjs "$BASE" --order19-refined-18

### Minimum degree four at packing number 17

The same order-18 test excludes $(r,e,d)=(17,106,4)$. The input is the verified 218-profile list. The other degrees at this pair, five through ten, survive the test.

    node check_19_21.cjs "$BASE" --order19-refined-17

### Minimum degrees two and three at packing number 16

Check the two profiles $(r,e,d)=(16,102,2)$ and $(16,103,3)$ with the same order-18 child refinement. Both fail. The verifier checks that each was present in the 217-profile input and carries all other profiles forward.

    node check_19_21.cjs "$BASE" --order19-refined-16

### Four more exclusions at packing numbers 15 and 16

The order-18 child refinement excludes $(16,106,4)$, $(16,107,5)$, $(15,101,2)$, and $(15,102,3)$ from the 215-profile input. The verifier carries every other profile forward.

    node check_19_21.cjs "$BASE" --order19-refined-later

### Cut bounds with a fixed pivot

The [fixed-pivot inequalities](ORDER19-ANCHORED-CUTS.md) use the exact degree of the pivot to strengthen the tests on its neighborhood and on the vertices outside it. Combine them with the sharper order-18 child tests and the two-pivot matching guarantees. The verifier excludes the following sixteen triples $(r,e,d)$ from the 211-profile input.

$$
\begin{aligned}
 &(24,111,9),\ (24,111,8),\ (24,110,7),\ (23,110,8),\ (23,109,7),\\
 &(22,108,7),\ (22,108,6),\ (21,107,6),\ (20,113,10),\ (20,106,7),\\
 &(20,106,6),\ (19,106,8),\ (19,105,6),\ (18,110,6),\ (18,105,7),\ (18,104,6).
\end{aligned}
$$

Thus no profile remains at $(r,e)=(19,106)$ or $(r,e)=(20,113)$.

    node check_19_21.cjs "$BASE" --order19-anchored

### Complement matching and balanced color cuts

The [complement matching proof](ORDER19-COMPLEMENT-RESERVES.md) excludes minimum degree 11 at both $(r,e)=(24,110)$ and $(24,111)$. A Tutteâ€“Berge partition guarantees nine pairs in the complement. At 111 edges, parity and the two conditional cut means force a unique degree pattern, which yields a cut of size 64. The 195-profile input is the output of the fixed-pivot check above.

    python verify-order19-complement.py

### Closing the 111-edge pair at packing number 24

The [111-edge proof](ORDER19-111-EDGES.md) excludes the remaining degree-ten profile. A nine-edge matching in the complement would produce one of three weighted color quotients, each ruled out by a single-vertex cut switch. With a smaller matching, the five possible Tutteâ€“Berge partitions are excluded by explicit cuts, a perfect link matching, or a 25-triangle packing. This closes the pair $(r,e)=(24,111)$.

    python verify-order19-111-edges.py

### Closing the 110-edge pair at packing number 24

The [110-edge proof](ORDER19-110-EDGES.md) excludes minimum degree nine. The eleven-vertex clique case reduces to four eight-vertex checks, using the degree allocation on the outside vertices, cut imbalance on the clique, and near-perfect link reservations. The [weighted color-cut comparison](ORDER19-110-DEGREE10.md) excludes the two remaining partitions at minimum degree ten. At minimum degree eight, the [clique packings, complement cuts, and exact separator checks](ORDER19-110-DEGREE8.md) exclude the last profile. Every pair at packing number 24 is now closed.

### Restrictions at packing number 23

The [109-edge complement analysis](ORDER19-109-EDGES.md) excludes eight-colorable graphs at both remaining edge counts and excludes an eleven-clique for the 109-edge pair in its remaining degree profiles. At minimum degree eight, the one-vertex separator is excluded by a clique packing and cuts based only on edge counts. The seven-vertex separator is excluded by the clique reserve and the six separator checks. Thus at 109 edges and minimum degree eight, nine, or eleven, and at 110 edges and minimum degree eleven, every remaining graph has a matching of size nine in its complement. At minimum degree ten a smaller complement matching now forces two universal vertices. The other 17 vertices admit eight complement pairs. The [opposite base reservations](ORDER19-CUT30.md) and [two-vertex moves at a neighborhood cut](ORDER19-NEIGHBORHOOD-CUTS.md) confine the **minimum** balanced cut on those vertices to 31 through 34. At 34, at most four degrees in the 17-vertex graph are odd. The nonadjacent degree-eight pairs with five common neighbors form a matching. This uses the [earlier checks through 29](ORDER19-BALANCED-CLIQUE-RESERVES.md) and the [ten- and eleven-hole checks](ORDER19-CUT30-A10.md). These restrictions leave the numerical inventory unchanged.

### Closing 113 edges at packing number 19

The [degree-two replacement](ORDER19-EXPOSED-PAIR.md) excludes the last profile $(19,113,10)$ from the [previous list](order19-24-closed.txt). Equality in the cut extension forces two exposed neighbors onto opposite sides. A reduced graph would have the already excluded profile $(15,101,2)$. With a smaller neighborhood matching, the independent-set argument in the same proof gives a contradiction. The [independent transversal extension](ORDER19-EXPOSED-PAIR.md#replacing-a-pivot-by-an-independent-transversal) also restricts links at degrees four, six and eight without deleting further profiles.

### Excluding all three-pair links at degree eight in six ranges

The [four-triangle reservation and mixed cuts](ORDER19-THREE-PAIRS.md) exclude all three remaining link shapes with matching number three at a degree-eight pivot for $(17,110)$, $(18,110)$, $(18,111)$, $(18,112)$, $(19,111)$ and $(19,112)$ when the minimum degree is at least five. The $(18,112)$ profile already requires minimum degree ten. In the other five pairs the degree-eight link must have matching number at most two. At $(18,110)$, $(18,111)$, $(19,111)$ and $(19,112)$ with minimum degree eight, the [sparse-link argument](ORDER19-THREE-PAIRS.md#the-sparse-end-of-the-same-interval) also confines its edge count to 3 through 13. These are restrictions within the existing profiles. This step left 40 pairs and 188 minimum-degree profiles.

### An external third spoke and a switch of pivot

**Correction.** The [third-spoke argument](ORDER19-THIRD-SPOKE.md) reduces $(19,112,10)$ to $(15,101,3)$ with the other degrees at least eight. The earlier exclusion is withdrawn because the excluded degree-three profile had 102 edges. The [corrected intermediate list](order19-third-spoke.txt) restores $(19,112,10)$. The [degree-eight argument](ORDER19-THIRD-SPOKE.md#three-edges-in-an-eight-vertex-link) excludes all three-edge links at minimum degree eight for $(18,110)$, $(18,111)$, $(19,111)$, and $(19,112)$. Those four profiles remain open with four to thirteen link edges.

### Excluding stars at degree eight

At minimum degree eight for $(18,110)$, $(18,111)$, $(19,111)$, and $(19,112)$, [seven independent neighbors and two changes of pivot](ORDER19-STAR-LINKS.md) exclude the four remaining stars, including their isolated vertices. Every degree-eight link now has matching number **exactly two**. The proof uses joint cut switches and a packing obtained by reserving a triangle before coloring the remaining bases.

The [two-pair inequality](ORDER19-STAR-LINKS.md#two-reserved-pairs) applies to every choice of two disjoint edges in such a link, with either end of each edge chosen as a center. If the centers have at most six edges to the other six neighbors $P$, every five-set $D$ outside the closed neighborhood satisfies $e(P)+e(D)\ge e(J)-r-91$. The four profiles remain open. The [intermediate inventory](order19-third-spoke.txt) contained 40 pairs and 188 minimum-degree profiles.

### Reserving before covering the link

The [two reserved bases and six-color construction](ORDER19-RESERVE-FIRST.md) apply to all four degree-eight profiles above when the link has at most six edges. Two centers cover what remains after reservation, even if two centers did not cover the original link. Among the other ten vertices there is no independent five-set and no seven-set with two isolates.

At packing number 19 the new pivot rules out all such links with a vertex of internal degree one. Every isolated neighbor sees exactly nine of the ten outside vertices. At $(19,112,8)$ a link with at most six edges and no two-vertex cover forces $(15,101,3)$ with every other degree at least six. This is the same open target as in the corrected degree-ten reduction, with a weaker lower bound on the other degrees. No entire profile is deleted here.

### Two triangles with a common vertex

At $(19,111,8)$ and $(19,112,8)$ the [six-triangle reservation](ORDER19-TWO-TRIANGLES.md) now excludes **all** links with four through six edges, independently of $(15,101,3)$. The key lemma finds two triangles through a common neighbor and four disjoint pairs in any nine-vertex graph with at least 25 edges in which every eight vertices admit a perfect matching. Both profiles remain open with **seven through thirteen** link edges. At $(18,110,8)$ and $(18,111,8)$ the range is still four through thirteen. All four require matching number two.

### Three triangles in a degree-nine link

The [degree-nine pivot argument](ORDER19-THREE-CLIQUE-LINK.md) excludes a link consisting of three disjoint triangles at 111 and 112 edges with minimum degree at least nine. It also records the reductions available when descending from order 20 at packing number 19. In that setting all three profiles at 112 edges and the degree-six and degree-eight profiles at 111 edges are excluded. At 111 edges and minimum degree nine the link must have clique sizes $1+1+7$ or $1+3+5$. The direct inventory still includes all twelve degree profiles at packing number 19.

At minimum degree eight the [Tutte–Berge partition](ORDER19-THREE-CLIQUE-LINK.md#the-denser-links-at-degree-eight) confines the surviving links to three families. In particular every link with eleven through thirteen edges has a two-vertex cover.

### Clique components and a packing that avoids the minimum vertex

The [new pivot proofs](ORDER19-CLIQUE-COMPONENTS.md) exclude the degree-nine link $K_1\sqcup K_3\sqcup K_5$ at 111 and 112 edges. They exclude $2K_1\sqcup K_7$ when the nine vertices outside the closed neighborhood have independence number at most two. Consequently the descending induction from order 20 now also excludes minimum degree nine at 111 edges. This brings the number of exclusions conditional on order 20 to six. At 111 edges and minimum degree six, a maximum packing must avoid each degree-six vertex in a separate choice. The note also proves that every edge is internal in some optimum cut. At that stage all twelve direct profiles at packing number 19 remained in the inventory.

### Uniform clique restrictions

The [clique reservation proof](ORDER19-CLIQUE-RESTRICTIONS.md) shows that every remaining counterexample has clique number at most eleven, and at most ten when $r\le19$. The proof uses disjoint pairs in the leave of a twelve-clique packing and a path of three pairs in the leave of an eleven-clique packing. The restrictions apply directly at order 19 and leave the numerical inventory unchanged.

The [eleven-clique proof at packing number 20](ORDER19-ELEVEN-CLIQUE-R20.md) extends the clique-number bound of ten to all four profiles at 106 and 107 edges. It uses the four-cycle left by the clique packing and disjoint reservations at the outside vertices, including when the outside graph is triangle-free and has twelve edges. These structural exclusions retain all four numerical profiles.

### Complement matchings at 105 and 106 edges

The [separator argument](ORDER19-COMPLEMENT-LOWEST-PAIRS.md) forces a nine-edge matching in the complement at $(r,e,\delta)=(19,105,11)$ and $(20,106,11)$. At minimum degree ten the only exception at 105 edges has two universal vertices. At 106 edges there is also a three-singleton configuration with a degree-ten or degree-eleven separator and an explicit bound on its contacts. No numerical profile is removed.

The [anchor matchings](ORDER19-ANCHOR-MATCHINGS.md) exclude both universal-vertex branches and the three-singleton separator. Consequently the degree-ten profiles at $(19,105)$ and $(20,106)$ also require nine complement pairs. The direct packing uses four or five internal triangles and two eight-edge matchings in the two-anchor branches, or three seven-edge matchings in the three-anchor branch. The nine-pair cases remain open.

### Six exclusions by a gap in the degree sequence

The [degree argument](ORDER19-DEGREE-GAP.md) excludes minimum degree ten at $r=18$ for $109\le e\le112$ and at $r=19$ for $111\le e\le112$. This closes the pair $(18,112)$. It also resolves $(19,112,10)$ independently of $(15,101,3)$. The key step bounds ten-vertex links by 26 edges and uses a two-vertex cut switch to exclude seven independent neighbors. The same note shows that every degree-six vertex at $(19,111,6)$ has an independent neighborhood. That profile is still open.

### Comparing nine-vertex neighborhoods

The [nine-neighbor proof](ORDER19-NINE-NEIGHBORS.md) excludes minimum degree nine at packing number 19 with 111 or 112 edges. It compares the vertices missed by different members of an independent set and packs twenty triangles when three vertices share a neighborhood. At 111 edges the remaining minimum degrees are six and eight. At that stage only eight remained at 112 edges. Neither exclusion uses the result at order 20.

### Four exposed neighbors at 112 edges

At $(19,112,8)$, the [four-spoke cut](ORDER19-FOUR-EXPOSED.md) forces a cut of at least 68 edges in the graph without the pivot for **each** two-edge matching in the link. The four matched vertices are on one side and the four exposed vertices on the other. At least four link edges cross. This rules out every link supported on five vertices. It also excludes any matching with more than $e(X)-4$ edges induced by its endpoints. The remaining cases at that stage were links covered by two vertices or reduced to a triple and isolated vertices after deleting one vertex.

### Closing the last case at 112 edges

The [mixed cut](ORDER19-MIXED-PAIRS.md) separates the two reserved pairs by changing which four spokes are retained. In both remaining link families, Hall’s theorem forces a five-against-five split outside the closed neighborhood. The equality cases for three missing contacts contradict the edge count. This closes $(19,112,8)$ and hence the entire pair $(19,112)$. Together with the previous exclusions, the residual implication at order 19 holds whenever $e\ge112$.

### The four-spoke reduction at 111 edges

The [fourth missing contact](ORDER19-MIXED-111.md) links two families at $(19,111,8)$ to $(17,105,4)$. For either family, every indicated choice of pairs and spokes would give a graph of cost 35 with a unique degree-four vertex, all other degrees at least six, and each spoke internal in some optimal cut. The proof also gives a necessary packing condition for missing edges. Links supported on five vertices at 111 edges are outside this reduction. The profile count is unchanged.

## 3. Assembly

The following proof obligations remain.

1. At $(r,e)=(14,100)$, exclude the remaining high-cost no-double leaves with 58 edges and four vertices outside the pivot neighborhoods. The four-cycle remainder is closed for all three pivot sizes.
2. At the same pair, exclude the corresponding leaves with five outside vertices.
3. At $(14,101)$, exclude the remaining 59-edge leaves with four outside vertices. The four-cycle remainder is closed for all three pivot sizes.
4. At the same pair, exclude the corresponding leaves with five outside vertices.
5. For packing numbers 15 through 23, exclude the remaining profiles in the table. Each exclusion must cover every graph represented by the corresponding line of the refined list.
6. Assemble the maximum-packing and opening choices at packing number 14, check coverage of the full profile list, and replay the finite checks with their pinned inputs and hashes. This proves the statement for all $e-r\ge86$ at order 19.

The threshold of 50 for the full problem stays in force while the orders from 19 through 49 remain open.

The small-remainder checks can be reproduced with a C++20 compiler supporting the popcount builtins.

    c++ -std=c++20 -O3 -mpopcnt no-double-leave.cpp -o no-double-leave
    c++ -std=c++20 -O3 -mpopcnt one-opening-three.cpp -o one-opening-three
    for k in 1 2 3; do ./no-double-leave 19 58 14 "$k" || exit 1; done
    for k in 1 2 3; do ./no-double-leave 19 59 14 "$k" || exit 1; done
    for k in 1 2 3; do ./one-opening-three 19 60 14 "$k" || exit 1; done
