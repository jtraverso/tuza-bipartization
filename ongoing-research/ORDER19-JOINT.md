# Complement separators and joint reservations at order 19

Use the notation and standing hypotheses of the [degree-sum reduction](ORDER19-SPECTRUM.md). In particular $b(J)\ge2r+1$ in a putative counterexample, so every cut crosses at most $K=e-2r-1$ edges.

## The last pair at packing size 25

The preceding verifier left $(r,e)=(25,112)$ only at minimum degrees eight and eleven. We exclude both by the same argument.

If the complement $\overline J$ has a matching of size seven, using the seven nonadjacent pairs as color classes gives a proper coloring with at most twelve colors. Assign six of twelve colors uniformly to each side, allowing empty color classes. Every edge crosses with probability $36/66=6/11$. For $e=112$ the expected cut is greater than 61, contradicting $K=61$.

Thus $\nu_2(\overline J)\le6$. A Tutte–Berge separator $S$ of size $a\le6$ leaves at least $7+a$ odd components. Merge even components into odd groups and then merge triples of odd groups until there are exactly $7+a$ groups on $t=19-a$ vertices. Every pair between different groups is an edge of $J$. The largest group has size at most $13-2a$, and at least $1+2a$ groups are singletons, since the total excess over one per group is $12-2a$.

For $a=0$ and $a=1$ a group of size at least five by itself gives more than 61 crossing edges in $J-S$. If all groups have size at most three, at $a=0$ use two triples as one side of the cut. At $a=1$ use a triple and two singletons. For $a=2$, a group of size nine gives a cut of size 72. Otherwise combine a nonsingleton group of size at most seven with singletons to obtain a side of size eight. At $a=3$ likewise use a nonsingleton group and singletons to obtain a side of size eight. The resulting cuts have more than 61 edges.

For $a=4$ and $a=5$, use seven singletons as one side in $J-S$. This gives 56 and 49 crossing edges respectively. Assigning the vertices of $S$ to independent fair sides adds at least
$$
 \frac{a\delta(J)-\binom a2}{2}
$$
in expectation, because there are at least $a\delta(J)-\binom a2$ edges meeting $S$. With $\delta(J)\ge8$ the expected cuts exceed 61 in both cases.

Finally if $a=6$, all 13 groups are singletons, giving a $K_{13}$ in $J$. Label its vertices modulo 13 and use the translates of $\{0,1,4\}$ and $\{0,2,7\}$. The three unsigned differences up to sign in each set partition $\{1,\ldots,6\}$. Thus the 26 triangles have distinct edges, contradicting $r=25$. This settles the pair $(25,112)$.

The proof gives a general test. A matching of size $m$ in the complement gives an $(n-m)$-coloring. This bounds the size of that matching whenever the expected cut of a balanced random split of the colors exceeds $K$. If the matching has upper bound $m_0<\lfloor n/2\rfloor$, test the $n-2m_0+a$ odd groups left by a separator of size $a$. The corresponding complete join in $J$ gives both cuts and cliques. Cuts may be extended by random placement of the separator, and one vertex from each nonempty group gives a clique.

## One degree sum across the reservations

For a fixed pivot and a fixed maximum matching in its neighborhood, the exact degree-sum calculation can retain all possible support values on the neighborhood, not just a feasibility flag. For each size $j$ of the reservation, take the union of the support over admissible children. A single graph uses one neighborhood sum for every $j$, so intersect the resulting sets. The verifier computes support by splitting the sum on the neighbors and its required complement on the nonneighbors.

For the full reservation, process the odd groups before the separator. If a prefix of groups has $t$ vertices and at most $z$ internal edges, and its degree sum is $W$, then $W\le K+2z$. Randomly moving $j$ vertices of the $R=n-t$ outside vertices into this prefix gives the additional bound
$$
 A W\le K R(R-1)-De+(2A+D)z,\qquad
 A=(R-j)(R-1-2j),\quad D=2j(R-j),
$$
for $2j<R$. This follows because the outside edge count is $e-W+z$ and the crossing count is $W-2z$. Use these caps directly on the prefix sums. The final support also obeys the full link cap.

## Coloring with a reserved matching

For a pivot $v$ with neighborhood $X$ and nonneighbors $Y$, fix a maximum matching $M$ in $J[X]$. We may first reserve its $m$ triangles through $v$ and then color bases in $J[Y]$ using $X$ as the anchors. None of those triangles uses $v$ or a base of $M$. The calculation also works in the other direction. Extend $M$ to a perfect or near-perfect matching of $K_{|X|}$ and take it as one factor in a factorization. This is possible by relabeling any prescribed factor of a complete-graph factorization. No added pair belongs to $J[X]$, since both its ends were unmatched by the maximum matching. Assign the other factors randomly to anchors in $Y$, discarding unused factors or adding empty colors when necessary. The triangles from $M$ and the retained triangles with anchors in $Y$ have disjoint edges.

For clarity, let $a=|X|$, $b=|Y|$, and $D$ be the number of absent pairs between $X$ and $Y$. For each $u\in X$ let $p_u$ count its absent neighbors in $Y$ and let $h_u$ be its missing degree in $J[X]$. If the cut $X\mid Y\cup\{v\}$ costs $B+1+\sigma$, switching $u$ gives $h_u\ge(p_u+a-b-2-\sigma)_+$. The missing degree in $J[X]-M$ is an additional unit at each matched endpoint. Thus the correction terms in the cross-coloring count are bounded below by balanced integer sums, with the extra term
$$
 \sum_{u\text{ covered by }M}p_u\ge\max\{0,D-(a-2m)b\}.
$$
Count the reserved triangles, the retained mixed triangles, and separately the triangles in the two remaining induced graphs using Erdős–Goodman–Pósa. The verifier takes the best lower bound among these schedules and the unreserved schedules. This is a restriction on each candidate pair of internal edge counts, even when neither side is independent.

## Coverage and reproduction

At depth 19 the joint tests give the [54-pair output](order19-joint.txt). At the two selected pairs with packing size 25 and the two with packing size 14, repeat the same tests at depth 18. The [upper output](order19-child-high.txt) excludes $(25,113)$, and the [lower output](order19-child-low.txt) excludes minimum degree two at $(14,101)$. The complement separator proof above then excludes $(25,112)$, the last pair with packing size 25. In all, the [current list](order19-next.txt) contains 52 pairs and 256 minimum-degree profiles. The removed pairs since the 56-pair checkpoint are $(20,108)$, $(23,112)$, $(25,112)$ and $(25,113)$.

Run the [verifier](check_19_21.cjs) with BASE set to the [pinned input tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research). From this folder the commands are

```sh
node check_19_21.cjs "$BASE" --order19-joint
node check_19_21.cjs "$BASE" --order19-child-high
node check_19_21.cjs "$BASE" --order19-child-low
```

The joint degree tests and the complement separator proof do not enumerate graphs of order 19. Both pairs with packing size 14 remain open. The upper threshold of 50 is unchanged.
