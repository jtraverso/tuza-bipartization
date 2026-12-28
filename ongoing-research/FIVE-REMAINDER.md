# A five-vertex remainder at orders 19 and 20

Let $J$ have $n$ vertices, $e$ edges, and a maximum packing of $r$ edge-disjoint triangles. Write $b(J)$ for the minimum number of edges internal to a bipartition and $h=e-3r$ for the number of unused edges. Throughout, suppose
$$
 e-r>T=\lfloor n(n-1)/4\rfloor .
$$

**Results.** At order 20 the bound $b(J)\le2r$ holds whenever $h\ge70$. This settles $r=13$ and also removes cases with larger packings. At order 21 it rules out the entire pair $(r,e)=(25,146)$ by a degree argument. At order 19 we obtain restrictions on the remaining cuts. The [reservation lemma](#reserving-a-matching-of-bases-with-only-two-witnesses) applies at every order.

At $h=T-25,T-24$, the maximum degree-sum argument used at larger orders leaves up to six vertices outside two independent neighborhoods. We prove that **five suffice at both 19 and 20**. The main restriction is a bound on how often packed triangles of large degree sum can intersect. The proof of this restriction uses no enumeration.

## The free graph

We recall the inputs from [the three-witness argument](TWELVE.md#1-three-witnesses-suffice) and [the cost bounds](THIRTEEN.md#3-the-low-cost-cases). Choose a maximum packing minimizing the sum of squared degrees of its triangle-free leave $H$. A witness of a pair is a common neighbor in the leave. Open as many packed triangles as possible with at least three witnesses on one side, up to $r-5$ triangles. Retain the witnessed side of each as a base and put the other two edges into $H$. If there are $p$ openings, the resulting graph $F$ is triangle-free and has $f=h+2p$ edges. The untouched triangles are independent triples in $F$. On each triple, if two pairs have witnesses in $F$, all witnesses coincide at one vertex.

Here $r\ge13$. The [dense leave bound](DENSE-OPENINGS.md#the-exchange-argument) settles $f\ge\lfloor(n-1)^2/4\rfloor-5$, including $p=r-5$. Thus all untouched triples are light in $H$, meaning that each pair has at most two witnesses there. For every cut of cost $c$ in $F$ with $u$ monochromatic untouched triples, its cost in $J$ is at most
$$
 c+p+(r-p)+2u=c+r+2u .
$$
Hence a counterexample requires $c+2u\ge r+1$ for every cut. The earlier cost bounds exclude $b(F)\le5$ at order 19 and $b(F)\le7$ at order 20 in the two layers considered here.

## An incidence bound for triples of maximum degree sum

Let $d(v)$ denote degree in $H$. The degree sum of a light untouched triple is at most $n-1$. Indeed, there are $n-3$ other vertices. At most two extra contacts can occur, either on one pair or from one vertex seeing the entire triple. Call a light triple **tight** when equality holds. Every outside vertex then sees the triple.

**Lemma.** Consider $l$ tight triples supported on a set of $B$ vertices, all of degree at least six in $H$. Let $t_v$ count the selected triples through $v$. Then
$$
 2\sum_v t_v^2\le (B+3)l,\qquad 18l\le B(B+3).
$$

**Proof.** Suppose two selected triples through $v$ contain $x$ and $y$, respectively, with $x,y$ distinct from $v$. A third selected triple cannot contain both $x$ and $y$. Indeed, if it were $xyz$, then $v$ would have to see $z$ because $vx,vy$ are packed edges. The other neighbors of $v$ cannot see $z$ by triangle-freeness. None of them equals $x$ or $y$. Thus every one of them sees $x$ or $y$ by tightness of $xyz$. But $vx$ and $vy$ each have at most two witnesses. This accounts for at most four neighbors besides $z$, fewer than required.

Now fix a selected triple $abc$. The other triples meeting it have two vertices each outside $abc$. All these outside vertices are distinct. A repetition at the same point of $abc$ would repeat an edge, and a repetition at different points would violate the preceding argument with $abc$ as the third triple. Thus
$$
 2(t_a+t_b+t_c-3)\le B-3 .
$$
Sum over the $l$ triples, then use $\sum_v t_v=3l$ and Cauchy–Schwarz. The case $l=0$ is immediate. $\square$

## The maximum degree-sum edge

Choose $uv\in E(F)$ maximizing $q=d_F(u)+d_F(v)$. Its two neighborhoods are disjoint independent sets. With $k=n-q$ vertices remaining,
$$
 4f^2/n\le\sum_v d_F(v)^2
 =\sum_{xy\in E(F)}(d_F(x)+d_F(y))\le qf .
$$

**Order 20.** Here $f\ge70$, so $q\ge14$. Equality requires $f=70$, $p=0$ and a 7-regular leave. Every untouched triple would then have degree sum $21>19$. Thus $q\ge15$.

**Order 19.** Here $f\ge60$ and $q\ge13$. Suppose $q=13$. Then $f\le61$, $p=0$ and $F=H$. Write $x_v=d(v)-6$. We have
$$
 \sum_v x_v=2f-114,\qquad \sum_v x_v^2\le684-11f\le24.
$$
A vertex of degree at least eight has at least eight neighbors of degree at most five. Removing eight such entries leaves eleven with sum at least fourteen. Their squares and the eight removed squares total at least $8+196/11>24$, impossible. The vertices of degree seven therefore form an independent set $A$ of size at least $2f-114$. If $|A|\ge8$, cutting off $A$ costs $f-7|A|\le5$, already excluded. Hence $f=60$ and $|A|=6$ or $7$.

If $|A|=6$, the thirteen other vertices all have degree six. Every packed triple lies on them and is tight. The lemma gives $18\cdot13\le13\cdot16$, impossible.

If $|A|=7$, one vertex $w$ has degree five and the remaining set $S$ consists of eleven vertices of degree six. At most six packed triangles contain $w$, since such triangles use two of the thirteen pairs at $w$ outside $H$. Every triangle avoiding $w$ must lie entirely in $S$ and is tight. Choose seven of these and let $t_v$ be their multiplicities in $S$. The lemma gives
$$
 \sum t_v=21,\quad \sum t_v^2\le49,\quad \sum(t_v-2)^2\le9.
$$
Consequently $D=\sum(2-t_v)_+\le5$, since $\sum|t_v-2|=2D-1$. Equality $D=5$ requires all deviations to be $0,\pm1$, with five multiplicities one, two multiplicities two, and four multiplicities three. Every selected triple must then attain equality in the lemma, with multiplicity sum seven. Five triples have pattern $(1,3,3)$ and the other two have pattern $(2,2,3)$. The latter would repeat the pair of multiplicity-two vertices. Hence $D\le4$.

For $v\in S$ put $a_v=|N_H(v)\cap A|$. The seven independent vertices contribute 49 contacts, at most five of them at $w$. Thus $\sum a_v\ge44$, and $a_v\le6$. Counting their contacts with the seven triples gives
$$
 64=2\cdot44-6\cdot4\le \sum_{v\in S}t_va_v\le 7(7+2)=63 .
$$
The upper bound uses the two extra contacts allowed per light triple. This contradiction proves $q\ge14$ and completes the reduction.

## Reserving a matching of bases with only two witnesses

The following extension applies to arbitrary orders and any maximum packing. It does not require the minimum degree-square choice. A base is one side of a packed triangle, and opening it releases the other two edges. Select at most one base in each packed triangle. Permit either of the following.

* A strong base has at least three witnesses in the original leave $H$.
* A weak base has exactly two witnesses in $H$. The four vertices consisting of the base and its two witnesses must not belong to a common $K_5$ of $J$. The weak bases must form a matching, and there must not be four edges of $H$ between any two of them. Their triangles need not be vertex-disjoint.

In particular, any matching of two-witness bases whose two witnesses are nonadjacent in $J$ works. The stronger formulation also allows adjacent witnesses.

**Lemma (local finite check).** After opening all selected triangles simultaneously, the enlarged leave is triangle-free and the two-side rule holds on every untouched triangle.

**Proof.** A triangle in the enlarged leave requests three edges $01,02,12$. A violation of the two-side rule requests the four edges $01,12,23,34$ of a path, with $024$ an untouched packed triangle. The latter requests have five distinct vertices because witnesses are distinct and the three edges of $024$ are unavailable. In either case, keep every opened triangle intact except those supplying a request. The affected bases and the protected triangle, when present, are the only packed triangles we may replace.

If each affected base can be assigned a witness in $H$ so that replacement spokes are disjoint and avoid the requests, we gain a triangle. In the second case we replace $024$ by $012$ and $234$. If no weak base is affected the earlier [three-witness lemma](TWELVE.md#1-three-witnesses-suffice) applies. Otherwise the [local verifier](check_two_witnesses.py) uses the same request placements and checks all nonempty subsets of affected bases designated weak that form a matching.

Let $V$ be the set of affected base endpoints. For each base record two or three actual witnesses as appropriate. A witness blocked by a requested edge of $H$ is recorded by label. Among the others, those in $V$ are recorded by label and the rest by count. The only possible blocked labels are endpoints of requested edges of $H$. Extra coincidences among unrecorded labels are allowed.

The algorithm tries to assign unblocked witnesses outside $V$ greedily in every order. Each previously assigned incident base can forbid at most one such label. For the remaining bases it tries assignments among the recorded unblocked labels in $V$. These spokes cannot conflict with the first assignments because both endpoints are in $V$. If this sufficient test fails, write $U$ for the set of edges of the affected and protected triangles and $D$ for the requested edges in $H$ together with the spokes of all explicitly recorded witnesses. In particular $D\subseteq H$.

| Request | Four cross edges | Five-clique | Four lists | Direct augmentation |
|---|---:|---:|---:|---:|
| Triangle | 3 | 0 | 0 | 0 |
| Path | 8,259 | 914 | 2 | 144 |

The counts refer to partial descriptions left after the greedy and local tests. The first two outcomes contradict the assumptions. In the first case all four cross edges between two weak bases belong to $D$. In the second, two witnesses in $D$ of one weak base are joined by an edge of $U$ and a fifth vertex sees all four vertices in $U\cup D$.

In the four-list column there are two disjoint weak bases and two strong bases. All witnesses are unblocked and outside $V$. Give the weak bases the same label if their lists meet. The strong bases can then take two distinct remaining labels. Otherwise the weak lists are disjoint. With two chosen weak labels, the only failure would be if both strong lists were the identical set of three labels containing both chosen labels. If the strong lists coincide, choose one weak label outside that common set, possible since the two disjoint weak lists contain four labels in total. This gives an assignment in every case.

For the last column the verifier constructs a packing of $|U|/3+1$ triangles in $U\cup D$, or reserves one base $b$ separately and constructs $|U|/3$ triangles in $(U\cup D)\setminus\{b\}$. In the second alternative the number of available witnesses of $b$ outside $V$ exceeds the number of vertices outside $V$ incident to $D$. Choose one incident to no edge of $D$. Its spokes are in $H$, hence avoid $U$ as well. Both alternatives increase the packing. This proves the lemma. $\square$

The five-clique condition matters even for a single weak base. In $K_5$ use two triangles with just their apex in common. Their opposite sides are disjoint, each with the two ends of the other as witnesses. Opening one leaves distinct witnesses on two sides of the untouched triangle.

## Applying the five-vertex bound

We use [the maximum degree-sum check](THIRTEEN.md#an-edge-of-maximum-degree-sum) at cost at least eight. The earlier run started at order 21. The [new comparisons](five-remainder.txt) cover the following ranges.

| Order | $h$ | $f$ covered by the check | Cost floor used |
|---:|---|---|---:|
| 19 | 60, 61 | 62–75 | 8 |
| 20 | 70, 71 | 70–84 | 8 |

Put $j=\lfloor (f-(T-25))/2\rfloor$. In either range this equals the total number of openings. There must be at least $13-j$ pair-disjoint untouched triples. Each has at most $2+2j$ witnesses per pair in $F$, since each new witness requires a new edge. This remains true when we open weak bases **after** all strong bases. We only need weak bases at 19, and then use at most one, stopping as soon as $f\ge62$.

For clarity, the finite step is an enumeration of constrained free graphs. We summarize its coverage here. Let $A,B$ be the neighborhoods at a maximum degree-sum edge and let $R$ be the remainder. Each of the $k$ vertices of $R$ misses both pivots. The check generates the triangle-free graphs on $R$ in nonincreasing degree order and, on each side, the lists of neighbor sets in $R$. These are independent sets. Pivots have empty sets. Other vertices on each side can be sorted by these sets. The sides are oriented so that $A$ sends at least as many edges to $R$ as $B$ does. Twins in $R$ can be ordered by their degrees into $A$.

If $a=|A|$, $b=|B|$, $g=e(F[R])$ and $t_A,t_B$ count the two sets of contacts, the number of missing pairs across $A,B$ is
$$
 D=ab+g+t_A+t_B-f .
$$
Each vertex in $A$ has degree at most $b$ by the opposite pivot, so it must miss at least as many members of $B$ as it sees in $R$. The analogous bound holds in $B$. Two masks that intersect force the corresponding pair to be missing. Along a column the excess of this requirement over the mask size, if positive, is charged against $D-t_B$. At completion the degree-sum inequality on each edge gives further necessary losses. Optional deletions are then made in the remaining rectangle, preserving the pivots. Equal-mask rows can be sorted by the number of optional deletions and equal-mask columns by their deletion vectors. These permutations preserve the row counts. The [full construction](TWELVE.md#reconstructing-the-remaining-graphs) explains the intermediate bounds.

For each placement of $R$ with $A$ opposite $B$, a cost below eight suffices to discard that placement's graph under the cost assumption. For each completed graph keep all independent triples satisfying the cap and the two-side rule. If the cost of a placement plus twice the number of all monochromatic candidates is at most 13, that cut suffices. Otherwise, test for $13-j$ candidates with no common pair. The search stops if any completion survives. None did in the 57 comparisons at order 19 or the 62 comparisons at order 20.

**Consequence at 20.** The low-cost result already covers costs through seven. The five-vertex argument and the comparison therefore settle both layers at every $r$. Together with [the previous bound](TWELVE.md), this proves
$$
 n=20,\quad e-r\ge96,\quad h\ge70\quad\Longrightarrow\quad b(J)\le2r.
$$
In particular $r\le13$ suffices since $h\ge96-2r$. This also removes pairs up to $r=19$.

**Consequence at 19.** Let $F$ first use only the $p$ strong openings. Let $m$ be the maximum size of a matching of eligible weak bases among the untouched triangles, with no four cross edges of $H$ between two of them. Since two sides of the same triangle share a vertex, such a matching uses distinct triangles. If $b(F)\ge8$ and $h+2(p+m)\ge62$, make only enough additional openings to reach the checked range. The cost cannot decrease when adding edges. The new lemma gives precisely the required triangle-freeness and two-side rule. Therefore a counterexample must satisfy
$$
 b(F)\in\{6,7\}\quad\text{or}\quad
 \bigl(b(F)\ge8\ \text{and}\ p=m=0\bigr).
$$
In the latter case $F=H$. Every packed side has at most two witnesses. If it has two, together with the side they must lie in a five-clique of $J$. Otherwise a **single** additional opening suffices. Thus this restriction needs only the one-base case of the lemma. The two layers remain open at 19.

## A consequence at order 21

Here is a way of using the bound at 20 without assuming that every packing number has been settled there.

**Proposition.** Suppose $n=21$, $\delta(J)\ge10$, $e\ge138$, $e-r\ge116$ and
$$
 e-3r\ge71,\qquad e+2r+1\ge193,\qquad K=e-2r-1\le99 .
$$
Then $b(J)\le2r$.

**Proof.** Suppose otherwise. Let $k$ be the maximum degree, so $k\ge14$. Fix a vertex of degree $k$ and write $X$ for its neighborhood. If there is a matching of size $j=\lfloor k/2\rfloor$ in $X$, delete its edges and the center. The resulting graph of order 20 has $e'=e-k-j$ edges and packing number $r'\le r-j$, since the reserved edges give $j$ triangles through the center. Hence
$$
 e'-r'\ge e-r-k\ge96,\qquad e'-3r'\ge e-3r-k+2j\ge70 .
$$
By the order-20 result its cut costs at most $2r'$. Restoring the matching costs at most $j$, and the center costs at most $j$ on its cheaper side. This is impossible.

Apply the [odd-group argument](ORDERS19-21.md#passing-a-degree-obstruction-through-three-orders) in $X$ with $m=\lfloor k/2\rfloor-1$. For some separator of size $a\le m$, the other $t=k-a$ vertices form $k-2m+a$ odd groups with no edges between groups. Each group has size at least $k-10-a$ since the internal minimum degree is at least $k-11$. Put $g=k-2m+a$ and let $p$ be the smallest positive odd integer at least $k-10-a$. We need $gp\le t$. By putting all excess vertices in one group, the union spans at most
$$
 z=\binom{t-(g-1)p}2+(g-1)\binom p2
$$
edges. Summing degrees inside and outside that union gives
$$
 193\le 2e-K\le2z+(21-t)k,\qquad 10t-2z\le K\le99 .
$$

Here are the short arithmetic details. The middle column retains the separator sizes that fit by the lower bound on the odd group sizes. The last column also imposes both degree inequalities.

| $k$ | Sizes that fit | Sizes surviving both inequalities |
|---:|---|---|
| 14 | 0–6 | none |
| 15 | 0, 4–6 | none |
| 16 | 0, 1, 5–7 | 0 |
| 17 | 6, 7 | none |
| 18 | 0, 7, 8 | 0 |
| 19 | 8 | none |
| 20 | 9 | none |

For $a=0$ the sizes are $7,9$ at degree 16 and $9,9$ at degree 18. The degree sum outside the closed neighborhood gives $e\le k+e(X)+k(20-k)$, at most 137 and 126, respectively. This finishes the proof. $\square$

In particular, at $(r,e)=(25,146)$ the [previous list](open19-21.txt) allowed only minimum degrees 10, 11 and 12. This removes the entire pair. At $(24,144)$ it leaves only minimum degree nine.

## Transfer and remaining profiles

The [transfer check](transfer_reservations.py) starts from [the preceding list](open19-21.txt) and uses the preceding proof at 20. In the [degree transfer](ORDERS19-21.md#a-joint-test-at-a-minimum-and-a-maximum-vertex) let $d,H$ denote minimum and maximum degree, respectively, and $k$ one of these two degrees. The following refinements apply at every order.

* The minimum vertex forces $2e\le d+(n-1)H$. On a set of $t$ neighbors spanning at most $z$ edges, the central vertex is outside. The crossing count is therefore at least $\max(0,td-2z,2e-k-(n-1-t)H-2z)$. Use this bound also in the expectation for moving vertices.
* After deleting a separator in the neighborhood, let the odd groups have sizes $p_i$ with sum $w$. A member of the group of size $p_i$ misses all $w-p_i$ vertices in the other groups. Consequently
$$
 2e\le k+(n-1-w)H+\sum_i p_i\min(H,n-1-w+p_i).
$$

For each possible maximum degree we test both extreme degrees. A full reservation is allowed if the density condition may fail in the child or if a child of the right edge count, packing number at most $r-\lfloor k/2\rfloor$, and admissible minimum degree occurs on the preceding list. At order 18 that list is empty. In the absence of such a reservation we require the odd-group bounds. We retain a profile if some maximum degree passes. No realization is asserted for the [remaining profiles](after-reservations.txt).

| Order | Earlier pairs | Remaining pairs | Earlier degree profiles | Remaining degree profiles |
|---:|---:|---:|---:|---:|
| 19 | 91 | 91 | 532 | 532 |
| 20 | 177 | 164 | 1,339 | 1,250 |
| 21 | 241 | 240 | 2,184 | 2,160 |

## Reproduction

Run in this directory with Python 3, assertions enabled, and a C++20 compiler supporting the Clang or GCC bit-count builtins. The last command repeats the full searches and can take considerable time. On Windows use the corresponding executable name.

~~~sh
python -B check_two_witnesses.py
python -B check_remainder.py
python -B transfer_reservations.py
clang++ -std=c++20 -O3 pairs1920.cpp -o pairs1920
python -B check_remainder.py ./pairs1920
~~~

The [search](pairs1920.cpp) uses the combinatorial code of [the earlier verifier](pairs13.cpp) with the order guard changed. For the local Clang toolchain the standard library calls were replaced by fixed storage for at most 1,400 triples, bit-count builtins and plain output. There are at most $\binom{20}{3}=1140$ triples. The columns after the tag give the packing parameter, order, free size, remainder size, first-side lists, mask pairs, accepted mask pairs, completed rectangles, rectangles passing the degree-sum test, and cases with enough candidate triples before testing their compatibility. Counts can include repeated representatives. An unresolved case terminates the search with its adjacency masks. The short check verifies the index and the arithmetic table. It cannot certify the exhaustive search from counters alone.

The new incidence bound is a written proof. The reservation lemma uses a finite local verification, and the application also relies on the preceding finite results and the new searches. There is no new Lean formalization or Certo certificate.
