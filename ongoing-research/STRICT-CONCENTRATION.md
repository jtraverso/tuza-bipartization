# A strict fractional bound from low-degree witnesses

Let $n\ge19$, $s=n-12$ and
$$
 B(n)=\lfloor s^2/4\rfloor+4s+18.
$$
In a graph $J$ of order $n$ choose a maximum edge-disjoint triangle packing $P$ of size $r$ maximizing the sum of squared degrees of the unused graph $H$. Assume $h=e(H)=e(J)-3r>2n-7$ and write $d$ for degrees in $H$. Use the [witness-degree openings](WITNESS-DEGREES.md), including the equality step. Denote by $\mathcal T$ the remaining triples.

**Theorem.** If $h\ge B(n)$ and the triples admit a fractional matching of mass four on their vertices, then $h=B(n)$ and $P$ contains four vertex-disjoint unwitnessed triangles. Consequently $b(J)\le r+n-7$ by the [equality cut](FOUR-DISJOINT.md).

At order 19 a counterexample with $r=14$ would therefore require
$$
 \nu^*(\mathcal T)<4\quad(e(J)=100),\qquad
 \nu^*(\mathcal T)<191/50\quad(e(J)=101).
$$
In either case there are at most three vertex-disjoint remaining triangles, including singles and partner exceptions. This conclusion uses the specified opening choice. The fractional variables in this note are on triples with **vertex** capacities, distinct from the original edge packing.

## 1. Charging low witnesses by their whole degree

Let $\lambda_T\ge0$ have mass $x=\sum_T\lambda_T$, with $w_v=\sum_{T\ni v}\lambda_T\le1$. Write $z_v=1-w_v$, $Z=\sum_v z_v=n-3x$ and $A$ for the adjacency matrix of $H$. Split the vertices into $L$ of degree at most four and its complement $C$. Write $l=\sum_{v\in L} z_v$, $V=\sum_{v\in C} w_v z_v$. Subscripts on vectors indicate restriction by setting entries elsewhere to zero.

For any remaining $T$ put $s_T=\sum_{v\in T}d(v)$ and
$$
 E_T^C=\sum_{v\in C\setminus T} (|N_H(v)\cap T|-1)_+ .
$$
We have
$$
 s_T+E_T^C\le n-3 . \tag{1}
