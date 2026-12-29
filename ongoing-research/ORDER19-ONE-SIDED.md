# One-sided minimum cuts at 101 edges

Let $J$ have order 19, 101 edges, and triangle packing number 14. Choose a maximum packing minimizing the sum of squared unused degrees. Use the [standard opening](OPENING-TOGETHER.md) of the doubles, leaving one in every partner pair, with the [allowed single openings](WITNESS-DEGREES.md). Let $H$ be the 59-edge triangle-free leave before opening and $F$ the enlarged leave. This section proves $b(J)\le28$ if a minimum cut of $F$ costs at most seven and all monochromatic untouched triangles lie on one side.

If the cut costs $c$ and there are $m$ monochromatic untouched triangles, the restoration bound is $14+c+2m$. A counterexample therefore has at least four monochromatic untouched triangles. If they all share a vertex, the [center exchange](CENTER-EXCHANGE.md) already gives the desired cut. Otherwise four can be chosen with empty total intersection. In fact a disjoint pair suffices after adding two others. For an intersecting pair, its shared vertex is unique, so first add a triangle avoiding it and then any fourth. The [catalogue checker](check_five_mono19.py) generates the 16 four-triangle types by recording the triangles incident with each vertex, up to relabeling the triangles. In [the input](four.txt), indices 0 through 14 are the types with empty total intersection. Index 15 has a common center.

There must be at least 52 crossing edges of $H$. The [integer verifier](one-side-symmetry.cpp) enumerates contact columns into the union of the four selected triples. For a triple, a contact column contributes at most one of the following witness events: the first witness on one base, a second witness on that same base, or one common witness on all bases. The two-side rule and the two-witness cap allow no further events once a second witness or a common witness has occurred. The code stores the five resulting states and uses a dynamic program to bound the maximum number of contacts in the unfilled columns.

Two witnesses on one base of a selected triple are possible only for a retained partner triangle. The two witness vertices then have exactly the base endpoints as common neighbors in $H$. The verifier checks this equality on the support of the selected triples and requires that every row outside the support omit at least one of the two corresponding columns. This is the reason the verifier requires the stated opening choice.

The remaining rectangle is filled by its omitted entries. Rows outside the selected support may be ordered by their omission counts. Columns with equal exposed prefixes may be ordered by their next bit. The source also discards a prefix if a relabeling of the selected union gives a smaller sorted prefix. This is safe since the first columns of the sorted complete image cannot exceed the sorted prefix of that image.

For every crossing matrix the verifier looks for a triangle-free completion of the required size. An internal edge is possible only between vertices with no common crossing neighbor. This also bounds the number of internal edges before completing the rectangle. For example, if the number of omissions in the outside rectangle is exactly the number of its rows, a compatible pair of columns must account for every omission. Two disjoint such pairs are impossible. The triangle-free graph of internal edges on that side is therefore a star, with the same bound also valid for zero or one edge. The code applies this test when that number of rows is positive.

For each completion, the minimum cut gives the local degree constraint and the minimum squared-degree choice gives $d_H(w)\le d_H(x)+2$ when $w$ witnesses the base opposite $x$. The four triples are extended to an edge-disjoint packing of size 14. A pair of packed triangles is rejected only when the verifier finds three edge-disjoint replacements using the two triangles and edges of $H$. On a full packing the verifier constructs $J$ and either finds 15 edge-disjoint triangles or checks all cuts until it finds one of cost at most 28. A graph that passes all filters and fails both tests would stop the run with an `OPEN` report.

The [recorded run](one-side-symmetry-101.txt) passed all 15 types. To replay:

```sh
python3 check_five_mono19.py
c++ -std=c++20 -O3 -mpopcnt one-side-symmetry.cpp -o one-side-symmetry
./one-side-symmetry 101 < four.txt
```

For 100 edges the [replay prefix](one-side-symmetry-100-prefix.txt) covers indices 0 through 13 and side sizes through ten at index 14. The [switching analysis](ORDER19-100-SWITCH.md) reduces the remaining part of index 14. The [renewable-base argument](ORDER19-100-RENEWABLE-BASES.md) closes the last 100-edge unilateral pattern.
