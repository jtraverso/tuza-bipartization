# Three witnesses and the twelfth packed triangle

Let $J$ be a finite simple graph of order $n$ with $e$ edges. Write $r$ for the maximum number of edge-disjoint triangles, and $b(J)$ for the minimum number of internal edges of a bipartition. Set
$$
 T=\lfloor n(n-1)/4\rfloor,\qquad Q_i=\lfloor(n-i)^2/4\rfloor,\qquad h=e-3r.
$$

**Theorem.** For $n\ge18$ suppose $e-r\ge T+1$. Then
$$
 h\ge T-23\quad\Longrightarrow\quad b(J)\le2r.
$$
In particular this holds for **every $r\le12$**, since $h\ge T+1-2r$. It also applies to larger packing numbers. At orders 22 through 25 the sufficient leave sizes are 92, 103, 115, and 127. Section 7 improves the last two bounds to 113 and 123, respectively. These are bounds on the number of unused edges. The theorem does not settle all packing numbers at those orders.

The [previous result](ELEVEN.md) covers $h\ge T-21$ at 18–21 and from 26 onward. We first fill its gap at 22–25, then treat $h=T-23,T-22$ in the entire range. The only new computations depending on the graph order are at 18–31. We give the local reservation proof and the finite checks separately.

## 1. Three witnesses suffice

Fix a maximum packing and write $H$ for the triangle-free graph of its unused edges. A witness of a side is a common neighbor of its endpoints in the free graph. On two sides of any packed triangle we cannot have distinct witnesses in $H$, since they would replace one triangle by two. Thus either at most one side has witnesses or the union of all three witness sets is a singleton. We call this the two-side rule.

**Reservation lemma.** Choose any number of packed triangles, each with a side having at least **three** witnesses in the original $H$. In each triangle, reserve that side as a base and release its other two edges. The enlarged free graph $F$ is triangle-free. On each untouched triangle the two-side rule holds in $F$.

**Proof.** Only two sets of requests for free edges matter.

1. A triangle in $F$ requests $01,02,12$.
2. Two distinct witnesses on different sides of an untouched triangle request $01,12,23,34$, with $024$ the untouched triangle. The five vertices are distinct since no side of $024$ is free.

Keep every opened triangle intact unless one of its released edges is requested. Each affected base must be given a witness in $H$ whose two spokes avoid the requests and all other replacement spokes. If this succeeds, the requested edges give an augmentation in either case. Four placements will instead give an augmentation directly.

Here is the complete local check, implemented in [three_reserves.py](three_reserves.py). Traverse the requested edges in the indicated order. Skip an edge already assigned to an affected triangle. Otherwise either place it in $H$ or make it a released edge of a triangle with third vertex $v$. Try all existing labels for $v$ except the endpoints and one fresh label, since new labels may be named in order of first appearance. Try either of the other two sides as base, excluding requested bases, shared packed edges, and edges already assigned to $H$. Include all three edges of $024$ among the occupied edges in the second problem. This gives 26 and 373 placements, respectively, with at least one affected base. When none is affected the augmentation is immediate.

For each base consider three actual witnesses. Record individually those blocked by requests in $H$ and those unblocked witnesses that are endpoints of affected bases. All other unblocked witnesses are recorded by their **number** only. A blocked label is necessarily a requested endpoint. The check tries every such list after excluding spokes on already occupied edges. It can include possibilities that would violate further constraints in $H$, which only enlarges the test.

Choose an outside witness whenever the outside count exceeds the number of already assigned incident bases. Only those bases can forbid an outside witness, each forbidding at most one. Search over the orders of these choices. For the remaining bases try all recorded unblocked endpoint witnesses, testing the two spokes for disjointness. These spokes cannot conflict with an outside choice, since both of their endpoints belong to the union of the bases.

