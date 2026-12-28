# Seven triples and the parity of their contacts

**Proposition.** Let $J$ have order 19, $r\ge14$ edge-disjoint triangles in a maximum packing, $e(J)-r>85$, and $h=e(J)-3r\ge58$. Among maximum packings choose one maximizing the sum of squared degrees of the unused graph $H$. If this can be done with minimum unused degree at least five, then $b(J)\le2r$.

In particular this handles both $e(J)=100,101$ at $r=14$ under the degree hypothesis, with **no restriction on the number of vertices of degree five**. For the other direction, any counterexample to either profile would have a vertex of unused degree at most four in every such maximizing leave.

Use the [simultaneous opening theorem](WITNESSED-OPENINGS.md) with $k=5$. A remaining triangle has three disjoint neighborhoods in $H$. Each outside vertex sees at most one of its points. Its degrees are either $5,5,6$ with every outsider seeing it or $5,5,5$ with exactly one outsider missing it. Suppose there are seven remaining triangles and fix seven of them. Throughout, multiplicities count only these seven. All edges and degrees below refer to $H$ unless stated otherwise.

## 1. Repeated points have degree five and multiplicity two

Use the notation $A,B,Y,a,y$ of [the neighborhood estimate (1)](WITNESSED-OPENINGS.md#4-a-common-order-independent-estimate). If $v$ occurs at least three times, take three triangles through it. As in that estimate, the other four triangles each contain a pair in $Y$. Select one such pair from each. They are distinct. If they span at least five vertices, use five of those for $L$. Their degree sum is at most 30. At $a=5$ the bound gives
$$
 h\le5+6+3\cdot2+5\cdot2+30=57.
$$
If the four pairs span four vertices, at most two have degree six, since no selected pair can have two such endpoints and a star has at most three edges. Their sum is at most 22. Now
$$
 h\le5+6+3\cdot3+5\cdot3+22=57.
$$
Both bounds decrease at $a=6$. This excludes multiplicity three or more.

Suppose next that a vertex of degree six has multiplicity two. Take its two triangles, so $a=6$, $|B|=4$, and $y=8$. Each of the other five triangles uses at most one point of $A$ and at most one of $B$ by the same neighborhood argument. A triangle using both would require two disjoint sets of at least four neighbors each in $Y$, avoiding its own third point. This is impossible since $|Y|-1=7$. Select one pair in $Y$ per triangle. These five edges have maximum degree two, so they use at least five points. At least three points have degree five in $H$, since such points cover the five edges. If there are at least six points, take six, including three of degree five. Then
$$
 h\le6+2+2\cdot2+6\cdot2+33=57.
$$

Otherwise the five pairs form a pentagon on a set $L$ of five points. Put $C=Y\setminus L$. The bound becomes
$$
 h\le6+2+2\cdot3+18+27=59.
$$
In particular $e_H(L)+18-e_H(A\cup C)\le1$, since summing degrees over $L$ counts its internal edges twice. An edge of $C$ would cost six cross pairs to $A$ while $C$ has at most two edges. Thus $C$ is independent and at most one pair between $A,C$ is missing. Every vertex sees at most two points of $L$, by independence in the selected pentagon. Each point of $B$ therefore sees at least two of the three points of $C$, having at most one neighbor in $B$ and none in $A\cup\{v\}$.

If a point of $L$ sees two or more points of $C$, it can see neither $B$ nor $A$, by triangle-freeness. It has degree at most $3+1=4$. Thus each point of $L$ sees at most one point of $C$, at most two of $B$, and at most one of $L$. It must see $A$. Every edge to $C$ from $L$ now requires a missing pair from $C$ to $A$. At most one point of $C$ can have such a missing pair, and it sees at most two of $L$. If $e_H(L)=1$ there is no missing pair at all. Hence $e_H(C,L)+2e_H(L)\le2$, giving
$$
 25\le\sum_{z\in L}d(z)\le 6\cdot2+5\cdot2+2=24.
$$

## 2. A contact inequality with a parity charge

Write $D,S,Z$ for points of multiplicities two, one and zero. Let $x=|Z|$. Counting the 21 positions gives
$$
 |D|=x+2,\qquad p=|S|=17-2x,\qquad 0\le x\le8.
$$
Let $g$ count the degree-six points of $S$, and put $g_0=\min(7,p)$. Exactly $7-g$ outside incidences are missed, since each degree-six point occurs just once. Write $m_X$ for the misses by points of $X$. Let $q,\alpha$ denote the size and independence number of $H[Z]$, $L=e_H(S,Z)$, and $Y=e_H(S\cup D,Z)$, using $L,Y$ as numbers from here on.

The total degree on $S\cup D$ is $5(19-x)+g$. Subtracting this and $2q$ from $2h$ gives
$$
 21+5x-g-2q\le Y\le7x,\qquad m_Z=7x-2Y+L,\qquad L\le p\alpha.
$$
The middle identity counts two contacts per neighbor in $D$ and one per neighbor in $S$. In particular a point in $Z$ with an even number of neighbors in $S$ must miss at least one triple. We obtain
$$
 0\le m_Z+(p\alpha-L)+2(g_0-g)
 \le R:=p\alpha-42-3x+2g_0+4q. \tag{1}
$$
A point of $S$ has six other triples to see. Each neighbor outside $Z$ accounts for at most two of them. Similarly a point of $D$ has five other triples to see. Hence
$$
 m_S\ge 2L-4p-2g,\qquad
 m_{\{v\}}\ge 2d_Z(v)-5\quad(v\in D). \tag{2}
$$

## 3. The small remainder is forced to be bipartite

We have $q\le\lfloor x^2/4\rfloor$ by Mantel and $q\le\alpha(x-\alpha)$ by summing degrees off a maximum independent set. Indeed every neighborhood is independent. Equality in the latter bound forces the complement of the independent set to be independent too, with all cross pairs present.

Since $Y\le7x$, we need $x+q\ge7$, excluding $x\le3$. For $x=4$, $R=9\alpha-40+4q<0$ by the two bounds. For $5\le x\le7$ the quadratic $p\alpha-42-3x+2g_0+4\alpha(x-\alpha)$ must be nonnegative. Its integer intervals and the resulting bounds are
$$
\begin{array}{c|c|c|c}
 x&\alpha&q&R\\ \hline
 5&3,4&6,4&2,1\\
 6&3,4&9,8&1,2\\
 7&3,4&12,12&0,3
\end{array}
$$
Each unit lost in $q$ costs four, so equality $q=\alpha(x-\alpha)$ is forced throughout. This also excludes $\alpha=3$ at $x=7$ since the other part would be larger. At $x=5,6$ with $\alpha=4$, (1) gives $L\ge4p-R$. Then (2) gives $m_S\ge4p-2R-2g>7-g$.

The three possibilities left have parts of sizes $(3,2),(3,3),(4,3)$, respectively. Assign each point of $S$ to the part containing its neighbors in $Z$, breaking empty ties arbitrarily. Since $p$ is odd, one part receives an even number of points. At every vertex in that part there is either a missing adjacency to an assigned point or a miss by parity. The former counts against $p\alpha-L$, which also pays the size difference for each point assigned to the smaller part. Thus (1) costs at least the size of the even part. This excludes $x=6$. For $x=5,7$ equality is necessary. The even part must be the smaller part and receive no assignments. Every vertex there therefore has a miss. This uses the entire budget $R$, so $L=p\alpha$ and $g=g_0$. For $x=5$ there are no misses available. For $x=7$ we have $m_S\ge6$ by (2), with only four misses available.

Finally $x=8$ gives $p=1$. Each point of $Z$ sees at most three of $D$, so
$$
 60-2q\le Y\le24+\alpha.
$$
Thus $\alpha+2q\ge36$, forcing $\alpha=4$, $q=16$, $g=1$, $L=4$ and $Y=28$. Then $m_Z=4$, leaving just two misses. By (2) no point of $D$ sees four points of $Z$. The six triples wholly in $D$ each see at least seven points of $Z$, so each needs a point seeing three. At least three distinct points are needed, each costing a miss by (2). This is the final contradiction.

We have proved that at most six triangles remain. Their degree sums are at least 15. The [six-triangle cut lemma](SIX-REMAINING.md#4-four-monochromatic-triples-cannot-fit) and [the bound for five or fewer](SINGLE-RESERVES.md#4-five-remaining-triangles-suffice-from-order-19) give $b(J)\le2r$. $\square$
