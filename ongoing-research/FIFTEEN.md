# Fifteen triangles and the bound T minus 29

**Theorem (computer-assisted).** Let $J$ be a simple graph of order $n\ge23$. Write $e=e(J)$, $r=\nu_3(J)$, $b=b(J)$ for the minimum internal edge count of a bipartition, $h=e-3r$, $T=\lfloor n(n-1)/4\rfloor$, and $Q_i=\lfloor(n-i)^2/4\rfloor$. Then
$$
 e-r\ge T+1,\qquad h\ge T-29\quad\Longrightarrow\quad b\le2r.
$$
In particular, the density condition alone suffices if $r\le15$, since $h=(e-r)-2r$. For larger packings the conclusion includes $e\ge T+3r-29$ under the same density condition. This is a restriction on the leave size, so the theorem by itself does not lower the unrestricted threshold.

## 1. Opening the packing

By [the previous theorem](FOURTEEN.md), only $h=T-29,T-28$ remain, and both require $r\ge15$. Minimize the sum of squared leave degrees among maximum packings. Write $H$ for this leave. As in [the three-witness argument](TWELVE.md#1-three-witnesses-suffice), open as many triples having at least three common neighbors of some pair in $H$ as possible, up to $r-5$. Opening keeps that pair in reserve and returns the other two edges. If there are $p$ openings, the enlarged leave $F$ is triangle-free and has $f=h+2p$ edges. Each untouched triple is independent in $F$. If two of its pairs have common neighbors, all three pairs have the same singleton witness set.

The [dense case](DENSE-OPENINGS.md#the-exchange-argument) covers $f\ge Q_1-5$, including $p=r-5$ since $f\ge T-9$. Otherwise each untouched pair has at most two witnesses in $H$ and at most $2+2p$ in $F$. In any cut of $F$ of cost $c$ let $u$ count the monochromatic untouched triples and $X$ the crossing edges of $H$. Putting back the bases and the untouched triples costs at most $r+2u$. A counterexample therefore requires
$$
 c+2u\ge r+1\ge16,\qquad X\ge T-29-c. \tag{1}
$$

## 2. Sharing a deletion budget

Fix an edge of $F$ maximizing the sum $q$ of its endpoint degrees. Its neighborhoods $A,B$ are disjoint independent sets. Let $a=|A|$, $b'=|B|$, and $R=V(F)\setminus(A\cup B)$, with $k=n-q$. Keep $A,B$ on opposite sides, and place $R$ as cheaply as possible. This cost is independent of the still undecided cross pairs between $A$ and $B$.

Suppose all edges touching $R$ have been fixed. Start with all still possible cross pairs present and allow $D$ more deletions. Use the [compatible reservation bound](FOURTEEN.md#reserving-compatible-triples-before-the-cross-pairs-are-fixed) with cap $2+2p$. Let $P$ count eligible same-side nonedges inside $R$ and $S$ count candidate triples entirely in one neighborhood. A triple of the latter kind has the opposite pivot as a common witness. Every other vertex must lose all but at most one of its contacts with the triple. Thus its required losses must fit in $D$, and no second vertex may have two permanent contacts.

For $v\in R$ take the vertices $x$ in its own neighborhood class (either $A$ or $B$ on the same side) that miss $v$ and have no permanent common neighbor with $v$. For each such $x$ put $d_x=|N(v)\cap N(x)|$ in the current graph. Keep the costs at most $D$, and sort them as $d_1\le\cdots\le d_{m_v}$. Then
$$
 u\le P+S+\sum_{v\in R}\max\{t: 0\le2t\le m_v,\ \sum_{j=1}^{2t}d_j\le D\}. \tag{2}
$$
Here $t$ is integral. A triple with at least two vertices in $R$ consumes a distinct pair counted in $P$. In a triple $vxy$ with only $v$ in $R$, the opposite pivot sees $x,y$ and misses $v$. Neither $vx$ nor $vy$ can have a witness in the completion. All current common neighbors for $vx$ must therefore lose their edge to $x$, since their edge to $v$ is fixed. For this fixed $v$ the partners are distinct by pair-disjointness, so their required deletions are distinct. This proves (2). The same deletion may be useful for two different vertices of $R$, which is why the budget is applied separately at each vertex. The verifier only needs the weaker upper bound $\lfloor m_v/2\rfloor$ for each maximum.

## 3. Cuts of small cost

Use a minimum cut of $F$. For $23\le n\le27$ put $C=7$ and for $28\le n\le39$ put $C=9$. If $c\le C$, equation (1) forces at least four monochromatic untouched triples. At $27\le n\le39$ the [four-triple contact bound](THIRTEEN.md#3-the-low-cost-cases) gives
$$
 X\le\max(Q_4+6,Q_5+9)<T-29-C.
$$
At orders 23 through 26, [light15.cpp](light15.cpp) uses the [25 patterns](four.txt) of four pair-disjoint triples and the [crossing matrix argument](TWELVE.md#5-four-light-triangles-at-1821). The new crossing floor is $T-36$. We require between $\max(0,T-29-X)$ and $\min(7,T-28-X)$ internal edges of $H$. Each of the four triples has witness cap two in $H$. For a witness $y$ opposite $x$ the energy exchange requires $d_H(y)\le d_H(x)+2$. Each internal neighbor forbids all its crossing contacts by triangle-freeness, yet the crossing degree in $F$ must be at least the internal degree in $H$ by switching that vertex. Finally eleven more triples would be required in $H$, with the two-side and energy conditions but without the light cap. The [100 records](light15.txt) count 73,593,604 completed crossing matrices including repeats. Only 63 internal placements pass the switch test. None reaches the final packing search.

## 4. Ruling out large remainders by variance

The degree sum satisfies $\sum d_F(v)^2\le qf$, so $k\le n-\lceil4f/n\rceil$. Write
$$
 p=\lfloor(f-T+29)/2\rfloor,\qquad L=15-p.
$$
Choose $L$ untouched triples and let $m_v$ now denote their incidence counts. The degree sum of any such triple in $H$ is at most $n-1$ by the witness cap and two-side rule. Each returned edge increases this sum by at most one, because the triple is independent in $F$. Thus
$$
 \sum_v m_vd_F(v)\le L(n-1+2p).
$$
If $M=\max m_v\le4$, then $\sum m_v^2\le12L$. Otherwise a triple outside a group of $M$ through one vertex can intersect at most three members of the group. Counting intersecting pairs of triples gives the upper bound
$$
 B=\max\left(\{12L\}\cup\{L^2+2L-2(L-M)(M-3):5\le M\le\min(L,\lfloor(n-1)/2\rfloor)\}\right)
$$
on $\sum m_v^2$. The upper limit follows from pair-disjointness at the vertex of highest multiplicity. Apply Cauchy–Schwarz to the centered incidence and degree vectors. Whenever the left side is positive we obtain
$$
 6fL-nL(n-1+2p)\le\sqrt{(nB-9L^2)(nqf-4f^2)}. \tag{3}
$$
This also works after openings. For example, at $(n,f,k)=(27,148,5)$ we have $p=1$ and $L=14$. The left side is 1,848 and its square exceeds the right square by 2,306,880.

For orders 23–26 we need only $k\le5$, and for 27–39 only $k\le4$. Indeed the seven exceptions allowed by the degree average are $(23,97,6)$, $(27,146\ldots148,5)$, $(28,160\ldots161,5)$, and $(29,174,5)$. Each violates (3) by at least 449,880 after squaring.

Five more cases satisfy the same strict exclusion, with square gaps at least 219,024. They have $k=5$ and $(n,f)$ equal to $(24,114),(25,124),(25,125),(26,134),(26,136)$.

## 5. Reconstructing the remaining cuts

For $k=0$ the cut costs zero. For positive $k$ the [947 comparisons](pairs15.txt) apply the [two-neighborhood construction](FOURTEEN.md#4-the-remaining-cuts) with cost floor $C+1$. The [verifier](pairs15.cpp) uses the same column loss, reconstruction, and pair-disjointness tests, with the new $L,p$ and the right side 16 in (1). At $n\le26$ it applies the weaker form of (2) before completing the cross pairs. At higher orders it suffices to check (1) after reconstruction, even counting every candidate separately.

Here are the extra reductions for $k=5$. Let $g=e(F[R])$, $t_A=e(A,R)\ge t_B=e(B,R)$, and $D_0=ab'+g+t_A-f$. There must be $t_B+D_0$ missing pairs across $A,B$. The two pivots have no contacts with $R$. A vertex in $B$ has degree at most $a$ by its pivot edge, so its missing cross pairs pay at least its contacts with $R$. Likewise the total missing count is at least $t_A$. This gives $D_0\ge0$ and $t_A,t_B\ge f-ab'-g$.

* By the degree sum inequality, $\sum_v(2d_F(v)-q)^2\le q(nq-4f)$. The larger-degree pivot and all its neighbors already contribute at least $(1+\max(a,b'))(a-b')^2$.
* At $v\in R$ put $x=d_A(v),y=d_B(v),d=x+y+d_R(v)$. Each of its $x$ neighbors in $A$ has degree at most $q-d$, costing at least $(d-a)_+$ extra missing cross pairs beyond that neighbor's contacts with $R$. Thus $x(d-a)_+\le t_B+D_0-t_A\le D_0$. Likewise $y(d-b')_+\le D_0$. Both estimates increase weakly with $y$. Use the largest possible $y\le b'-1$ at each vertex. These upper bounds must sum to at least $f-ab'-g$ and must give $g+\sum_v\min(x,y)\ge C+1$ by placing the vertices of $R$ individually.
* A column of $B$ with mask $S\subset R$ must miss all rows whose mask meets $S$. If there are $j$ such rows, put $\ell(S)=(j-|S|)_+$. The sum of these losses is at most $D_0$. Since the pivot column is empty, $t_B\le D_0+(b'-1)\max_S(|S|-\ell(S))$. We can omit masks with $\ell(S)>D_0$.
* For twins of $R$ choose the first differing row of $A$ to hit the earlier twin. Indeed, among twin permutations take the lexicographically least sorted list of numerical row masks. Swapping twins in violation of the rule would strictly decrease that list. Ties of rows before this first difference are unaffected. For $k<5$ the earlier ordering by total incidence is retained.

At $(n,f,k)=(23,99,5)$ we also ran the stronger version of (2). Keeping the full deletion cost for each partner reduces completed graphs from 610,128 to 600,656. The number passing the degree test falls from 138,989 to 138,533. Both versions leave three graphs with enough individual proposals. None survives the remaining cut and compatibility tests. These counts include repeated representatives.

No reconstruction passes all tests. Together with Sections 3 and 4 this proves the result through order 39.

## 6. Larger orders

At $40\le n\le52$ repeat the [pentagon proof](FOURTEEN.md#2-a-uniform-pentagon-argument) with the following constants. Put $A_i=5i^2+2i(n-5i)$. The inequalities
$$
 A_i+2(n-5i)-7+Q_{5i+7}<T-29\quad(i=0,1),\qquad
 A_2+Q_{11}+1<T-29
$$
leave at most two successive shortest odd cycles, each a pentagon. In the two-cycle case $Q_2+4-f\le4<\lfloor(n-10)/2\rfloor$, giving a cut of cost at most nine as before.

For one pentagon let $a,b'$ now be the exterior part sizes, $z=n-5$, and $D$ the number of missing exterior pairs across the parts. Put $U=20-Q_5+ab'$. Since $Q_1+1-f\le20$, the number of missing pentagon contacts is at most $U-D$. A good vertex has two contacts and misses at most one opposite vertex. If both parts have good vertices but no adjacent good pair, each vertex with two contacts misses at least one opposite vertex. There are at least $2(z-U+D)-2D\ge30$ good vertices, impossible. The adjacent good pair costs at most four in the contact placement and the last cycle vertex at most $1+\lfloor\sqrt D\rfloor\le5$.

If one part of size $a$ has no good vertex, the same argument gives $D\le2(U-a)\le6$ and $b'>2(U-a)$. A vertex of the opposite part therefore has two contacts and sees the entire first part. Only three cycle vertices can have neighbors on both sides. The cheaper placements cost at most $\sqrt{6D}$ in exterior edges, and cannot be constant around the cycle since $2\min(a,b')-U+D>\sqrt{6D}$. This adds at most three cycle edges. Hence $c\le9$ in all cases. Two monochromatic triples already contradict
$$
 T-38\le X\le\max(Q_3+4,Q_6+n+1).
$$
For $n\ge53$, $T-29\ge Q_2+5$ and $Q_1+1-f\le17$. The [one-pentagon estimate](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) gives $c\le5$ and $X\ge T-34>Q_3+6$, again impossible. The three numerical comparisons follow by checking 53 through 56 and shifting by four, which increases $T$ by $2n+3$ and $Q_i$ by $2(n-i)+4$.

## 7. Reproduction

Run the [previous checks](FOURTEEN.md#5-reproduction), then run these commands from this directory.

~~~sh
python -B check_fifteen.py
g++ -O3 -std=c++20 light15.cpp -o light15
g++ -O3 -std=c++20 pairs15.cpp -o pairs15
python -B check_fifteen.py --replay
~~~

For the optional comparison in Section 5 use
~~~sh
g++ -O3 -std=c++20 -DSHARED_BUDGET pairs15.cpp -o joint15
python -B check_fifteen.py --joint
~~~

The [short check](check_fifteen.py) verifies the numerical inequalities, variance exclusions, index coverage, and counter consistency. Full replay recomputes the finite searches. The record fields have the [previous meanings](FOURTEEN.md#5-reproduction), now with threshold 15. This is a written argument with integer computation. No new Lean or Certo verification is claimed.
