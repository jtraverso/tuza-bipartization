# Moving neighbors of a pivot

With the [singleton classes](DESCENSO128.md), put $\eta=1/n$, $\mu=0.43$, and let $K$ bound the maximum cut divided by $n^2$. We obtain
$$
 2u+Qb_2+PA+RS\le \frac{K}{4\mu}+\frac{\mu}{4}-d+3x,
$$
$$
 Q=2-3\eta/\mu,\qquad P=3-6\eta/\mu,\qquad
 R=\frac45+\frac{0.06\mu-0.0029}{2\mu}-\frac{0.96\eta}{\mu}.
$$
Write $d_i,w_i,q_i$ for the degrees divided by $n$ in $D$, the single-witness arms, and their reserved sides, respectively. Put $h_i=d_i+w_i+q_i$. The neighborhood of a uniform pivot in $D$ cuts at least the following expected normalized number of edges of $D$ and the arms
$$
 \mathbb E(d_i^2+d_iw_i)-6\,\#K_3(D)/n^3-4\eta S .
$$
Each common neighbor removes two pivot incidences. By Hicks (53) each arm has at most one such neighbor. Move each arm neighbor independently with probability $0.2$. For pivot $j$ and moving neighbor $i$ put $z=\min(d_j,w_i)$. The usable gain per oriented arm is
$$
 g_{ji}=0.2(h_i-2z)-0.04(\min(w_j,h_i-z)-\eta).
$$
The subtraction allows for edges between two moving vertices. The pivot cannot move. Contacts through reserved sides that were omitted initially can be charged to the edges already crossing, once each. See [the two-probability version](DESCENSO97.md) for the full calculation.

Subtract the baseline $g^0_{ji}=0.2(h_i-2d_j)-0.04(w_j-\eta)$. Then
$$
 g_{ji}-g^0_{ji}\ge 0.4(d_j-w_i)_++0.04(w_j-h_i)_+.
$$
Summing the baseline gives
$$
 \mathbb E(d_i+0.4w_i)^2+0.2\mathbb E(w_iq_i)
 +0.04\eta\mathbb E w-6\,\#K_3(D)/n^3-4\eta S .
$$
Take $\delta_i=d_i+0.4w_i-\mu$. Orient each arm from its center $j$ to the endpoint $i$ of its reserved side. Summing $0.2w_i$ over these orientations and dividing by $n^2$ accounts for $0.2\mathbb E w_iq_i$. The similarly normalized sum of $\delta_i^2+\delta_j^2$ is at most $\mathbb E\delta_i^2$. Since $h_i\le d_i+2w_i$,
$$
\begin{aligned}
&\delta_i^2+\delta_j^2+0.2w_i+g_{ji}-g^0_{ji}\\
&\quad\ge \delta_i^2+\delta_j^2+0.2w_i+
 0.1(d_j-w_i)+0.04(w_j-d_i-2w_i)\\
&\quad=(\delta_i-0.02)^2+(\delta_j+0.05)^2
 +0.036w_i+0.06\mu-0.0029\\
&\quad\ge0.06\mu-0.0029.
\end{aligned}
$$
There are $2Sn^2$ arms. Insert the resulting saving in the tangent at $\mu$ and substitute the edge and triangle counts of $D$. This spends the term $0.2\mathbb E w_iq_i$ exactly once.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/MOVIMIENTO.md)
