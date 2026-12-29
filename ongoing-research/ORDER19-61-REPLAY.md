# Closing the high-cost 61-edge enlargement

Let $J$ have order 19, 101 edges, and triangle packing number 14. Choose a maximum packing minimizing the sum of squared unused degrees. Write $H$ for its 59-edge triangle-free leave. Use the compatible opening from the [joint opening reduction](ORDER19-JOINT-OPENINGS.md). This section excludes its branch with one double opened and $b(F)\ge8$, where $F$ is the 61-edge enlargement.

Let $xy$ be the withheld base and $c$ the apex. The two released spokes are $cx,cy$. The 13 untouched triangles are independent triples in $F$ and satisfy its two-side witness rule. Their sides have at most three witnesses in $F$. In $H$ they have at most one witness per side, with the possible exception of the pair of witnesses of $xy$ when it has exactly two. The preceding reduction proves that if all 13 untouched triangles have at most two witnesses per side in $F$, the earlier 61-edge check applies. Otherwise an untouched triangle is $cvw$, where $cv$ has three witnesses in $F$, including $x,y$, and $w$ sees neither $x$ nor $y$ in $H$.

Choose an edge of maximum degree sum in $F$. Its endpoint neighborhoods are disjoint independent sets, and their complement is a remainder of at most five vertices by the [61-edge degree-sum bound](ORDER19-ODD-CYCLE.md#the-degree-sum-reduction-at-61-edges). The bipartite case with empty remainder has cost zero.

The [verifier](one-opening-three.cpp) enumerates the triangle-free graphs on each remainder, the independent contact sets of the vertices in the two endpoint neighborhoods, and the missing cross pairs. Equal contact sets may be ordered within each neighborhood. A cross pair must be missing when its endpoints share a neighbor in the remainder. The degree-sum condition on the chosen edge gives additional lower bounds on the number of missing pairs in each row and column. A graph is discarded if an actual cut, including the single-vertex moves tested in the code, costs at most seven.

The remaining checks use the following necessary conditions.

1. The list of possible untouched triangles is formed using the two-side rule and the three-witness cap. For a cut with cost $d$, the actual packing must include enough monochromatic untouched triangles that $14+d+2m>28$. Otherwise restoring the untouched triangles and the withheld base proves the desired cut bound.
2. Only inverse openings with the required three-witness side $cv$ are considered. The verifier deletes the spokes $cx,cy$, tests the cap in the resulting $H$, and checks that any witness $z$ on the opened base has $d_H(z)\le d_H(c)+2$. It also uses the [earlier 60-edge check](ORDER19-JOINT-OPENINGS.md#transferring-the-verified-60-edge-layer-to-61-edges) separately on each one-spoke deletion when the maximum edge degree sum of that deletion is at least 14.
3. After filtering the untouched triangles again in $H$, the verifier tests the cut bounds on this reduced list and looks for an edge-disjoint family of size 13 including a required three-witness triangle. Any surviving opening and family would stop the run with an `OPEN` report.

The [recorded output](one-opening-three-61.txt) has a completed pass for each of the five nonempty remainder sizes. To replay use a C++20 compiler and run

```sh
c++ -std=c++20 -O3 -mpopcnt one-opening-three.cpp -o one-opening-three
./one-opening-three 19 61 14
```

The verifier proves the high-cost exclusion for this enlargement choice. The low-cost checks using a different opening choice require the hypotheses stated in their own proofs.
