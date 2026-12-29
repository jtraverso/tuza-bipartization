# A pentagon in the high-cost leave

For a graph $F$, let $b(F)$ be the least number of internal edges in a vertex bipartition.

**Lemma.** Let $F$ be triangle-free of order $n\ge19$. If
$$
 e(F)\ge \left\lfloor\frac{(n-7)^2}{4}\right\rfloor+n+3
 \quad\text{and}\quad b(F)\ge8,
$$
then $F$ contains a cycle of length five.

**Proof.** Suppose that $F$ has no pentagon. It is nonbipartite since $b(F)\ge8$. On a shortest odd cycle of length $g\ge7$, the cycle has no chord. For any two neighbors on the cycle of an outside vertex, the odd arc between those neighbors must have length at least $g-2$. Thus their even arc has length two. No three vertices of the cycle are pairwise separated by an even arc of length two, so each outside vertex has at most two cycle neighbors. Mantel's theorem gives
$$
 e(F)\le 2n-g+\left\lfloor\frac{(n-g)^2}{4}\right\rfloor .
$$
If $g\ge9$, the right side is largest at $g=9$ and is four below the hypothesized lower bound. Thus $g=7$.

Delete the cycle and call the surviving graph $Q$, of order $s=n-7\ge12$. At most $7+2s$ edges were deleted, giving $e(Q)\ge\lfloor s^2/4\rfloor-s+3$. If $Q$ had an odd cycle, the same estimate with shortest odd cycle length at least seven would give $e(Q)\le2s-7+\lfloor(s-7)^2/4\rfloor$. The lower bound exceeds this by $s/2-2$ for even $s$ and by $(s-5)/2$ for odd $s$. Hence $Q$ is bipartite. It has at most one isolated vertex, since $\lfloor(s-2)^2/4\rfloor=\lfloor s^2/4\rfloor-s+1$.

Fix a bipartition of $Q$. The number of missing cross pairs is at most $s-3$. If nonisolated vertices $x,y$ on opposite sides have no path of length one or three between them, their neighborhood rectangle is empty. Counting its missing pairs and the missing pairs incident to either $x$ or $y$ gives at least
$$
 d_Q(x)d_Q(y)+s-d_Q(x)-d_Q(y)-1
 =s-2+(d_Q(x)-1)(d_Q(y)-1)\ge s-2.
$$
This is impossible. Every vertex of the seven-cycle therefore has its nonisolated neighbors in $Q$ all on one side. Otherwise a path of length one or three between two such neighbors would give a triangle or a pentagon in $F$.

Place each cycle vertex opposite its nonisolated neighbors in $Q$. If all cycle vertices go on one side, place the possible isolated vertex of $Q$ on the other side. There are then at most seven internal edges. If the cycle vertices occupy both sides, at least two cycle edges cross, and the possible isolated vertex can be placed at a cost of at most one internal edge, since it has at most two cycle neighbors. That cut has at most six internal edges. Both alternatives contradict $b(F)\ge8$. $\square$

At order 19 the threshold is 58. In particular this applies to every high-cost enlarged leave in the two cases with packing number 14, since their unused graphs start with 58 and 59 edges.

## A four- or five-vertex remainder at 62 edges

For the enlarged leaves with cost at least eight, the [previous check](ORDER19-TWO-PIVOTS.md) excluded sizes at least 63. At size 62 the maximum degree-sum edge gives a remainder of at most five vertices. The initial enumerator closed remainder sizes one, two, and three. The following additional cut test closes sizes four and five.

Fix a putative enlarged leave and let $\mathcal T$ be its list of admissible remaining triples. A cut of this leave costing $c$ can extend to a cut of the original graph costing at most $r+c+2m$, where $m$ is the number of monochromatic triples among the actual remaining packed triangles. Thus, for each cut of cost $c\le r$, the monochromatic portion of $\mathcal T$ must contain at least
$$
 \left\lfloor\frac{r-c}{2}\right\rfloor+1
$$
pairwise edge-disjoint triples. The new test checks this by the same finite packing routine used for the unrestricted list. It tries the cuts obtained by assigning the remainder vertices to either side of the two neighborhoods, and also the cuts obtained by moving a single neighborhood vertex after such an assignment. The test only uses actual cuts of the candidate and is valid in every order.

The [five comparisons](high19-r14-62.txt) are complete. Thus a counterexample with high-cost enlarged leave must have $f\le61$. At 100 edges this permits at most one strong opening. It also rules out any collection of additional [weak openings](FIVE-REMAINDER.md#reserving-a-matching-of-bases-with-only-two-witnesses) that would bring the size to at least 62 while preserving the two-side rule and leaving the untouched triples light in $H$.

To replay the layer, compile the [strengthened program](pairs19-r14.cpp) and run

```sh
c++ -std=c++20 -O3 -mpopcnt pairs19-r14.cpp -o pairs19-r14
./pairs19-r14 19 62 14
```

## The degree-sum reduction at 61 edges

For a triangle-free graph on 19 vertices with 61 edges and cut cost at least eight, a maximum degree-sum edge has degree sum at least 14. Indeed, if all edge degree sums are at most 13 then
$$
 \sum_v(d(v)-6)^2\le684-11\cdot61=13.
$$
A vertex of degree at least eight would have eight neighbors of degree at most five. The deviations $d(v)-6$ of the other eleven vertices would sum to at least 16, contradicting the displayed bound by Cauchy–Schwarz. Therefore the maximum degree is at most seven. At least eight vertices have degree seven, and they form an independent set under the edge degree-sum bound. Cutting them off crosses at least 56 edges and costs at most five. This contradiction proves the reduction to at most five remainder vertices at size 61.
