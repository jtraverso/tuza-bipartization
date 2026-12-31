# Opposite base reservations and the range of a minimum balanced cut

Suppose that $J$ has 19 vertices, 109 edges, two universal vertices $u,u'$, minimum degree ten, and maximum cut at most 62. Write $W=J-\{u,u'\}$. Thus $e(W)=74$, $\delta(W)\ge8$, and $\operatorname{MaxCut}(W)\le44$, since placing the universal vertices apart adds 18 crossing edges to every cut of $W$. Let $c$ denote the minimum number of edges crossing a partition of $W$ into sets $X,Y$ of sizes nine and eight.

**Proposition.** If $\nu_3(J)\le23$, then $31\le c\le36$.

The [earlier local packings](ORDER19-BALANCED-CLIQUE-RESERVES.md) give $c\ge30$. We first exclude equality, then give a separate upper bound on the minimum.

The subsequent [neighborhood argument](ORDER19-NEIGHBORHOOD-CUTS.md) improves the upper bound to 34 and gives additional restrictions at equality.

## Moving a single vertex

Suppose $c=30$. Let $a,b$ be the numbers of missing pairs inside $X,Y$, respectively. Write $\ell_v$ for missing degree within a side and $r_v$ for cross degree. Then
$$
a+b=20,\qquad r_x\ge\ell_x,\qquad r_y\ge 1+\ell_y,
\qquad 9\le a\le15.
$$
Moving $x$ alone to $Y$ still gives a balanced cut. Its change in size is $8-\ell_x-r_x\ge0$. Thus $\ell_x\le4$. If $\ell_x=4$, the new cut is also minimum and its nine-vertex side has $b+4=24-a$ holes. When $a\ge14$, the sum $2a>27$ guarantees such an $x$. This reduces 14 to 10 and 15 to 9.

The [ten- and eleven-hole cases](ORDER19-CUT30-A10.md) are closed. We treat 12 and 13 before 9. The swap bound
$$
r_x+\ell_x+r_y+\ell_y\le15+2\mathbf1_{xy\in E(W)}
$$
gives $7r_y+9\ell_y\le105-2a$ on summing over $x$. Hence $\ell_y\le4$ at 12 and 13, and $\ell_y\le5$ at 9.

At $a=9$, suppose some $y$ has $\ell_y=5$. Then $r_y=6$ and the sum bound is tight, so all nine swaps with $y$ preserve the minimum. The new number of holes in the nine-vertex side is
$$
a_x'=9+(8-\ell_x)-(6-\mathbf1_{xy\in E(W)})=11-\ell_x+\mathbf1_{xy\in E(W)}.
$$
Every $a_x'$ lies between 9 and 12, and their sum is $99-18+6=87>81$. A swap therefore gives 10, 11 or 12. This accounts for the missing-degree-five case before using the local checks with cap four.

## Reserving a base on each side

The first core consists of $X$ and the two universal vertices. The second consists of $Y$ and those vertices, omitting $uu'$. The cores have disjoint edge sets. At a target of $p$ triangles, a base is an internal edge of the side which a packing of size $p$ in its core can avoid. Each base may have its own witness packing.

| $a$ | Target on the first core, including a possible crossing triangle | Edges inside $Y$ | Target on the second core, including a possible crossing triangle |
|---:|---:|---:|---:|
| 12 | 13 | 20 | 11 |
| 13 | 12 | 21 | 12 |
| 9 | 15 | 17 | 9 |

For a target $p$ on the first side, use $p$ core triangles if possible. Otherwise let $D$ consist of bases reservable at $p-1$. A vertex $y$ seeing an edge of $D$ gives one crossing triangle and the required total. Three tests force such a vertex.

1. If $\alpha(D)\le3$, use $30>3|Y|$.
2. Otherwise let $T$ be the union of independent sets of $D$ of size at least four. If no vertex sees a base, at least $k=\lceil6/(\alpha(D)-3)\rceil$ vertices of $Y$ have at least four neighbors. Together they send at least $6+3k$ edges to $T$. The cut placing $T,u,u'$ together has size at least
$$
e_W(T,X\setminus T)+2(17-|T|)+\max\{6+3k,\sum_{x\in T}\ell_x\}.
$$
The test succeeds if this exceeds 62.
3. Suppose $S\subset X$ is an independent four-set fully joined to its complement in $X$, and at least four of the five outside vertices are joined to every vertex of $S$ in $D$. Put $t=e_W(S,Y)$ and $z=30-t$. Then $t\ge12$ by minimum degree. Placing $S,u,u'$ together gives a cut of size $46+t$. Moving any $y$ to that side gains at least $6-2d_W(y,S)$, so $2d_W(y,S)\ge t-10$. In particular every $y$ sees $S$. If no vertex sees a base of $D$, it can see at most one vertex outside $S$ in $X$. Thus $z\le8$. Summing the switch inequalities gives $6t\le80$, contradicting $t+z=30$. The [exact LP](certo_order19_four_set.py) has [optimum](certo_order19_four_set.cert.json) $64/3$.

