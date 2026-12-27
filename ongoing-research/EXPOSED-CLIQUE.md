# Two exposed vertices in a clique

Throughout, $H=\overline J$, $e=e(J)$ and $b$ is the minimum internal edge count of a cut. This note proves a cut theorem. It does not require a hypothesis on the triangle packing number.

**Theorem.** Let $J$ have order 18 with $e=98$ or $99$ and $\delta(J)\ge e-90$. Use either of the following partitions.

* A set $A$ of eight vertices and a clique $S$ of ten vertices.
* At $e=98$ only, a set $A$ of seven vertices, a clique $S$ of nine vertices and two further vertices nonadjacent to one another and complete to $S$ in $J$.

Suppose the bipartite graph of nonedges between $A$ and $S$ has the strict Hall property $|N_H(B)\cap S|\ge |B|+1$ for every nonempty $B\subseteq A$. Then $b(J)\le42$.

These are precisely the clique configurations needed below. The strict Hall condition holds for the Gallai–Edmonds separator when the odd components are the singletons in $S$. Indeed, a maximum matching assigns the members of $A$ to distinct odd components, and any specified singleton can be left uncovered. The two extra vertices in the second partition constitute an even component.

## 1. Which vertices may be exposed together?

Write $N(B)=N_H(B)\cap S$. Call $x,y\in S$ compatible if $A$ can be matched in $H$ to $S\setminus\{x,y\}$. By Hall's theorem a distinct pair fails exactly when it belongs to $N(B)$ for some nonempty $B$ with $|N(B)|=|B|+1$. Whenever two such neighborhoods meet, their union is again such a neighborhood. In fact the intersection has size at least $|B\cap B'|+1$ by strict Hall if $B\cap B'$ is nonempty, and by the assumed overlap otherwise. Subtraction gives the claim.

Thus the maximal such neighborhoods, together with uncovered singletons, partition $S$ into classes. Compatibility means belonging to different classes. Every class $X$ of size at least two has a witness $B$ of size $|X|-1$ with $N(B)=X$. There are at least two classes since $|S|=|A|+2$.

For $v\in S$ put $R_v=N_J(v)\cap A$, the **row** at $v$. Its degree is $9+a_v$, where $a_v=|R_v|$ in the first partition and $a_v=1+|R_v|$ in the second. Hence
$$
 \sum_{v\in S}a_v\le
 \begin{cases}
 42 & (|S|=10,\ e=98),\\
 36 & (|S|=10,\ e=99),\\
 41 & (|S|=9,\ e=98).
 \end{cases}
$$
For the first two bounds, at most $8(17-\delta)$ complement incidences lie on $A$ and all $153-e$ nonedges touch it. Thus $h=e(H[A])\le17,10$ respectively, and the crossing count is $e-45-28+h$. In the last case $h\le7\cdot9-55+1=9$. There are $22+1+h\le32$ edges from $A$ to the other eleven vertices.

We may assume no $v\in S$ is universal. Otherwise expose it and any compatible partner and apply the [universal vertex proof](CUT-SEPARATOR.md). At 99 edges we can also exclude degree 16. In that proof the unique nonneighbor is paired to a vertex of degree at least nine, so its pair sum is at least 18. The exposed sum is at least 25. Among the other seven pairs the lightest has sum at most $\lfloor(198-25-18)/7\rfloor=22$. The proof for an almost universal vertex applies to this pair: the degrees lie between nine and thirteen, so the loss sum is at most $48/5<16$. Only the availability of a light pair avoiding the unique nonneighbor was needed there. These matchings leave two vertices and are maximum since $S$ is independent in $H$ and has two more vertices than $A$; in the second partition the extra vertices have no $H$-edges to $S$.

## 2. A general two-vertex bound

The next argument works at any order. Suppose two adjacent vertices $x,y$ remain free, and the rest split into $2k$ independent blocks. Split the blocks uniformly into two groups of $k$, using signs $\epsilon_i$. Let $X,Y$ be the signed neighbor counts of $x,y$ on the blocks, and $D=d_J(x)+d_J(y)$. Optimizing the two placements gives the following lower bound on the maximum cut:
$$
 \frac{k(e+1-D)}{2k-1}+\frac D2+
 \frac12\,\mathbb E\max\{|X-Y|,\ |X+Y|-2\}. \tag{1}
$$
Every edge avoiding $x,y$ crosses with probability $k/(2k-1)$. Opposite placements give the contribution $D/2+|X-Y|/2$ including $xy$. Equal placements give $(D-2)/2+|X+Y|/2$. This proves (1). For an integer cut ceiling one can also charge the probability of parity disagreement as in [the parity inequality](CUT-PARITY.md).

