# What remains at order 19

The statement to close is $b(J)\le2r$ for every simple graph $J$ of order 19 with $e(J)-r\ge86$. Here $r=\nu_3(J)$ and $b(J)$ is the minimum number of internal edges of a cut. The [two-pivot list](order19-two-pivots.txt) gives every surviving necessary profile $(19,r,e,\delta(J))$. It contains **52 edge-count and packing pairs and 251 minimum-degree profiles**. Orders through 18 supply the smaller-order induction inputs. The order-19 result is independent of any assumed result at orders 20 through 49.

## 1. Packing number 14

These two pairs have an additional case analysis. The 17 degree profiles for them are still counted in the numerical list.

| Pair and subcase | Completed coverage | Remaining obligation |
| --- | --- | --- |
| $(14,100)$, 58 unused edges and no double | Low-cost cuts, maximum edge degree sum at most 13, and remainder sizes at most two for larger sums | Exclude high-cost leaves with three, four, or five vertices outside the two pivot neighborhoods |
| $(14,100)$, 60 edges after a compatible single opening | Maximum edge degree sum at most 13 for the refined packing choice, every high-cost leaf obeying the two-witness cap in $F$, and the inverse-opening rows with remainder sizes at most two | With maximum degree sum at least 14 and a side with three witnesses in $F$, exclude the inverse-opening cases with remainder sizes three through five |
| $(14,100)$, choice of opening | All low-cost cuts under the standard opening. All high-cost compatible enlargements with at least 62 edges | Connect the two choices outside their common cases. In particular, treat the low-cost cut of a compatible single opening when it retains the weak rectangle's exceptional double. For larger incompatible collections, find a compatible enlargement or a cut that meets the low-cost hypotheses |
| $(14,101)$, 59 unused edges and no double | Low-cost cuts, maximum edge degree sum at most 13, and remainder sizes at most two for larger sums | Exclude high-cost leaves with three, four, or five vertices outside the two pivot neighborhoods |
| $(14,101)$, at least one double | One compatible opening with 61 edges, at most two exceptional bases, all-strong exceptional collections, all-weak exceptional collections whose bases form a matching, and the mixed family below | Treat collections of at least three exceptional bases with intersecting weak bases, and mixed collections where some weak base and its witnesses lie in a five-clique of $J$. A successful choice must preserve the witness rule for the high-cost proof and remove the exceptional sides needed by the low-cost proof |

The sources are the [standard low-cost closure](ORDER19-100-RENEWABLE-BASES.md), the [compatible-opening proof](ORDER19-OPENING-BRIDGE.md), the [new degree argument at 60 edges](ORDER19-60-DEGREE-13.md), the [no-double degree bounds](ORDER19-NO-DOUBLES.md), and the [no-double proof at 58 edges and degree sum 13](ORDER19-SIX-REMAINDER.md). The [inverse-opening verifier](one-opening-three.cpp) uses the same necessary conditions at 60 and 61 edges. The 60-edge [replay](one-opening-three-60-small.txt) records its first two remainder sizes. The [no-double source](no-double-leave.cpp) and [replay](no-double-small.txt) treat the first two sizes at 58 and 59 edges. In all three checks, a remainder of size zero gives a bipartite graph.

At 101 edges, the [mixed opening lemma](FIVE-REMAINDER.md#reserving-a-matching-of-bases-with-only-two-witnesses) also covers a mixed set of exceptional bases if its weak bases form a matching and no weak base together with its two witnesses lies in a five-clique of $J$. Two weak exceptional bases cannot have all four unused cross edges, since that would make each the exact witness pair of the other with no extra common neighbor. Thus the lemma opens all exceptional bases simultaneously, up to nine if necessary. When all are opened, the low-cost proof applies, and the compatible high-cost checks apply as soon as at least two are opened. If nine are opened, the 77-edge enlargement uses the dense leave bound. This leaves only the mixed configurations listed in the table.

For the no-double replay, take an edge maximizing the sum of its endpoint degrees in the triangle-free leave. Its neighborhoods are disjoint independent sets. The source enumerates the triangle-free graph on their remainder, the independent sets of contacts into it, and missing pairs between the neighborhoods. It tests the high-cost condition on actual cuts and tests the necessary packing and witness conditions in the resulting leave. For these rows the number of candidates reaching the packing test is zero. The arbitrary original side with two witnesses is the definition of a double here. The same source cannot be used for that branch without changing its witness cap.

## 2. Packing numbers 15 through 24

The table lists all remaining pairs, also displaying the two packing-number-14 pairs so that the totals can be checked. For exact minimum degrees at each individual pair use the linked two-pivot list. An interval in the table includes both endpoints.

| $r$ | $e(J)$ | Pairs | Minimum-degree profiles |
|---:|---|---:|---:|
| 14 | 100, 101 | 2 | 17 |
| 15 | 101–104 | 4 | 31 |
| 16 | 102–107 | 6 | 44 |
| 17 | 103–110 | 8 | 47 |
| 18 | 104–112 | 9 | 39 |
| 19 | 105, 106, 108–113 | 8 | 21 |
| 20 | 106, 107, 113, 114 | 4 | 10 |
| 21 | 107, 108 | 2 | 8 |
| 22 | 108–110 | 3 | 11 |
| 23 | 109–111 | 3 | 11 |
| 24 | 110–112 | 3 | 12 |
| **Total** | | **52** | **251** |

The earlier degree and packing arguments exclude all packing numbers outside this table. For $r\ge15$, the remaining 50 pairs have 234 profiles. They still require a common structural exclusion, more individual certificates, or a combination. The [two-edge avoidance lemma](ORDER19-EDGE-RESERVES.md) applies to 17 of these 234 profiles and to eight of the packing-number-14 profiles. It supplies restrictions on remaining graphs without removing the profiles by itself.

## 3. Assembly

For a complete order-19 proof, account for every line of the two-pivot list with a proved exclusion. At packing number 14 also show that the chosen enlargement always belongs to a covered case, so that the conclusions about cuts of different costs apply to one choice of packing and opening. Then replay the finite checks, verify their inputs and hashes, and assemble the statement for all $e-r\ge86$. The threshold of 50 for the full problem stays in force while the orders from 19 through 49 remain open.

The small-remainder checks can be reproduced with a C++20 compiler supporting the popcount builtins.

    c++ -std=c++20 -O3 -mpopcnt no-double-leave.cpp -o no-double-leave
    c++ -std=c++20 -O3 -mpopcnt one-opening-three.cpp -o one-opening-three
    for f in 58 59; do for k in 1 2; do ./no-double-leave 19 "$f" 14 "$k" || exit 1; done; done
    for k in 1 2; do ./one-opening-three 19 60 14 "$k" || exit 1; done
