# Opening triangles with singleton classes

For $n\ge128$ we prove
$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b(J)\le2r .
$$
Here $e=e(J)$, $r=\nu_3(J)$, $x=r/n^2$, and $d=e/n^2$. Extend a counterexample by isolated vertices to its largest admissible order. Integrality gives
$$
d=\tfrac14+x+\epsilon,\qquad
-\tfrac1{4n}+\tfrac1{2n^2}\le\epsilon\le\tfrac1{4n},\qquad
\operatorname{MaxCut}(J)\le e-2r-1 .
$$
A balanced random cut gives $4x<(1-1/n)d$ and hence $x<1/12$.

## 1. Requests

In a maximum packing, the free graph consists of all unused edges. In one round open all intact triangles having a side with at least $q$ common free neighbors, called witnesses. Set this side aside and add both other sides, the arms, to the free graph. A request for free edges asks for a packing of the same size retaining the intact pieces and avoiding all requested edges simultaneously.

Use a suffix of $64,32,12,6,3$. By [Hicks, Lemma 4.2](https://hexagonmath.org/pdf/2612.03200v1#page=11), a request of size $s$ touching $k$ pieces lifts to at most $s-k+2k\le2s$ previous edges. Thus preliminary rounds allow 32 requests before threshold 12. In the remaining rounds apply the three-witness alternative of [Hicks, (47), Sections 6–8](https://hexagonmath.org/pdf/2612.03200v1#page=35) with singleton classes. This gives 12 requests after 12, six after 6, and either three arbitrary edges or a simple four-edge path after 3. Missing initial levels start with every free edge available. In the path argument at most eight edges reach round 6. Its assignment sends at most eight pieces to round 12, with at most two two-edge paths centered at each vertex. The endpoint pairs are distinct sides reserved at 6. Thus at most sixteen edges reach round 12 and at most 32 earlier edges are needed.

Three free edges cannot form a triangle, since satisfying the request would enlarge the original packing. Two different sides of an intact triangle with distinct witnesses would similarly allow two replacements, using a four-edge path. Hence all witnesses lie on one side or one vertex witnesses all three sides. An opened arm had no earlier witness.

## 2. Witness counts

Let $F$ be the free graph before round 3 and $u$ the final opening count divided by $n^2$. Among the final intact triangles count those with a common triple witness, two witnesses on one side, and a single witness on one side in $F$. Denote the normalized counts by $A,b_2,S$. Then
$$
b_2+A+S\le x-u,\qquad L=2b_2+3A+S .
$$
Form $D$ from $F$, the new arms, the two arms in each two-witness piece, and the full triangles of the triple class. By [Hicks, (51)–(53)](https://hexagonmath.org/pdf/2612.03200v1#page=45),
$$
d_D=e(D)/n^2=d-3x+2u+2b_2+3A,\qquad
\#K_3(D)\le4n^2(A+b_2/2).
$$
Indeed the only triangle sources are triple groups and reciprocal pairs, each using two pieces of class $b_2$. These exchanges require at most six edges of $F$.

Cut at the neighborhood of a uniform pivot in $D$. Each edge crosses for the symmetric difference of the two neighborhoods. Summing and using Cauchy–Schwarz gives
$$
d-2x\ge\operatorname{MaxCut}(D)/n^2
\ge4d_D^2-6\#K_3(D)/n^3 .
$$
At $N=160$ take $\mu=21/50$ and use $4d_D^2\ge4\mu d_D-\mu^2$. For $Z=3A+2b_2$ this gives
$$
(4\mu-8/N)Z\le (1-4\mu)d+(12\mu-2)x+\mu^2-8\mu u .
$$
The constant on a band ending at $h$ is
$$
C=\frac{(1-4\mu)(1/4+h-1/(4N))+(12\mu-2)h+\mu^2}{4\mu-8/N}.
$$
Since $L\le x-u+2Z/3$, this bounds all witnesses.

At $N=128$ move neighbors along the single-witness arms using the first option of [Hicks (54)](https://hexagonmath.org/pdf/2612.03200v1#page=47) with probability $1/5$. The basic bound, with $\mu=0.46$, $P=3-6/(\mu N)$, $Q=2-3/(\mu N)$ and $R=0.8-0.86/(\mu N)$, is
$$
2u+Qb_2+PA+RS\le
\frac{d-2x}{4\mu}+\frac{\mu}{4}-d+3x\le
B_2=\frac{1/4-h-1/(4N)}{4\mu}+\frac{\mu}{4}-\frac14+2h+\frac1{4N}.
$$
Set $a=2/(P-R)$ and $c=1-aR$. Multiply by $a$ and add $c$ times the piece count. The coefficients dominate $3,2,1$ respectively. Hence
$$
L\le H_0-\sigma u,\qquad H_0=aB_2+ch,\qquad \sigma=2a+c<5 .
$$
Reading the rounds backwards, each newly counted piece survived the preceding threshold. Thus
$$
nT\le H_0-\sigma t_0+
\sum_{i=0}^{j-1}p_i(t_i-t_{i+1}),
\qquad (p_0,p_1,p_2,p_3)=(5,11,31,63).
$$
Use $t_i\le U_i$ and the nonnegative successive slope differences to obtain
$$
T\le(H_j-s_jt_j)/N,\qquad H_{i+1}=H_i+(s_{i+1}-s_i)U_i.
$$
Use the [local prices and polarization](DESCENSO.md) at each stage. The [upper](base128a.json) and [middle](base128b.json) bands meet at $0.070$.

## 3. Low density

The free graph $S_0$ satisfies
$$
\delta=n^2/4-e(S_0)\le n/4+2r .
$$
Remove $k$ vertices under the stated degree threshold $D$ and obtain a bipartite core by the second pruning and restoration in [the first proof](DESCENSO.md). Open once at threshold four to obtain $S'$ from $S_0$. Let $M$ count missing cross edges, $s_i,t_i$ the smaller and larger numbers of core neighbors of deleted vertex $i$ in the enlarged leave, and $g_i=D-c_i$, where $c_i$ is its original number of core neighbors. Thus $g_i\ge D-s_i-t_i$. The rectangle between its two sets of neighbors is absent, so
$$
D(2s_i-g_i)\le4s_it_i\le4M .
$$
If $4k\le D$, summing gives
$$
2\sum_i s_i\le M+\sum_i g_i .
$$
Write $E_0$ for original free edges among deleted vertices. Let $W$ count internal edges of the enlarged leave among deleted vertices plus twice the number of monochromatic intact triangles. Each same-side pair in the core has four witnesses. Such a pair would have forced an opening, so each monochromatic intact triangle has at least two deleted vertices. Counting the available pairs among deleted vertices gives
$$
b(J)\le r+\sum_i s_i+W,\qquad E_0+2W\le4\binom k2.
$$
The edge deficit gives
$$
M+\sum_i g_i\le n/4+2r-kn/2+k^2/4+kD+E_0.
$$
Together these imply $b\le2r$ if
$$
4k\le D,\qquad kD+2k(k-1)\le kn/2-k^2/4-n/4. \tag{P}
$$
For $k=0$ the cost is at most $r$. For one deletion use $s_i\le\sqrt M$. If $r$ is small, the shortest odd cycle of length $g\ge5$ in a triangle-free graph has at most two neighbors at each outside vertex, giving for a nonbipartite free graph
$$
e(S_0)\le e(S')\le(n-g)^2/4+2(n-g)+g\le n^2/4-n/2+5/4 .
$$
At $x\le0.0038$ choose $D=0.335n$. The deficit is at most $0.00956n^2$, so $0.165kn-k^2/4$ forces $k<0.065n$. For $k\ge2$ check by concavity
$$
(0.165k-0.25)n\ge2.25k^2-2k .
$$
For the remaining low range through $1/250$ at orders 128–159 take $d_0=\lfloor(34n+50)/100\rfloor$, $D=d_0-1$ and
$$
E=\lfloor n(n-1)/4\rfloor+1-2\lfloor n^2/250\rfloor .
$$
After $k$ deletions the lower edge bound is $E-kD$. In the second pruning reduce it by $\lfloor2v/5\rfloor$ at each order $v$. A bipartite graph with $e'$ edges has larger side at most
$$
a(v,e')=\left\lfloor\frac{v+\sqrt{v^2-4e'}}2\right\rfloor .
$$
For $m=n-k$ the restoration tests are
$$
d_0-(m-v)>v/5,\quad 2(d_0-(m-v))>a(v,e'),\quad
2d_0-a(m,E-kD)\ge4 .
$$
The first two conditions prevent a restored vertex from seeing both sides and force adjacent restored vertices to see opposite sides. The last gives four witnesses. [The integer check](poda128.py) tests 2,461 states and excludes empty cores. See also [160](verificar160.py), [128](verificar128.py), and [scalar Lean checks](Audit128.lean).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO128.md)
