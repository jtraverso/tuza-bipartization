# Removing and restoring blocks

Let $J$ be a minimum-order counterexample. Fix a maximum packing with leave $S$, write $\rho_v=d_S(v)$, and use $m=e-r$. For a block $X$ of size $s$ let $e_X,C_X$ be its edge count and maximum cut. Let $p_i$ count packed triangles with $i$ vertices in $X$, and $L=\sum_{v\in X}d(v)-e_X$. The following two inequalities cannot hold together
$$
 L-p_2-p_3\le m-T_{n-s}-1,\qquad
 \left\lfloor\frac{\sum_{v\in X}\rho_v}{2}\right\rfloor+p_3\le C_X. \tag{1}
$$
Remove $X$ and the opposite sides of the $p_1$ triangles. The remaining graph $H$ has packing number exactly $p_0$ by extension, so
$$
 e(H)-r(H)=m-L+p_2+p_3.
$$
Apply minimality and restore the $p_1$ sides. Choose the cheaper orientation of a maximum cut of $J[X]$. The boundary contains $2p_1+2p_2+e_S(X,\bar X)$ edges. Thus
$$
 b(J)-2r \le e_X-C_X-p_2-2p_3+
 \left\lfloor e_S(X,\bar X)/2\right\rfloor
 =\left\lfloor\frac{\sum_{v\in X}\rho_v}{2}\right\rfloor+p_3-C_X.
$$
This contradicts a counterexample under the two stated inequalities.

## Guaranteed triangles in an extension

Suppose $s$ new vertices form a clique and each sees at least $t$ vertices of a fixed core of order $h$. Pair each new edge with a common core neighbor, using distinct neighbors. At least the following many pairs can be matched
$$
 P=\min\left\{\binom s2,\ \min_{2\le w\le s}
 \left[\sum_{j=0}^{w-1}\binom{\lfloor(s+j)/w\rfloor}{2}
 +\max\left(0,\left\lceil\frac{wt-h}{w-1}\right\rceil\right)\right]\right\}.
$$
Take zero at $s=1$. For any nonempty set of requested pairs with clique number $w$, Turán bounds the pairs outside that set by the first sum from below. A $w$-clique sends at least $wt$ incidences to the core. Each core vertex outside the union of the lists receives at most one. The others receive at most $w$. This proves the second summand. Hall's deficiency formula gives the minimum, including the empty set.

Alternatively each list has size at least $c=\max(0,2t-h)$. A matching works for $c\ge1$, a spanning path for $c\ge2$, and greedy edge coloring works for all pairs if $c\ge2s-3$. Nonincident pairs may reuse a neighbor. Inside the clique alone one triangle fits at size three and two at size five. Take the largest guarantee for the same block. Only edge-disjoint blocks can have their guarantees added.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/BLOQUES.md)
