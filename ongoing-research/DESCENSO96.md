# Closing order 96

For every simple graph of order $n\ge96$ with $m=e-r$,
$$
 2m>\binom n2\quad\Longrightarrow\quad b(J)\le2r.
$$
By [the result at 97](DESCENSO97.md) only order 96 remains. Project the [63 histories](RIGIDEZ96.md) to the last round, retaining $r,m,v,u$. For each parameter pair enlarge the set to the product of its integer intervals for $v,u$. The resulting 45 points admit one [price vector](cierre96.json).

Set $N=n^2$, $\mu=0.43$, $R=0.85395-0.932/(n\mu)$, $a=2/(3-6/(n\mu)-R)$, $c=1-aR$. The witness count is at most
$$
 W=\left\lfloor a\left(\frac{m-r-1}{4\mu}+\frac{\mu N}4-m+2r-2u\right)+c(r-u)\right\rfloor
$$
The minimum permutation average over the 56 types is $g=-5610997393411/722700000000$. For $P=2(m+r-u)$, $M=2(m-2r+2v)$, $\pi=(N-P,P-M,M)$, $\pi'=\pi-(N/99,0,0)$ and $B=m-3r+u-2$, the expectation multiplied by $N^2$ is at most
$$
\begin{aligned}
 D={}&\alpha_0N^2+(\alpha_1 P+\alpha_2 M)N+\alpha_3 P^2+
 \alpha_4 PM+\alpha_5 M^2+\alpha_6 n W\\
 &+B\,[w\cdot\pi'+2z_0(r-u)+2z_1(u-v)]
 +2(u-v)\lambda\cdot\pi
\end{aligned}
$$
It must also be at least $gN^2$. [Both calculations](cierre96.py) contradict this at all 45 points, with minimum normalized gap
$$
 \frac{gN^2-D}{10^{10}N}\ \ge\
 \frac{11619068999117752070323}{14454000000000000000000}>0.
$$
[Certo](certo96.cert.json) checks the supporting scalar polynomial. The actual coefficients are compared individually in the verifier.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO96.md)
