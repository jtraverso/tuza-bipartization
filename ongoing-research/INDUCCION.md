# Compensated induction

Consider a hypothetical counterexample of *minimum* order. Write $m=e-r$ and $T_n=\lfloor n(n-1)/4\rfloor$. Remove a nonempty vertex set $X$ and the $L$ edges meeting it. Reserve $p$ edge-disjoint triangles meeting $X$ and remove their $c$ remaining edges $F$. Add $z$ missing pairs $D$ outside $F$. Suppose at most $\lambda$ edge-disjoint triangles in the new graph $H'$ can each use some added pair.

For a cut $\chi$ of the remaining vertices let $l(\chi)$ be the cheapest extension cost on edges touching $X$ and $i_\chi$ count internal edges. It suffices for some optimum cut to satisfy
$$
 m-L-c+z+p-\lambda>T_{n-|X|},
 \qquad
 l(\chi)+i_\chi(F)-i_\chi(D)\le 2(p-\lambda)
$$
Indeed removing at most $\lambda$ triangles and restoring the reserved pieces gives $r(H')\le r-p+\lambda$. Apply minimality using the first inequality and restore the cut using the second.

If $d(v)=2k+2$, reserve $k$ disjoint pairs in its neighborhood. Let $a,b$ be the two unused neighbors. Add a path of $z$ absent edges from $a$ to $b$ avoiding the reserved pairs and creating no triangles jointly. It suffices that $z\equiv k\bmod2$ and
$$
 m-(2k+2)+z>T_{n-1},
$$
The only possible excess occurs when all pairs are internal and the neighbors split evenly. Then $a,b$ are together for odd $k$ and apart for even $k$. Either way the path must have an internal edge, saving the required unit. This is a sufficient criterion. Existence of such paths in every case remains open.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/INDUCCION.md)
