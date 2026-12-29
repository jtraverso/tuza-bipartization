# Order 19 from degree bounds and independent sets

Let $J$ have 19 vertices, $e$ edges, packing number $r$, and minimum internal cut cost $b(J)$. We consider $e-r\ge86$ and $b(J)\ge2r+1$. Earlier results through order 18 and the [two excluded leave sizes](TWO-LAYERS-19.md) leave the profiles in [the finite window](FINITE-WINDOW.md). In particular $r\ge14$.

## A cut and packing inequality for an independent set

Let $I$ be an independent set of size $k$, and write $X=V(J)\setminus I$, $a=|X|$, and $z=e(J[X])$. Assume $K_a$ admits a proper edge coloring with at most $k$ colors. For each $u\in X$, write $m_u$ for the number of its missing neighbors in $I$ and $d_X(u)$ for its degree in $J[X]$. Let $D=\sum_{u\in X}m_u=z+ak-e$. Assign the colors uniformly to distinct vertices of $I$, adding unused colors if necessary. Keep the triangle on every edge of $J[X]$ whose assigned vertex sees both ends. The triangles are edge-disjoint because a color class is a matching. Therefore
$$
 kr\ \ge\ \sum_{uv\in E(J[X])}|N_I(u)\cap N_I(v)|
       \ \ge\ kz-\sum_{u\in X}m_u d_X(u).                         \tag{1}
$$
The cut $I\mid X$ has internal cost $z$. Set $s=z-2r-1\ge0$. Moving one $u$ into $I$ saves $d_X(u)$ internal edges and creates $k-m_u$, so
$$
 d_X(u)+m_u\le k+s.                                               \tag{2}
$$
This couples the loss in the coloring construction to a necessary cut condition. Neither argument needs an optimal choice of $I$.

### An independent set of size ten

Take $k=10$, so $a=9$. Coloring each pair by its sum modulo nine gives a proper edge coloring. We have $D\le z+4-r$ and $d_X(u)\le8$. Consequently (1) gives $10r\ge 10z-8(z+4-r)$, or $z\le r+16$. Combined with $z\ge2r+1$ and $r\ge14$, this leaves $(r,z)=(14,29),(14,30),(15,31)$.

* At $(14,29)$ we need $\sum m_ud_X(u)\ge150$. Since $D\le19$ and each degree is at most eight, $D=19$. But $s=0$ and (2) give
  $$
  \sum m_ud_X(u)\le 190-\sum m_u^2
            \le190-\lceil361/9\rceil=149 .
  $$
* At $(14,30)$ we need $\sum m_ud_X(u)\ge160$ and $D\le20$. Equality forces all misses to occur at vertices of degree eight. Each such vertex misses at most three points by (2), since $s=1$. The six missing edges in $J[X]$ meet at least four vertices, so at most five vertices have degree eight. This cannot account for 20 misses.
* At $(15,31)$ the same lower bound of 160 forces $D=20$ and all misses at vertices of degree eight. Here $s=0$, so even nine such vertices can account for at most 18 misses.

Thus $\alpha(J)\le9$ in any counterexample of order 19.

### When even nine is impossible

Take $k=9$ and $a=10$. A factorization of $K_{10}$ is obtained by labeling its vertices $\{\infty\}\cup\mathbb Z_9$ and assigning $\infty i$ and the pairs $\{i-j,i+j\}$, $1\le j\le4$, to color $i$. For $w\in I$ let $t_w$ count the missing neighbors of $w$ in $X$, and for $v\in X$ let $h_v=9-d_X(v)$. Using the same random assignment as in (1), the sum of the potential successful assignments over all pairs in $K_{10}$ is
$$
 9\binom{10}{2}-9D+\sum_{w\in I}\binom{t_w}{2}.
$$
Removing an absent core edge $uv$ subtracts $9-|M_u\cup M_v|$, where $M_v$ is the missing-neighbor set of $v$ in $I$. Since $|M_u\cup M_v|\ge (m_u+m_v)/2$, summing over the absent edges gives
$$
 18r\ \ge\ 18(e-90)+
    \sum_{w\in I} t_w(t_w-1)+\sum_{v\in X}m_vh_v .
