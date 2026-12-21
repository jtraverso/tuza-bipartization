# Measuring the contribution of repeated labels

For the [1,608 histories](ENTERO95.md), keep three additional terms in the local inequalities. Each witness $z$ of a side $xy$ of color 1 has colors 2 to both endpoints. The samples $xyzz,xxyz,xyyz$ have twelve orderings each. The three distinct labels and the unique color-1 pair recover the incidence. These samples are therefore disjoint across incidences. With $D$ the permutation average less its minimum $g$, the lower bound on the total is
$$
 gn^4+\Gamma W_q,\qquad
 \Gamma=12D(022221)+24D(012122)\ge0 .
$$
For upper bound $V$ at zero witnesses and multiplier $c_6$ put $c=nc_6-\Gamma$, checked positive. With $E_q=0,5(u-v),5(u-v)+11(v-t)$ for $q=3,6,12$ respectively, set
$$
 L_q=\max_{\text{certificates at }q}
 \left\lceil (gn^4-V)/c-E_q\right\rceil.
$$
Put $d_q=W-L_q$. A piece with $j$ sites seeing a pair retains an expected credit $H'j(q-1-j)/n^2$. Thus
$$
 c(W+E_q)\ge gn^4-V+2H'Z_q,
$$
$$
 Z_3=A+S,\quad Z_6=4(A+S)+6B-4d_6,\quad
 Z_{12}=10(A+S)+18B+30(u-v)-10d_{12}.
$$
Moving backwards loses at most one site per lost incidence and at most $q-2$ units per site. A piece opened at 3 has at most five witnesses at 12, giving $5(11-5)=30$ before losses.

For a center pivot, move the two endpoints using disjoint intervals of length $p=0.303$ of one uniform variable. Different pairs are independent since no arm repeats. This avoids the original $2p^2$ double-move cost of their reserved edge. Thus
$$
 PA+QB+RS\le C,\qquad C=(m-r-1)/4+n^2\mu^2/4-\mu(m-2r+2u),
$$
$$
 P=3\mu-6/n,\quad Q=2\mu-3/n,\quad R=0.8539505\mu-0.88588828/n.
$$
Since $P>3R>0$ and $2Q\ge P+R$,
$$
 (P-R)W\le 2C+(P-3R)k.
$$
[The calculation](coincidencias95.py) and [audit](auditar_coincidencias95.py) leave [678 histories](resto95.json), 610 at $m=2233$ and 68 at $2234$. This historical filter is optional in [the direct proof](ROOTS.md).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/COINCIDENCIAS95.md)
