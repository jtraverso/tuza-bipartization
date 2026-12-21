# Low densities by counting pairs of deleted vertices

Assume $2(e-r)>\binom n2$. The ranges are $80\le n\le95$ with $r/n^2\le0.0062$ and $96\le n\le111$ with $r/n^2\le0.0065$.

Use [adaptive pruning](DESCENSO112.md) with $E=\lfloor n(n-1)/4\rfloor+1-2r$. After $k$ deletions write $m=n-k$, $E_k=E-\sum D_i$ and $B=\lfloor m^2/4\rfloor-E_k$. The restored bipartite core has larger side at most $a=\lfloor(m+\sqrt{m^2-4E_k})/2\rfloor$. Every pair on one side has four common neighbors. Open pieces with at least four witnesses on a side, forming $S'$ from the original leave $S_0$. Every intact piece now meets each core part at most once. No new internal edge can enter the core.

Place a deleted vertex $i$ on its cheaper side, with $s_i\le t_i$ neighbors on the two sides in $S'$. Put $g_i=D_i-d_{S_0}(i,\mathrm{core})$. If $M$ cross pairs are missing in the core and $E_0$ edges of $S_0$ join deleted vertices, counting original edges gives $0\le M\le B$ and
$$
 0\le M\le B,\qquad
 \sum_i g_i\le B-M+E_0=:G.
$$
Since $s_it_i\le M$ and $g_i\ge D_i-s_i-t_i$, we have $D_i(2s_i-g_i)\le4M$. For $z=\lfloor\sqrt M\rfloor$,
$$
 \sum_i s_i\le C:=\min\left(kz,\left\lfloor\frac{G+M\sum_i4/D_i}{2}\right\rfloor\right).
$$
Charge one edge per packed triangle. The extra cost $W$ counts internal edges of $S'$ among deleted vertices plus two for each monochromatic intact triangle. Form $P$ from those edges and one pair of deleted vertices per such triangle. All pairs are distinct. A second unit requires a pair outside $S_0$. For $p=\binom k2$,
$$
 b\le r+C+W,\qquad W\le\min(2e(P),e(P)+p-E_0).
$$
Adjacent vertices of $P$ have at most three common neighbors in the opposite part, or their piece would have opened. Thus a clique of size $u$ requires a union of neighborhoods of size at least
$$
 \sum_{i=1}^u D_{(i)} - G-\min(uz,C) - 3\binom u2,
$$
where the allowances are sorted increasingly. If this exceeds $a$, Turán's theorem with $h=u-1$ gives
$$
 e(P)\le K=p-\sum_{j=0}^{h-1}\binom{\lfloor(k+j)/h\rfloor}{2}.
$$
Otherwise use $K=p$. Check $C+\min(2K,K+p-E_0)\le r$ for $k\ge2$. With one deletion use $C\le r$ or, when $8r<n-5$, the shortest odd cycle bound for $S'$. [The checker](poda80.py) runs through every admissible integer state.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/PODA80.md)
