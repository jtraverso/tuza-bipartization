# An optional integer witness filter

The [initial histories](FRONTERA95.md) use the three witness bounds
$$
 W,\quad W+5(u-v),\quad W+5(u-v)+11(v-t).
$$
Let $L$ be the largest required lower bound on $W$ after subtracting each stage increment. Count triple, double, and single pieces in integer units. Then
$$
 W=3A+2B+S,\qquad A+B+S\le k=r-u.
$$
For a tangent $\mu\in[0.40,0.46]$ set
$$
 p=3\mu-6/n,\quad q=2\mu-3/n,\quad
 f=0.8539505\mu-0.93179278/n.
$$
[The movement inequality](DESCENSO97.md) requires
$$
 pA+qB+fS\le (m-r-1)/4+N\mu^2/4-\mu(m-2r+2u).
$$
The following functions are positive by evaluation at the interval endpoints
$$
 f,\quad p-3f,\quad q-2f,\quad 2q-p-f,\quad p-q-f.
$$
When $L>k$, write $L-k=2a+b$ with $b\in\{0,1\}$ and $s=k-a-b$. Then
$$
 fL+(p-3f)A+(q-2f)B\ge pa+qb+fs .
$$
Indeed $A\le a$ forces $B\ge b+2(a-A)$, costing $2q-p-f>0$ per missing triple. For $A>a$ the increase is at least $p-q-f>0$ even when $b=1$. Set
$$
 Z=m-2r+2u+3a+2b+0.8539505s,\qquad
 Y=m-r-1+\frac4n(6a+3b+0.93179278s).
$$
One needs $N\mu^2-4Z\mu+Y\ge0$. [The checker](entero95.py) verifies $2Z/N$ lies in the interval before testing $4Z^2\le NY$. This eliminates [73 histories](descartes95.json) and leaves 1,608. The [direct proof](ROOTS.md) bypasses this filter.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/ENTERO95.md)
