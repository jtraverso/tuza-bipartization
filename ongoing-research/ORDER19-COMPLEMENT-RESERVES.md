# Matching reserves in the complement at order 19

**Proposition.** If a graph $J$ on 19 vertices has 110 edges and minimum degree at least 11, then $b(J)\le48$. This excludes the minimum-degree-11 profile at $(r,e)=(24,110)$.

Suppose all cuts in $J$ have at most 61 crossing edges. A matching of size nine in $H=\overline J$ would give ten independent color classes of $J$: nine pairs and a singleton. Partitioning the ten classes uniformly into two groups of five makes each edge cross with probability $5/9$. The expected number of crossings is $550/9>61$. Thus the matching number of $H$ is at most eight.

The Tutte–Berge formula gives a set $S$ of $s$ vertices such that $H-S$ has at least $s+3$ odd components. In particular $0\le s\le8$. Merge even components into odd components. If more than $s+3$ groups remain, merge three odd groups at a time. Parity guarantees that the final number of groups is $s+3$. Write their odd sizes as $p_1,\ldots,p_{s+3}$. They sum to $w=19-s$, and every pair of vertices in different groups is an edge of $J$.

Let $C$ be the largest value of $x(w-x)$ over the subset sums $x$ of the group sizes. Put the corresponding union on one side of a cut and its complement in $H-S$ on the other side. Assign the vertices of $S$ independently and uniformly to the two sides. The number of edges of $J$ meeting $S$ is at least $11s-\binom{s}{2}$, since summing degrees on $S$ counts its internal edges twice. The expected cut size is at least $C+(11s-\binom{s}{2})/2$. Consequently
$$
2C+11s-\binom{s}{2}\le 122.
$$

The complement has maximum degree at most seven. Its edges with an endpoint in $S$ number at most $7s$. Inside the $i$th group there are at most $\lfloor p_i\min(7,p_i-1)/2\rfloor$ edges. Also, vertices in that group have degree in $H$ at most $\min(7,p_i+s-1)$. These give two upper bounds on the same count:
$$
e(H)\le \min\left\{
7s+\sum_i\left\lfloor\frac{p_i\min(7,p_i-1)}2\right\rfloor,
\left\lfloor\frac{7s+\sum_i p_i\min(7,p_i+s-1)}2\right\rfloor
\right\}.
$$
The table lists all partitions surviving the cut inequality. It uses only odd integer partitions and their subset sums.

| $s$ | Group sizes | $C$ | Upper bound on $e(H)$ |
|---:|---|---:|---:|
| 0 | $1,1,17$ | 34 | 59 |
| 0 | $1,3,15$ | 60 | 55 |
| 1 | $1,1,1,15$ | 45 | 57 |
| 2–7 | None | | |
| 8 | Eleven singletons | 30 | 56 |

Every row contradicts $e(H)=61$. This proves the proposition. The [integer verifier](verify-order19-complement.py) reproduces the table and removes exactly one profile from the pinned 195-profile input. It uses no graph generation.

## Application to 111 edges

Suppose $J$ has 111 edges and every cut has at most 62 crossing edges. For any proper coloring with at most ten classes, pad the list with empty classes up to ten. Let $d_i$ be the sum of the degrees in class $i$. For every five-class subset $U$, the crossing count has parity $\sum_{i\in U}d_i$ and is at most 62. The sum of the deficits from 62 over the $\binom{10}{5}=252$ subsets is
$$
252\left(62-\frac59\cdot111\right)=84.
$$
The number $t$ of odd $d_i$ is even. If $t$ is 2, 4, 6, 8, or 10, the number of subsets with odd crossing count is 140, 120, 132, 112, or 252, respectively. Each of those subsets contributes at least one to the deficit. Thus all $d_i$ must be even in every such coloring.

In particular, if $J$ has an odd-degree vertex, then $\chi(J)\ge10$: a coloring with at most nine classes would allow the odd-degree vertex to form a new singleton class by itself. Any nine-edge matching in the complement must leave an even-degree vertex exposed and pair vertices whose degrees in $J$ have the same parity. These conditions apply to the 111-edge profile of minimum degree 11. Its exclusion remains open.

To reproduce the arithmetic and the [refined list](order19-complement.txt), run

    python verify-order19-complement.py
