# Excluding six remainder vertices at 58 edges

Let $P$ be a maximum packing of fourteen triangles in an order-19 graph. Let $H$ be its triangle-free leave, and suppose $e(H)=58$, $b(H)\ge8$, every edge degree sum of $H$ is at most 13, and every side in $P$ has at most one witness in $H$. We exclude all three [remaining degree types](ORDER19-TIGHT-CENTERS.md#excluding-the-eight-contact-profiles). This completes the degree-sum-13 part of the 58-edge no-double branch.

Use the notation $L,M,S$ for vertices of degrees at most five, six and seven, respectively. In these three types $S$ is independent with size seven and the other vertices all have degree at least four. The cut separating $S$ from the rest costs nine. Each low vertex has at least two neighbors in $S$, since moving a low vertex with at most one such neighbor to $S$ saves at least two. Two degree-five vertices with exactly two neighbors in $S$ must be adjacent in $H$, since moving a nonadjacent pair of them saves two.

Every packed triangle meets $L$. Indeed a nonlow triple has degree sum at least 18, whereas a packed triangle without a common witness has sum at most 17, and one with a common witness $w$ has sum at most $21-d_H(w)\le17$. A packed triangle with a single low vertex of degree five uses two vertices in $M$. It is tight in the [sense used for dominating pairs](ORDER19-TIGHT-CENTERS.md): a common witness would have degree four and at most one neighbor in $S$, which we just ruled out. No packed triangle has two high vertices, since it would have degree sum at least 18.

## Two tight pairs suffice in these degrees

Suppose two tight triangles meeting at $x$ supply pairs $W_1,W_2$, with $d_H(x)=4$ or 5. The exchange argument for dominating pairs gives a perfect matching in $H[W_1,W_2]$. Label the two vertices on each side of this matching so that its edges cross between the label classes. Every vertex outside the pairs and the closed neighborhood of $x$ must meet both pairs. Triangle-freeness implies that it sees both vertices of one label and neither of the other. A third edge between the pairs would exclude one of the two labels, making each vertex of the opposite label adjacent to all of these exterior vertices. There are nine or ten exterior vertices, whereas the maximum degree is seven. Thus the pairs have exactly the matching between them.

Consequently the bipartite structure from the earlier proof holds also for two pairs in this situation. In particular the two bases have no common witness. Outside the pairs and the closed neighborhood this follows from the label classes. A common witness in the neighborhood of $x$ would be a full witness of a tight triangle. Within the pairs this is excluded by the perfect matching. Hence exactly one neighbor of $x$ contacts each pair, and each vertex outside the pairs and the closed neighborhood has exactly two neighbors in the pairs.

## Degree-five centers have at most one tight triangle

Suppose $x\in L$ has degree five and two tight triangles with middle partners. Denote the four partners by $W$, the five neighbors of $x$ by $N$, and the remaining nine vertices by $U$. We have two edges in $H[W]$, eighteen from $W$ to $U$, two from $N$ to $W$, and five from $x$ to $N$. Thus $e_H(U)+e_H(N,U)=31$.

Write $h=|N\cap S|$. The high vertices of $N$ require at least $6h-2$ edges into $U$, since the total number of contacts from $N$ to $W$ is two. The $7-h$ high vertices of $U$ each have just two neighbors in $W$, and require another five in $U\cup N$. These are distinct edges, disjoint from the ones already counted, because $S$ is independent. The combined requirement is $33+h>31$. This contradiction proves the bound.

## A degree-four center in six packed triangles has at most one tight triangle

Let $x$ have degree four, take $k\ge6$ packed triangles through it, and let $p$ of them be tight. Each tight triangle uses one middle and one high partner. For $p\ge5$, the earlier bound $e(H)\le d_H(x)+p^2+\Delta(H)(19-1-d_H(x)-2p)$ is at most 57 for $5\le p\le7$. Thus only $2\le p\le4$ needs consideration.

Use the pair structure at $x$. Since high vertices form an independent set, all high partners occupy the same label class, denoted $A$. The other partners, of degree six, occupy class $B$. Let $U_A,U_B$ be the corresponding parts of the exterior set, and write $c=|N_H(x)\cap S|\ge2$. Every high partner has $p-1$ neighbors among the other partners and sees all of $U_B$. Every middle partner likewise sees all of $U_A$. Thus the numbers of contacts into $N_H(x)$ per partner on the two sides are constant nonnegative integers. These constants sum to one because there are exactly $p$ contacts in total.

* If the high partners receive those contacts, then both exterior parts have size $7-p$. The high vertices in $N_H(x)$ have no neighbors among the partners. They need $6c$ edges into $U=U_A\cup U_B$. There are $7-p+c$ nonhigh vertices in $U$. At most two vertices of $U$ are unused by the packing through $x$. Each used vertex has at most one neighbor in $N_H(x)$, by the one-witness condition on its side to $x$. Even allowing $c$ such neighbors at each unused vertex, there are at most $7-p+c+2(c-1)=5-p+3c<6c$ edges into $U$ from high neighbors of $x$.
* If the middle partners receive the contacts, then $|U_A|=6-p$ and $|U_B|=8-p$. Every additional packed triangle through $x$ uses one vertex from each exterior part, since two vertices on the same side share at least two witnesses among the partners. Hence all of $U_A$ is used and exactly two vertices of $U_B$ are unused. There are $7-p-c$ high exterior vertices, all in $U_A$ because the other side sees the high partners. The number of used nonhigh exterior vertices is therefore $5-p+c$. Including the two unused vertices and at most $p$ edges to the partners, the high neighbors of $x$ have at most $5+3c<6c$ edges outside the closed neighborhood of $x$. This is again too few.

## Excluding degrees $(4,4,5)$

Let $x,y$ have degree four and $z$ degree five. First suppose a degree-four center, say $x$, belongs to seven packed triangles. It uses every nonneighbor. Put $a=|N_H(x)\cap(L\setminus\{x\})|$ and $c=|N_H(x)\cap S|$. The $7-c$ high partners must lie in distinct triangles through $x$. At most $2-a$ are paired with another low vertex. The others produce tight triangles except for a possible one fully witnessed by $y$, which requires $xy\in E(H)$ and hence $a\ge1$.

If $a=0$, there are at least $5-c$ tight triangles. If $a\ge1$, there are at least $4+a-c\ge2$, since $c+a\le4$. The bound just proved forces $a=0$ and $c=4$. In particular $x$ has no middle neighbors. No single-low triangle through $z$ can then dominate $x$. All fourteen packed triangles must therefore meet $x$ or $y$. But $xy$ is nonadjacent in $H$ and is used by one of the seven triangles at $x$, so at most thirteen packed triangles can meet these two centers. This excludes saturation.

Each of $x,y$ is now in at most six packed triangles and $z$ contributes at most one avoiding both. This again gives at most thirteen.

## Excluding degrees $(4,5,5,5)$

Let $x$ have degree four. If $x$ belongs to seven packed triangles, it uses $7-c$ high partners. Writing $a=|N_H(x)\cap(L\setminus\{x\})|$, at most $3-a$ are paired with another low vertex. The remaining partners give tight triangles, since no vertex other than $x$ has degree four and hence no full witness is possible for degree sum 17. Thus $4+a-c\le1$, forcing $c\ge3+a$. Together with $a+c\le4$ this gives $a=0$ and at most one middle neighbor.

Regardless of saturation, at most one triangle through each degree-five center avoids all other low vertices, and at most three further triangles avoiding $x$ use two or more low vertices. Even seven triangles through $x$ yield at most thirteen overall.

## Excluding degrees $(5,5,5,5,5)$

There are at most five single-low triangles, so at least nine packed triangles use low pairs. This forces at most one edge in $H[L]$ and excludes any packed triangle with three low vertices, which would cost two extra low pairs. Mark each point of $S\cup M$ by its set of neighbors in $L$.

Suppose first that $H[L]$ has one edge. There are exactly five single-low triangles, and all nine low pairs outside $H$ are packed. Each of these pairs has at most one common neighbor, and the low edge has none. Across the fourteen marked points there are 23 contacts, so the total of $\binom{j}{2}$ over their mark sizes $j$ is at least nine. Equality is forced. Every point has a mark of size one or two, and there are exactly nine double marks. At least thirteen contacts go to $S$, since at most two lows have only two high neighbors. If there are at least fourteen, then at most two double marks are in $M$. The three low vertices isolated in $H[L]$ require two double-marked partners each, and the two endpoints of the low edge need at least one each. A double mark can serve at most three centers. This rules out fewer than three double marks in $M$.

There are therefore exactly three double marks in $M$. Each low vertex isolated in $H[L]$ requires two of those marks forming a matching covering the other four low vertices. Those three centers require three different matchings, so any two of the three marked pairs would have to be disjoint. Three disjoint pairs on five vertices are impossible.

Finally let $H[L]$ be independent. The 25 contacts distributed over fourteen points create at least eleven occurrences of low pairs. Thus the packing cannot use all ten low pairs. It uses exactly nine, the five single-low triangles all occur, and there is one unassigned pair $ab$.

For a high vertex with marked set $K$, it needs $7-|K|$ middle neighbors. Triangle-freeness implies $|\bigcup_{v\in K}N_H(v)\cap M|\le |K|$. The middle neighborhoods in this union are disjoint except possibly for $a,b$: any packed pair in $K$ already has the given high vertex as its one witness. Every low vertex has at least one middle neighbor by domination from the other single-low triangles. If a low vertex outside $\{a,b\}$ had at least two middle neighbors, every one of its high neighbors would have to see both $a,b$ to supply an overlap in that union. This gives two high witnesses of a packed low pair. Therefore each of the other three lows has exactly one middle neighbor. That middle vertex sees no other low: otherwise it could not serve as partner at the other low's tight triangle, leaving the first low undominated there. The three unique middle neighbors are distinct. The tight triangle at $a$ cannot dominate all three with its two middle partners. This last contradiction completes the proof.
