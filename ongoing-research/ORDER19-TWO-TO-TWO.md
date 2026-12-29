# Two monochromatic triangles on each side at order 19

Let $J$ have order 19, packing number 14, and 100 or 101 edges. Among its maximum packings choose one minimizing the sum of squared unused degrees. Write $H$ for its leave and obtain $F$ by the [partner and single openings](OPENING-TOGETHER.md). Suppose some minimum cut of $F$ costs at most seven and has at least two remaining monochromatic triangles on each side. Then $b(J)\le28$.

The [previous crossing bound](TWO-CENTER-BOUNDARY.md) already handles 101 edges. At 100 edges, any counterexample must have exactly 51 crossing and seven internal edges of $H$. By the [two-center reduction](TWO-CENTERS.md), two triangles chosen on each side meet at a center. Denote their five-point unions by $A,B$, and the sets of other points on those sides by $U,V$. After exchanging sides if necessary, $u=|U|\le v=|V|$ and $u+v=9$.

## Eight crossing budgets

Set $\ell=uv-e_H(U,V)$ and use the contact notation $a',b',p,q,i,j,S$ of the two-center argument, with primes on the two extra-contact counts to distinguish them from side sizes. At crossing count 51 we have
$$
 S=23-uv+\ell\le7,
$$
so $(u,v)$ is $(3,6)$ or $(4,5)$. The missing-entry budget is at most two in the first case and four in the second. The [structured enumeration](two-two-core-fast.cpp) checks these eight possibilities.

First choose the $A\times V$ and $U\times B$ contact matrices, ordering their outside-vertex masks. The two pairs of leaves and the two triangles through each center may be interchanged, so it is enough to use the lexicographically least outside contact list under these permutations. The opposite rectangle $U\times V$ and the middle rectangle $A\times B$ are still unspecified, so these relabelings impose no additional constraint on either. The two-side witness rule allows two distinct outside witnesses only on the same base. Two witnesses in $V$ for a base of $A$ would have a common neighbor in $U$ if $\ell<u$, which is forbidden by the partner rule. The transposed statement applies to two witnesses in $U$.

For these two outer contact lists the size of the central rectangle is fixed by the total crossing count. The verifier checks the two-side witness rule and the [contact inequalities](TWO-CENTERS.md#2-the-contact-budget). In particular, if $R=e_H(A,B)$ then
$$
 R\le14-a'-i,\qquad R\le14-b'-j,qquad
 S\le4+\min(b'-i,a'-j)-p-q .
$$
It also checks $2S\le4+a'+b'+2\epsilon-2p-2q$, with $\epsilon$ the indicator that the two centers are adjacent in $H$. These inequalities bound the two center rows and columns while the middle rectangle is constructed. Because the witness restrictions are necessary even on a partially exposed contact matrix, inconsistent partial assignments can be discarded.

## Bounding the seven internal edges

Two vertices on the same side cannot be joined in $H$ if they have a common crossing neighbor or are already paired in one of the four packed triangles. This bounds the candidates within $A$ and within $B$ directly. An internal edge from $A$ to $U$ requires an endpoint in $U$ that misses every neighbor of its other endpoint in $V$. For each row of $U$ and each possible set of missed $V$-entries, count compatible edges to $A$. A finite integer maximization over distributions of at most $\ell$ omissions gives an upper bound on all such edges. Apply the transposed calculation for edges from $B$ to $V$. These two maxima may use different distributions, so adding them is a valid upper bound.

There are no internal edges within $U$, since $\ell<v$. Within $V$ there are none for $\ell<u$. In the boundary $\ell=u$, the omissions must be concentrated in the two columns of any eligible pair, since those two columns must not share a neighbor in $U$. All eligible pairs are then incident to one column if there are at least two, so at most $v-1$ such edges are possible.

If the resulting upper bound is at least seven, enumerate the exact $\ell$ omissions. Repeated witnesses must have just the two endpoints of their common base as common neighbors in $H$. Finish with the seven internal edges, maintaining triangle-freeness and the [minimum-square witness bound](MINIMUM-ENERGY-CUT.md). A vertex with internal neighbors in $H$ must have at least as many crossing neighbors in $F$, by single-vertex optimality of the $F$ cut. Its possible crossing neighbors in $F$ cannot meet any of those internal neighbors in $H$, since $F$ is triangle-free. This gives a necessary test using only the completed $H$. The [eight completed comparisons](two-two-core-fast.txt) found no completion reaching the packing test.

## One-sided consequence of the same contact rule

For $k$ chosen monochromatic triples on one side of a cut, let $W$ be their union and let $\tau$ be the minimum vertex-cover size of the graph consisting of their triangle edges. At an opposite vertex, one can delete at most the total surplus $\sum_T(|N_H(z)\cap T|-1)_+$ of contacts in order to leave at most one contact on each selected triple. The surviving contacts on $W$ form an independent set of size at most $|W|-\tau$. Summing over opposite vertices and adding the contacts from outside $W$ gives the following bound on the crossing count, with $b$ the size of the opposite side:
$$
 X\le b(n-b-\tau)+2k.
$$
For $k=4$ and $\tau\ge6$, this is at most 50 when $n=19$. More generally, for $n\ge19$ it is strictly less than $\lfloor n(n-1)/4\rfloor-34$, by the two parity formulas for the floors. Thus this family of four-triangle configurations is excluded in every order $n\ge19$ whenever the crossing count reaches that lower bound. At order 19 the condition $\tau\ge6$ eliminates six of the sixteen one-sided incidence patterns in [the catalogue](four.txt).

## Reproduction

```sh
c++ -std=c++20 -O3 -mpopcnt two-two-core-fast.cpp -o two-two-core-fast
./two-two-core-fast
```

At packing size 14 the low-cost branch now requires all remaining monochromatic triangles to lie on one side. This uses the result above together with the previous [three-to-one check](ORDER19-THREE-TO-ONE.md) and [exclusion of larger distributions with one opposite triangle](PASCH-CUT.md). Both edge-count pairs still require the one-sided and high-cost branches.
