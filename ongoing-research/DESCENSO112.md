# Adaptive deletion thresholds at 112

At the largest admissible order $112\le n\le127$,
$$
 \binom n2+1\le2(e-r)\le\binom{n+1}2,\quad
 d=\tfrac14+x+\epsilon,\quad
 -\tfrac1{448}+\tfrac1{2\cdot127^2}\le\epsilon\le\tfrac1{448}.
$$
For $x\le1/200$ start with
$$
 e(S_0)=e-3r\ge E=\lfloor n(n-1)/4\rfloor+1-2\lfloor n^2/200\rfloor.
$$
At step $k$ choose the least degree threshold $d_k$ meeting all restoration tests below. Stop if the minimum degree reaches the threshold. Otherwise delete a vertex, recording $D_{k+1}=d_k-1$. Before the next deletion use
$$
 m=n-k,\quad L=\sum_{i=1}^k D_i,\quad E_k=E-L .
$$
Discard a state as soon as $4E_k>m^2$. For every possible stopping point $(v,z)$ of the second pruning check
$$
 2d_k\ge a(m,E_k)+4,\qquad
 d_k-(m-v)>v/5,\qquad 2(d_k-(m-v))>a(v,z)
$$
Here $a$ is the larger-side bound of [the previous argument](DESCENSO128.md). The deeper core is bipartite by the triangle-free minimum-degree theorem. In restoring vertices, a vertex seeing both parts would miss the disjoint neighborhoods of its two neighbors. Its degree would be less than $v/5$. Two adjacent restored vertices seeing the same part would need two disjoint neighborhoods larger than half the part. This proves restoration, and the first comparison gives four common neighbors.

Open all pieces with at least four witnesses on a side. Write $s_i$ for the cheaper placement cost, $g_i$ for the unused part of the original deletion allowance toward the core, and $M$ for missing cross pairs. The rectangle argument now gives
$$
  D_i(2s_i-g_i)\le4M.
$$
The counting step from [128](DESCENSO128.md) yields
$$
 b(J)\le r+\sum_i s_i+W,\quad E_0'+2W\le 2k(k-1),\quad
 M+\sum_i g_i\le n/4+2r-kn/2+k^2/4+L+E_0'.
$$
[The integer verifier](poda112.py) checks these costs.

For higher densities take $N=112$, $\mu=23/50$ and use
$$
 P=3-6/(\mu N),\quad R=4/5-0.86/(\mu N),\quad a=2/(P-R),\quad c=1-aR,
$$
$$
 H_0=a\left(\frac{1/4-h-1/(4N)}{4\mu}+\frac{\mu}{4}-\frac14+2h+\frac1{4N}\right)+ch,
 \qquad \sigma=2a+c .
$$
$$
 0\le y\le t\le U_j,\quad T\le(H_j-s_jt)/N,\quad
 H_{j+1}=H_j+(s_{j+1}-s_j)U_j
$$
The successive upper bounds use [the same polarization](DESCENSO.md). [The verifier](verificar112.py), [a second calculation](auditoria112.py), and [negative tests](rechazos112.py) check the bands. [Lean](Audit112.lean) covers selected scalar lemmas.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO112.md)
