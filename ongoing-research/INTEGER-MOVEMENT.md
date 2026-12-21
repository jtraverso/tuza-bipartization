# Integer witness bounds for the opening argument

The [paired movement bound](PAIRING.md) can be applied at any of several tangents. Fix $n$ between 80 and 90, put $N=n^2$, and write $m=e-r$. Let $u$ be the number of opened packed triangles after the last round and $k=r-u$ the number retained. The three witness classes have integer counts $A,B,S$, with $A+B+S\le k$. The witness total is $W=3A+2B+S$. For each $\mu\in[0.4,0.46]$ we have
$$
 PA+QB+RS\le F-2u,\qquad
 F=\frac{m-r-1}{4\mu}+\frac{\mu N}{4}-m+2r,
$$
where $P=3-6/(\mu n)$, $Q=2-3/(\mu n)$, and $R=0.85395-0.886/(\mu n)$. These are the paired movement coefficients before interpolation.

## The least cost of an integer total

For $0\le W\le k$, its least cost is $RW$, attained with $W$ singles. For $k<W\le3k$, write $W-k=2a+b$ with $b\in\{0,1\}$. Its least cost is
$$
 Rk+(P-R)a+(Q-R)b.
 \tag{1}
$$
One can first use all $k$ places. If some place is unused, splitting a triple into a double and single or a double into two singles preserves the total and decreases the cost. The inequalities required here are $P>Q+R$ and $Q>2R$. With all $k$ places used, $2A+B=W-k$. Increasing $A$ by one and decreasing $B$ by two changes the cost by $P-2Q+R<0$. This gives (1). The minimum cost increases with $W$ because $R>0$, $Q-R>0$, and $P-Q>0$.

For fixed $u$, let $W_\mu(u)$ be the largest integer in $[0,3k]$ whose least cost fits the budget $F-2u$, using zero when the budget is negative. Take the minimum of $W_\mu(u)$ over a finite collection of tangents. This is an upper bound on the witness count. The [checker](integer_movement.py) uses tangents spaced $0.005$ apart.

## Compatibility with the monotone reduction

For every tangent, $W_\mu(u+1)\ge W_\mu(u)-4$ when $u<r$. If $W_\mu(u)\le4$ this is automatic. Otherwise take counts attaining its cost. To decrease the number of used places and save at least two units of cost, remove one triple if any exists, or two doubles, or one double and one single, or three singles. One of these choices exists, and it loses at most four witnesses. The cost conditions are
$$
 P\ge2,\qquad 2Q\ge2,\qquad Q+R\ge2,\qquad 3R\ge2 .
$$
All coefficient inequalities used in this note follow at once from $0<1/(\mu n)\le1/32$. The operation decreases the witness budget by at least two and the number of places by at least one, as required. Taking the minimum over tangents preserves the inequality. In particular $W(u)+5u$ remains nondecreasing, which is the hypothesis of the [monotone reduction](WINDOW86.md).

The bound is independent of the choice of local certificates. Its proof gives a stronger inequality available for further descent.
