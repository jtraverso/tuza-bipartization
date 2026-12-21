# A tangent for each opening history

Reciprocal pairs use two double-witness pieces apiece, so replace $B/2$ by $\lfloor B/2\rfloor$ in the triangle bound. The endpoint reserve in the movement proof works for every $\mu>0$ since
$$
 (d_i-\mu)^2/w_i+I(d_i-\mu)+I^2w_i/4
 = (d_i-\mu+Iw_i/2)^2/w_i\ge0
$$
Thus [the preceding inequality](COINCIDENCIAS95.md) becomes
$$
 n^3\mu^2-4nD\mu+K\ge0,
$$
$$
 D=m-2r+2u+3A+2B+0.8539505 S,\qquad
 K=n(m-r-1)+24(A+\lfloor B/2\rfloor)+4(0.88588828)S .
$$
Here $D>0$, so choosing $\mu=2D/n^2$ gives
$$
 4D^2\le nK.
$$
[One check](tangencia95.py) fixes $W,B$ and decreases $A$ until the price tests fail monotonically. [The second](auditar_tangencia95.py) fixes $A,B$ and increases $S$, testing that the derivative of the convex difference $4D^2-nK$ is positive before discarding a tail. Both exclude [six more histories](seis95.json). The resulting 672 histories are included in the larger domain covered by [separate root signs](ROOTS.md).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/TANGENCIA95.md)
