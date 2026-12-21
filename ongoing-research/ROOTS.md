# Separate cut means at the two roots

**Theorem.** Let $J$ be any finite simple graph on $n\ge95$ vertices, with $e$ edges and triangle packing number $r$. If $2(e-r)>\binom n2$, a cut of $J$ has at most $2r$ internal edges.

The result from [order 96](DESCENSO96.md) leaves only 95. The [initial reduction](FRONTERA95.md) leaves 1,681 integer histories. We exclude them directly. The cut construction below works at arbitrary order whenever the 74-color hypothesis holds.

## 1. Allow the two roots to choose their own sides

In one round let $K$ be the graph after removing the reserved sides and $c$ the [three-color labeling](DESCENSO97.md). Take independent uniform roots $U,V$ and sites $X,Y$. Use only $U\ne V$. For root color $a=c(U,V)$ set $j(X)=3c(U,X)+c(V,X)$. The usual cut assigns a mean to each of the nine indices. This forces $U$ to have the same mean as every other site with index $a$, and $V$ to share index $3a$.

Instead use index 9 at $U$ and 10 at $V$. Any eleven means in $[-1,1]$ still give a legitimate cut by the independent-class pairing construction. Squares keep the nine ordinary indices. This distinction permits different signs even when both roots have color-zero neighborhoods of the same type.

## 2. Computing the correction with four sites

Write the six colors in pair order $UV,UX,UY,VX,VY,XY$ as $a,b,h,d,e',f$. Put $x=3b+d$, $y=3h+e'$. For a cut of root color $s$, let $K_s(i,j)=\Phi(v_i,v_j)$, where $\Phi$ is the paired product in [the color-class proof](DESCENSO97.md). Interpret $K_s$ as zero for colors without a test. Use linearity for sums of tests. Write $\Delta^s_{i\to j}(z)=K_s(j,z)-K_s(i,z)$.

The following expression has the **same expectation** as the corrected product on an ordered edge $XY$ with distinct roots, with the edge and distinctness indicators included. It need not agree sample by sample.

$$
\begin{aligned}
&1_{f>0}K_a(x,y)-n^{-1}1_{d>0}K_0(4a,4b)\\
&+2n^{-1}\big[1_{b>0}\Delta^a_{a\to9}(x)+1_{d>0}\Delta^a_{3a\to10}(x)\big]\\
&-2n^{-2}1_{b>0}\big[\Delta^0_{0\to9}(4b)+\Delta^0_{0\to10}(4b)\big]\\
&+2n^{-2}1_{a>0}\big[K_a(9,10)-K_a(9,3a)-K_a(a,10)+K_a(a,3a)\big].
\end{aligned}
$$

The first line subtracts coincident roots, a three-site average of mass $1/n$. Change one site at a time. Each hit on a specified root has probability $1/n$ and either site can hit, giving the second line. Remove equal roots from that line to get the third. A simultaneous hit can contribute only on the two orderings of adjacent roots. The mixed difference on those orderings is the last line. The two sites cannot coincide on an edge. For a square use only the first line, with both edge indicators replaced by one and ordinary products in place of $\Phi$. Its expectation is a conditional square weighted by distinctness.

## 3. Exact comparison

Use [the quadratic at fixed order](DESCENSO99.md) with the following conventions. Put $N=n^2$, $m=e-r$, $P=2(m+r-T)$, $M=2(m-2r+2Y)$, $B=m-3r+T-2$, $\pi=(N-P,P-M,M)$. Replace $\pi'$ by $\pi-(n,0,0)$ because exactly $n$ ordered pairs are diagonal. Keep $\pi$ in the path fees. Let $D$ be the displayed quadratic $F(Y,T)$ there **without** its final $10^{10}NY$ term and with the witness argument replaced by the integer upper bound in [the history table](RIGIDEZ96.md). At the terminal stage its coefficient vanishes. All piece prices and square and cut multipliers satisfy [the local comparisons](DESCENSO97.md).

For a certificate let $g$ be the least of the 56 permutation averages with the correction above. Averaging bounds the same quantity below by $g$ and above by $D/N^2$. Hence a positive gap $(gN^2-D)/(10^{10}N)$ is impossible. Maximize this gap over [five certificates](root-cuts.json) for each history. In file order the numbers still possible are 189, 47, 27, 3, and 0. The minimum of the best gaps is
$$
\frac{982636653662655079}{4512500000000000000}>\frac15 .
$$
This proves the theorem. The split corollary follows by Lemma 4 of the preprint.

Run `python -B -O paso95.py`, then `python -B -O audit_roots.py`. The [first evaluation](root_prices.py) uses labeled words. The [audit](audit_roots.py) uses permutation orbits, recomputes the auxiliary prices, and compares the local minima and every gap exactly. They share inputs and earlier mathematical lemmas. [Certo](certo_roots.cert.json) verifies the scalar reserve via [this specification](certo_roots.py). Domain coverage and the combinatorial proof are separate from that scalar check.
