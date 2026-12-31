# The ten- and eleven-hole sides at 30 crossings

Let $J$ have 19 vertices, 109 edges, two universal vertices $u,u'$, and maximum cut at most 62. Suppose the graph $W=J-\{u,u'\}$ has minimum degree at least eight. We prove that if a minimum balanced cut $X\sqcup Y$ of $W$ has 30 crossing edges and $X$ has nine vertices and either ten or eleven missing pairs, then $J$ has a packing of 24 triangles. First take the ten-hole case, in which $Y$ has eight vertices, ten missing pairs, and 18 edges.

Write $\ell_v$ for the missing degree of a vertex on its own side and $r_v$ for its cross degree. For $x\in X$, $r_x\ge\ell_x$. For $y\in Y$, $r_y\ge1+\ell_y$. Swapping $x$ and $y$ in the minimum balanced cut gives
$$
r_x+r_y+\ell_x+\ell_y\le15+2\mathbf1_{xy\in E(W)}.
$$
Summing over $Y$ and over $X$, respectively, gives
$$
6r_x+8\ell_x\le70,\qquad 7r_y+9\ell_y\le85.
$$
In particular, the maximum missing degrees in $X$ and $Y$ are five and four. Let $q_x=\min\{8,\lfloor(70-8\ell_x)/6\rfloor\}$, an upper bound on $r_x$.

## Reducing the nine-vertex graph to two types

