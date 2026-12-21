# A smaller witness budget at orders 190 and 180

Use the notation and the two pruning steps of [the four-site proof](DESCENSO.md). For $n\ge180$ we prove
$$
2(e(J)-r)>\binom n2\ \Longrightarrow\ b(J)\le2r,
$$
where $r$ is the triangle packing number. A request specifies free edges to avoid in a packing of the original size. If a request for $Q_i$ edges touches $k$ opened pieces, replace those triangles through distinct available spokes. The number of earlier edges requested is at most
$$
(Q_i-k)+2k=Q_i+k\le 2Q_i
$$
The last four-edge request used to replace one triangle by two is a path. The two end edges have leaves of degree one. In the exceptional configuration of two stars, removing that path frees its two distinct leaves from all requests. Its center can then be reassigned without a collision. The improved backward thresholds are $4,7,15,31$.

At each step count witnesses before releasing the arms. A piece surviving threshold $q$ contributes at most $q-1$ on a single side, or three incidences from one common witness. Telescope the bounds for the pieces that open later. For cumulative opening density $t$ bounded by $U_j$ this gives
$$
T\le\frac{H_j-(q^{(j)}-1)t}{N},\qquad
H_{j+1}=H_j+(q^{(j+1)}-q^{(j)})U_j.
$$
Apply the same prices and polarization as at 200. [The audit](auditar180.py) checks 122 margins in 33 bands and tests eight corruptions of the certificate. The smallest margin at 180 is
$$
\frac{31473592881580189}{51328080000000000000000}>0.00000061318.
$$

For $x=r/n^2\le0.003$ the deficit is below $0.00739n^2$. Use degree thresholds $0.33n$ and $0.4n$. The first forbidden deletion fractions lie in $[0.047,0.053]$ and $[0.098,0.104]$. On these intervals $0.17u-u^2/4$ and $0.1u-u^2/4$, respectively, exceed $0.00739$. The restoration comparison reduces to $2(\theta-0.095)^2+0.00016>0$. For $k$ deletions we need $(0.17k-0.25)n\ge3.25k^2-2k$. Check the endpoints $2,8$ at 180 by concavity. For $k\ge9$, $k<0.047n$ forces $n\ge192$. At 192 only 9 remains. From 193 use concavity up to $0.047n$, where the slack is $n(0.00081075n-0.156)>0$. For one deletion $n/8-5/8>\sqrt{0.00739}n$. [Lean](Audit180.lean) checks scalar steps only. The later [singleton argument](DESCENSO128.md) also covers these orders.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/APERTURAS.md)
