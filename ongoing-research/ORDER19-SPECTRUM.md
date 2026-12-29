# Joint degree sums at order 19

Work under the hypotheses and notation of the [previous order-19 reduction](ORDER19-REFINED.md). In particular $J$ has $n=19$ vertices, $e$ edges, triangle packing number at most $r$, and $b(J)\ge B+1$ with $B=2r$. Every cut has at most $K=e-B-1$ crossing edges. The new tests apply to the [63 pairs and 305 minimum-degree profiles](order19-current.txt) from the previous calculation. The mathematical restrictions below do not require enumerating graphs.

## One neighborhood sum for all reservations

Fix a pivot $v$ and a maximum matching $M$ in its neighborhood $X=N_J(v)$. Let $k=|X|$, $m=|M|$ and $Y=V(J)\setminus(X\cup\{v\})$. For each $0\le j\le m$ delete $v$ and $j$ edges from $M$. A surviving child at order $n-1$ prescribes a set of possible degree and neighborhood-matching types.

Relative to that submatching there are four groups. Their sizes are $|Y|$, $k-2m$, $2(m-j)$ and $2j$. The groups consist of nonneighbors, unmatched neighbors in $M$, endpoints of reserved edges not deleted from $M$, and endpoints of deleted matching edges. The latter two groups both consist of endpoints of the original matching. The original-to-child degree losses in the four groups are respectively $0,1,1,2$. The earlier matching-interval restrictions determine the allowed types in each group.

For a child the degree choices in a group are encoded by exact nonnegative integer sums. A choice carries two flags recording whether it realizes the required parent minimum degree and child minimum degree. Adding a degree adds its value to the sum and takes the union of its flags. The pivot contributes the parent flag if it is a minimum vertex. For the nonneighbors the degree sum must complement that on $X$ to $2e-k$. For every $j$, the verifier checks that at least one child supports the exact degree sum $2e-k$. It also enforces the upper bound on the neighborhood sum from the cut around $X$. This test retains exact sums and requires both flags in the same configuration.

## Where the unmatched neighbors can occur

Suppose $m<\lfloor k/2\rfloor$. A Tutte–Berge separator $S$ of size $a$ leaves $k-2m+a$ odd components. Fix the same maximum matching $M$. Each vertex of $S$ is matched to a different odd component. Otherwise more than $k-2m$ odd components would have no matching edge to $S$, each forcing an unmatched vertex. Thus each of the remaining $k-2m$ odd components contains one exposed vertex and no other vertex is exposed. Even components can be merged into one odd group for the upper bounds. They contribute no exposed vertices. The resulting odd groups have no edges between them.

In a group of size $p$ a vertex has at most $a+p-1$ neighbors inside $X$. A vertex of degree $\lambda$ in that group therefore sees at least
$$
 L=\max(0,\lambda-1-(a+p-1))
$$
vertices of $Y$. The cut $X\mid Y\cup\{v\}$ implies $e(J[X])+e(J[Y])\ge B+1$. If $\bar z$ bounds $e(J[X])$, then $J[Y]$ is missing at most $f=\binom{|Y|}{2}+\bar z-B-1$ pairs. On any $L$ neighbors in $Y$ there are at least $\binom L2-f$ edges. If $\lambda-1>|Y|$, one additional matching edge can use $v$ and a neighbor inside $X$. In the link of this group vertex this edge is disjoint from all edges in $Y$. A possible link matching number $m'$ must satisfy
$$
 m'\ge \varepsilon,\qquad \binom L2-U(L,m'-\varepsilon)\le f,\qquad
 \varepsilon=\mathbf 1_{\{\lambda-1>|Y|\}},
$$
where $U$ is the [matching edge bound](ORDERS19-21.md). This distinguishes the admissible degrees of covered and exposed vertices in each group.

For the full reservation $j=m$, the sum calculation processes the groups, using either no exposed vertex or one exposed vertex from each group. It counts exactly $k-2m$ exposed vertices and covers the entire separator.

## Result and reproduction

The [updated list](order19-spectrum.txt) retains 56 pairs and 282 minimum-degree profiles. The excluded pairs are
$$
\begin{array}{c|l}
r & e\\ \hline
19 & 107\\
20 & 109,\ 112\\
21 & 109,\ 110\\
22 & 111\\
25 & 114
\end{array}
$$
The previous 63-pair list provides a separate comparison. The new list is a subset of it, and is produced from the same historical inputs as the previous verifier. The two packing-size-14 pairs still survive.

Use Node.js with a checkout of the [pinned order-17 input tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research). Set BASE to that checkout's research directory. From this directory run

```sh
node check_19_21.cjs "$BASE" --order19-spectrum
```

The program compares the full output with the saved list. All possible degree sums are represented as integer bit sets. The earlier modes and the historical lists remain available.
