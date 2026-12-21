# Independent color classes and two movement probabilities

For $m=e-r>\lfloor n(n-1)/4\rfloor$ the result at this step is
$$
 b(J)\le 2r\quad(n\ge97),\qquad b(J)\le2r+1\quad(n=96).
$$
[The preceding reduction](AJUSTES.md) leaves 452 profiles. The following proof also specifies the local tests used at smaller orders.

## 1. Pairing color classes

Here $e\le3073$ and $r\le695$. If 74 colors were insufficient, a minimal induced obstruction of order $h$ would have minimum degree at least 74, so $h\le83$. A maximum complement matching of size $a$ would color it with $h-a$ colors, forcing $a\le h-75$. Its unmatched vertices form a clique of size at least $150-h\ge67$. Label 67 of them modulo 67. Distinct triples summing to zero share no pairs and miss at most 67 pairs of the form $\{i,-2i\}$. This packs at least $67\cdot64/6>695$ triangles.

Pair the 74 independent classes uniformly, allowing empty classes. For each pair use an independent uniform variable, placing the positive intervals of the prescribed lengths at opposite ends. Adjacent vertices belong to distinct classes, paired with probability $1/73$. For means $a,b$ the expected product on an edge is exactly
$$
 \Phi(a,b)=ab-\frac{1+ab-|a+b|}{73}.
$$
Conditional squares retain ordinary products. The two-root diagonal weight is $1-(n/99)1_{u=v}$, including the terminal stage.

## 2. Moving the two ends of an arm

Use the [singleton construction](DESCENSO128.md) with thresholds 12, 6, 3. The auxiliary graph satisfies
$$
 e(D)/n^2=d-3x+2u+2b_2+3A,\qquad
 \#K_3(D)\le4n^2(A+b_2/2).
$$
Add the arms and reserved sides of the single-witness pieces. Write $d_i,w_i,q_i$ for the three degrees divided by $n$, $h_i=d_i+w_i+q_i$, and $\eta=1/n$. Orient each arm from center $j$ to endpoint $i$ of the reserved side. The normalized indegree is $q_i$ and outdegree $w_i-q_i$.

Cut at the neighborhood of a uniform pivot in $D$. Counting pivots seeing exactly one endpoint gives an initial contribution from $D$ and the arms of at least
$$
 \mathbb E(d^2_i+d_iw_i)-6\#K_3(D)/n^3-4\eta S .
$$
Move each arm neighbor independently to the neighborhood side with probability $p=0.303$ for a center pivot and $b=0.2112$ for an endpoint pivot. For a move of probability $v$ use
$$
 G_v(j,i)=v(h_i-2z)-v^2(\min(w_j,h_i-z)-\eta),\qquad z=\min(d_j,w_i).
$$
Indeed if the actual fraction of contacts on the destination side is $z'$, the individual gain is $v(h_i-2z')$. An edge between movers costs $2vv'\le v^2+(v')^2$ in the correction. At most $n\min(w_j,h_i-z')-1$ neighbors can move since the pivot stays. By Hicks (53) at most one contact comes from $D$ and at most $nw_i-1$ from arms. The excess of $z'$ over $z$ is covered by contacts through reserved sides. The slope has magnitude at most $2v\le1$, and each such side already crossed initially and is charged at most once per pivot.

For either orientation,
$$
 G_v(j,i)\ge v(h_i-2d_j)-v^2(w_j-\eta).
$$
For the center pivot add
$$
 \alpha(d_j-w_i)+p^2(w_j-d_i-q_i),\qquad \alpha=0.31391.
$$
The remaining gain is at least $(2p-\alpha)(d_j-z)+(\alpha-p^2)(w_i-z)\ge0$. Allocate $d_i+d_j$ per arm from $\mathbb E d_iw_i$. Also $\sum_{j\to i}(q_i+q_j)=\sum_{j\to i}w_i=n\sum_i w_iq_i$, so add $t(w_i-q_i-q_j)$ with $t=0.21119$. Together the two moves and the initial term give
$$
 I d_i+J_0 d_j+(p-b^2+t-\alpha)w_i+b w_j
 +(p-p^2-t)q_i+(b-t)q_j+(p^2+b^2)\eta,
$$
Here $I=1+p-2b-p^2$, $J_0=1+b-2p+\alpha$. The two coefficients of $q$ are nonnegative and
$$
 p-b^2+t-\alpha\ge I^2/4,\qquad b\ge J_0^2/4.
$$
Reserve $(d_i-\mu)^2/w_i$ per arm endpoint with $w_i>0$. Dividing the sum by $n^2$ costs at most $\mathbb E(d_i-\mu)^2$. Completing the square yields
$$
 (d_i-\mu)^2/w_i+I d_i+I^2w_i/4\ge I\mu
$$
and the corresponding inequality at $j$. The remaining baseline is at least $2\mu\mathbb E d_i-\mu^2$. With $\mu=0.43$ and $K=(m-r-\ell)/n^2$ under $b(J)\ge2r+\ell$, we get
$$
 2u+Qb_2+PA+RS\le K/(4\mu)+\mu/4-d+3x,
$$
$$
 Q=2-3\eta/\mu,\qquad P=3-6\eta/\mu,\qquad
 R=0.85395-0.932\eta/\mu.
$$
Indeed $(I+J_0)/2=0.8539505$ and $1-(p^2+b^2)/2=0.93179278$. Set $a=2/(P-R)$ and $c=1-aR$. Check $a,c\ge0$, $aQ+c\ge2$, $2a+c<5$. The integer witness count for cumulative opening number $T$ is at most $H-(2a+c)T$ with
$$
 H=a((m-r-\ell)/(4\mu)+\mu n^2/4-m+2r)+cr.
$$

## 3. Local prices

Use [the four-site inequalities](DESCENSO.md). Colors 0, 1, 2 mean absent, present outside the reference leave, and free. The reference leave is the one before the round, or the final leave for the terminal test. For an intact triangle let $u,v$ indicate whether the two independent sites see at least two of its vertices by free edges, and $i,j$ whether they see three. If both see pairs, their contact sets coincide by the exchange argument. If both see three, the sites coincide. Add the following terms with nonnegative coefficients to the required triangle price
$$
 C\left(\frac{i+j}{2n}-ij\right)
 +E\left(\frac1n-\frac{i+j}2\right)
 +H'\left(\frac{(q-1)(u+v)}{2n}-uv\right).
$$
The triple-witness probability is zero or $1/n$, and the probability of seeing a pair is at most $(q-1)/n$ by survival at threshold $q$. This proves nonnegative conditional expectations. Take $H'=0$ at the terminal stage. For a newly opened path let $u,v$ now indicate seeing both ends. Add $G((u+v)/2-q/n)$ with $G\ge0$. At least $q$ witnesses saw the ends, so its mean is nonnegative.

The four evaluations run in reverse order, terminal, 3, 6, 12. After the seven moment coefficients come $C,E,G,H'$. Use the [integer recurrence](DESCENSO99.md) with $\pi'=\pi-(n^2/99,0,0)$ and
$$
 U_{\rm initial}=\lfloor(n^2+1-4\ell-4(m-r))/8\rfloor,\quad B=m-3r+T-2\ell.
$$
The same diagonal subtraction applies throughout. [The primary computation](colores.py) and [audit](auditar_colores.py) exclude all 60 and 120 profiles at 98 and 97. At 96 they exclude 197 of 272 at excess one and all [75 others](frontera96.json) at excess two. Continue with [joint histories](RIGIDEZ96.md).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO97.md)
