# Sixteen triangles and a leave of size T minus 31

**Theorem (computer-assisted).** Write $T=\lfloor n(n-1)/4\rfloor$ and $Q_i=\lfloor(n-i)^2/4\rfloor$. For a simple graph $J$ of order $n\ge25$, let $e=e(J)$, $r=\nu_3(J)$, and $h=e-3r$. Then
$$
 e-r\ge T+1,\quad h\ge T-31\qquad\Longrightarrow\qquad b(J)\le 2r,
$$
where $b$ denotes the least number of edges internal to a bipartition. Since $h\ge T+1-2r$, the second hypothesis is automatic for $r\le16$.

For $n\ge39$ the [pentagon deficit theorem](PENTAGON-DEFICIT.md) is stronger. We prove the claim here for $25\le n\le38$. We use the [fifteen-triangle theorem](FIFTEEN.md), including its reconstruction and compatibility arguments. That theorem handles $h\ge T-29$. It remains to consider
$$
 h\in\{T-31,T-30\},\qquad r\ge16.
$$

## 1. Reserving the triangles

As in [the opening construction](TWELVE.md#1-three-witnesses-suffice), use a maximum packing minimizing the sum of squared degrees of its leave $H$. A witness of a pair is a common neighbor. Open as many triples as possible with three or more witnesses on some pair in $H$, up to $r-5$. Each opening adds the two other sides to the leave. The resulting graph $F$ is triangle-free. Write $p$ for the number opened and $f=h+2p$. If $f\ge Q_1-5$ the [dense argument](DENSE-OPENINGS.md#the-exchange-argument) applies. In particular, reaching $p=r-5$ gives $f\ge T-9$ and suffices.

Otherwise we can recover the parameters from $n$ and $f$ by writing
$$
 p=\left\lfloor\frac{f-T+31}{2}\right\rfloor,\qquad L=16-p,\qquad D_*=2+2p.
$$
There are at least $L$ untouched triples, each independent in $F$ and with no pair repeated. Each pair has at most two witnesses in $H$ and at most $D_*$ in $F$. If two pairs in one triple have witnesses, all three witness sets are the same singleton.

For any cut of $F$ with $c$ internal edges let $X$ count crossing edges of $H$, and let $u$ count monochromatic untouched triples. Replacing the reserved bases and the untouched triangles adds at most $r+2u$ internal edges. Consequently every counterexample satisfies
$$
 c+2u\ge17,\qquad X\ge T-31-c. \tag{1}
$$

## 2. Inexpensive cuts

Take a minimum cut of $F$. Put $C=7$ through order 28, $C=9$ at 29, and $C=10$ above 29. If $c\le C$ then $u\ge4$. From 28 through 38, [four-triple contact counting](THIRTEEN.md#3-the-low-cost-cases) gives the contradiction
$$
 T-31-C\le X\le\max(Q_4+6,Q_5+9)<T-31-C.
$$

For orders 25–27, [light16.cpp](light16.cpp) uses the same [25 patterns](four.txt) and [crossing-matrix enumeration](TWELVE.md#5-four-light-triangles-at-1821). The new lower bound is $X\ge T-38$. There must be between $\max(0,T-31-X)$ and $\min(7,T-30-X)$ internal edges of $H$. The four chosen triples satisfy the witness cap two and the two-side rule. For each witness opposite $x$ its degree in $H$ is at most $d_H(x)+2$ by the exchange minimizing degree energy. At each vertex, all cross contacts of its internal neighbors in $H$ are forbidden in $F$ by triangle-freeness. The remaining available crossing degree must be at least the internal degree in $H$, since switching this vertex cannot improve the chosen cut. The [75 records](light16.txt) count 437,837 crossing matrices, with repetitions. No internal placement passes the switch test. The additional search for twelve further triples is never needed.

## 3. Large cut costs and the incidence bound

Take an edge of $F$ maximizing its degree sum $q$, let $A,B$ be the independent sets given by its endpoint neighborhoods, and let $R$ be the remaining $k=n-q$ vertices. By $\sum_v d_F(v)^2\le qf$ we have $k\le n-\lceil4f/n\rceil$. The case $k=0$ is bipartite. For the rest use the [centered incidence inequality](FIFTEEN.md#4-ruling-out-large-remainders-by-variance). With
$$
 V=\max\left(\{12L\}\cup
 \{L^2+2L-2(L-m)(m-3):5\le m\le\min(L,\lfloor(n-1)/2\rfloor)\}\right)
$$
we must have
$$
 6fL-nL(n-1+2p)\le\sqrt{(nV-9L^2)(nqf-4f^2)}.
$$
Indeed $V$ bounds the squared incidence sum of $L$ triples, whose combined degree sum in $F$ is at most $L(n-1+2p)$. Each released edge hits at most one vertex of any fixed independent triple. The verifier squares only when the left side is positive. This eliminates 40 parameter triples $(n,f,k)$, with smallest positive square gap 14,136.

For the remaining 852 triples, [pairs16.cpp](pairs16.cpp) uses the [degree-sum reconstruction](FIFTEEN.md#5-reconstructing-the-remaining-cuts) with the column budgets and twin order at every positive $k$. Each side has a distinguished pivot with no contacts in $R$. Two intersecting masks on opposite sides force the corresponding pair to be absent. The code checks all placements of $R$ keeping $A,B$ opposite, and requires cost at least $C+1$. At completion, the two-side rule and $D_*$ give the candidate triples. For each tested cut the total number of monochromatic candidates must be sufficient for (1). At least $L$ candidates must be simultaneously available without reusing a pair.

## 4. Compatibility before completion

At orders through 29 the full [shared deletion inequality](FIFTEEN.md#2-sharing-a-deletion-budget) is now part of the search. Suppose $D$ optional deletions remain across $A,B$. Fix a cheapest placement of $R$ with $A,B$ opposite. For $v\in R$ consider possible partners $x$ in the class on its side, omitting neighbors and pairs with a permanent common neighbor. Sort the current numbers of common neighbors as $d_1\le d_2\le\cdots$. At most
$$
 t_v=\max\{t:2t\text{ partners are available and }\sum_{i=1}^{2t}d_i\le D\}\tag{2}
$$
monochromatic triples can meet $R$ in just $v$. In fact, the opposite pivot sees both partners and misses $v$. Thus each partner must lose every common neighbor with $v$. The required deletions are distinct for distinct partners of the same vertex. Different vertices of $R$ may share a deletion, so the budget is applied separately at each.

Add $\sum_v t_v$ to the number of eligible same-side pairs in $R$ and the number of possible triples contained in a single class. Each such class triple already has the opposite pivot as a witness. Every other vertex must lose all but one of its contacts with it. The resulting upper bound for $u$ must still satisfy (1). The [degree-sum records](pairs16.txt) give no surviving case. This completes the finite range.

## 5. Reproduction

Run the [previous checks](FIFTEEN.md#7-reproduction) and then, in this directory,

~~~sh
python -B check_pentagon_deficit.py
python -B check_sixteen.py
g++ -O3 -std=c++20 light16.cpp -o light16
g++ -O3 -std=c++20 pairs16.cpp -o pairs16
python -B check_sixteen.py --replay
~~~

The short checker verifies the parameter ranges, arithmetic, and counter consistency. Full replay regenerates the [same record fields](FOURTEEN.md#5-reproduction) with threshold 16. The fixed-order data and integer calculations complement the written argument. The preprint and its Lean coverage are unchanged.