Take a compatible pair, and use the eight matched nonedges (including the fixed even component if present) as blocks. Label them by their $A$ endpoints, with one spare label if needed. Since each free vertex sees the same baseline in each matched block, $X,Y$ are the signed sums of two sets of positions $U,V$. These are the two rows, with the spare position added to both in the second partition. Their sizes are $a=a_x\le b'=a_y$. Write
$$
 G=7\,\mathbb E\max\{|X-Y|,\ |X+Y|-2\}.
$$
A counterexample would have all cuts at most $C=e-43$. Formula (1) then implies
$$
 G\le a+b'-4\quad(e=98),\qquad
 G\le a+b'+2\quad(e=99). \tag{2}
$$
The mean deficit below $C$ is at most the difference between the right side and $G$, divided by 14.

For nested sets, the opposite-placement term alone gives $G\ge7g(b'-a)$, where [the balanced sum](FREE-PAIR.md) gives the values
$$
 7g(t)=0,7,6,9,36/5,9,6,7\qquad(t=0,\ldots,7).
$$
For incomparable sets, put $t=b'-a$. Balance away opposite pairs of coefficients $+1,-1$ in $Y-X$ until one minus and $t+1$ pluses remain. This cannot increase the absolute mean by convexity and symmetry. Conditioning on a plus at the minus coefficient gives
$$
 G\ge 8+t+14\,\mathbb E(2Z-t-2)_+ ,
$$
where $Z$ counts how many of the $t+1$ positive coefficients occur among three positions drawn from the remaining seven. Thus for $t=0,1,2,3,4,5$ the bounds are $8,11,54/5,63/5,12,13$. If $t=0$ and each set has at least two private positions, retaining two opposite pairs gives $G\ge56/5$: the absolute sum is four on 12 splits, two on 32 and zero on 26.

One useful consequence is the following. If every row compatible with a minimum row contains it and two compatible minimum rows are equal, then that row is empty. Every vertex is compatible with at least one of the two, so any common member of $A$ would have no nonneighbor in $S$, contrary to strict Hall.

## 3. The 98-edge bound

Choose a vertex of minimum $a\le4$. For every compatible vertex $b'\le7$. Incomparability is impossible since $a+b'-4\le7$ and the incomparable bound is at least eight (for $t\ge6$ the bound $8+t$ suffices). The nested bound in (2) rules out $a<2$, forces $b'=a$ at $a=2,3$, and at $a=4$ permits only $b'=4,6$. The minimum row is nonempty in each remaining case.

It remains to find a compatible minimum vertex at $a=4$. Otherwise all vertices outside the chosen class have $b'=6$. With ten vertices the total bound 42 allows at most one such vertex, so its row contains at least eight members by the class witness. With nine vertices the total bound 41 allows at most two, so the row contains at least six members and $b'\ge7$. Both are impossible. The preceding common-row argument completes the proof at 98 edges.

## 4. The 99-edge bound

Now $|S|=10$, the minimum $a$ is at most three and every $b'\le6$. For a compatible pair with the first row minimum, incomparability contradicts (2). Indeed for $a\le2$ the upper bound is at most $6+t$ and for $a=3$ it is $8+t$, where $0\le t\le3$. The only possible tie is $a=b'=3$ with one private position each. Here giving all four positions in the union the same sign makes the equal-side term strictly better, breaking the tie.

### Empty and three-element rows

If $a=0$, the nested bound leaves $b'=0,6$. Use opposite placements. The added contribution is odd in the first case. In the second case it is $12+|Y|/2$ with $|Y|/2$ indicating equal signs at the two positions outside $V$. Equivalently, the optimized cut is a constant 13 plus the cut on the eight blocks with one unit subtracted from the pair outside $V$. In both cases it is an odd constant plus an integral weighted cut. For clarity, at $b'=0$ the constant is nine. The mean deficit from 56 is $1/7$ in each case. But the weighted cut is even with probability at least $3/7$ by the balanced sign moments. This is impossible.

If $a=3$ then $b'=4$ is impossible. Indeed the opposite term yields seven, and on the event that the three common signs agree (probability $1/7$), the equal-side term improves by at least two, and by four with positive probability. This exceeds the allowed nine. A compatible equal minimum row is impossible by the common-row argument. Thus outside the chosen class every size is at least five. The degree total 36 allows at most three such vertices. The class therefore has at least seven members and all outside sizes are at least six by its witness. Since they are at most six the class must have exactly seven members. But $7\cdot3+3\cdot6>36$.

### Two-element rows

Suppose $a=2$. For $b'=3,5$ the nested bound is already $2+a+b'$ and equal placements improve it strictly. For three, align the three signs. For five, take both common signs plus and two of the three extra signs plus. For four the opposite term gives six. With probability $(3/7)(1-6/15)$ the two common signs agree and the other two are not both opposite them. This adds at least $14(3/7)(1-6/15)>2$ to the bound for $G$.

For $b'=6$, $Y$ is the negative of the sum on the two positions outside $V$. The opposite term gives $36/5$. The equal placement is strictly better exactly when $X=Y=2$ or $X=Y=-2$, with probability $12/70$, and gains two there. Thus $G=48/5$ and the mean deficit is at most $2/70$. Both free degrees are odd. On the opposite-placement events their signs multiply to $-1$. The product of signs at the blocks with odd original degree sum is $+1$ with probability at least $3/7$ by the sign moments. The cut is therefore odd with probability at least $3/7-12/70>2/70$, impossible.

This leaves only $b'=2$, which would give compatible equal nonempty minimum rows. This case is also impossible.

### One-element rows

Suppose $a=1$. The nested bound excludes $b'=2,4$. For six it attains the allowed nine. All opposite-optimized cuts would then equal 56. The degree-ten vertex has even degree and the degree-fifteen vertex has odd degree. The sign of the latter is determined up to a fixed sign by the majority on the three positions outside the five extra positions, because the eight signs sum to zero. A constant cut parity would force this majority to be a signed product of block signs. This is impossible: every product on a nonempty proper set of positions is either constant on the balanced slice or takes each value with probability at least $3/7$ by the sign moments. Yet the majority of three agrees with the negative product of its three signs except on the monochromatic triples of probability $1/7$. Multiplying the claimed identity by that negative product gives a contradiction.

Let $p_0$ denote the common position and $T$ the positions in $V\setminus U$. For $b'=3$ or 5, write $w_{ij}$ for the edge counts between the eight blocks. The opposite-optimized size is the cut on these weights plus $D/2+|\sum_{i\in T}\epsilon_i|/2$.

* At $b'=3$ all these cuts equal 56 by the mean. Subtract a unit from the pair $T$. This absorbs the nonconstant term, leaving constant balanced cuts with adjusted total $99-21-1=77$.
* At $b'=5$ the sum of deficits over the 70 balanced choices is four. Put $Z=\sum_{i\in T}\epsilon_i$. Pair each position in $T$ bijectively with one outside. In the sixteen choices assigning opposite signs within these pairs, sum deficits with signs given by the product on $T$. The quadratic terms vanish and $-|Z|/2$ contributes $-4+8=4$. Thus every positive deficit lies on these sixteen choices, for every bijection. Only the two choices with $|Z|=4$ meet this requirement. Each has deficit two by reversal. Replacing $|Z|/2$ by $Z^2/4$ therefore gives constant size 56. Subtracting a unit from every pair inside $T$ absorbs the variation since the cut on $T$ is $4-Z^2/4$. The adjusted total is $99-23-6=70$.

By the [additive-weight lemma](FREE-PAIR.md), the adjusted weights are $h_i+h_j$. All $h_i$ are integers or all are nonintegral half-integers. Write $D_i$ for the original degree sum in a block. It is at least 19 since each block has one member of $A$ of degree at least nine and a member of $S$ of degree at least ten.

For $b'=3$,
$$
 \sum h_i=11,\qquad D_i=6h_i+13+2\mathbf1_{\{i\in T\}}+2\mathbf1_{\{i=p_0\}}.
$$
Indeed the adjusted degree is $6h_i+11$, and one must restore the subtracted pair and the edges to the two exposed vertices. Half-integers would all be at least $3/2$. In the integral case all are at least one and pair sums are at most four, forcing three twos and five ones. The three twos cannot contain the pair $T$ since its original weight would exceed four. Put these three blocks and both exposed vertices together opposite the other five. If $z$ members of $T$ lie in the three blocks, the resulting size is at least
$$
 3\cdot11+2\cdot6+z(2-z)+10+2-z\ge57.
$$

For $b'=5$,
$$
 \sum h_i=10,\qquad D_i=6h_i+12+4\mathbf1_{\{i\in T\}}+2\mathbf1_{\{i=p_0\}}.
$$
Integral values are at least one, and at the three positions outside $T\cup\{p_0\}$ at least two, impossible. Half-integers are at least $1/2$, with this value possible only in $T$. Choose three positions avoiding $p_0$, let $H_0$ be their sum and $z$ the number in $T$. Put these blocks with the exposed vertices against the other five. The cut is
$$
 3\cdot10+2H_0+z(4-z)+10+6-z=46+2H_0+z(3-z).
$$
If any position in $T$ has value at least $3/2$, take it with two positions outside $T\cup\{p_0\}$. This gives at least 57. Otherwise the four positions outside $T$ sum to eight, and $h_{p_0}\le5/2$ since it has pair sum at most four with another of value at least $3/2$. The three outside $T\cup\{p_0\}$ give $H_0\ge11/2$, also sufficient.

Only $b'=1$ remains. This again contradicts the common-row argument. The proof of the theorem is complete.
