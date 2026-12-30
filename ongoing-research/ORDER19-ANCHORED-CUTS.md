# Cut bounds with a fixed pivot

Let $J$ have $n$ vertices and $e$ edges, and suppose every cut crosses at most $K$ edges. Fix a pivot $v$ of degree $k$. Take a set $S\subseteq V(J)\setminus\{v\}$ of size $t$. Write $D_S=\sum_{x\in S}d_J(x)$, $z=e(J[S])$, and $a=|N_J(v)\cap S|$. Put $R=n-1-t$ and $g=k-a$. We use the estimate when $R\ge2$.

Choose a uniform $p$-subset of the $R$ other vertices and put it on the side of $S$. Test the two placements of $v$. A crossing edge between $S$ and the other $R$ vertices is counted with probability $(R-p)/R$. An edge within the other $R$ vertices is counted with probability $2p(R-p)/(R(R-1))$. The corresponding numbers of edges in the two categories are $D_S-2z-a$ and $e+z-D_S-g$. The expected crossing contribution of the pivot is $a+pg/R$ if $v$ is opposite $S$, and $(R-p)g/R$ if it is on the side of $S$.

Put $L=R(R-1)$, $u=(R-p)(R-1)$, and $w=2p(R-p)$. Both expectations are at most $K$. Taking the larger gives
$$
 (u-w)D_S-(2u-w)z+w e-u a-wg
    +\max\{aL+p g(R-1),(R-p)g(R-1)\}\le KL .
$$
The estimate uses the exact degree of the pivot and the known number of its edges into $S$. In particular, when $S\subseteq N_J(v)$, use $a=t$. For $u-w\ge0$, any lower bound on $D_S$ gives a lower bound on $z$ by division by $2u-w>0$. The same inequality with an upper bound on $z$ bounds $D_S$ from above. These bounds strengthen the neighborhood matching and degree tests.

There is a second application to the full neighborhood $N=N_J(v)$. Write $D_N=\sum_{x\in N}d_J(x)$, and let $C$ be an upper bound on $e(J[N])$ from a matching test. For $S=V(J)\setminus(N\cup\{v\})$ we know $a=0$ and
$$
 D_S=2e-k-D_N,\qquad z=e-D_N+e(J[N])\le e-D_N+C.
$$
Substituting in the displayed inequality gives another upper bound on $D_N$. Its coefficient on $D_N$ is $u>0$ for $p<R$. This substitution is valid even if $u-w<0$, since it uses the exact value of $D_S$. The verifier intersects this bound with the bound obtained using $S=N$.

The computation uses integer ceilings and floors. It tests only the stated input profiles and keeps the same smaller-order facts, matching partitions, and packing bounds. The fixed-pivot cut tests are used alongside the two-pivot matching guarantees and the sharper tests on order-18 children.