$$
Indeed the only exception in the [original contact estimate](FRACTIONAL-CONTACTS.md#a-contact-correction-for-the-exceptional-triangles) is a single of degree sum $n-3$, thus with one missed outsider. The new rule opens it if its witness has degree at least five. Otherwise the extra contact is outside $C$. The other cases in that estimate use just the degree-sum bound and the choice of the smaller partner, both preserved here.

With $Q=z_C^\top A z_C$ and $D=z_C^\top A z_L$ we obtain
$$
\begin{aligned}
 2h &= w^\top A\mathbf 1+z_L^\top A\mathbf 1+z_C^\top Aw+Q+D\\
 &\le (n-3)x+4l+x(Z-l)-V+Q+D . \tag{2}
\end{aligned}
$$
Indeed, for $v\in C$ the contribution from outside triples before extra contacts is at most $x-w_v$. Every extra contact costs at most one before multiplication by $\lambda_T$. Combining with the first summand and applying (1) gives (2). On $L$ we simply charge the whole degree once.

Write $F(x)=(n-3)x+xZ+Z^2/2$. Weighted Mantel gives $Q\le(Z-l)^2/2$. Using $D\le l(Z-l)$ first and $D\le4l$ second gives
$$
 2h\le F(x)-V+\min\{(4-x)l-l^2/2,\; -(Z+x-8)l+l^2/2\}. \tag{3}
$$

## 2. The half-unit at odd order

Independently retain each point of $C$ with probability $z_v$. Let $K$ count the retained points. Its mean is $Z-l$ and its variance is $V$. The expected doubled edge count is $Q$. By the integer form of Mantel,
$$
 Q\le \tfrac12\big((Z-l)^2+V-\Pr(K\text{ odd})\big).
$$
For any odd integer $s$ we have $\Pr(K\text{ even})\le\mathbb E(K-s)^2=V+(Z-l-s)^2$. Inserting these inequalities in (2), using $D\le4l$, yields
$$
 2h\le F(x)-\tfrac12+\tfrac12(Z-s)^2
       -(Z+x-8+Z-s)l+l^2. \tag{4}
$$

Set $x=4$, scaling down if necessary. Then $Z=s$. For even $s$ the first term of (3) gives $2h\le2B(n)$ with equality only for $l=V=0$. For odd $s$, if $l\ge2$ the first term of (3) gives strict inequality. Otherwise (4) gives $2h\le2B(n)-(s-4)l+l^2$, forcing $l=0$ at equality since $s\ge7$. Thus $h\ge B(n)$ forces equality and $l=0$ in both cases.

For the refinement at $n=19$ put $x=4-\delta$ with $\delta=9/50$, so $Z=7+3\delta$. If $l\ge2$, (3) gives $2h\le F(x)+2\delta-2<118$. For $l<2$ the terms involving $l$ in (4) are nonpositive, giving
$$
 2h\le116+10\delta+6\delta^2=\frac{737465}{6250}<118.
$$
This excludes mass $191/50$ at $h=59$.

## 3. The support at equality

Return to $x=4$, $h=B(n)$, $l=0$. Every inequality leading to the bound must be tight. In particular, for every $v$ with $z_v>0$, every supported triple not containing $v$ has at least one contact with it. All extra contacts in $C$ of supported triples occur at points with $z_v=1$, since they were charged with coefficient one. Every supported triple attains (1).

Only odd $s$ needs an integrality argument. Equality in the parity comparison requires $K\in\{s-1,s,s+1\}$ almost surely. By independence there are at most two strictly fractional $z_v$, since every count between the minimum and maximum occurs. The mean $s$ excludes just one. If there are two, say $i,j$, their values sum to one. The other positive entries are $s-1$ ones. With both fractional points retained we have a balanced complete bipartite graph by equality in Mantel. With neither retained the same holds on the $s-1$ fixed points. Hence $i,j$ are on opposite sides and adjacent.

Thus in either parity the positive $z$-support induces a balanced complete bipartite graph, possibly with the two fractional positions just described. On each side the sum of the $z$ values is at least $\lfloor s/2\rfloor$.

Suppose a supported triple has an extra contact in $C$ at $v$. Then $z_v=1$ and $(Aw)_v>4$, since every supported triple sees $v$ and one contributes more than once. Also $(Az)_v\ge\lfloor s/2\rfloor$, so $d(v)\ge8$. The common-witness exception now has degree sum at most $n+2-8=n-6$, too small for equality in (1). For an unopened partner the bound $(n+3+(n-5)/5)/2<n-5$ already rules out equality. The only other possibility is a single with degree sum $n-4$, hence two missed outsiders. But a witness of degree at least eight satisfies the new opening rule for two misses. This is impossible.

Consequently every supported triple has degree sum $n-3$. It is unwitnessed with no misses, or a single with one miss and witness of degree at most four.

## 4. The misses of the singles cannot balance

Let $M$ be the total weight on these singles. For each vertex $u$, let $m_u$ be the total weight of supported triples missed by $u$ as an outsider, and let $e_u$ be the weight of singles witnessed by $u$. Then
$$
 \sum_u m_u=M,\qquad (Aw)_u=4-w_u-m_u+e_u .
$$
Every apex $c$ of a supported single has $d(c)\le2$ by the square-sum exchange. Thus $w_c=1$ since $l=0$, and $(Aw)_c\le2$ gives $m_c\ge1+e_c$. There are at least $M$ distinct apices since each carries weight at most one. Equality is forced in the whole chain. Every miss occurs at an apex, every apex carries weight one as an apex alone, and every apex has degree two.

If $M>0$, take a supported single $abc$ with witness $v$ on $ab$. The witness has degree four by the exchange and hence $w_v=1$. It cannot be an apex. It cannot be a base endpoint either. Indeed the two base degrees of every supported single sum to $n-5=s+7$. A base endpoint of degree four would require a vertex of degree $s+3$. But a vertex of degree above four has $(Aw)_u\le4$ by the contact identity, and $(Az)_u\le\lceil s/2\rceil$ since its neighbors on the positive $z$-support are independent. Thus its degree is at most $4+\lceil s/2\rceil<s+3$.

Take any supported triple $Q$ through $v$. It is unwitnessed and disjoint from $abc$, since $va,vb$ are unused and $c$ occurs only as an apex. Each of $a,b,c$ sees exactly one point of $Q$. Two see $v$, so some point of $Q$ misses $abc$. That point would be an apex, impossible in $Q$. Hence $M=0$.

## 5. From fractional loads to four actual triples

Now $Aw=4\mathbf1-w$. If the two fractional points $i,j$ were present, each vertex with $w_u=1$ would see at most one of them since $ij$ is unused. It cannot see exactly one, since $(Aw)_u=3$ is integral. But $i$ would then have $(Aw)_i=w_j$ rather than $4-w_i=3+w_j$. Thus all loads are integral.

On the twelve points with $w_u=1$ the unused graph is cubic. Suppose two supported triples meet at $v$. Denote the three neighbors of $v$ in these twelve points by $A$, its four partners by $B$, and the other four points by $Y$. There are no edges from $A$ to $B$, and $A$ is independent. The two pairs of partners are joined by a perfect matching since each outsider sees exactly one point of each triple and no partner sees $v$. Hence $A$ sends six edges to $Y$ and $B$ sends eight, exceeding the twelve available incidences. This proves disjointness. The mass of four now gives four disjoint unwitnessed triples, as claimed. $\square$

## 6. Uniform consequence

For $19\le n\le37$, $e(J)-r>\lfloor n(n-1)/4\rfloor$ and $r\le n-7$, a counterexample necessarily has $\nu^*(\mathcal T)<4$. In fact
$$
 \lfloor n(n-1)/4\rfloor+1-2(n-7)-B(n)
 =\lfloor n(n-1)/4\rfloor-\lfloor n^2/4\rfloor+9
 \ge0 .
$$
At $n=37$ the difference is zero, and it is nonincreasing with $n$ by substitution modulo four. Thus $h\ge B(n)$, strictly if $r<n-7$. At equality $r=n-7$ the cut supplied by the theorem costs at most $2r$.

In particular the remaining triangles admit a vertex cover of fractional cost strictly below four by finite LP duality. A maximal disjoint subfamily supplies an actual hitting set of at most nine vertices. If there are $t>0$ remaining triangles and maximum multiplicity $p$, assigning weight $1/p$ to each gives $t<4p$. These conclusions apply to the full remaining family for the new construction. They do not by themselves bound the cost of restoring the hitting set.