$$
By (2), $h_v\ge(m_v-s)_+$. The functions $t(t-1)$ and $m(m-s)_+$ have nondecreasing successive differences on the nonnegative integers. For either function the sum at fixed total $D$ is minimized by entries differing by at most one, by transferring a unit from a larger to a smaller entry. These bounds and $D\le9(10-\delta(J))$ give exact numerical restrictions on a nine-vertex independent set. If they exclude every $z$ between $2r+1$ and 45, we may use $\alpha(J)\le8$.

## Applying a maximum degree ceiling to the order-18 induction

Use the [matching and degree constraints](ORDERS19-21.md) at every surviving packing size at order 19. Keep the original recursive child tests. In addition, try each possible maximum degree $\Delta$ of the parent. For any $t$ vertices their degree sum is at least
$$
 L_t=\max\{t\delta(J),\ 2e-(19-t)\Delta\}.
$$
Use $L_t$ in the fixed-set cut inequalities in place of $t\delta(J)$. Use also the lower bound on the induced edge count from $\alpha(J)\le8$ or $9$. For $t=q\alpha+s$, $0\le s<\alpha$, that bound is $\alpha\binom q2+sq$ by Turán's theorem on the complement.

In a neighborhood with matching number less than $\lfloor k/2\rfloor$, the odd-group argument gives a list of upper bounds on the induced edge counts of suitably chosen subsets. A list survives only if each upper bound is at least the corresponding required minimum. Among surviving lists take the largest upper bound at $t=k$ as an upper bound on the number of edges in the whole neighborhood. Hence the sum of degrees over that neighborhood is at most the cut ceiling plus twice that upper bound. If the matching number reaches $\lfloor k/2\rfloor$, the bound $\binom k2$ suffices. Iterate the tests with only degrees at most $\Delta$ and require both the prescribed minimum and maximum degrees to occur. Every test is necessary for the same graph at its actual maximum degree, so deleting a failing degree or matching type preserves all counterexamples.

## Excluding $r=25$, $e=111$ and minimum degree ten

The profile computation leaves only minimum degree ten at $(r,e)=(25,111)$. Suppose a graph with these parameters has $b(J)\ge51$, so every cut has at most 60 crossing edges. Before requiring that the minimum degree of each child actually occur, the degree and matching calculation at this profile gives the following list. The second entry is the matching number in a neighborhood of a vertex of the given degree.
$$
 (10,5),\ (12,6),\ (14,7),\ (16,8),\ (18,9).
$$
Choose a vertex $v$ of degree ten and reserve five triangles on a perfect matching of its neighborhood. For any cut of the remaining graph, the cost of returning $v$ and the five matching edges is at most nine. If the ten neighbors split five and five, at least one of the five matching edges crosses, so the contribution is at most $5+4$. Otherwise the cost at $v$ is at most four. The child has 96 edges, packing number at most 20, and $b\ge42$.

All parent degrees are even, and deleting $v$ and the matching lowers the degrees of its neighbors by two and keeps the other degrees. Therefore the child has only even degrees and minimum degree at least eight. Since $2\cdot96/18<11$ its minimum degree is eight or ten. The order-18 degree and matching verifier excludes each of those minima at $(e,r_{\text{upper}},b_{\text{lower}})=(96,20,42)$. A child with minimum degree nine would have passed the coarser test, but its minimum cannot occur.

The strengthened test makes the same requirement at every step. For each proposed child and every role (outside the neighborhood, unmatched neighbor, or matched neighbor), use the same permitted degree types as in the earlier induction. At least one nonempty role must permit a vertex whose degree after the deletion equals the proposed child minimum. Likewise the parent minimum must occur. This is a joint requirement on the choice of child even though the two minima can be witnessed by different vertices.

## Reproduction

Run the [exact integer verifier](check_19_21.cjs) with the [pinned order-17 input tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) and the option `--order19`. The normalized input digest in the program identifies the required small-order data. To replay the parity calculation separately, use `--order19-parity`. This checks the degree and matching list and the two excluded child minima.

The [current list](order19-current.txt) retains 63 pairs $(r,e)$ and 305 profiles $(r,e,\delta(J))$, from 80 pairs and 464 profiles. The following pairs have no surviving minimum degree.
$
\begin{array}{c|l}
r&e\\ \hline
18&113\\
19&114\\
20&110,111\\
21&111,112,113,114,115\\
22&112,113,114,115\\
23&113\\
24&113,114\\
25&111
\end{array}
$
Both pairs with $r=14$ remain in the list. The proof still requires a separate argument for the surviving profiles before the order-19 theorem can be stated.
