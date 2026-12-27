# Two vertices placed after the cut

**Theorem.** Let $J$ have 18 vertices and minimum degree at least nine. Write $H=\overline J$.

1. If $J$ has 98 edges, then either it has a cut of size at least 56 or it contains 22 edge-disjoint triangles.
2. If $J$ has 99 edges and $H$ has a perfect matching, then $J$ has a cut of size at least 57.

In either setting $\nu_3(J)=21$ implies $b(J)\le42$. The proof uses no enumeration of graphs or earlier computational bounds. The key step is to allow two vertices to choose their sides after we have cut the other sixteen. In the one borderline configuration, a shortfall of four units over all balanced cuts forces an additive identity on the edge counts between pairs.

## A balanced sum

Choose uniformly four of eight positions. Let $\epsilon_i=1$ on the chosen positions and $-1$ elsewhere. For integers $a_i$ whose sum is congruent to $t$ modulo 8, $0\le t<8$, we have
$$
 \mathbb E\left|\sum_i\epsilon_i a_i\right|\ge g(t),\qquad
 g(t)=\frac{\sum_j |2j-t|\binom tj\binom{8-t}{4-j}}{\binom84}.
$$

Indeed, moving one unit from a largest entry to a smallest entry when they differ by at least two cannot increase the expectation. The new vector is a convex combination of the old vector and its transposition. The functional is convex and symmetric. The sum of squares decreases, so we reach a vector with entries differing by at most one. Subtracting a common integer leaves $t$ ones and $8-t$ zeros. Counting the selected ones gives the formula. In particular,
$$
 g(0)=0,\quad g(1)=1,\quad g(2)=8/7,\quad g(3)=9/7,\quad
 g(4)=36/35,\qquad g(8-t)=g(t)\quad(1\le t\le7).
$$
We also have $7g(t)\ge t$.

## A perfect matching

Write $e=e(J)$. Free a pair $x,y$ of minimum degree sum $D$ in a perfect matching of $H$. Put four of the other eight pairs on each side, uniformly. All edges among these sixteen vertices cross with probability $4/7$. Since $xy$ is absent from $J$, we can place the two free vertices independently. For each $z=x,y$, let $a_i$ count its nonneighbors in pair $i$. Its better placement contributes
$$
 d_J(z)/2+\tfrac12\left|\sum_i\epsilon_i a_i\right|
$$
crossing edges. The two sides have eight vertices each, and the $a_i$ sum to $16-d_J(z)$. Thus with $G=g(16-d_J(x))+g(16-d_J(y))$, the expected cut size is at least
$$
 \frac{4e}{7}-\frac{D-7G}{14}. \tag{1}
$$
The nine degree sums total $2e$, so $D\le22$. Both degrees lie between 9 and 13. When $D\le21$ we have $G\ge2$, and when $D=22$ we have $G>2$ since at least one degree is between 10 and 13. Hence $D-7G<8$. Formula (1) exceeds 55 at $e=98$ and 56 at $e=99$. Cuts have integral sizes.

## Eight matching edges

From now on $e=98$. Suppose $H$ has maximum matching size eight. Write $u,v$ for the two exposed vertices, with degrees $d\le d+t$ in $J$. They are adjacent in $J$. Set $U=2d+t$.

First suppose $U\le21$. Then $d\le10$ and $0\le t\le3$. Split the eight matched pairs as before. Put $u,v$ opposite one another, choosing the better orientation. The differences between their neighbor counts in each pair have sum $t$. Including the edge $uv$, the expected size is at least
$$
 \tfrac47(99-U)+1+\tfrac{U-2}{2}+\tfrac12 g(t)
 \ge \tfrac{396}{7}-\tfrac{2d}{14}>55 .
$$

Suppose $U\ge22$. Among the eight matched pairs, free one of minimum degree sum $D$. We have $8D\le196-U\le174$, so $D\le21$. In the remaining eight blocks include $\{u,v\}$ as a pair. Exactly one edge is now internal to a block. Thus the lower bound in (1) becomes
$$
 \frac{4\cdot97}{7}-\frac{D-7G}{14}. \tag{2}
