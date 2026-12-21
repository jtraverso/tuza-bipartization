# Integer recurrences at fixed order

Write $m=e-r$, $N=n^2$, $q=\binom n2$. After [the previous filters](DESCENSO100.md), the remaining profiles at orders 96–99 satisfy
$$
 0.056N<r<0.080N,\quad \lfloor q/2\rfloor<m<N/4,\qquad
 (q-\lfloor N/4\rfloor)(m+r)\ge (2r+1)q.
$$
The last inequality is the expected internal cost of a uniformly balanced partition. The [second opening bound](DESCENSO.md) gives $\operatorname{MaxCut}(J)\ge 2(m-r)+2T-N/4-1/4$. Comparing with $m-r-1$ yields $8T\le N-3-4(m-r)$, so we can use the slightly weaker starting cap
$$
 U=\min\{r,\lfloor(N-1-4(m-r))/8\rfloor\}.
$$
Use the movement constants of [the single-witness argument](MOVIMIENTO.md) with $\mu=0.43$ and write
$$
 H=a\left(\frac{m-r-1}{4\mu}+\frac{\mu N}{4}-m+2r\right)+cr,\qquad \sigma=2a+c.
$$
When passing back from one stage to the next replace the current slope $\sigma$ by $s$, using the old cap $U$ in
$$
 H\leftarrow\lfloor H+(s-\sigma)U\rfloor .
$$
The witness count is integral, so downward rounding is valid.

Let $Y,T$ be the numbers opened before and through the stage. Use
$$
 P=2(m+r-T),\quad M=2(m-2r+2Y),\quad B=m-3r+T-2,\quad
 \pi=(N-P,P-M,M).
$$
Here $\pi'=\pi-(N/103,0,0)$ except at the terminal stage, where it equals $\pi$. The vectors $w,v,\lambda$ collect the two-root cut weights, the two piece cut weights, and the path fees. In certificate units the quadratic is
$$
\begin{aligned}
 F(Y,T)={}&\alpha_0 N^2+(\alpha_1P+\alpha_2M)N+\alpha_3P^2+\alpha_4PM+\alpha_5M^2\\
 &+\alpha_6 n(H-\sigma T)+B[w\cdot\pi'+2v_0(r-T)+2v_1(T-Y)]\\
 &+2(T-Y)(\lambda\cdot\pi)+10^{10}NY.
\end{aligned}
$$
The last linear term charges $Y$ to obtain an upper bound on it. On the triangle $0\le Y\le T\le U$, or its diagonal for the terminal stage, bound $F$ by the largest vertex value and the pairwise polarizations
$$
 2F((V+V')/2)-(F(V)+F(V'))/2
$$
Indeed a convex combination of vertices induces a convex combination of these bilinear values with product weights. For minimum local average $g$, the update is
$$
 U_{\rm new}=\min\{U,\lfloor(\overline F-gN^2)/(10^{10}N)\rfloor\}.
$$
A negative value is impossible. [The discrete check](discreto.py) and [polarization check](polar96.py) exclude every profile at 99. The smaller orders are refined in [the price adjustments](AJUSTES.md).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO99.md)