There are no unresolved lists in the first problem. The only four in the second have bases $15,36$ and occupied triangles $15i,36j$ with $i\in\{0,2\}$ and $j\in\{2,4\}$. In all four the recorded witnesses, including the blocked ones, and the occupied edges supply the four triangles
$$
 012,\quad135,\quad234,\quad256.
$$
Their twelve edges are distinct. They replace $024,15i,36j$. The verifier checks inclusion of all twelve edges separately on each list. This proves the lemma without assuming the ability to avoid four arbitrary requests. $\square$

## 2. The common reduction

The [small-packing and dense-leave results](DENSE-OPENINGS.md#the-exchange-argument) handle $r\le5$. For $r\ge6$ choose a maximum packing minimizing $\sum_v d_H(v)^2$. For a packed triangle $xuv$ and a witness $y$ of $uv$ in $H$, replacing $xuv$ by $yuv$ changes this sum by $4(d_H(x)-d_H(y)+2)$. Hence
$$
 d_H(y)\le d_H(x)+2. \tag{1}
$$
We use (1) in $H$ only.

Open $p$ triangles by the reservation lemma, taking the smaller of $r-5$ and the number eligible. Put $s=r-p$, $f=e(F)=h+2p$. If $f\ge Q_1-5$, the dense-leave result applies to $F$ and the $s\ge5$ untouched triangles, using precisely triangle-freeness and the two-side rule. The bases cost at most $p$ on restoration. This also settles $p=r-5$, since then $f\ge T-9\ge Q_1-5$.

Hence every untouched triangle is **light** in $H$, with at most two witnesses on each side. Its contacts in $H$ with any $z$ outside vertices number at most $z+2$. There can be two repeated contacts on one pair or a single outside vertex seeing all three. In particular its degree sum is at most $n-1$.

Take a minimum cut of $F$ of cost $c$. Let $u$ be the number of monochromatic untouched triangles and $X$ the crossing edge count in $H$. A counterexample requires
$$
 2r+1\le c+p+s+2u,\qquad 2u\ge r+1-c,\qquad X\ge h-c. \tag{2}
$$

**A partition inequality.** For a vertex set $S$ let $L(S)$ count pairs in $S$ missing from $H$ with at most two common neighbors in $H$ (the neighbors need not lie in $S$). Partition the vertices into any number of parts $S_i$. Suppose $t$ untouched triangles lie within individual parts. Let $P$ be any set of missing cross pairs meeting every remaining possible transversal untouched triangle, meaning one in three different parts. Then
$$
 s\le \sum_i L(S_i)-2t+|P|. \tag{3}
$$
Each nontransversal triangle consumes one of the counted pairs, and each internal one consumes two more. Each transversal triangle consumes a distinct member of $P$. More generally one may give the cross pairs nonnegative prices with sum at least one on every such transversal triangle, and replace $|P|$ by the sum of prices. This follows by summing over the packing. The three-part test in [the preceding argument](ELEVEN.md#charging-further-triangles-to-missing-entries) selects all missing pairs between two fixed parts.

We use a related contact count to dispose of inexpensive cuts. For two monochromatic light triangles on one side the bound on $X$ is $Q_4+4$ if disjoint and $Q_3+4$ if they meet. Indeed, on sides of sizes $a,b$, substitute $b+2$ for the contacts of each triple, subtracting the repeated row's degree when necessary. On opposite sides the bound is $Q_6+n+1$ by counting one triple against the whole opposite side and the other against the remaining rows.

When three or more triples occupy both sides, count the three columns of one triple first, then two row triples against the remaining columns. This gives at most $a+2+(a-3)(b-3)+4\le Q_5+9$ even when the row triples intersect.

For three through one vertex of crossing degree $d$ the bound is $(a-4)b+6-2d\le Q_4+6$. For three pairwise intersecting but nonconcurrent triples on one side, let $S$ sum the crossing degrees of their three shared vertices and let $l$ be the loss from full degree of the three private vertices. Then $2S\le6+l$ and $X\le Q_3+S-l\le Q_3+3$. For four pairwise intersecting triples on one side with no three through a vertex, all six vertices occur twice. Halving the sum of the four bounds gives $X\le Q_4+4$.

## 3. The two ranges checked at 22–25

**First pass.** Suppose $h\ge T-21$. If $f\le T-20$ we have $r\ge11$ and can exclude $c\le5$. Otherwise exclude $c\le4$. In detail, for $r\ge10$ the respective cut bounds force at least four monochromatic untouched triangles and $X\ge T-26$. The preceding four-triple alternatives all give a smaller upper bound at 22–25. For $r=8,9$ we have $c\le4$, at least three such triangles, and $X\ge T-21>Q_3+3$. For $r=6,7$ there are at least two and $X\ge T-17>Q_3+4$. The other bounds in each alternative are also strictly smaller.

**Second pass.** Now $T-23\le h\le T-22$, so $r\ge12$. At all orders 22–31, if $c\le5$, we need four monochromatic untouched triangles and $X\ge T-28$. Only equality for three concurrent triples at order 22 is possible. Here $X=87$, $a=13$, $b=9$, $d=0$, and every one of the six rows off the seven vertices is full. Each concurrent triple has eleven contacts, giving two witnesses of the pair opposite the common vertex. Such a witness has degree at least eight, forcing the common vertex to have degree at least six by (1). Its entire degree in $H$ is internal, contradicting $c\le5$.

At 18–21 this second pass uses the four-triple enumeration in Section 5 to exclude $c\le6$. For the larger costs the following method applies to both passes.

## 4. An edge maximizing the sum of degrees

At orders 19–31 this replaces a search over the complements of large neighborhoods by a search on two independent sets and a small remainder. Choose an edge of $F$ maximizing the sum $q$ of its endpoint degrees. The two open neighborhoods $A,B$ are independent and disjoint, of sizes $a,b$ with $a+b=q$. Write $R$ for the remaining $k=n-q$ vertices. Then
$$
 \frac{4f^2}{n}\le\sum_v d_F(v)^2
 =\sum_{uv\in E(F)}(d_F(u)+d_F(v))\le qf.
$$
Thus $k\le n-\lceil4f/n\rceil$. A zero remainder gives a bipartition. At orders 19–21 a one-vertex remainder also gives a cut of cost at most six. Otherwise the last vertex would have at least seven neighbors in each side, forcing at least 49 missing pairs by triangle-freeness. But $ab+n-3-f<49$ in this range, and the vertex misses the two pivots.

### A variance bound for the largest remainders

At 22–31 the only possibilities above $k=4$ are
$$
 (n,f,q)=(22,92,17),(22,93,17),(23,103,18).
$$
They occur in the second pass with $p=0$, so $F=H$. Take twelve light triangles. Let $m_v$ count those using vertex $v$. Then $\sum m_v=36$ and $\sum m_v^2\le152$. Indeed, if their maximum multiplicity $M$ is at most four then the sum is at most 144. Otherwise $5\le M\le11$ since the triangles through a vertex use disjoint pairs of other vertices. Each of the remaining $12-M$ triangles misses at least $M-3$ of the first $M$, so the sum of squares is at most
$$
 36+2\left(\binom{12}2-(12-M)(M-3)\right)\le152.
$$
With $\mu=2f/n$, the sum of the twelve degree sums is at most $12(n-1)$. By centering both vectors and applying Cauchy–Schwarz,
$$
 0<36\mu-12(n-1)\le
 \sqrt{(152-36^2/n)(qf-4f^2/n)}.
$$
Squaring contradicts each of the three parameter choices. This argument works for any number of light triangles with the corresponding incidence bound.

### Reconstructing the remaining graphs

For pass $r_0=11$ or $12$ put
$$
 h_0=T+1-2r_0,\quad j=\lfloor(f-h_0)/2\rfloor,\quad
 L=r_0-j,\quad D_*=2+2j.
$$
We need only $h_0\le f<Q_1-5$. We have $p\le j$ and $s\ge L$ by $f\ge T+1-2s$. Each untouched side has at most $D_*$ witnesses in $F$, as each new witness requires an added edge. The [maximum degree-sum verifier](max_pair.cpp) uses these necessary conditions as follows.

1. Enumerate the triangle-free graphs on $R$ in decreasing degree order. Assign each vertex in $A,B$ a mask giving its neighbors in $R$. Each mask is independent. In each part the pivot has empty mask and comes first. The remaining masks are sorted by integer value. Write $g=e(F[R])$, $x_i,y_i$ for the contacts of $i\in R$ in $A,B$, and $t_A,t_B$ for their respective totals. For $n\le21$ use $a\le b$, breaking a tie by $t_A\ge t_B$. At larger orders simply use $t_A\ge t_B$. Twins in $R$ (equal neighborhoods after excluding one another) can be ordered by decreasing $x_i$ since swapping them preserves the graph on $R$.
2. The number of missing cross pairs is $D=ab+g+t_A+t_B-f$. The pivot in $B$ has degree $a$, so every vertex in $A$ has degree at most $b$. Likewise every vertex in $B$ has degree at most $a$. Hence $D\ge\max(t_A,t_B)$, giving $t_A,t_B\ge f-ab-g$ and $f\le ab+g+k\min(a-1,b-1)$. Placing all of $R$ on either side also gives $t_A,t_B\ge c_{\min}-g$, where $c_{\min}$ is the required lower bound on the cut cost.
3. Intersecting masks force missing pairs. If a column with mask $S$ meets $z$ row masks, it requires at least $\max(z,|S|)$ misses. Thus in the column recursion charge $\max(0,z-|S|)$ against $ab+g+t_A-f$. After both lists are known the degrees of $R$ are known. A row meeting vertex $i$ has degree at most $q-d_F(i)$. Tighten each row and column requirement using all such neighbors, testing the two totals separately against $D$. Reject a degree-sum violation in $R$ or a placement of $R$ with cost below $c_{\min}$.
4. Delete exactly the remaining missing pairs from the allowed rectangle, preserving both pivots. In equal-mask row classes order the rows by decreasing number of optional deletions. Within equal-mask columns put deletions first among columns with identical prefixes. This is attainable by sorting the columns after sorting the rows. The prescribed row counts are unchanged. Check all degree sums on completion.
5. Form every independent triple in $F$ with the witness cap $D_*$ and the two-side rule. For a first pair with no witnesses, at least one of the other pairs has none, since a common witness of both would also see the first pair. If it has at least two, both other sets are empty. If it has one, the other sets must be subsets of that singleton. These are exactly the bit-mask tests in the verifier.
6. If at least $L$ triples survive, try each placement of $R$ with $A,B$ opposite. Count **all** surviving triples monochromatic in this cut. Twice that count plus the internal cost in $F$ suffices if at most $L$ in the first pass or 12 in the second, by (2). Finally search for $L$ triples sharing no pair, in increasing index order and discarding conflicts. Finding such a family without an adequate cut would stop the run with the adjacency masks.

### The high-cost check at order 18

At order 18 we instead use the [maximum-degree neighborhood enumeration](DENSE-OPENINGS.md#enumeration-and-symmetry), as in [the preceding check](ELEVEN.md#when-every-cut-costs-at-least-six). The [verifier](twelve_dense.cpp) uses the same $j,L,D_*$ as the second pass, with $53\le f\le66$. Choose a maximum-degree pivot of degree $d$, minimizing the cost of the neighborhood cut among such pivots. Its neighbors $N$ form an independent set. Enumerate the triangle-free graph on the remaining $17-d\le11$ vertices $P$ and the $d$ independent row masks in $P$ for the vertices of $N$. The initial cut has cost $e(P)$. We use the neighbor-degree tie breaker on $P$ at every free size.

For $S\subseteq P$ move $S$ to the side of $N$, keeping the pivot on the other side. The least cost after allowing each neighbor to switch sides is exactly
$$
 e(P)-e(S,P\setminus S)+
 \sum_{\text{rows }U}\min\{|U\cap S|,1+|U\setminus S|\}.
$$
The one pays for the pivot edge. When the first term is below seven, this gives a pruning test. During row generation the code uses up to six such tests. For each unfinished row it substitutes the largest contribution among the suffix of allowed masks. Even that upper bound must reach seven. The ordering of tests affects the running time only.

On completed graphs we check the pivot tie breaker, then form the same admissible triples as in step 5. A greedy cover by fewer than $L$ pairs suffices to reject the graph. Otherwise the disjointness search tests for $L$ triples. If they exist, we check the neighborhood cut and the subsets above. For each subset we can either find a cut below seven by the displayed formula or use the cut **without** switching any neighbors, adding twice the number of monochromatic admissible triples to its actual cost and comparing with twelve. This last comparison uses (2) for the very same cut. The program would report any unresolved graph.

## 5. Four light triangles at 18–21

If $c\le6$, (2) forces four monochromatic untouched triangles with $X\ge T-29$. The [light-triangle verifier](twelve_light.cpp) uses the [25 incidence patterns and crossing-matrix proof](ELEVEN.md#when-some-cut-costs-at-most-five) with these precise changes.

* The contact allowance on $b$ columns is $b+2$. Each pair has at most two witnesses. For two fixed disjoint row supports the last row may use at most two columns inside the union, all from one support. On a column triple the loss for $l$ future rows after $j$ doubles is at least $\max(0,2l-2+j)$, or $2l$ after a triple contact. The weighted missing-entry bounds are otherwise unchanged.
* With $X$ crossing edges the internal edge allowance is from $\max(0,T-23-X)$ through $\min(6,T-22-X)$. A selected apex in $m$ chosen triples in a part of size $a$ has at most $\min(5,a-1-2m)$ internal neighbors. Indeed, six internal neighbors in $H$ would require at least six crossing neighbors in $F$ by minimality of the cut. Triangle-freeness of $F$ would forbid all 36 pairs between these two sets, whereas $\lfloor n^2/4\rfloor-36<T-29$ throughout. Apply (1) to every witnessed side, then test the completed leaves.
* In patterns 13 and 19 at order 18 we also use minimality of the cut of $F$. An internal neighbor in $H$ forbids all its opposite contacts in $H$ as crossing neighbors of the vertex in $F$, by triangle-freeness. The number of remaining opposite vertices must be at least its internal degree in $H$, or switching the vertex would improve the cut of $F$. This optional test is used only in those two runs.
* For every surviving choice of four light triangles, look for eight further admissible triangles sharing no edge with each other or the first four. The additional triangles obey (1) and the two-side rule in $H$, with no witness cap. None of the searches returned a family.

## 6. Pentagon cuts from order 32

For $32\le n\le38$, the [pentagon proof](ELEVEN.md#a-direct-proof-from-order-26) works with $f\ge T-23$. We give the numerical details so the shift in threshold can be checked independently. Put $A_t=5t^2+2t(n-5t)$. At $t=0,1$,
$$
 A_t+2(n-5t)-7+Q_{5t+7}<T-23,\qquad A_2+Q_{11}+1<T-23.
$$
Thus the successive shortest odd cycles are pentagons and at most two are needed. The one-cycle deficit $Q_1+1-f$ is at most 16, and the two-cycle deficit $Q_2+4-f$ at most four. Two cycles admit the placement with two full exterior vertices and cost at most nine from the cited proof. With one cycle, the outside order $z=n-5$ is now 27 through 33. If each part has a good vertex the same adjacent good pair gives cost at most nine. Otherwise, with $a+b=z$ and $U=16-\lfloor z^2/4\rfloor+ab$, the side of size $a$ without a good vertex gives $D\le2(U-a)\le6$ missing cross pairs. Also $b>2(U-a)$, so the opposite side has a full vertex. There are at most three contested indices and the cheaper exterior placements cost at most $\sqrt{6D}\le6$. A constant placement would cost at least $2\min(a,b)-U+D>\sqrt{6D}$. Thus at most three cycle edges cost extra.

The cut of cost at most nine forces two monochromatic untouched triangles and $X\ge T-32>Q_3+4$, impossible. From order 39, $T-23\ge Q_2+5$ and the [one-pentagon criterion](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) applies whenever the dense-leave argument has not already finished. Its cut bound is at most four since $Q_1+1-f\le24-\lfloor n/4\rfloor\le15$, and $T-27>Q_3+6$. These comparisons follow by splitting $n$ modulo four. $\square$

### A direct pentagon test at 22–25

There is a shortcut that also works beyond the unconditional ranges. Suppose $22\le n\le25$, $r\ge10$, and use the three-witness openings of Section 2. Then
$$
 h\ge Q_4+11,\qquad f=h+2p\ge Q_2+4
 \quad\Longrightarrow\quad b(J)\le2r.
$$

To see this, we show that $F$ has a cut of cost at most four. As above, the bounds $A_t+2(n-5t)-7+Q_{5t+7}<Q_2+4$ for $t=0,1$ exclude a shortest odd cycle longer than five at either step. Also $A_2+Q_{11}+1<Q_2+4$ excludes a third cycle. Here the last comparison uses the bound $Q_{11}+1$ on a nonbipartite triangle-free remainder of order $n-10$, obtained by taking its shortest odd cycle and applying the same inequality. A bipartite $F$ costs zero.

With one pentagon the remaining $z=n-5$ vertices have parts of sizes $a,b$. Put $\Delta=\lfloor z^2/4\rfloor-ab$. The sum of $\Delta$, the number $D$ of missing cross pairs, and the number of missing contacts out of two per vertex is
$$
 Q_1+1-f\le Q_1-Q_2-3=\lfloor z/2\rfloor-1\le9.
$$
Since $\Delta+\min(a,b)\ge\lfloor z/2\rfloor$, each part contains a vertex adjacent to the entire other part and to two vertices of the pentagon. Put the two pairs opposite their respective vertices. They are disjoint independent pairs, and this creates no internal edges. The fifth vertex has exterior degrees with product at most $D$, as its opposite neighbors must be nonadjacent. Place it on the cheaper side. It costs at most $1+\lfloor\sqrt D\rfloor\le4$, including its cycle edges.

With two pentagons the deficit is $Q_2+4-f=0$. Label one cycle modulo five. Each vertex of the other has two contacts on the first, say $\{i-1,i+1\}$, and receives label $i$. Adjacent vertices have disjoint pairs and hence consecutive labels. Five steps of size $\pm1$ can close modulo five only by going all the way around, so every label occurs once. Every exterior vertex uses the same pair of labels on both cycles, since only those two labels on the second avoid its contacts on the first. Choose one exterior vertex from each part and place their pairs as above. The two unplaced vertices have the same label, so are nonadjacent. Each can avoid all its exterior neighbors since $D=0$. It pays exactly one edge on each cycle, giving a total of four.

Now (2) forces four monochromatic untouched triangles, while $X\ge h-4>Q_4+6$, contradicting Section 2. The numerical thresholds are as follows. The last column applies at the listed minimum $h$.

| Order | Minimum $h$ | Minimum $f$ | Sufficient openings |
|---:|---:|---:|---:|
| 22 | 92 | 104 | 6 |
| 23 | 101 | 114 | 7 |
| 24 | 111 | 125 | 7 |
| 25 | 121 | 136 | 8 |

For instance at order 23, $r=13$ implies $h\ge101$. Seven eligible triangles suffice, since the opening limit is $13-5=8$. The analogous sufficient counts are seven at $(24,14)$ and eight at $(25,15)$. This does not assume those triangles always exist.

## 7. Two further passes at 24 and 25

At order 24 the result extends to $h\ge T-25=113$, and at 25 to $h\ge T-27=123$. For each successive value $r_0=13$ at 24 and 25, then $14$ at 25, we only have to consider $h=h_0,h_0+1$. Thus $r\ge r_0$. A cut of cost at most six would require four monochromatic untouched triangles, yet $X\ge h_0-6>Q_4+6$, excluding every alternative in Section 2. Use Section 4 with $c_{\min}=7$ and compare the cut cost plus twice the count of surviving monochromatic triples with $r_0$.

Here $k\le5$. At $k=5$ the possible $f$ are 113 and 114 at 24, and 123 through 125 at 25. At $f=125$ we have equality in the degree-sum bound, forcing regularity of degree ten. An untouched triangle has degree sum at most $24+2p$ in $F$, since each released edge meets at most one of its vertices because a released edge cannot be a side of an untouched triangle. This is at most 26, less than 30.

In the remaining cases $p=0$. The same incidence argument as before with $l=r_0$ selected triangles gives
$$
 B=\max\left(12l,\max_{5\le M\le\lfloor(n-1)/2\rfloor}
 [l^2+2l-2(l-M)(M-3)]\right),\qquad \sum_v m_v^2\le B.
$$
The necessary comparison
$$
 [6lf-nl(n-1)]^2\le (nB-9l^2)(nqf-4f^2)
$$
fails in each case, with positive unsquared left term. This leaves exactly the $k\le4$ comparisons in the verifier.

## 8. Coverage and reproduction

For order 18, $T=76$. At $r=12$ the two remaining edge counts 89 and 90 give $h=53$ and $54$. The same test eliminates $(13,92),(13,93),(14,95),(14,96),(15,98),(15,99)$ and $(16,101)$ from the [previous list](order18-eleven.txt). This leaves [55 pairs and 257 minimum-degree profiles](order18-twelve.txt), beginning with $(13,90),(13,91)$. The list is an upper bound on possible counterexamples.

Run from this directory with Python 3 and C++20. Leave Python assertions enabled. The first three scripts check the inherited pattern table and evidence, the local reservation lemma, and the parameter bounds and scope of the saved runs. The last command recomputes the C++ evidence and compares all counters. It can take hours.

```sh
python -B check_eleven.py
python -B three_reserves.py
python -B check_twelve.py
g++ -O3 -std=c++20 twelve_light.cpp -o twelve_light
g++ -O3 -std=c++20 twelve_dense.cpp -o twelve_dense
g++ -O3 -std=c++20 max_pair.cpp -o max_pair
python -B check_twelve.py --replay
```

The [light comparisons](twelve-light.txt) give the order, pattern index, recursion nodes, crossing matrices, matrices with room for the required internal edges, matrices passing the witness degree bounds, completions, and tests of the remaining packing. For a single pattern use `./twelve_light 18 13`. The [order-18 neighborhood comparisons](twelve-dense.txt) combine the disjoint ranges of pivot degrees for each free size. For instance, `./twelve_dense 18 53 7` restricts the run to degree seven. The [degree-sum comparisons](twelve-pairs.txt) give the pass, order, free size, remainder size, row lists, mask pairs, accepted mask pairs, completed rectangles, rectangles passing the degree-sum test, and cases with at least the required number of candidate triples. Use `./max_pair 22 92 12 4` for one example. Counts can include repeated representatives. The retained evidence gives aggregate counters. Reproducing the exhaustive checks requires running the programs.

These are written arguments with exact integer computations. The extension has not been formalized in Lean. The general threshold of 59 and the published preprint are unchanged.
