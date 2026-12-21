# A terminal evaluation at 104

At the last admissible order,
$$
 \lfloor n(n-1)/4\rfloor+1\le e-r\le\lfloor n(n+1)/4\rfloor.
$$
Apply [low-density pruning](PODA80.md) and retain the finite corrections of [110](DESCENSO110.md). For $N=104$ take
$$
 -1/(4N)+1/(2\cdot111^2)\le\epsilon\le1/(4N).
$$
A terminal evaluation uses the final leave, after all openings. If $u,v$ indicate that independent sites see all three vertices of an intact piece, their common success probability per site is $p\le1/n$. Indeed two distinct witnesses would permit an exchange. Thus
$$
 \mathbb E\left[\frac{u+v}{2N}-uv\right]=p(1/N-p)\ge0,\qquad
 \mathbb E\left[\frac1N-\frac{u+v}2\right]=1/N-p\ge0 .
$$
One may add to the required triangle price
$$
 C\left(\frac{u+v}{2N}-uv\right)+D\left(\frac1N-\frac{u+v}2\right),\qquad C,D\ge0 .
$$
with nonnegative multipliers, since this increases its expected lower bound. There are no path pieces at this evaluation. The two cumulative opening counts coincide, giving
$$
 P=2(d-t),\quad M=2(d-3x+2t),\quad B=d-4x+t-2/111^2.
$$
If the minimum local average is $g$ and the expectation upper bound is $R$, a certified cap $Y$ on the terminal opening density follows from
$$
 g-\overline{R+t}+Y>0,
$$
Then proceed backwards through the other rounds. [The primary check](verificar104.py) and [audit](auditoria104.py) leave the following necessary window for lower orders in their range
$$
 96\le n\le103,\qquad
 0.056<r/n^2<0.080,\qquad
 n(n-1)<4(e-r)<n^2 .
$$

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO104.md)
