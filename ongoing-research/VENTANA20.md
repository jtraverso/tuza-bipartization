# Small orders by edge and packing counts

Let $M=\lfloor(n-1)^2/4\rfloor$, $h=e-3r$, and $H$ be the leave. For $n\ge16$ and $h\ge M-1$ we have $b\le\max(2r,r+3)$. At $h=M+1$ we have $b\le r+1$, and above that $b\le r$.

If $H$ is nonbipartite, a shortest odd cycle of length $k$ is chordless. Three outside contacts would give a shorter odd cycle from an odd interval of length at most $k-4$. Thus by Mantel
$$
 h\le k+2(n-k)+\lfloor(n-k)^2/4\rfloor .
$$
Only $k=5$ is possible. The exterior has at least $\lfloor(n-5)^2/4\rfloor-2$ edges and is bipartite by the same bound. In each part choose a vertex adjacent to all of the other part with two cycle contacts, possible since the total deficit is at most two. Their two independent contact pairs are disjoint. Put each pair opposite its vertex. For the fifth vertex the two exterior degrees have product at most two by missing cross pairs. Its cheaper placement costs at most one exterior edge and one cycle edge. Thus $c=b(H)\le2$, improved to one at $h=M+1$ and zero above.

In an optimum cut of $H$ any monochromatic packed triangle in a part of size $a+1$ has two opposite witnesses seeing a pair. Otherwise, with $b'$ opposite vertices,
$$
 (a-1)b'+2\le \lfloor(n-2)^2/4\rfloor+2<M-3\le h-c .
$$
By exchange both see the same pair. The remaining vertex $x$ has cross degree $d$ and each of these neighbors misses both endpoints, so
$$
 h-c\le ab'-d\le M-d,\qquad d\le c+M-h\le3 .
$$
After deleting $x$ at least $M-6>\lfloor(n-2)^2/4\rfloor$ edges cross. An internal free edge would force its endpoints to have disjoint cross neighborhoods, impossible. A monochromatic packed triangle avoiding $x$ is also impossible by counting its opposite contacts. Optimality gives $c\le d$. When $c+d\le1$, the two placements of $x$ cost at most $4r+1$ in total. Otherwise flipping $x$ cannot create a monochromatic triangle $xyz$. At most $1+c+d$ cross pairs are missing away from $x$, with $2d$ already absent outside the columns of $y,z$. Two common witnesses of $y,z$ would force another $2c$ absences. Fewer than two force another $a-1$, also impossible since $a\ge5$ and $d\ge c$. The new cost is $r+d\le r+3$. Together with $h\ge T_n+1-2r$ this settles $r\le3$ in orders 16–20.

## Filtering parameter pairs

For $w=\binom n2-e$ and $S(z)$ the minimum sum of squares of $n$ nonnegative integers summing to $z$, the triangle count is at least
$$
 \max\left(0,\frac{S(2e)-ne}3,\binom n3-w(n-2)+\frac{S(2w)-2w}3\right).
$$
Sum the common-neighbor lower bounds over edges, or use the missing-pair expansion with contributions $1,0,-1/3,0$. Randomly permuting [the clique packings](testigos20.json) gives a packing lower bound by multiplication by $L_n/\binom n3$. Round up both the triangle count and the resulting expectation.

At minimum degree $d$ the neighborhood has minimum degree at least $2d-n$. A maximum matching covers at least $\min(\lfloor d/2\rfloor,\max(0,2d-n))$ pairs, since two unmatched vertices send at most two incidences per matched pair. For capacity $s$ reserve any $j$ guaranteed pairs. Upper bounds $E,B$ on edges and internal cost satisfy
$$
 e\le E(n-1,s-j)+d+j,\quad
 b\le B(n-1,e-d-j,s-j)+j+\lfloor d/2\rfloor.
$$
Minimize over $j$ and maximize over admissible $d$. Also a complement matching of maximum size $k$ leaves a clique of size $l=n-2k$. Keep $j\ge2$ of the matched pairs together and split the blocks evenly. They induce at least $I=\max(0,e-\binom n2+\binom{2j}2+k-j)$ edges, giving expected cut excess at least $I/(j-1)$ for even $j$ or $I/j$ otherwise. Add the clique excess $\lfloor l/2\rfloor$ by independent flips. [The checker](ventana20.py) combines these tests and the result through 15.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/VENTANA20.md)