$$
This exceeds 55 when $D-7G<6$. For degrees from 9 to 11 we have $7g(16-d_J(z))=d_J(z)-2$, giving $D-7G=4$. Since $D\le21$, the only remaining possibility is $d_J(x)=9$, $d_J(y)=12$.

## Rigidity when the free degrees are 9 and 12

Suppose every cut has size at most 55. Bound (2) is $55-4/70$. Each of the 70 choices of four blocks gives an optimized cut. Their total deficit from 55 is at most four.

The nonneighbor counts for $x$ must be seven ones and a zero. Those for $y$ must be four ones and four zeros. To see this, if a count is two, split all but one double entry into ones by the balancing operation above. For $x$ this leaves one two, five ones and two zeros. After subtracting one everywhere, the absolute signed sum is three when the sign at the double entry is opposite both signs at the zeros, an event of probability $2/7$. Otherwise it is one. Its expectation is $11/7$. For $y$ one two and two ones give expectation $12/7$, since the absolute value of $2\epsilon_i+\epsilon_j+\epsilon_k$ equals $2+\epsilon_i\epsilon_j+\epsilon_i\epsilon_k$. In either case half the improvement over $g$ exceeds $4/70$, a contradiction.

Let $p$ be the zero position for $x$, and $S$ the four positions containing one nonneighbor of $y$. Write $Z=\sum_{i\in S}\epsilon_i$. The optimized contributions of $x,y$ are $5$ and $6+|Z|/2$. Let $w_{ij}$ count edges of $J$ between blocks $i$ and $j$. The total of these weights is $98-21-1=76$.

Pair each member of $S$ bijectively with a member of its complement. Consider the sixteen choices that put opposite signs at the ends of each of these four pairs of positions. Sum the deficits with signs given by the product of the four signs on $S$. Every polynomial of degree at most two in the signs cancels, including the cut on the eight blocks. The contribution of $|Z|/2$ to the signed sum of cut sizes is $2\cdot2-8=-4$. Thus the signed sum of deficits is four. The total deficit over all 70 choices is at most four, so every positive deficit belongs to these sixteen choices. This holds for every bijection. Only the two choices with $|Z|=4$ belong to all such families, since any position in $S$ may be paired to any position outside it. By reversal, each of those two deficits is two.

Consequently replacing $|Z|/2$ by $Z^2/4$ makes every optimized expression equal to 55. The number of crossing pairs within $S$ is $4-Z^2/4$. Hence the weights
$$
 w'_{ij}=w_{ij}-\mathbf 1_{\{i,j\in S\}}
$$
have constant cut size 40 on every four-against-four split.

These weights must have the form $w'_{ij}=h_i+h_j$. Indeed, swapping $i,j$ on opposite sides shows that the sums of $w'_{ik}-w'_{jk}$ over any three of the other six positions and over their complement are equal. Comparing triples differing in one position shows that the difference is independent of $k$. Fixing position 1 gives $w'_{ik}=w'_{1k}+c_i$ for $i,k\ne1$ distinct. Symmetry makes $w'_{1i}-c_i$ a constant $2h_1$, and we can set $h_i=c_i+h_1$. Since all weights are integers, the $h_i$ are either all integers or all nonintegral half-integers. Also $7\sum_i h_i=76-6=70$.

Consider the seven ordinary matched blocks other than the released pair, excluding the block $\{u,v\}$. Write $D_i$ for their original degree sums. Summing the adjusted weights at $i$ gives $6h_i+10$. Restoring the three possible subtractions and counting the neighbors of $x,y$ gives
$$
 D_i=6h_i+13+2\mathbf 1_{\{i\in S\}}+\mathbf 1_{\{i=p\}} .
$$
Every $D_i\ge21$ by minimality of the released pair, while $\sum D_i=196-21-U\le153$.

