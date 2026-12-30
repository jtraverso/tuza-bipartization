# Matching reserves in the complement at order 19

**Proposition.** If a graph $J$ on 19 vertices has 110 or 111 edges and minimum degree at least 11, then $b(J)\le48$. This excludes the minimum-degree-11 profiles at $(r,e)=(24,110)$ and $(24,111)$.

## Finding nine pairs in the complement

Suppose every cut in $J$ has at most 62 crossing edges. We prove that $H=\overline J$ contains a matching of size nine. Assume otherwise.

The Tutte–Berge formula gives a set $S$ of $s$ vertices such that $H-S$ has at least $s+3$ odd components. In particular $0\le s\le8$. Merge even components into odd components. If more than $s+3$ groups remain, merge three odd groups at a time. Parity guarantees that the final number of groups is $s+3$. Write their odd sizes as $p_1,\ldots,p_{s+3}$. They sum to $w=19-s$, and every pair of vertices in different groups is an edge of $J$.

Let $C$ be the largest value of $x(w-x)$ over the subset sums $x$ of the group sizes. Put the corresponding union on one side of a cut and its complement in $H-S$ on the other side. Assign the vertices of $S$ independently and uniformly to the two sides. The number of edges of $J$ meeting $S$ is at least $11s-\binom{s}{2}$, since summing degrees on $S$ counts its internal edges twice. The expected cut size is at least $C+(11s-\binom{s}{2})/2$. Consequently
$$
2C+11s-\binom{s}{2}\le 124.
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

Every row contradicts $e(H)\ge60$. The nine-edge matching in $H$ gives ten independent color classes of $J$, nine pairs and a singleton. Partitioning the classes uniformly into two groups of five makes each graph edge cross with probability $5/9$. At 110 edges, the expected number of crossings is $550/9>61$, giving the first case of the proposition.

## Application to 111 edges

Suppose $J$ has 111 edges and every cut has at most 62 crossing edges. For any proper coloring with at most ten classes, pad the list with empty classes up to ten. Let $d_i$ be the sum of the degrees in class $i$. For every five-class subset $U$, the crossing count has parity $\sum_{i\in U}d_i$ and is at most 62. The sum of the deficits from 62 over the $\binom{10}{5}=252$ subsets is
$$
252\left(62-\frac59\cdot111\right)=84.
$$
The number $t$ of odd $d_i$ is even. If $t$ is 2, 4, 6, 8, or 10, the number of subsets with odd crossing count is 140, 120, 132, 112, or 252, respectively. Each of those subsets contributes at least one to the deficit. Thus all $d_i$ must be even in every such coloring.

Use the nine matched pairs and the singleton. Write $d$ for the degree of the singleton and $D_i$ for the sum of the degrees of the vertices in pair $i$. Write $w$ for the number of edges between two classes with degree sums $D,D'$. A uniform five-against-five division, conditioned on separating those two classes, has expected crossing count
$$
\frac{444}{7}-\frac{D+D'-8w}{14}.
$$
Their mutual edges cross certainly, the edges from these classes to the other eight cross with probability $1/2$, and the edges among the other eight cross with probability $4/7$. If the two specified classes go on the same side, the corresponding probabilities are $0,5/8,15/28$, giving expectation $(3330+5(D+D'-8w))/56$. The two expectations are at most 62. Since $D+D'-8w$ is an even integer,
$$
20\le D+D'-8w\le28. \tag{1}
$$

Write $x_i$ for the number of edges from the singleton to pair $i$. Equation (1), $D_i\ge22$, and $d\ge12$ imply $x_i\in\{1,2\}$. Each $D_i$ is an even integer. If $d=16$, every $x_i$ must be two, giving $d=18$, a contradiction. Thus $d$ is 12, 14, or 18. The degree budget is
$$
\sum_i(D_i-22)=24-d.
$$
If $D_i\ge24$, (1) requires at least three edges from its class to each of the eight other pair classes. With $x_i=1$, its degree sum would then be at least 25, whereas (1) would give $D_i\le36-d\le24$. Hence $D_i\ge26$ and $x_i=2$. In particular, a class of degree sum 26 has exactly three edges to each other pair class.

A class of degree sum 28 needs at least two of its eight class-pair weights to be four, since it has two edges to the singleton. It cannot have weight four to a class of degree sum 22 by (1), or to a class of degree sum 26 by the preceding paragraph. Two further degree sums at least 28 would use 18 units of the degree budget, which is at most 12. This excludes degree sum 28. The singleton bound in (1) also gives $D_i\le44-d$.

At $d=18$, the budget is 6 and each $D_i\le26$, so it cannot be filled. At $d=14$, the budget is 10, and the only increments available are 4 and 8. At $d=12$, the budget is 12, and the increments are 4, 8, and 10. The only combinations are three increments of 4, or one each of 4 and 8. The latter puts a class of degree sum 26 and a class of degree sum 30 at weight three, contradicting the upper bound in (1). Six pairs therefore have degree sum 22, and three have degree sum 26.

The singleton uses two edges to each of the three degree-sum-26 classes and one to each of the six other classes. By (1), the edges between the latter six classes have weights two or three. Each has one edge to the singleton and nine edges to the three degree-sum-26 classes. Its weights to the other five low classes sum to 12. Thus the class pairs of weight three form a graph of degree two on six vertices. Choose two nonadjacent vertices of this graph. Put their two classes and all three degree-sum-26 classes on one side of a cut. The other side contains the singleton and the four remaining classes. The singleton contributes eight crossing edges. The three high classes contribute 36 edges to the four low classes opposite them. The two chosen low classes contribute $2\cdot2\cdot4+4=20$ edges to the other four low classes, since the two chosen vertices of the degree-two graph are nonadjacent. The cut has $8+36+20=64$ crossing edges, a contradiction.

This proves the 111-edge case of the proposition. The [integer verifier](verify-order19-complement.py) checks the partition bounds, parity counts, degree budgets, and cut arithmetic, and checks the resulting [profile list](order19-complement.txt) against its pinned input.

    python verify-order19-complement.py