The earlier eighteen-edge check gives nine triangles on $Y\cup\{u,u'\}$ avoiding $uu'$. The sum of $1+\ell_y$ over vertices $y$ at which the spoke $uy$ cannot be reserved in this packing is at most nine. There are only two excess cross degrees on $Y$, so at least nineteen crossing edges meet a vertex of $Y$ with a reservable spoke. Call these edges usable.

Fifteen triangles on $X\cup\{u,u'\}$ suffice. Fourteen with one reserved spoke also suffice whenever the set $G$ of possible spoke endpoints receives more than eleven cross edges. We check this using
$$
e_W(G,Y)\ge\max\left\{\sum_{x\in G}\ell_x,\ 30-\sum_{x\notin G}q_x\right\}.
$$
An edge from $G$ is usable in that case and gives the additional triangle.

For an edge $xz$ of $W[X]$, test for every $w\in X$ whether a packing of thirteen triangles can avoid both $xz$ and $uw$. Charge $q_w$ if it cannot. If it can, charge one only when $w=x$ or $w=z$. Let $D$ be the graph on $X$ consisting of the edges $xz$ for which the total charge is less than nineteen. If some $y\in Y$ sees an edge $xz$ in $D$, the charge bound guarantees a usable edge $wv$ with a simultaneous reservation. The two crossing triangles are $xzy$ and $uwv$. The only possible common edge is $xy$ or $zy$, and the unit charges exclude both choices. Pack thirteen triangles on the first side avoiding $xz$ and $uw$, and nine on the second side avoiding $uv$ and $uu'$. This gives 24 triangles.

If $\alpha(D)\le3$, some $y$ sees an edge of $D$, as $30>3\cdot8$. Otherwise let $T$ be the union of the independent sets of size at least four in $D$, and put $\alpha=\alpha(D)$. If no $y$ sees a base in $D$, at least $k=\lceil6/(\alpha-3)\rceil$ vertices of $Y$ have four or more neighbors, and those vertices send at least $6+3k$ edges to $T$. Thus
$$
e_W(T,Y)\ge\max\left\{\sum_{x\in T}\ell_x,\ 6+3k\right\}.
$$
Add $e_W(T,X\setminus T)$ and $2(17-|T|)$ to this bound. If the result exceeds 62, the cut placing $T,u,u'$ together contradicts the maximum-cut cap.

The local checker reproduces the following counts on the 1,537 admissible types, generated from the 1,637 nine-vertex graphs with ten missing pairs.

| First applicable test on $X$ | Types |
|---|---:|
| Fifteen triangles | 19 |
| Fourteen triangles and a usable spoke | 315 |
| Two reservations and $\alpha(D)\le3$ | 1,139 |
| Two reservations and the cut comparison with $T$ | 62 |
| Remaining | 2 |

## The two remaining types

The missing-edge masks are 2197488 and 1075939184, in the lexicographic pair order on $0,\ldots,8$. In both, $S=\{1,2,3,4\}$ is independent and fully joined to $X\setminus S$. Put $t=e_W(S,Y)$. The cut placing $S,u,u'$ together crosses $46+t$ edges, so $t\le16$. Flipping a vertex $y\in Y$ changes its size by $d_W(y)-2d_W(y,S)-2$. The cap gives $2d_W(y,S)\ge t-10$. If $t\ge13$, every $y$ has at least two neighbors in $S$, forcing $t\ge16$. At $t=16$ every $y$ would have at least three, contradicting $t=16$. Thus $t\le12$. Each vertex of $S$ already has five neighbors in $X$ and needs at least three in $Y$, so $r_x=3$ for $x\in S$. Every $y\in Y$ has at least one neighbor in $S$.

Every edge between $S$ and $X\setminus S$ can be reserved by a thirteen-triangle packing on $X\cup\{u,u'\}$ in both types. Some vertex of $Y$ sees an edge between these sets. Otherwise every neighborhood in $X$ is confined to one side, and placing each vertex of $Y$ opposite its neighbors gives at least $20+30=50$ crossing edges in $W$. But placing the two universal vertices on opposite sides of any cut of $W$ adds 18, so $\operatorname{MaxCut}(W)\le44$. Therefore, if ten triangles can be packed on $Y\cup\{u,u'\}$ without $uu'$, a crossing triangle on a reserved base gives 24.

The eight-vertex checker enumerates the remaining local graphs. Grouping them up to isomorphism leaves ten types on $Y$. For each pair of remaining types of $X$ and $Y$, the formula has 72 variables for the cross edges. It requires 30 cross edges, the degree bounds above, $r_x=3$ for $x\in S$, and at least one neighbor in $S$ for each $y$. For each pair $xy$ the swap inequality can be written as a bound on the sum of the incidences in the row of $x$ and column of $y$, omitting $xy$ from both. No vertices or internal edges of either side are unknown in these formulas.

The local packers test which sets of one or two physical edges of the cores can be reserved. A crossing triangle can use a base within $X$, a base within $Y$, or one spoke in each core at a single universal vertex. Two crossing triangles are candidates only when their cross edges and all their reserved core edges are distinct. For each candidate pair whose reserved edges can be avoided in respective packings of thirteen and nine triangles, the formula forbids the simultaneous presence of all its cross edges. This is a necessary condition for a counterexample, since the two crossing triangles and the two local packings are edge-disjoint. The verifier also includes the clauses from a single crossing triangle and respective packing sizes fourteen and nine or thirteen and ten whenever the reserved edges allow them. All twenty formulas are unsatisfiable with independently checked DRAT traces.

## Eleven holes on the nine-vertex side

Now $Y$ has nine holes and nineteen edges. Its ten-triangle packing has bad capacity at most fourteen. With four excess cross degrees on $Y$, at most eighteen crossing edges lack a reservable spoke on that side. The swap bound gives $r_x\le\min\{8,\lfloor(72-8\ell_x)/6\rfloor\}$ and therefore $\ell_x\le5$.

Fourteen triangles on $X$ suffice. Otherwise the checker tests whether the endpoints that can reserve a spoke in a thirteen-triangle packing receive more than eighteen crossing edges, using the two bounds on $e_W(G,Y)$ with the new $q_x$. This permits a crossing triangle using one anchor. In the remaining types, use the graph $D$ of bases in $X$ reservable by a thirteen-triangle packing. If any neighborhood in $Y$ sees a base of $D$, we add one crossing triangle to the thirteen and ten local triangles. The same independence and cut comparisons from the ten-hole case force such a neighborhood. The local replay counts 2,966 admissible types, with 1,568 covered by fourteen triangles, 1,386 by a spoke reservation, six by the independence bound, and six by the cut comparison.

## Reproduction

Compile `nine-hole-types.cpp`, `check-nine-with-universal-edge.cpp`, and `check-eight-with-two-anchors.cpp` with a C++20 compiler and `-O3 -mpopcnt`. Use Python-SAT `1.9.dev15` and [DRAT-trim](https://github.com/marijnheule/drat-trim/blob/master/drat-trim.c), source blob `cf8a676ffcc7ef5a47124bbafc9b680a2df333e0`. Run

```sh
python verify-order19-cut30-a10.py --nine ./check-nine-with-universal-edge \
  --eight ./check-eight-with-two-anchors --types ./nine-hole-types --drat-trim ./drat-trim
```

The verifier regenerates the two bad-capacity bounds, the local classifications, and each DIMACS formula, checks the input and compressed proof hashes, and replays every proof. The [replay record](order19-cut30-a10-replay.txt) lists the local results and the twenty successful checks.
