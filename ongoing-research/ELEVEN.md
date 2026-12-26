# Degree balance, four light triangles, and pentagon cuts

Let $J$ have order $n$ and $e$ edges. Write $r$ for the maximum size of an edge-disjoint triangle packing, and $b(J)$ for the minimum number of internal edges over all bipartitions. Put
$$
 T=\lfloor n(n-1)/4\rfloor,\qquad Q_i=\lfloor(n-i)^2/4\rfloor,\qquad h=e-3r.
$$

**Theorem.** Suppose $e-r\ge T+1$. For $18\le n\le21$ and for $n\ge26$,
$$
 h\ge T-21\quad\Longrightarrow\quad b(J)\le2r.
$$
In particular, the implication holds for $r\le11$ in these ranges since $h\ge T+1-2r$. The proof below uses exact integer enumeration at orders 18–21 and a direct argument from order 26. It strengthens the [previous bound](FIVE-RESERVES.md) by two free edges at 18–21 and from 27 onward. Order 26 is an additional case.

## Choosing the packing before making reservations

At 18–21 and from 27 onward the previous result lets us assume $r\ge11$ and $T-21\le h\le T-20$. At 26 we first treat $r\ge11$ with any $h\ge T-21$, then return to smaller packing numbers below. Among maximum packings choose one minimizing $\sum_v d_H(v)^2$, where $H$ is the graph of unused edges. It is triangle-free. A witness of a packed side $uv$ is a common neighbor in $H$. If two sides of a packed triangle have distinct witnesses, they give two triangles in place of one. Thus either only one side has witnesses or all nonempty witness sets consist of the same single vertex. The case of no witnesses is allowed throughout.

**Degree balance.** If $xuv$ is packed and $y$ witnesses $uv$, then
$$
 d_H(y)\le d_H(x)+2.
$$
Indeed, switch $xuv$ to $yuv$. The unused degrees of $x,y$ change by $+2,-2$, respectively, and no other degree changes. The change in the sum of squares is $4(d_H(x)-d_H(y)+2)$, which must be nonnegative. We will use this bound in $H$ only.

A triangle is heavy if one side has at least four witnesses in $H$. Reserve that side and release the other two edges into the free graph. Do this simultaneously for
$$
 p=\min(r-5,\text{number of heavy triangles}),\qquad s=r-p,\qquad f=e(F)=h+2p
