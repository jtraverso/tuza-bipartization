# Cut bounds from an independent set at order 19

Let $A$ be an independent set of size $a$ in $J$, let $W=V(J)\setminus A$, and write $w=|W|$, $e=e(J)$, and $d=\delta(J)$. Put $C=e(A,W)$ and $z=e-C$. The cross count lies in the interval
$$
\max\{ad,e-\tbinom w2\}\le C\le\min\{aw,e,2e-wd\}.
$$
The last bound follows from the degree sum on $W$.

Choose a uniform $t$-subset of $W$ to be one side of a cut and then place each vertex of $A$ on its cheaper side. For an edge of $J[W]$ the number of choices leaving it internal is
$$
q_t=\binom{w-2}{t-2}+\binom{w-2}{t}.
$$
For a vertex of $A$ of degree $k$, the sum of its internal contribution over the $\binom wt$ choices is
$$
F_t(k)=\sum_j \binom{k}{j}\binom{w-k}{t-j}\min(j,k-j).
$$
As usual, an out-of-range binomial coefficient is zero. Thus, if the degrees on $A$ are $k_1,\ldots,k_a$, there is a cut whose internal count is at most
$$
\frac{zq_t+\sum_{i=1}^a F_t(k_i)}{\binom wt}.
$$

The [integer verifier](check-order19-independence.cjs) computes the maximum possible sum of $F_t(k_i)$ over $d\le k_i\le w$ and $\sum_i k_i=C$. Its recurrence records the largest sum attainable with each partial degree total. For each possible $C$, it suffices to find one $t$ for which even this upper bound is strictly below $2r+1$. If that is true for every $C$, a counterexample of the given profile cannot have an independent set of size $a$.

On the [195 candidate profiles](order19-anchored.txt), the [output](order19-independence-caps.txt) gives 68 bounds strictly below eight. The bound is four for eight profiles, five for eight, six for nine, and seven for 43. The bound is four for every remaining profile with $r=24$. These restrictions can be combined with the existing bounds on induced subgraphs of the pivot neighborhoods. They leave the list of numerical profiles unchanged.

    node check-order19-independence.cjs


## Equality in the link deficiency

Suppose a vertex $v$ has a link $L=J[N(v)]$ with matching number $m$, and the known upper bound $A_0$ on $\alpha(J)$ satisfies $|N(v)|-2m=A_0$. Then $L$ is a disjoint union of exactly $A_0$ odd cliques.

Indeed, the Tutte–Berge formula gives a set $S\subseteq N(v)$ with $o(L-S)-|S|=A_0$, where $o$ counts the odd components. One vertex from each odd component is an independent set in $J$. Thus $o(L-S)\le A_0$, and $S$ is empty. There can be no even component and no odd component containing a nonadjacent pair, since either would enlarge the resulting independent set.

Every vertex outside $N[v]$ must therefore be adjacent to all vertices of at least one of these cliques. Otherwise one could choose a nonneighbor in every clique and add the outside vertex. Also, each clique has size at least $d-(19-1-d_J(v))$, since a vertex in it sees only its clique, the pivot, and vertices outside $N[v]$. For example, at a degree-ten vertex of a profile with $d=10$ and $\alpha(J)\le4$, a link matching of size three is impossible. The resulting four odd cliques would each have size at least three and could not fit in the ten-vertex link.
