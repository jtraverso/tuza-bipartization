# A four-site certificate for the bipartization bound

For every simple graph of order $n\ge200$, put $e=e(J)$, $r=\nu_3(J)$ and $b=e-\operatorname{MaxCut}(J)$. We prove
$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r .
\tag{1}
$$
The split application follows from Lemma 4 of the [preprint](https://doi.org/10.5281/zenodo.25457087). We use [Hicks, Lemma 4.2](https://hexagonmath.org/pdf/2612.03200v1#page=11) and [inequalities (57), (58), and (60)](https://hexagonmath.org/pdf/2612.03200v1#page=49) for general graphs.

## 1. The density window

Extend a counterexample by isolated vertices until the hypothesis would fail at the next order. The three parameters are unchanged. Now $2(e-r)$ lies between $\binom n2$ and $\binom{n+1}2$. With $d=e/n^2$ and $x=r/n^2$ this gives
$$
d=\tfrac14+x+\epsilon,\qquad |\epsilon|\le\tfrac1{4n}.
\tag{2}
$$
A uniform balanced cut crosses each edge with probability at least $(1+1/n)/2$. Thus $4x<(1-1/n)d$, giving $x<1/12$.

## 2. Opening triangles

Fix a maximum packing. Its leave $S_0$ is triangle-free. A witness for an edge is a common neighbor of its endpoints in the current leave. Use thresholds $q_i=2q_{i+1}$ ending at $q_L=4$. At stage $i$, simultaneously open every intact triangle with a side having at least $q_i$ witnesses in $S_{i-1}$. Reserve that side and add its other two edges (the arms) to form $S_i$. Write $y_i n^2$ for the cumulative number of openings, with $y_0=0$.

Any set of at most $q_i$ edges of $S_i$ can be freed simultaneously in a maximum packing preserving the intact triangles. Indeed, if requests touch $k$ newly opened triangles, Lemma 4.2 allows us to replace each using its reserved side and two old edges, avoiding collisions and requested old edges. There are at most $q_i-k+2k\le2q_i$ old edges to free by induction. At stage zero they are already free. This leaves all other new triangles untouched.

Three requests would free any triangle in $S_i$, contradicting maximality. Four would replace an intact triangle by two if distinct sides had distinct witnesses. Thus either only one side has witnesses or all three have just one common witness. The reserved side is unique and the new arms had no old witnesses.

Hicks (57) with $w=89/100$ yields
$$
d-2x>\frac{\operatorname{MaxCut}(J)}{n^2}
\ge w(2d-4x+2y_L)-w^2/4-8(x-y_L)/(5n).
\tag{3}
$$
For (60), start with $S_L$ and add two witness-free sides per intact triangle when possible, and all three sides in the single common witness case. Let $Z$ count the latter groups. Each added side closes at most one triangle with two free edges. By (58),
$$
e(D)+e(S_L)-Z=(2d-4x+2y_L)n^2.
$$
With $w=1$, $\kappa=1/4$, and no two-leaf groups this yields
$$
d-2x>\operatorname{MaxCut}(D)/n^2
\ge 2d-4x+2y_L-\tfrac14-\tfrac1{4n^2}.
$$
Consequently $y_L<x/2+1/(8n)+1/(8n^2)$.

## 3. Low packing density

For $x\le0.003$ the Mantel deficit satisfies
$$
0\le\delta=n^2/4-e(S_0)\le n/4+2r\le0.00725n^2 .
$$
Delete vertices of degree below $0.33n$. After $j$ deletions Mantel gives $\delta\ge0.17jn-j^2/4$, ruling out $j=\lceil0.047n\rceil$. Denote the remaining graph by $H$ and the number deleted by $k$. Temporarily continue removing vertices of degree at most $0.4n$ to obtain $H'$. The total $a<0.098n$ by the same comparison with $0.1an-a^2/4$.

A shortest odd cycle has length $g\ge5$ and no chords. An outside vertex has at most two neighbors on it, since among three or more successive gaps one would be odd and at most $g-4$. Thus its degree sum is at most twice the order. This contradicts the minimum degree of $H'$, so $H'$ is bipartite. Put $\theta=a/n$ and $z^2=0.00725-0.1\theta+\theta^2/4$ with $z\ge0$. Since
$$
0\le (n-a)^2/4-e(H')\le\delta-0.1an+a^2/4.
$$
the larger side has at most $(0.5-\theta/2+z)n$ vertices. Each temporarily deleted vertex sees at least $(0.33-\theta)n$ vertices in $H'$. Contacts on both sides would exclude the disjoint neighborhoods of two such contacts, more than $0.8n$ vertices. Place it opposite its neighbors. Two vertices restored to the same side have a common neighbor because
$$
2(0.33-\theta)>0.5-\theta/2+z .
$$
Indeed the difference of the relevant squares is $2(\theta-0.095)^2+0.0003$. They cannot be adjacent. This proves that $H$ is bipartite. Its larger side has size at most $(0.5+\sqrt{0.00725})n$, so same-side pairs have more than $0.07n>4$ common neighbors and $H$ is connected.

Open once at threshold four to obtain $S'$. It adds no internal edge of $H$. Each intact triangle has at most one vertex on each core side, so it costs one internal edge unless at least two vertices were removed. Each opened triangle costs at most its reserved edge in addition to the edges of $S'$. With $M$ missing cross pairs of the core, a removed vertex seeing $s,t$ vertices on its two sides has $st\le M$. Put it on the cheaper side. Exceptional triangles use distinct pairs of deleted vertices outside $S'$ and cost at most two extra units each. Hence
$$
b\le r+k\sqrt M+k(k-1),\qquad
M+0.17kn-k^2/4\le\delta\le n/4+2r .
\tag{4}
$$
For $k=0$ we are done. For $k\ge2$ use $2k\sqrt M\le k^2+M$. It suffices that $(0.17k-0.25)n\ge3.25k^2-2k$, by concavity and the endpoints $2,0.047n$. For $k=1$ a bipartite $S'$ extends the core cut. Otherwise the shortest odd cycle argument and Mantel give
$$
e(S')\le (n-g)^2/4+2(n-g)+g\le n^2/4-n/2+5/4 .
$$
by convexity in $5\le g\le n$. Hence $r\ge n/8-5/8>\sqrt M$.

## 4. Prices on triangles and paths

At stage $i$ put $S=S_{i-1}$, $y=y_{i-1}$, $t=y_i$, $q=q_i$. Delete all reserved sides through this stage to get $K$. Color pairs 0 if absent (including the diagonal), 1 on $K-S$, and 2 on $S$. Two independent uniform vertices are adjacent in $K,S$ with respective probabilities
$$
p=2(d-t),\qquad m=2(d-3x+2y).
$$
The excess of crossing over internal edges of $K$, divided by $n^2$, is at most $B=d-4x+t$ since $b>2r$. Let $T$ count witness incidences on unordered edges of $K$, divided by $n^3$. Free edges and new arms contribute zero. A triangle opened later in round $j$ survived round $j-1$, so had at most $q_{j-1}-1$ earlier incidences. The final survivors had at most three. Thus
$$
nT\le\sum_{j=i+1}^L (q_{j-1}-1)(y_j-y_{j-1})+3(x-y_L)
=3x+\sum_{j=i+1}^L(q_{j-1}-q_j)y_j-(q-1)t .
\tag{5}
$$

For independent test sites $v,w$ of mutual color $s$, label each vertex by $i(a)=3c(a,v)+c(a,w)$. Label 8 is impossible for $s=2$. Give each color-1 edge the symmetric price $P_s(i(a),i(b))$. Such edges partition into intact triangles and newly opened two-edge paths. For a triangle, the two sets of free contacts of the sites must agree if both have size at least two, by the exchange above. For a path neither site sees both ends of an arm by free edges.

Order the three vertices of a piece, keeping the center of a path second. Define
$$
j_3(u)=c(r_1,u)+3c(r_2,u)+9c(r_3,u).
$$
For each vector $f$ of length 27 use either of
$$
f_{j_3(v)}f_{j_3(w)},\qquad
\tfrac12{\bf1}_{s>0} f_{j_3(v)}f_{j_3(w)} .
$$
The first has nonnegative mean by independence. For the second, entries lie in $[-1,1]$. Assign independent signs with those means, conditional on the ordered piece. The negative expected term is a cut gain, at most $B$. Let $L_k$ combine these terms with nonnegative multipliers, averaged over six triangle orders ($k=0$) or two path orders ($k=1$). Let $C_k$ sum the cut multipliers. For every allowed labeling the verifier requires, with $\lambda_s\ge0$,
$$
\sum_{ab\text{ de la pieza}}P_s(i(a),i(b))
+{\bf1}_{k=1}\lambda_s\ \ge\ L_k .
$$
Summing over $(x-t)n^2$ triangles and $(t-y)n^2$ paths and counting both orientations gives, with $\pi=(1-p,p-m,m)$,
$$
\begin{aligned}
-\mathbb E[{\bf1}_{c(a,b)=1}P_{c(v,w)}(i(a),i(b))]
&\le 2(t-y)\sum_s\pi_s\lambda_s\\
&\quad+2B[(x-t)C_0+(t-y)C_1]=:D_*.
\end{aligned}
\tag{6}
$$

For two ordered roots $a,b$ put $j(z)=3c(a,z)+c(b,z)$. Conditional on these roots, use the same cut and square arguments to obtain
$$
\mathbb E[-\tfrac12{\bf1}_{c(a,b)=s}{\bf1}_{c(z,z')>0}v_{j(z)}v_{j(z')}]\le B\pi_s,
\quad(\pi_0,\pi_1,\pi_2)=(1-p,p-m,m).
\tag{7}
$$
$$
\mathbb E[-{\bf1}_{c(a,b)=s}v_{j(z)}v_{j(z')}]\le0 .
\tag{8}
$$

## 5. Checking the certificate

Sample four independent positions with replacement. The pair indicators $P,M$ for membership in $K,S$ give local coordinates
$$
(1,P_{ab},M_{ab},P_{ab}P_{zz'},P_{ab}M_{zz'},M_{ab}M_{zz'})
$$
with means $(1,p,m,p^2,pm,m^2)$. The seventh coordinate is half the indicator of two free edges meeting at a vertex with the third pair present. Its mean is $T$. The multiplier on it is nonnegative. Add the left sides of (6)–(8) with the prescribed multipliers. The minimum $g_*$ of the permutation averages over the 56 admissible four-position types bounds the expectation from below, even with coinciding labels.

For $n\ge N$ and $x$ in a band ending at $h$, initialize the backward pass by
$$
U_{57}=\frac{w^2/4-(2w-1)(1/4-h-1/(4N))+8h/(5N)}{2w}.
$$
$$
U=\min\{h,U_{57},h/2+1/(8N)+1/(8N^2)\},\qquad H=3h.
$$
At a stage, $T\le(H-(q-1)t)/N$. With $D_*$ the bound in (6) and $W_s$ the sums of cut multipliers, the expectation is at most
$$
R=\alpha\cdot(1,p,m,p^2,pm,m^2,(H-(q-1)t)/N)
+D_*+ B\sum_{s=0}^2 W_s\pi_s .
\tag{9}
$$
To certify $y<Y$ put $F=R+y-Y$. This quadratic on the density rectangle times $0\le y\le t\le U$ is bounded by its polarized values over all pairs of the twelve vertices, including repeated vertices. Indeed barycentric weights give products of weights for the polarization. Check
$$
2F((u+v)/2)-(F(u)+F(v))/2 < g_* .
\tag{10}
$$
Update $H$ to $H+qU$ before replacing $U$ by $Y$. This is (5) read backwards. The final $Y=0$ contradicts $y_0=0$. The overlapping bands reach $0.083334>1/12$. Run [the audit](auditoria.py) or [the full replay](replay.py).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO.md)
