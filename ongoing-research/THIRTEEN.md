# The thirteenth triangle and five monochromatic triples

For a simple graph $J$ of order $n$ and size $e$, let $r$ be its triangle packing number and let $b(J)$ be the minimum number of internal edges of a bipartition. Put
$$
 T=\lfloor n(n-1)/4\rfloor,\quad Q_i=\lfloor(n-i)^2/4\rfloor,\quad h=e-3r.
$$
We assume throughout that $e-r\ge T+1$.

**Theorem.** For every $n\ge 21$,
$$
 h\ge T-25\quad\Longrightarrow\quad b(J)\le2r.
$$
In particular the conclusion holds for every $r\le13$ in this range. At 24 and 25 we retain the [stronger previous conclusions](TWELVE.md#7-two-further-passes-at-24-and-25) where applicable. This is a sufficient condition on the leave size. The general threshold remains 59.

At orders 18 and 19 we exclude counterexamples in the new two layers when the enlarged leave defined below has a cut of cost at most five. At order 20 this exclusion holds through cost seven. At 18, [Section 4](#the-remaining-window-at-18) leaves only maximum degrees seven and eight in the enlarged leave, with at most one opening. The two pairs $(r,e)=(13,90),(13,91)$ remain on the [open list](order18-twelve.txt).

## 1. What must a counterexample look like?

By [the preceding theorem](TWELVE.md), only $h=T-25,T-24$ need consideration, and the density assumption implies $r\ge13$. Fix a maximum packing minimizing the sum of squares of the degrees in its triangle-free leave $H$. If $y$ sees $u,v$ in $H$ and $xuv$ is packed, then
$$
 d_H(y)\le d_H(x)+2. \tag{1}
$$
Indeed substituting $yuv$ changes the sum by $4(d_H(x)-d_H(y)+2)$.

Use the [three-witness lemma](TWELVE.md#1-three-witnesses-suffice). Call a packed triangle heavy if one of its sides has at least three common neighbors in $H$. Open $p$ heavy triangles, as many as possible up to $r-5$, keeping their witnessed sides as bases and adding their other two edges to $H$. The resulting graph $F$ has $f=h+2p$ edges and is triangle-free. The $s=r-p$ untouched triangles are independent triples of $F$. In each such triple, either just one pair has common neighbors, no pair does, or all witnesses coincide in a single vertex. This is the two-side rule.

If $f\ge Q_1-5$ use the [dense leave result](DENSE-OPENINGS.md#the-exchange-argument) for the $s$ triangles and pay at most $p$ for the bases. This includes $p=r-5$ since $f\ge T-9$. All remaining untouched triangles are light in $H$, so each pair has at most two witnesses there. Their contacts with any $z$ vertices outside the triple number at most $z+2$.

Let $c=b(F)$ and fix a cut attaining it. Write $X$ for the number of crossing edges of $H$ and $u$ for the number of monochromatic untouched triples. Failure requires
$$
 2r+1\le c+p+s+2u,\qquad 2u\ge14-c,\qquad X\ge h-c. \tag{2}
$$
Indeed each nonmonochromatic triangle costs just one edge. The same lower bound on $2u$ works with the actual cost of any other cut in place of $c$.

## 2. Pentagon cuts from order 33

For $33\le n\le40$ we claim $c\le9$. Put $A_t=5t^2+2t(n-5t)$. The [successive odd cycle argument](ELEVEN.md#a-direct-proof-from-order-26) applies because
$$
 A_t+2(n-5t)-7+Q_{5t+7}<T-25\quad(t=0,1),\qquad
 A_2+Q_{11}+1<T-25.
$$
A shortest odd cycle is induced and receives at most two edges from each outside vertex. These bounds exclude lengths above five at the first two steps and exclude a third cycle. If there are two pentagons, the total deficit $Q_2+4-f$ is at most five. In the bipartite exterior each side has a vertex adjacent to the entire opposite side and with two contacts on each pentagon. Otherwise the losses in that part plus the imbalance from equal part sizes would total at least $\lfloor(n-10)/2\rfloor>5$. Their contact pairs leave one vertex on each cycle to place. Each costs at most four before restoring their possible common edge, giving nine.

With one pentagon the exterior has order $z=n-5$, with part sizes $a,b$ and $D$ missing cross pairs. Put $U=18-\lfloor z^2/4\rfloor+ab$. Since $Q_1+1-f\le18$, at most $U-D$ contacts are lost from the allowance of two per exterior vertex. Call a vertex good if it has both contacts and misses at most one opposite vertex. If there are good vertices in both parts, there are adjacent ones. Indeed, assuming that both sets are nonempty and there is no edge between them, every vertex with both contacts misses at least one opposite vertex, and the number of good vertices is at least $2(z-U+D)-2D\ge20$, impossible for two nonempty good sets with no edge between them. Putting the contact pairs opposite their defining vertices costs at most four edges. The last cycle vertex costs at most $1+\lfloor\sqrt D\rfloor\le5$, since the product of its exterior degrees is at most $D$.

If the part of size $a$ has no good vertex then its $k$ vertices with two contacts each miss at least two opposite vertices. Thus $D\ge2k$ and $a-k\le U-D$, giving $a\le U$ and $D\le2(U-a)\le8$. In addition $b>2(U-a)$. The opposite part has a vertex with both contacts missing no opposite neighbor, since otherwise $b\le U-a+k\le2(U-a)$. Its two contacts cannot have neighbors in both parts. For the other three indices let $m_i$ denote the smaller exterior degree. Then $\sum_i m_i^2\le2D$ since each missing pair accounts for at most two common contacts. The cheaper placements cost at most $\lfloor\sqrt{6D}\rfloor\le6$ outside the cycle. They cannot all agree since a constant placement costs at least $2\min(a,b)-U+D>\sqrt{6D}$. There are at most three internal cycle edges.

Thus (2) forces at least two monochromatic triples and $X\ge T-34>\max(Q_3+4,Q_6+n+1)$, contradicting the [two-triple contact bounds](TWELVE.md#2-the-common-reduction). For $n\ge41$ we have $T-25\ge Q_2+5$ and $Q_1+1-f\le26-\lfloor n/4\rfloor\le16$. The [one-pentagon criterion](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) gives a cut of cost at most five, and $T-30>Q_3+6$. This completes the upper range.

## 3. The low-cost cases

For $26\le n\le32$ a cost at most seven forces four monochromatic triples. As in [Section 2 of the previous proof](TWELVE.md#2-the-common-reduction), their crossing bound is
$$
 X\le\max(Q_4+6,Q_5+9)<T-32.
$$
Indeed a mixed placement gives the second term. On the same side use a disjoint pair, three concurrent triples, or four pairwise intersecting triples on six vertices. This contradicts (2).

For $20\le n\le23$ and $c\le7$ we use the same four triples but keep the crossing matrix. For $n=18,19$ and $c\le5$ we have **five** such triples and $X\ge T-30$. The following table specifies the two checks.

| Orders | Cost ceiling $C$ | Selected triples $l$ | Patterns per order | Further packed triangles needed |
|---|---:|---:|---:|---:|
| 18, 19 | 5 | 5 | 82 | 8 |
| 20–23 | 7 | 4 | 25 | 9 |

Encode each vertex in the selected triples by the set of triple labels containing it. Two masks intersect in at most one label. So nonsingleton masks occur at most once, and no label occurs more than three times. Enumerate compatible lists of nonsingleton masks, quotient by label permutations, and fill each label to three places with singleton masks. For zero through five triples on one side the counts are $1,1,2,5,16,56$. Up to exchanging sides, five triples give $56+16+5\cdot2=82$ patterns.

The [crossing matrix checks](light13.cpp) use the [crossing matrix construction](TWELVE.md#5-four-light-triangles-at-1821) with the parameters above. For clarity, the sum of the remaining row deficits for each triple bounds the necessary missing entries in those rows. The program takes nonnegative integer combinations with each row used at most twice and compares to twice the missing-entry budget. At a column triple a second double contact must use the very same pair, and a triple contact precludes further repeated contacts. There are at most two column triples. If they overlap, subtract at most one double-counted loss per future row. Rows with the same mask may be ordered by decreasing size, then equal-mask columns by lexicographic order.

For a completed crossing matrix use between $\max(0,T-25-X)$ and $\min(C,T-24-X)$ internal edges of $H$. Only missing pairs avoiding the selected triples and having no common neighbor are eligible. Each selected apex appearing in $m$ triples in a part of size $a$ has at most $\min(C,a-1-2m)$ internal neighbors. Apply (1), and check minimality of the cut of $F$ at every vertex. Each internal neighbor in $H$ forbids all its crossing contacts as opposite neighbors of the vertex in $F$. The remaining opposite vertices must suffice to match its internal degree in $H$, or a switch would improve the cut. Finally test for $13-l$ further triangles obeying (1) and the two-side rule in $H$, with no pair reused and no witness cap on those additional triangles. No compatible family survives.

## 4. The higher costs

For any fixed $f$ put
$$
 j=\left\lfloor\frac{f-(T-25)}2\right\rfloor,\qquad L=13-j,\qquad D_*=2+2j.
$$
In this two-layer window $p=j$. In particular $s\ge L$, and each pair of each untouched triangle has at most $D_*$ witnesses in $F$, since each additional witness uses at least one released edge.

### An edge of maximum degree sum

At orders 21–23 and 26–32 use the [maximum degree-sum construction](TWELVE.md#4-an-edge-maximizing-the-sum-of-degrees) with cost floor eight. Take an edge maximizing the sum $q$ of the endpoint degrees in $F$. Its two neighborhoods are disjoint independent sets. The number of remaining vertices satisfies
$$
 k=n-q\le n-\lceil4f/n\rceil
$$
by the degree second moment. For $f\ge T-25$ this gives at most five at 21–23, and at most four at 26–32. A zero remainder is bipartite.

The [verifier](pairs13.cpp) generates every triangle-free remainder up to degree ordering, then the masks of contacts of the two independent sets with it. We put the larger total contact count first. Both neighborhood pivots have empty masks. Intersecting masks forbid a cross pair, and the degree-sum bound gives further required deletions. The remaining optional deletions are made in equal-mask symmetry classes as in the earlier proof. We discard placements of the remainder giving a cut of cost below eight. For each completed graph form all independent triples satisfying the two-side rule and cap $D_*$. If a placement costs at most thirteen even after adding twice the number of monochromatic candidate triples, (2) rules out the graph. Otherwise we must find at least $L$ candidates sharing no pair. No graph passes all the necessary tests.

The [comparisons](pairs13.txt) cover every integer $T-25\le f<Q_1-5$ and every positive $k$ up to the indicated bound. The [previous proof](TWELVE.md#7-two-further-passes-at-24-and-25) supplies orders 24 and 25. This completes the proof of the theorem.

### The remaining window at 18

For $r=13$, the two edge counts give $h=51,52$. We can reduce both to the same small set of parameters. With $H,F,p$ chosen as in Section 1, any counterexample must satisfy
$$
 p\le 1,\qquad 6\le b(F),\qquad \Delta(F)\in\{7,8\}. \tag{3}
$$
These restrictions apply to every choice minimizing the degree square sum. In particular at most one of the thirteen triangles has a side with three witnesses in $H$. Neither pair is ruled out by (3).

The [neighborhood check](dense13.cpp) uses [the order-18 pivot enumeration](TWELVE.md#the-high-cost-check-at-order-18) with $L,D_*$ above. The pivot has maximum degree $d\ge\lceil2f/18\rceil$ and minimizes the neighborhood cut cost among tied vertices. Enumerate the triangle-free graph on the vertices outside its closed neighborhood and its incidences with the $d$ neighbors. For a fixed subset switch, the best cost over the choices of sides for the neighbors is a sum of row contributions and a fixed term. Bounding each unfinished contribution from above can certify that all completions have a cut cheaper than six. In the final cut tests we use the actual cost plus twice the total number of monochromatic candidate triples and compare with thirteen.

For $d=6$ and $f=51,52$ no triangles were opened. We may discard triples with degree sum above 17 and apply (1) to any one witness. In all cases a cover of the candidate triples by fewer than $L$ pairs excludes a packing of size $L$. If $m$ distinct other vertices occur with a fixed vertex in candidate triples, at most $\lfloor m/2\rfloor$ of these triples through that vertex can be used. The routine also tests recursively whether enough triples remain off that vertex. The final search branches on the next chosen triple and discards all that share a pair with it.

At $f=55,56$ we use one more restriction if needed. Enumerate the two opened triangles as two wedges of $F$ with distinct bases and no shared pair. Each base must have at least four common neighbors in $F$, namely its original three witnesses and the apex. Delete the four spokes to recover a proposed $H$. Both bases must still have at least three witnesses, all satisfying (1). Remove every candidate sharing a pair with an opening, exceeding two witnesses on a side in $H$, or violating (1) there. Eleven pair-disjoint triples must remain possible.

The [saved comparisons](dense13.txt) cover all maximum degrees at $55\le f\le66$ and all except seven and eight at $51\le f\le54$. The entry `all` sums over the whole degree range. For $f\ge67$ the dense leave result already applies. Together with the low-cost check this proves (3).

A further necessary condition follows directly from the previous theorem. Removing any single edge must leave the packing number unchanged. Otherwise $r$ drops by one, $e-r$ stays fixed and $h$ rises by two, so the child has a cut of cost at most $2r-2$, and restoring the edge costs at most one. At $e=91$, removing any two edges must also preserve $r$. A loss of one still leaves $e-r\ge77$ and $h\ge53$, and a loss of two is even better. Thus for $e=91$ **any two prescribed edges can be avoided simultaneously** by a maximum packing, without requiring the packing to minimize degree energy.

### Flexible openings at order 18

For these two pairs there is also an obstruction to *any* attempt to release more spokes, even when the chosen base has fewer than three witnesses. Start with $F$ as above, after all $p$ heavy openings. Suppose $p<3$. Choose $3-p$ untouched triangles and a base in each. Add the corresponding spokes to $F$, obtaining $F'$. It suffices that

1. $F'$ is triangle-free, and
2. each of the ten remaining triples satisfies the two-side rule in $F'$.

Indeed $b(F')\ge b(F)\ge6$. These ten triples are independent in $F'$ and were light in $H$. Their pair witness counts can have increased by at most six, one per released edge, so their cap is eight. At $f'=57,58$ the neighborhood check uses just these restrictions, the cut test and the requirement of ten pair-disjoint triples. No reconstruction of heavy bases is used at these two sizes. The cost estimate (2) holds for arbitrary choices of the three reserved sides. Thus the indicated choice is impossible in a counterexample.

For $p=1$ each pair of proposed openings must fail one of these two tests. For $p=0$ we can test many choices at once. Start with all proposals that preserve triangle-freeness individually. A proposal consists of a packed triangle and a choice of base. All three choices may be included. For two proposals on distinct triangles join them in an auxiliary graph if they satisfy the following rules.

* Releasing their four spokes together preserves triangle-freeness and the two-side rule on all eleven other triples.
* No path of length two using one spoke from each proposal has both endpoints in a third packed triangle.

The second rule is automatic for vertex-disjoint proposals, but also permits some intersecting proposals. This auxiliary graph is triangle-free. Indeed, take three mutually adjacent proposals. A triangle using one spoke from each would violate the second rule, and any other new triangle would already occur in a pair test. A failure of the two-side rule on an untouched triple would use two paths of length two. By the second rule each path uses spokes of at most one proposal. The failure would again occur in a pair test. This would give three admissible openings, a contradiction.

In particular let $a_i$ be the number of proposals on packed triangle $i$ and let $a=\sum_i a_i$. Then at least
$$
 \max\left(0,\binom a2-\sum_i\binom{a_i}2-\left\lfloor a^2/4\right\rfloor\right)
$$
pairs on distinct triangles must fail a compatibility test, by Mantel's bound. For example, with exactly one proposal per triangle at least 36 of the 78 pairs must fail. This condition alone does not guarantee that three compatible proposals exist.

A second shortcut applies for $p=0$. If opening one triangle gives a triangle-free graph of cut cost at least seven in which the other twelve triples are light and obey the two-side rule, the [earlier check at free sizes 53 and 54](TWELVE.md#the-high-cost-check-at-order-18) gives a contradiction. Indeed the check uses those twelve independent triples and a cut budget of twelve before restoring them. The twelve triples add twelve plus twice the monochromatic count, which was already charged in that budget. The single reserved side then raises the final cost to at most 25.

## 5. Reproduction

Run from this directory with Python assertions enabled and a C++20 compiler. Use the usual executable suffix on Windows.

~~~sh
python -B check_twelve.py
python -B three_reserves.py
python -B check_thirteen.py
g++ -O3 -std=c++20 light13.cpp -o light13
g++ -O3 -std=c++20 pairs13.cpp -o pairs13
g++ -O3 -std=c++20 dense13.cpp -o dense13
python -B check_thirteen.py --replay
~~~

The short check regenerates the [82 five-triple patterns](five-mono.txt), verifies the scalar inequalities and checks the index sets of the saved runs. The full replay reruns the finite searches and compares the counters, which can include repeated representatives. The [light comparisons](light13.txt) use the column meanings of [the preceding checks](TWELVE.md#8-coverage-and-reproduction). These are written arguments and exact integer verifications. There is no new Lean formalization or Certo certificate.