$$
where $F$ denotes the enlarged free graph. [Lemma 1 on simultaneous reserves](FIVE-RESERVES.md#the-number-of-reserves-can-exceed-four) lets us avoid any four requested free edges while retaining all $s$ untouched triangles. Consequently $F$ is triangle-free and every untouched triangle satisfies the two-side witness rule in $F$.

If $f\ge Q_1-5$, the dense leave argument cited in that lemma gives a cut of cost at most $2s$ before restoring the $p$ bases. This suffices. In particular $p=r-5$ would give $f\ge T-9\ge Q_1-5$. Thus all remaining untouched triangles are light, with at most three witnesses per side in the original $H$.

In any cut of $F$ of cost $c$, write $u$ for the number of monochromatic untouched triangles and $X$ for the number of crossing edges of $H$. Each restored base costs at most one. Hence a counterexample requires
$$
 2r+1\le b(J)\le c+r+2u,\qquad 2u\ge r+1-c,\qquad X\ge h-c.
$$
In particular a monochromatic untouched triple sends at most $z+3$ edges of $H$ to any $z$ vertices opposite it. Only one pair can have repeated witnesses, or a single column sees all three vertices.

The number of heavy triangles gives a separate test across the intervening orders. If $r\ge11$, $22\le n\le25$, $h\ge T-21$, then $f\ge Q_2+5$ suffices. Indeed the [one-pentagon criterion](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) gives $C\le4$ ($C\le3$ at 22), $r\ge C+6$, and $h-C>Q_4+9$ in this range whenever the dense leave argument has not already applied. Thus the following counts of heavy triangles suffice at the bottom of the band.

| Order | 22 | 23 | 24 | 25 |
|---|---:|---:|---:|---:|
| Heavy triangles sufficient | 6 | 5 | 5 | 4 |

## Orders 18 through 21

### When some cut costs at most five

There must be at least four monochromatic untouched triangles, and $X\ge T-26$. We select four, retain only their incidence pattern, and reconstruct possible leaves $H$. The [first verifier](eleven_light.cpp) needs neither the opened bases nor a choice of the rest of $J$.

**Patterns.** Up to swapping parts we may put four, three, or two of the triples in the first part. On either side encode a vertex by the set of selected triples containing it. Two vertices cannot share two labels, since the packing uses each edge at most once. Thus every nonsingleton mask occurs at most once. Select a set of these masks, check pairwise intersections and the three places per label, then fill the deficits with singleton masks. Keep the least sorted list of shared masks up to permutation of the labels. Vertices outside the triples have mask zero. For zero through four labels the numbers of lists are $1,1,2,5,16$, respectively. This gives $16+5+2^2=25$ [patterns](four.txt), keeping both orientations in the last product. The Python checker regenerates them.

**Crossing edges.** For each admissible pair of part sizes $a,b$, fill the crossing matrix row by row. Adjacent rows with the same mask may be ordered by decreasing row sum. Columns of equal mask may then be ordered by decreasing lexicographic column, since permuting them leaves row sums unchanged. In particular, within equal column prefixes the next ones precede the zeros.

Here are the bounds used to discard prefixes. After $i$ rows containing $X_i$ edges, the remaining $l=a-i$ rows may omit at most $X_i+lb-(T-26)$ entries.

* In a row triple, the total is at most $b+3$. Subtract the known row sum when one row is fixed. When two rows are fixed, with supports $P,R$, the last can use every column outside their union. Inside, it can use at most one column if $|P\cap R|=1$ and none if the intersection is larger. For disjoint supports it can use at most $\min(3,\max(|P|,|R|))$ inside, by the two-side rule. Enforce the witness restrictions again when the triple is complete.
* Subtract these upper bounds from the corresponding available places to obtain lower bounds on missing entries. Combine them with integer weights $0,1,2$ such that each future row receives total weight at most two. The weighted loss cannot exceed twice the remaining allowance. This covers overlapping triples without charging a missing entry too often.
* In a column triple, rows with multiple contacts must repeat a single pair at most three times, or one row hits all three and every other row has at most one contact. If $j$ double contacts have occurred, the remaining loss is at least $\max(0,2l-3+j)$, or $2l$ after a triple contact. For two overlapping column triples subtract $l$ from the sum of their bounds to allow for overlap.
* In a completed row triple $xuv$, a column witnessing $uv$ has final crossing degree at most the row sum of $x$ plus $2+\min(5,a-1-2m_x)$, by degree balance. Here $m_x$ counts selected triples at $x$, each forbidding two internal neighbors. Intersect these bounds column by column and charge the resulting unavoidable missing entries.

**Internal edges.** With $X$ crossing edges we need between $\max(0,T-21-X)$ and $\min(5,T-20-X)$ internal edges. Their endpoints must have disjoint crossing neighborhoods and cannot be paired in a selected triple. Write $d_\times$ for crossing degree. At each selected apex $x$ reserve at least
$$
 \max\big(\{0\}\cup\{d_\times(y)-d_\times(x)-2:\ y\text{ witnesses the opposite pair across the cut}\}\big)
$$
internal incidences, taking the maximum over all its selected triples. Check availability at each vertex and compare the total to twice the remaining edge budget. Insert edges in increasing index order, forbidding triangles and decrementing the two endpoint requirements at each step.

On each completion check the four triangles for lightness, the two-side rule, and degree balance in $H$. Enumerate every additional triple avoiding edges of $H$ and the four selected triples' edges. Require the two-side rule and degree balance, allowing heavy triangles here. Recursively choose seven further triples sharing no pair, always discarding earlier choices and conflicting triples. A successful choice would stop the verifier. There were none. At order 18, 972 internal completions reached the four-triple test and 604 passed it, so the last packing check matters.

### When every cut costs at least six

Use the [second verifier](eleven_dense.cpp) on $F$, with the [neighborhood enumeration](DENSE-OPENINGS.md#enumeration-and-symmetry). The parameters are
$$
 T-21\le f<Q_1-5,\quad j=\lfloor(f-T+21)/2\rfloor,\quad L=11-j,\quad D=3+2j.
$$
Then $p\le j$, $s\ge L$, and each side of each untouched triangle has at most $D$ witnesses in $F$, since each additional witness requires at least one released edge. We need $L$ independent triples in $F$ sharing no pair, with this cap and the two-side rule.

Choose a maximum-degree pivot minimizing the cost of separating its neighborhood. With degree $d$ and $P$ the graph outside its closed neighborhood, this cost equals $e(P)$ because the neighborhood is independent. The order $k=n-1-d$ of $P$ is at most eleven except possibly for $n=21,f=84,d=8$. That case is regular of degree eight and $p=0$. Any packed triangle would have degree sum 24 but sends at most $18+3$ edges outside it by lightness. This excludes the exception.

Enumerate triangle-free $P$ and then the independent neighborhoods in $P$ of the pivot's $d$ neighbors. The [earlier enumeration](FIVE-RESERVES.md#larger-cut-costs) explains capacities, twin ordering, and the test moving subsets of $P$. For clarity, moving $S$ costs $e(P)-e_P(S,\bar S)$ plus the number of incidences with $S$. Each future row adds at most the lesser of $|S|$ and the last row size. Reject if even this upper bound is below six.

For $n=21$, and for $n=19,20$ with $f>T-21$, break ties in degree within equal earlier prefixes by decreasing sum of neighboring degrees in $P$. This is valid by maximizing the sequence of tuples (degree, sum of neighboring degrees, upper adjacency row) lexicographically. Swapping two vertices with equal earlier prefixes preserves every earlier tuple. Elsewhere omit the middle entry. The row search skips masks larger than the remaining number of incidences.

After verifying pivot minimality, a greedy cover by fewer than $L$ pairs rules out the necessary packing of triples. If this fails, search the triples exactly. If a packing is possible, count all admissible triples monochromatic on the pivot cut, say $m$. Cost $c+2m\le11$ suffices since $u\le m$ and $r\ge11$. The program stops on any graph left over. All 46 comparisons passed.

## A direct proof from order 26

For $n\ge36$ we have $T-21\ge Q_2+5$. Unless the dense leave argument applies,
$$
 C=1+\lfloor\sqrt{Q_1+1-f}\rfloor\le4,\qquad h-C\ge T-25>Q_3+6.
$$
Indeed $Q_1+1-f\le22-\lfloor n/4\rfloor$, and the other two inequalities follow on substituting the four residues of $n$ modulo four. The [one-pentagon criterion](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) now applies since $r\ge11$.

**Lemma.** At orders 26 through 35 every triangle-free $F$ with $f\ge T-21$ has a cut costing at most nine.

**Proof.** If necessary, remove a shortest odd cycle and repeat until the remainder is bipartite. As in [Lemma 4](FIVE-RESERVES.md#two-pentagons-instead-of-an-enumeration-at-2832), every cycle removed is a pentagon and at most three are needed. Here are the bounds with the new threshold. A shortest odd cycle is induced, and three neighbors on it would give a shorter odd cycle using an odd gap. Thus $t$ removed pentagons account for at most $A_t=5t^2+2t(n-5t)$ edges. For $t=0,1$ we have
$$
 A_t+2(n-5t)-7+Q_{5t+7}<T-21,
 \qquad A_2+Q_{11}+1\le T-21.
$$
The first comparison excludes a shortest length of seven or more by Mantel's bound outside that cycle. The second excludes a third odd cycle except at equality for $n=26$. In that case the third shortest odd cycle has length five, since the shortest-cycle bound strictly decreases with length. All bounds are attained, including Mantel on the final eleven vertices.

Write $A,B$ for the remaining parts, of sizes $a,b$, and put $\Delta=Q_{5t}-ab$. Let $D$ be the number of missing cross pairs. Adding $\Delta$, $D$, the shortfalls from two contacts per exterior vertex per cycle, and the shortfall from ten edges between cycles gives exactly $Q_t+t^2-f$. For $t=1$ the budget is at most 16, and for $t=2$ at most seven.

With **two or three cycles**, each side has a vertex adjacent to the entire opposite part and having two contacts on each pentagon. Otherwise the budget would be at least $\Delta+\min(a,b)\ge\lfloor(n-10)/2\rfloor$. Place each of these vertices' contact pairs opposite it. They are disjoint on each cycle, and no internal edges arise, since two vertices with a common neighbor cannot be adjacent. Each remaining vertex has one neighbor on each side of its own cycle. Its two exterior degrees have product at most $D\le7$. If their minimum is at most one, placing it on the cheaper exterior side costs at most $1+1+2=4$ including contacts on the other cycle. Otherwise the two degrees sum to at most five, so the total degree into already placed vertices is at most nine. The cheaper placement costs at most four. For two cycles this gives nine in all, allowing for an edge between the two remaining vertices.

For three cycles every allowance is attained. In particular each pair of cycles has ten edges between them. Label one pentagon modulo five. Each vertex on the second sees a pair $\{i-1,i+1\}$ on the first, giving it label $i$. Adjacent vertices have consecutive labels since their pairs are disjoint. A closed walk of length five with increments $\pm1$ modulo five must go all the way around in one direction. Thus each label occurs once. For a full exterior vertex with pair $\{i-1,i+1\}$ on the first, the only allowed labels on the second are $i-1,i+1$, and it uses both. Hence the two unplaced vertices on these cycles have the same label, are nonadjacent, and each has one neighbor on each side of the other cycle. Applying this to all three pairs, each unplaced vertex can be put on the side avoiding its exterior neighbors, at cost three. This proves the bound in the equality case.

With **one cycle**, put $q=n-5$ and $U=16-\Delta$. Call a vertex good if it has two contacts and misses at most one opposite vertex. If each side has good vertices, an adjacent good pair exists. Indeed a good vertex missing nothing works at once. Otherwise at least $q-(U-D)$ vertices have two contacts, and all those vertices miss at least one cross pair. In each part, twice the number of double contacts minus $D$ bounds the number of good vertices from below. Summing gives at least $2q-2U\ge10$ good vertices, so one side has at least two. Place the two disjoint contact pairs opposite their defining vertices. Each pair costs at most two exterior edges, all at the one possible missed vertex. The last vertex costs at most $1+\lfloor\sqrt D\rfloor\le5$.

Suppose instead that $A$ has no good vertex. If $k$ of its vertices have two contacts, then
$$
 2k\le D,\qquad D+a-k\le U,\qquad D\le 2(U-a)\le12,
$$
since $\Delta+a\ge\lfloor q/2\rfloor\ge10$. For pentagon vertex $i$ denote its exterior degrees by $a_i,b_i$ and set $m_i=\min(a_i,b_i)$. Call the index contested if $m_i>0$.

At most three indices are contested. Indeed a full vertex of $B$ would forbid two indices for $A$. If there is no such vertex, every vertex of $B$ misses a cross pair or a cycle contact. The losses in $A$ give $b\le U-a+k$, so $k\ge q-U\ge5$. For four contested indices choose one neighbor in $A$ for each. All $b_i$ neighbors on the other side must be missed by that chosen vertex. Beyond the first two misses per double-contact vertex there are $D-2k$ misses, each usable on at most two indices. The four $b_i$ therefore sum to at most $8+2(D-2k)$. The fifth is at most $b$. Counting all contacts from $B$ would give
$$
 2b-(U-D-a+k)\le b+8+2(D-2k),\qquad q-U+3k-D\le8.
$$
But $D\le k+6$, so the left side is at least $5+2k-6\ge9$.

Each common contact requires a missing cross pair, so
$$
 \sum_i m_i^2\le\sum_i a_i b_i\le 2D\le24.
$$
If $\sum_i m_i\ge7$, then $\sum_i m_i^2\ge17$, whence $D\ge9$. Some $m_i\ge3$ would require three vertices in $A$ each missing at least three opposite vertices. Therefore $3\le D-2k\le12-D$, forcing $D=9$ and $k=3$. The three double-contact vertices must each miss exactly three, leaving no other misses. Only these three can reach contested indices, so $\sum_i m_i\le6$, a contradiction.

Place the cycle vertices on their cheaper exterior sides. A constant placement costs at least $2\min(a,b)-U+D\ge4+D$ in exterior edges, by substituting $21\le q\le30$ and $a\le U$. This exceeds $\sqrt{6D}$, an upper bound for $\sum_i m_i$ by Cauchy–Schwarz. The placement therefore costs at most six exterior edges and three cycle edges. $\square$

### Charging further triangles to missing entries

Take a minimum cut of $F$ of cost $c\le9$. In a counterexample at least two untouched triangles are monochromatic, since $2u\ge r+1-c\ge3$. Their parts must agree and they must meet. Indeed disjoint triples on one side give $X\le Q_4+6$, and opposite triples give $X\le Q_6+n+3$ by bounding the first triple against the entire opposite side, then the second against the remaining rows. Both bounds are below $T-30\le X$.

Suppose these two triangles meet at $x$ on side $A$ of size $a$, with $b$ vertices on the other side $B$. Let $W$ be their five vertices. Let $w$ count missing crossing entries of $H$ in the rows $A\setminus W$, and let $d$ be the crossing degree of $x$ in $H$. Adding the two contact bounds and subtracting the common row gives
$$
 h-c\le X\le(a-3)b+6-d-w\le Q_3+6-d-w.
$$
This is impossible for $32\le n\le35$. For the other orders the following table uses $c\le9$ and $(a-3)b\ge T-36$. The last column is a sufficient number of openings for the one-pentagon criterion $f\ge Q_2+5$, using $C\le4$ here.

| $n$ | Upper bound on $d+w$ | Minimum $a$ | Minimum $b$ | Sufficient $p$ |
|---:|---:|---:|---:|---:|
| 26 | 6 | 12 | 9 | 4 |
| 27 | 5 | 13 | 10 | 4 |
| 28 | 3 | 14 | 11 | 3 |
| 29 | 2 | 15 | 12 | 3 |
| 30 | 1 | 16 | 13 | 3 |
| 31 | 0 | 17 | 14 | 2 |

**A reusable bound.** Whenever $a-5-w\ge4$ and $b-w\ge4$,
$$
 s\le 6+w.
$$
In fact two vertices of $B$ have at least $a-5-w$ common neighbors outside $W$. Two vertices of $A\setminus W$ have at least $b-w$ common neighbors. Neither pair can occur in an untouched triangle, since all such triangles are light in $H$. Of the ten pairs in $W$, the two chosen triples already use six. At most four more packed triangles can use one of the other pairs. Every remaining untouched triangle must have one vertex in each of $W,A\setminus W,B$. Its edge between the last two sets uses a missing crossing entry of $H$, and different triangles require different entries. This proves the bound for any order under these hypotheses.

More generally choose any $W\subseteq A$ containing $t$ untouched triples, and put $R=A\setminus W$. Let $L(S)$ count pairs in $S$ outside $H$ with at most three common neighbors in $H$. Then
$
 s\le L(W)-2t+L(R)+L(B)+|R||B|-e_H(R,B).
$
Each untouched triangle with two vertices in one of the three sets uses a different eligible pair there. The $t$ specified triangles consume three such pairs each. Every transversal triangle consumes a different missing $R,B$ entry. This argument allows exceptional pairs on either side and can be applied before enumerating completions of a packing.

At 28–31 assume $p$ is below the last column. Then $s\ge9$, whereas $6+w\le8$ except possibly at 28 with $w=3$. That exception requires $p=2$ since $s\le9$. But $p=2$ gives $f\ge T-19$, so [Lemma 4](FIVE-RESERVES.md#two-pentagons-instead-of-an-enumeration-at-2832) gives $c\le7$, reducing the bound on $w$ to one.

At 27, [the pentagon estimates in Lemma 5](FIVE-RESERVES.md#one-more-order-by-moving-the-intersection) give $c\le8,7,4$ for $f\ge156,158,160$, respectively. These estimates use only triangle-freeness and the indicated edge count. In particular the one-cycle deficits are at most $14,12,10$ and the two-cycle deficits are at most $4,2,0$. Thus for $p=0,1,2,3$ the bounds on $d+w$ become $5,4,3,0$. For $p=3$ the result follows from $8\le s\le6+w$. For $p\le2$, if $w<5-p$, the reusable bound applies and gives $11-p\le s\le6+w<11-p$.

Only $w=5-p$ with $p\le2$ remains. Here $d=0$, and the contact bounds must both be tight because $X\ge h-c$. In either triangle $xuv$, the pair $uv$ has three witnesses across the cut. Such a witness $y$ has degree at least $a-5-w+2$ in $H$. Degree balance gives $d_H(x)\ge a-5-w\ge3+p$. But a minimum cut of $F$ has at least as many crossing as internal edges at $x$. All its crossing edges there come from the $2p$ released edges, since $d=0$. Hence $d_H(x)\le2p<3+p$. This eliminates the equality case at 27.

### The last two witnesses at order 26

Here $T=162$. We can assume $0\le p\le3$. For $p=0,1$ use $c\le9$. For $p=2$ we have $f\ge145$, giving $c\le8$. Indeed the one-cycle deficit is at most twelve, so two adjacent good vertices suffice as above, and in the absence of good vertices on one side $D\le4$ gives cost at most $4+3$. With two cycles $D\le3$. The two unplaced vertices each cost at most four, or at most three before restoring their edge if they are adjacent, since each then has at most one other contact on the opposite cycle.

For $p=3$, $f\ge147$ gives $c\le6$. With one pentagon the deficit is at most ten. One side has a full vertex, since in the absence of full vertices we would have $2D\ge q-U+D$ with $q=21$ and $D\le U\le10$. Thus if both sides have good vertices the two contact pairs cost at most two and the fifth vertex at most four. If one part has no good vertex, the bound $D\le2(U-a)$ with the reduced budget gives $D=0$. With two pentagons $D\le1$. Each unplaced vertex costs at most three, or at most two before restoring their edge if adjacent. Indeed if it has exterior neighbors on both sides, it has exactly one on each, so we may average the costs. Otherwise choose the side avoiding its exterior neighbors.

These cut bounds give the following possibilities. The improved lower bounds on $a$ follow from $(a-3)b\ge141-c-6$.

| $p$ | $c$ at most | $d+w$ at most | $a$ at least | $w$ still needed |
|---:|---:|---:|---:|---:|
| 0 or 1 | 9 | 6 | 12 | 4 |
| 2 | 8 | 5 | 13 | 3 |
| 3 | 6 | 3 | 13 | 2 |

For smaller $w$ the reusable bound applies and contradicts $s\ge11-p$. Let $M$ denote the third column. In the remaining range $d\le2$. The two contact bounds have total slack at most $M-d-w\le2$.

For $d\le1$, choose a tight triple if $M-d-w\le1$. Otherwise $d=0$ and we can take one with slack at most one. In both cases its pair opposite $x$ has at least two witnesses. In the tight case it has three, since $x$ has too few neighbors to participate in three double contacts. In the slack-one case $x$ has no crossing edges, so a triple contact is impossible. For $k'$ such witnesses one misses at most $\lfloor w/k'\rfloor$ rows outside $W$. By degree balance and minimality of the cut,
$
 a-5-\lfloor w/k'\rfloor\le d_H(x)\le\min(2d+2p,c+d).
$
The first bound counts that witness's two neighbors in $W$ as well. The second uses the at most $d+2p$ crossing edges of $F$ at $x$ and the at most $c$ internal edges of $H$. Substitution in the table makes the lower bound strictly larger than the upper bound.

Finally $d=2$ requires $p\le2$ and $d+w=M$. Both triples are tight. They give six witness incidences on the two opposite pairs. A column witnessing $j=1$ or $2$ of these pairs has at least $2+j$ neighbors in $W$, since it avoids $x$ and both tight triples meet every column. Also $d_H(x)\le4+2p\le a-5$. Degree balance forces that column to miss at least $j$ rows outside $W$. Summing gives $w\ge6$, whereas $w=M-2\le4$. This finishes the proof. $\square$

### Smaller packing numbers at order 26

It remains to justify the reduction to $r\ge11$ at this order. Here $h\ge163-2r$. For $r\le5$ use the [small packing results](DENSE-OPENINGS.md#the-exchange-argument) with $Q_1=156$. For $r=6,7$ the one-pentagon criterion or the dense leave argument applies, since $h\ge149=Q_2+5$ and $C\le3$. We record the cut bounds for $F$ needed for $8\le r\le10$.
$
 f\ge143,\ 145,\ 147\quad\Longrightarrow\quad c\le8,\ 7,\ 6
 \quad\text{respectively}.
$
The last was proved above. For the first two bounds we detail the changes to the nine-edge proof, writing $U$ with the reduced budget.

* For $f\ge143$ the one-cycle deficit is at most fourteen and the two-cycle deficit at most five. Two cycles therefore cost at most eight. Each remaining vertex has exterior degree product at most five, so if both degrees exceed one they are both two. If the two unplaced vertices are adjacent each costs at most three before restoring their edge. With one cycle an adjacent good pair gives cost at most eight. If $A$ has no good vertex then $D\le8$, $k\ge D-4$ and $B$ has a full vertex since $b>2(U-a)$. Thus at most three indices are contested. A sum of minima of at least six requires either $(1,2,3)$ or $(2,2,2)$ up to permutation by the sum of squares. The first needs $D\ge7$ and three vertices each missing at least three, impossible since $D-2k\le1$. In the second case at least six contacts of $A$ must be at the three contested indices. For $D=6$, if $k=2$, there are just four contacts from double-contact vertices, and any other contributing vertex would have to miss at least two, using the entire excess and contributing at most one contact. This gives at most five. For $D=6,7$ with $k=3$ only the three double-contact vertices can contribute. To cover the three indices twice they must use all three pairs, impossible on a pentagon. For $D=8$ we have $k=4$. Each double-contact vertex misses exactly two, so the two indices of each contact pair have exactly the same two neighbors in $B$ (the full vertex forbids both other indices). Two distinct such pairs with a common index would give three contacts at a vertex of $B$. This too is impossible. Thus the exterior cost is at most five, and the nonconstant placement adds at most three.
* For $f\ge145$ the two-cycle deficit is at most three, giving the seven-edge bound of [Lemma 4](FIVE-RESERVES.md#two-pentagons-instead-of-an-enumeration-at-2832). Its proof uses only full vertices in each part and alignment when $D=3$. For one cycle the deficit is at most twelve. Without a good vertex on one side we have $D\le4$, so the exterior cost is at most four. With a full vertex and a good vertex opposite, the bound is at most six. Otherwise $D\ge21-U$, forcing $\Delta\le1$ and both parts of size at least ten. Each part has at least $2a-2U+D\ge5$ good vertices (using its own size for $a$), and the total is at least eighteen. Choose the larger good set. Its vertices use at most two different pairs, since any two have a common good neighbor opposite and hence intersect in their contact pairs. Three pairwise intersecting distinct independent pairs are impossible in a pentagon. At most two opposite vertices repeat one of these pairs, since each must be missed by the corresponding good vertex. They are incident to at most $U-b+2\le4$ missing pairs in total, because all but $U-D$ vertices of the opposite part need a miss. Choose a good vertex adjacent to both exceptional vertices if present, and a good neighbor opposite. Its pair costs at most one, the opposite pair at most two, and the last vertex at most four.

Now $c\le r-2$ throughout, forcing two monochromatic untouched triples. They must intersect on one side or the earlier bounds give $X\le132$, whereas $X\ge135$. For eight we have $X\ge141>Q_3+6$. For nine, $p\ge1$ gives $X\ge139>Q_3+6$. Otherwise $X\ge138$ forces $w=0$, so $9=s\le6$. For ten, $p\ge3$ gives the one-pentagon criterion. For $p=2$ we have $X\ge137$, so $w\le1$ and $s\le7$. For $p=0,1$ we have $X\ge135$, $a\ge13$, $b\ge9$, and $w+d\le3$. Hence $10-p\le s\le6+w$ forces $p=1,w=3,d=0$. Both triples are tight. A witness of the pair opposite $x$ forces $d_H(x)\ge a-5-w\ge5$, contradicting $d_H(x)\le2p$. $\square$

## Reproduction and scope

Run the following in this directory with Python 3.10 or later and a C++20 compiler.

~~~sh
python -B check_eleven.py
g++ -O3 -std=c++20 eleven_light.cpp -o eleven_light
g++ -O3 -std=c++20 eleven_dense.cpp -o eleven_dense
for n in 18 19 20 21; do ./eleven_light "$n" || exit 1; done > light.out
./eleven_dense > dense.out
diff -u light-replay.txt light.out
diff -u eleven-replay.txt dense.out
~~~

The Python check regenerates the patterns, checks the numerical ranges, verifies the coverage of the saved runs, and updates the comparison against the previous candidate list. The graph searches require the C++ runs. The [light output](light-replay.txt) gives the order, pattern index starting at zero, recursion nodes, completed crossing matrices, those passing the internal edge count test, those passing the degree requirements, internal completions, and completions passing the four-triple check. The [dense output](eleven-replay.txt) has a header and can be reproduced in parts by supplying the order and optionally the number of free edges. Its last counter counts leaves reaching the cover test. Counts include repeated representatives.

The dense comparison file combines runs by increasing order and free edge count, retaining one header. The initial runs at 18 and at the minimum free size at 19 and 20 used the original degree ordering. Other runs used the neighbor degree tie-breaker. The combined source preserves both choices and skips oversized rows in both versions. The light comparison was replayed in full with the combined files. These are written proofs with integer verification. They have not been formalized in Lean.

**Order 18.** The [previous list](order18-ten.txt) has 74 pairs and 364 minimum-degree profiles. The theorem removes exactly the pairs in this table.

| Packing number | Edge counts |
|---:|---|
| 11 | 88, 89 |
| 12 | 91, 92 |
| 13 | 94, 95 |
| 14 | 97, 98 |
| 15 | 100, 101 |

The [remaining list](order18-eleven.txt) has 64 pairs and 308 profiles. Each line gives the packing number, the edge count, and the remaining minimum degrees. It starts with $(12,89)$ and $(12,90)$. These are necessary conditions only. Order 18 as a whole remains open.