* If the $h_i$ are integers, at least two of the seven positions lie outside $S\cup\{p\}$. Their sums are 1 modulo 6 and at least 25. Thus the total is at least $2\cdot25+5\cdot21=155$.
* Otherwise at least six sums are even, hence at least 22. At least two of these positions lie in $S$ and differ from $p$. Their sums are 0 modulo 6, hence at least 24. The total is at least $2\cdot24+4\cdot22+21=157$.

Both conclusions contradict the upper bound. This proves the cut assertion whenever $H$ has a matching of size eight.

## Smaller matchings

Suppose a maximum matching of $H$ misses at least four vertices. By the matching deficiency formula (also a consequence of the [Gallai–Edmonds theorem, Theorem 3.1 in Cheriyan](https://web.eecs.umich.edu/~pettie/matching/Cheriyan-matrix-mult-algs-for-Edmonds-Galai-decomp.pdf#page=7)), there is a set $A$ of size $a$ such that the number of odd components of $H-A$ equals $a$ plus the matching deficiency. This number is at least $a+4$. Thus $a\le7$. Put $m=18-a$.

If a union of components has size $y$, place it opposite all remaining components. All $y(m-y)$ pairs across are edges of $J$. Place $A$ by independent fair coins. At least $9a-\binom a2$ edges touch $A$, so the expected size is at least
$$
 y(m-y)+\tfrac12(9a-\tbinom a2).
$$

For $a\le3$ it suffices to find $4\le y\le m-4$, since the bound is then at least $56+a(3-a)/4$. If there is no such union, a component has size at least $m-3$. Otherwise all components have size at most three, and accumulating components until reaching four gives a union of size at most six. The large component leaves at most three vertices for at least $a+3$ other components. Thus $a=0$, with one component of size 15 and three isolated vertices in $H$.

The latter three vertices are universal in $J$. Removing them leaves 50 edges on 15 vertices. A maximum matching in $H$ misses exactly four vertices by the choice of $A$ realizing the deficiency, so there are seven pairs and one remaining vertex of degree $k\ge6$ in this graph of order 15. Put the three universal vertices with two uniformly chosen pairs on one side and all other vertices on the other side. The expected size is
$$
 33+(50-k)\tfrac{10}{21}+k\tfrac57
 =33+\tfrac{500+5k}{21}>55.
$$

For $a=4,5$ a union with $5\le y\le m-5$ exists. No component can have size greater than $m-5$, and if all have size at most four, accumulating components gives a union of size five to eight. The expectation is at least $5(13-a)+(9a-\binom a2)/2>55$.

For $a=6$, at most 48 edges of $H$ touch $A$ because $\Delta(H)\le8$. Its other twelve vertices lie in at least ten components and span at most three edges. This contradicts $e(H)=55$.

For $a=7$, the other eleven vertices form a clique in $J$. Every edge of $H$ touches $A$, and its degree sum on $A$ is at most 56. Thus at most one edge of $H$ lies inside $A$. The eleven-clique gives 17 edge-disjoint triangles. Indeed, split it into six and five vertices. Label the six by $\{\infty\}\cup\mathbb Z_5$. For each $i\in\mathbb Z_5$, use the matching $\{\infty i,(i-1)(i+1),(i-2)(i+2)\}$ with its own anchor among the five remaining vertices. These matchings partition the edges on the six vertices. Add two triangles inside the five sharing just one vertex. On $A$, the seven translates of $\{0,1,3\}$ modulo seven partition the edges of a complete graph into triangles, and at most one triangle is spoiled. We obtain at least $17+6=23$ triangles, as required.

## Consequence for the finite range

This removes the profiles $(r,e,\delta)=(21,98,9)$ and $(21,98,10)$ from the [earlier list](order18-higher.txt). At $(21,98,8)$ the minimum-degree assumption is still missing. At 99 edges, a counterexample in the list must have a complement without a perfect matching. The [updated list](order18-free-pair.txt) contains 68 profiles in 25 pairs. The theorem does not assume the pending 139 order-14 tests.