Now remove from consideration the at most two crossing edges used so far. At least 28 remain. For a target $q$ on the second side use $q$ core triangles if possible. Otherwise let $F$ consist of bases reservable at $q-1$. If $\alpha(F)\le3$, the remaining $28>3|X|$ crossing edges force the second triangle.

The other successful test is a complete $3$-by-$5$ join in $F$. If no vertex of $X$ sees both parts through the remaining edges, place each vertex of $X$ opposite its remaining neighbors. Both parts receive edges, since every $y$ had at least one and at most two edges were used. This splits $X$ nontrivially. Its internal minimum degree is at least four, so a smaller part of size $s\in\{1,2,3,4\}$ sends at least $s(5-s)\ge4$ edges across. The cut of $W$ therefore has at least $15+28+4=47$ edges, contradicting 44. This produces a second crossing triangle disjoint from the first. Using the corresponding core packings gives $p+q=24$ triangles in every row.

## Local checks

Use the [generation and packing algorithms](ORDER19-BALANCED-CLIQUE-RESERVES.md#the-local-packing-checks) with the additional missing-degree cap four on each side. The first table counts isomorphism types. The second counts masks in nonincreasing degree order, which can include isomorphic copies.

| $a$ | Generated | Admissible | Direct | Independence | Support cut | Four-set |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | 5,995 | 2,723 | 2,721 | 2 | 0 | 0 |
| 13 | 10,120 | 3,129 | 3,129 | 0 | 0 | 0 |
| 9 | 771 | 610 | 79 | 467 | 60 | 4 |

| Edges inside $Y$ | Admissible | Direct | Independence | Complete join |
|---:|---:|---:|---:|---:|
| 20 | 10,193 | 6,357 | 3,836 | 0 |
| 21 | 3,616 | 315 | 3,300 | 1 |
| 17 | 37,701 | 37,692 | 0 | 9 |

## Upper bound from a matching

Take a maximum matching of $W$. If it had fewer than eight edges, two unmatched vertices would have degree sum at least 16. They are nonadjacent, and together send at most two edges to each matched pair, since three give an augmenting path. This is impossible. Call a vertex exposable if some eight-edge matching leaves it unmatched.

Assume $c\ge37$. Fix any such matching and its exposed vertex $v$ of degree $d$. Take four of the eight matched pairs uniformly as the smaller side. Edges between pairs cross with probability $4/7$ and edges at $v$ with probability $1/2$. The mean cut size is
$$
 \frac47(66-d)+\frac d2=\frac{528-d}{14}.
$$
The sum of the excesses above 37 over the 70 choices is $5(10-d)\le10$. Write $s_I$ for the number of neighbors of $v$ among the four pairs indexed by $I$. Complementary choices give cut sizes differing by $2s_I-d$. Their two nonnegative excesses sum to at least the absolute difference. Thus
$$
\sum_{|I|=4}|s_I-d/2|\le 5(10-d).
$$
If two matched pairs contain different numbers of neighbors of $v$, take any three of the other six pairs and append one or the other of these two. The two absolute deviations sum to at least one. The twenty choices give disjoint pairs of four-subsets, contradicting the bound ten. It follows that $8\mid d$ and $8\le d\le10$, hence $d=8$ and each pair has exactly one neighbor of $v$.

Replacing any matched pair by the edge from $v$ to its neighbor exposes the other endpoint. Thus every nonneighbor of an exposable vertex is exposable. If $h$ vertices are never exposed, they are adjacent to all $17-h$ exposable vertices, and $h\le8$. All exposable degrees are eight. Consequently
$$
12=2e(W)-17\cdot8 \ \ge\ h(9-h).
$$
For $2\le h\le7$ the right side is at least 14. For $h\le1$ the surplus is at most eight. For $h=8$ the complete join alone gives 72 crossing edges, exceeding 44. This proves $c\le36$.

## Reproduction

Compile the three C++20 programs as in the [ten-hole check](ORDER19-CUT30-A10.md#reproduction). Run the ten- and eleven-hole verifier there and the following checks. The [replay](order19-cut30-replay.txt) contains the six local reports. Certo verifies the four-set arithmetic independently.

~~~sh
./nine-hole-types 12 | ./check-nine-with-universal-edge 12 13 0 --opposite-bases
./check-eight-with-two-anchors 20 10 4 4 3 --opposite-bases
./nine-hole-types 13 | ./check-nine-with-universal-edge 13 12 0 --opposite-bases
./check-eight-with-two-anchors 21 11 4 4 3 --opposite-bases
./nine-hole-types 9 | ./check-nine-with-universal-edge 9 15 0 --opposite-bases
./check-eight-with-two-anchors 17 8 4 4 3 --opposite-bases
certo verify certo_order19_four_set.cert.json --spec certo_order19_four_set.py --obligation certo_order19_four_set.py --complete
~~~
