# Seventeen triangles and a leave of size T minus 33

**Theorem (computer-assisted).** Let $J$ be a finite simple graph of order $n\ge30$, with $e$ edges and a maximum packing of $r$ edge-disjoint triangles. Write $b$ for the least number of internal edges of a bipartition, $h=e-3r$, $T=\lfloor n(n-1)/4\rfloor$ and $Q_i=\lfloor(n-i)^2/4\rfloor$. Then
$$
 e-r\ge T+1,\qquad h\ge T-33 \quad\Longrightarrow\quad b\le2r.
$$
In particular this proves the implication under the density hypothesis alone for $r\le17$, since $h\ge T+1-2r$.

The [sixteen-triangle theorem](SIXTEEN.md) handles $h\ge T-31$. For $n\ge42$ the [pentagon argument](PENTAGON-DEFICIT.md) needs only $h\ge Q_2-d$ with $d\ge4$. Indeed, $T-Q_2$ is 30 at order 42 and is nondecreasing thereafter. To see the monotonicity, compare the increments $\lfloor(n+1)n/4\rfloor-\lfloor n(n-1)/4\rfloor$ and $\lfloor(n-1)/2\rfloor$. Thus it suffices to consider
$$
 30\le n\le41,\quad h\in\{T-33,T-32\},\quad r\ge17.
$$

## 1. A common cut bound

Choose a maximum packing minimizing the sum of squared degrees of its leave $H$. Use the [three-witness construction](TWELVE.md#1-three-witnesses-suffice). Open as many packed triangles as possible with at least three witnesses on one pair in $H$, up to $r-5$ triangles. Each opening reserves that pair and releases the other two edges. If there are $p$ openings, the enlarged leave $F$ is triangle-free and has $f=h+2p$ edges. The [dense case](DENSE-OPENINGS.md#the-exchange-argument) applies if $f\ge Q_1-5$. This includes $p=r-5$, which gives $f\ge T-9$.

Otherwise $p=\lfloor(f-T+33)/2\rfloor$. We still need $L=17-p$ pair-disjoint independent triples in $F$. Each of their pairs has at most two witnesses in $H$ and at most $2+2p$ in $F$. Two witnessed pairs in the same triple force the same singleton witness set on all three pairs in $F$.

For a cut of $F$ with $c$ internal edges, let $u$ count untouched triples on just one side and $X$ the crossing edges of $H$. Restoring the reserved pairs costs at most $p$ edges. The other $r-p$ triangles cost one edge each, with two additional edges for each monochromatic triangle. Hence a counterexample requires
$$
 c+2u\ge r+1\ge18,\qquad X\ge T-33-c. \tag{1}
$$

Let $C=8$ at order 30, $C=10$ at 31, and $C=11$ from 32 to 41. In a cut with $c\le C$, inequality (1) forces at least four monochromatic triples. The [four-triple contact bound](THIRTEEN.md#3-the-low-cost-cases) gives
$$
 T-33-C\le X\le\max(Q_4+6,Q_5+9)<T-33-C.
$$
For example, at order 30 the lower bound is 176 and the upper bound is 175. No enumeration of crossing matrices is needed in this step.

## 2. Bounding the number of vertices outside two neighborhoods

Choose an edge maximizing the sum $q$ of its endpoint degrees in $F$. The two neighborhoods $A,B$ are disjoint independent sets, with $k=n-q$ vertices left over in $R$. The sum of squared degrees is at most $qf$, so $k\le n-\lceil4f/n\rceil$. The case $k=0$ gives a cut of cost zero.

As in the [centered incidence inequality](FIFTEEN.md#4-ruling-out-large-remainders-by-variance), select $L$ untouched triples and set
$$
 V=\max\left(\{12L\}\cup\{L^2+2L-2(L-m)(m-3):
 5\le m\le\min(L,\lfloor(n-1)/2\rfloor)\}\right).
$$
Here $V$ bounds the sum of the squares of the vertex multiplicities in those triples. Their combined degree sum in $F$ is at most $L(n-1+2p)$, as each released edge meets an independent triple in at most one vertex. Cauchy–Schwarz gives
$$
 6fL-nL(n-1+2p)\le\sqrt{(nV-9L^2)(nqf-4f^2)}.
$$
Squaring when the left side is positive rules out 50 triples $(n,f,k)$, with smallest positive difference 32,400. The remaining 713 triples have $1\le k\le4$.

## 3. Compatibility and verification

Use the [two-neighborhood reconstruction](FIFTEEN.md#5-reconstructing-the-remaining-cuts), with its column budgets and twin ordering at each $k$. For every placement of $R$ with $A,B$ opposite we must have $c\ge C+1$. At order 30 we also use [the shared deletion bound](SIXTEEN.md#4-compatibility-before-completion) before completing the optional cross pairs.

Specifically, for the cheapest placement under consideration, fix a vertex $v\in R$. A monochromatic untouched triple $vxy$ with both partners in the same neighborhood class has the opposite pivot witnessing $xy$ and missing $v$. The other two pairs must have no witnesses after completion. For each eligible partner $x$ let $d_x$ be the current number of common neighbors with $v$. Exclude partners with a permanent witness. Given $D$ remaining deletions, $t$ triples of this kind require the sum of the $2t$ smallest costs to be at most $D$. Indeed the required deletions use different partners, hence different edges. We impose this condition separately for each $v$, allowing different vertices to benefit from the same deletion. The bound for triples entirely in a class and the bound by pairs inside $R$ are unchanged.

At completion the program tests the maximum degree sum, the witness conditions, inequality (1) for each placement even counting all eligible monochromatic triples, and the existence of $L$ pair-disjoint triples. The [records](pairs17.txt) have no surviving case. This proves the theorem.

### Reproduction

Run the earlier checks linked above. Then in this directory run

~~~sh
python -B check_seventeen.py
g++ -O3 -std=c++20 pairs17.cpp -o pairs17
python -B check_seventeen.py --replay
~~~

The [short checker](check_seventeen.py) verifies the arithmetic, the exact index set, and the counter inequalities. Full replay regenerates the integer records with the [C++ program](pairs17.cpp). This is a written argument with a finite computation. The published preprint and the scope of its Lean formalization are unchanged.
