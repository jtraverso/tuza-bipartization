# Five monochromatic triangles in a cut at order 19

Let $J$ have 19 vertices, $e\in\{100,101\}$ edges, and triangle packing number 14. Choose a maximum packing minimizing the sum of the squares of unused degrees, and write $H$ for its triangle-free leave. Form $F$ by [opening the doubles](OPENING-TOGETHER.md), leaving one triangle in each partner pair, and allowing the [single openings](WITNESS-DEGREES.md). If $b(F)\le5$, then $b(J)\le28$.

## Selecting five triangles

On a minimum cut of $F$ of cost $c$, the restoration bound is $c+14+2m$, with $m$ the number of monochromatic remaining triangles. For a counterexample with $c\le5$, there must be at least five such triangles. Choose any five. The leave $H$ has 58 or 59 edges, so its crossing count is at least 53. If at least two of the chosen triangles lie on each side, the [two-center crossing bound](TWO-CENTER-BOUNDARY.md) gives at most 51. The cases left to check are therefore five triangles on one side or four on one side and one on the other.

Index the triangles on each side separately. A point of their union is recorded by the mask of its incident triangles. An unordered pair of triangle indices can occur together in at most one mask, since the triangles are edge-disjoint. Each index must occur in exactly three masks. Conversely every multiset of nonempty masks satisfying these conditions defines a family of edge-disjoint triples. Thus one can first choose the masks with two or more bits, using each pair at most once, then fill the remaining positions for each index with singleton masks. Relabel the triangle indices and choose the lexicographically least sorted list to identify isomorphic families.

The [independent catalogue checker](check_five_mono19.py) counts 56, 16, and 5 types for five, four, and three triangles on a side. There are 2 types for two triangles and 1 each for zero and one. It compares the full list of 82 types in [the input](five-mono.txt) against this construction. Only rows 0 through 71 are needed for the proof.

## Checking the two remaining distributions

The [C++ verifier](light19-five-r14.cpp) assigns crossing contacts row by row. Each of the prescribed triangles is light, so each base has at most two witnesses in $H$. If two different bases have witnesses, their witness sets consist of a single common vertex. These rules bound the number of contacts that can be added to a partially specified triple.

The sum of the missing-contact lower bounds over disjoint row sets is a lower bound for the total number of missing entries. The code uses multipliers in $\{0,1/2,1\}$ on the row sets of the incomplete triangles and keeps the sum of multipliers at most one on each row. The same contact bound applies to columns on the other side. For a given opposite triple every future row uses at least two missing contacts on average, except for at most two remaining extras in total. If the opposite side has two intersecting triples, their shared column is counted at most once per future row in the total. This is the only correction needed when combining those opposite-side bounds.

Rows with identical triangle membership may be sorted by crossing degree. Within that ordering, columns with identical membership and identical exposed prefixes may be ordered by the next bit. These relabelings preserve the existence of a completion.

For every crossing matrix with at least 53 edges the verifier extends $H$ to have 58 or 59 edges, with at most five internal edges. The internal candidates exclude any selected triangle edge and any pair already sharing a crossing neighbor. Completion keeps $H$ triangle-free. The minimum-square witness inequality
$$
d_H(w)\le d_H(x)+2
$$
holds whenever $w$ witnesses the base opposite $x$. It gives lower bounds on internal degrees during completion and is checked again at the completed leave. A minimum cut of $F$ also gives a necessary local bound on the internal degree in $H$: it cannot exceed the number of possible crossing neighbors in $F$ that avoid the $H$-neighborhoods of all internal neighbors in $H$. Finally the verifier tries all edge-disjoint extensions of the five triples to 14, using the same witness and degree tests for every additional triangle. An extension at this last step would be reported as `OPEN`. No such completion occurred in any of rows 0 through 71.

## Reproduction

From this directory run

```sh
python3 check_five_mono19.py
c++ -std=c++20 -O3 -mpopcnt light19-five-r14.cpp -o light19-five-r14
for row in $(seq 0 71); do ./light19-five-r14 19 "$row" || exit 1; done
```

The driver also accepts order 19 alone to check the full catalogue. The range 72 through 81 already follows from the two-center crossing bound.
