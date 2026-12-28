# A dense exterior forces joint restoration

Write $e$ for the size of a simple graph $J$ of order $n$, $r$ for its maximum number of edge-disjoint triangles, and $b(J)$ for the least number of internal edges in a cut. Among maximum packings take one maximizing the sum of squared degrees of its unused graph $H$. Write $h=e-3r$ and $d_1\le\cdots\le d_n$ for the degrees in $H$.

**Order 19.** If $r=14$, $e\in\{100,101\}$ and
$$
 d_1+d_5+d_6\ge17,
$$
then $b(J)\le28$. No upper bound on the degrees of the four lowest points in $J$ is required. We prove a general restoration lemma first.

## 1. A bound using only the unused graph and the number of triangles

Call a side witnessed if its endpoints have a common neighbor in $H$. A witness of a side opposite $z$ has degree at least $d_H(z)+2$, by the square-sum exchange in [the opening argument](SINGLE-RESERVES.md#1-equality-supplies-an-opening).

Fix a set $S$ of $a$ points and let $R=V(J)\setminus S$, $N=|R|$, $D=\sum_{v\in S}d_H(v)$ and $l=\min_{v\in R}d_H(v)$. Suppose all pairs in $S$ occur in distinct packed triangles, each with just two points in $S$. Write $t=\binom a2$. Assume
$$
 \Delta(H)\le l+1,\qquad 3l>n-3,\qquad g=l-1>0,\qquad
 5g\ge2N .
$$
In case $5g=2N$ require also $h-D>Ng/2$. Require $n\ge19$, $h>2n-7$ and $\min_{v\in S}d_H(v)+2l\ge n-2$.

Then
$$
 b(J)\le r+2t+\left\lfloor\frac{N-2g}{2}\right\rfloor
 \min\left(a,\left\lfloor\frac{a(N-g)-D-2(r-t)}{g}\right\rfloor\right). \tag{1}
$$

**Proof.** No packed side opposite a point of $R$ can have a witness. In particular there is no packed triangle wholly in $R$. Its three neighborhoods would be disjoint and contain at least $3l$ outsiders. Every packed triangle meeting $S$ just once has degree sum at least $n-2$.

The graph $H[S]$ is empty. A point in $R$ sees at most one point of $S$ in $H$, since every pair in $S$ lies opposite a point of $R$ in its triangle. Thus $H[R]$ has minimum degree at least $g$ and $h-D$ edges.

We show that $H[R]$ is bipartite. A shortest odd cycle has length $j\ge5$ and receives at most two contacts from each outside point, since three contacts would give a shorter odd cycle along an odd gap. Consequently $jg\le2N$. Only $j=5$ with $5g=2N$ is possible. Every point has exactly two neighbors on the cycle. Group the vertices by their contact pair, indexed by the intervening position on the cycle. Edges run only between consecutive groups. If the group sizes are $a_i$, then $a_{i-1}+a_{i+1}\ge g$ for every $i$ modulo five, since every group contains a cycle point. Summing gives equality throughout. Thus every degree equals $g$, contrary to $h-D>Ng/2$.

Apply the [single-witness construction](SINGLE-RESERVES.md#3-how-many-can-remain-unopened). It leaves only triangles of degree sum at most $n-3$ unopened. Hence all $r-t$ triangles meeting $S$ just once are opened. Their withheld bases must lie in $R$, since each withheld base has a witness. Disregard any other openings. The resulting graph $F$ is still triangle-free, $F[R]=H[R]$, and $F[S]$ is empty. The sum of its degrees on $S$ is exactly $D+2(r-t)$.

Fix the bipartition of $H[R]$. Both parts have size at least $g$. A point of $S$ with $F$-neighbors in both parts has at most $N-2g$ neighbors. Indeed a neighbor on either side forbids at least $g$ points on the other side by triangle-freeness. Every other point has at most $N-g$ neighbors. Thus the number of points with neighbors on both sides is at most
$$
 \left\lfloor\frac{a(N-g)-D-2(r-t)}{g}\right\rfloor .
$$
Place each point of $S$ on its cheaper side. Only the points counted above can cost anything. Restoring the $r-t$ bases and all $3t$ sides of the other triangles proves (1). $\square$

## 2. When the pair hypothesis is forced

Suppose $e-r>\lfloor n(n-1)/4\rfloor$, $n\ge19$, $h>2n-7$ and $r\ge14$. Let $S$ consist of the four lowest points. If $d_1+2d_5\ge n-2$, each unopened triangle uses at least two points of $S$. Five or fewer suffice by the [five-triangle estimate](SINGLE-RESERVES.md#4-five-remaining-triangles-suffice-from-order-19). Otherwise the six pairs are exhausted by six distinct triangles. This forces exactly the pair hypothesis in Section 1. Thus with $N=n-4$ and $g=d_5-1$ the degree conditions there and
$$
 12+\left\lfloor\frac{N-2g}{2}\right\rfloor
 \min\left(4,\left\lfloor\frac{4(N-g)-D-2(r-6)}{g}\right\rfloor\right)\le r
$$
suffice without inspecting individual triangles. A negative numerator already excludes the six-triangle alternative. For example, whenever $5g>2N$, $\Delta(H)\le d_5+1$, $3d_5>n-3$ and $d_1+2d_5\ge n-2$, one may use the simpler condition $r\ge12+4\lfloor(N-2g)/2\rfloor$. The argument has no order-specific search.

## 3. The two leave sizes at order 19

Assume a counterexample under the order-19 hypothesis at the start. By [the seven-triple argument](SEVEN-CONTACTS.md), $a=d_1\le4$. The degree sum is $2h=116$ or $118$. Since $d_5+d_6\ge17-a$ and the degrees are sorted,
$$
 2h\ge4a+d_5+14d_6
 \ge 4a+17-a+13\left\lceil(17-a)/2\right\rceil .
$$
For $a\le2$ the last expression is at least $124$ and for $a=4$ it is $120$. Hence $a=3$, where the lower bound is $117$. Only $h=59$ survives. We must have $d_5=d_6=7$, since $d_6\ge8$ costs at least thirteen more, and one unit of slack cannot raise $d_5$ above seven. The first four degrees sum to 12 or 13, and every other degree is seven or eight.

Now $d_1+2d_5=17$, $g=6$, $N=15$, $5g=2N$, and $h-D\ge46>45$. In the six-triangle alternative the number of points with neighbors in both parts is at most
$$
 \left\lfloor\frac{4\cdot9-12-16}{6}\right\rfloor=1 .
$$
Each costs at most one. Hence $b(J)\le14+12+1=27$, a contradiction. This completes the proof.

Consequently every counterexample in the two profiles requires $d_1+d_5+d_6\le16$. This degree restriction concerns every square-sum maximizing leave. It does not assert the nonexistence of such leaves.
