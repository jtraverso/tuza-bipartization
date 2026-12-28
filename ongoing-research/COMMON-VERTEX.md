# Setting aside a common vertex before taking the cut

Let $J$ have order $n\ge19$, size $e$, and maximum triangle packing size $r$. Put $m=e-r\ge T+1$ with $T=\lfloor n(n-1)/4\rfloor$. The target is $b(J)\le2r$. Suppose a packing of size $r$ has been partially opened. Each opened triangle contributes two sides to the unused graph $H$ and keeps one base out. The only requirement is that the resulting graph $F$ be triangle-free.

**Theorem.** Fix any vertex $v$. Let $s$ count unopened triangles through $v$, and $u$ count the other unopened triangles. Put
$$
 k=d_F(v)+2s,\quad N=n-1,\quad f=m-k-2u,\quad Q_i=\lfloor(N-i)^2/4\rfloor .
$$
In particular $k$ is the degree of $v$ in $J$ less the number of withheld bases incident with $v$. Suppose $f\ge Q_2+4$. Define
$$
 C(f)=\begin{cases}
 0 & f> Q_1+1,\\
 1+\lfloor\sqrt{Q_1+1-f}\rfloor & Q_2+4<f\le Q_1+1,\\
 \max(4,1+\lfloor\sqrt{Q_1+1-f}\rfloor) & f=Q_2+4.
 \end{cases}
$$
Then
$$
 b(J)\le r+\lfloor k/2\rfloor+2u+C(f). \tag{1}
$$
The gain is that the $s$ triangles have disappeared from the penalty $2u$. This works even when the center has very low unused degree and occurs in many triangles.

**Proof.** Remove $v$ from $F$. The remaining triangle-free graph has precisely
$$
 m-2(s+u)-d_F(v)=f
$$
edges. Take a cut of this graph of cost at most $C(f)$, justified below. Restore the $r-s-u$ bases, the opposite edge of each of the $s$ triangles, and the $3u$ edges of the other triangles, paying for all of them, even any bases incident with $v$. Place $v$ on the cheaper side for its $k$ still uncharged edges. This costs at most $\lfloor k/2\rfloor$ and proves (1).

### The boundary of the pentagon estimate

The [one-pentagon argument](OPENING-TOGETHER.md#3-converting-the-supply-into-a-cut) on $N$ vertices proves the bound for $f>Q_2+4$. For clarity, a shortest odd cycle of length $j$ is induced and each outsider sees at most two of its vertices. For $j\ge7$ this gives at most $2N-7+Q_7<Q_2+4$ edges. If the exterior of a pentagon is bipartite, the deficit $D=Q_1+1-f$ pays for imbalance of the exterior parts, their missing cross pairs and missing contacts relative to two per outside vertex. Even at equality $f=Q_2+4$,
$$
 D\le\lfloor(N-1)/2\rfloor-3<\lfloor(N-5)/2\rfloor .
$$
Each part has a vertex with two contacts seeing the whole other part. Otherwise the size of that part plus the imbalance is at least $\lfloor(N-5)/2\rfloor$ and at most $D$. Put the two disjoint contact pairs opposite their defining vertices. The fifth vertex costs one cycle edge and at most $\lfloor\sqrt D\rfloor$ exterior edges, since the product of its two exterior degrees is at most $D$.

If the exterior has an odd cycle, a second shortest-cycle deletion gives
$$
 f\le 2N-5+2(N-5)-5+Q_{10}=Q_2+4 .
$$
Equality forces two pentagons, two contacts on the first from each other vertex, and a balanced complete bipartite remainder by Mantel equality. Label each vertex by the index $i$ between its two neighbors $i-1,i+1$ on the first pentagon, including the cycle points themselves. Edges can join only consecutive labels modulo five. The second pentagon visits each label once since its five steps of size one must have the same sign. The complete bipartite remainder uses at most three consecutive labels. Indeed if a part has two distinct labels, the other part uses their unique common neighbor, and the first part uses only its two neighbors. Thus two consecutive classes have size two. Alternating sides except at this pair costs at most four. This proves the boundary estimate. $\square$

## A degree test for concentration

Choose a maximum packing maximizing the squared unused degrees, assume $e(H)>2n-7$, and apply the [single-witness construction](SINGLE-RESERVES.md#3-how-many-can-remain-unopened). Every remaining triangle has degree sum at most $n-3$ in $H$. Take a lowest-degree vertex for $v$, ordering the degrees $d_1\le\cdots\le d_n$ with $v$ first. For $1\le j\le n-3$ we have
$$
 d_2+d_{j+2}+d_{j+3}\ge n-2
 \quad\Longrightarrow\quad u\le\binom j2 . \tag{2}
$$
Indeed a remaining triangle avoiding $v$ needs two vertices among positions $2,\dots,j+1$. Each such pair occurs at most once. One may count only actual packed pairs there. No lower bound on $d_1$ is needed. Upper bounds on $k,u$ may be substituted throughout (1), since $C$ is nonincreasing in $f$.

At order 19 with $r=14$, both $m=86$ and $87$ admit the following sufficient conditions, using the smaller value of $m$. Here $Q_2+4=68$ and $Q_1+1=73$.

| $j$ | Degree hypothesis | Upper bound on $u$ | Sufficient $k$ | Lower bound on $f$ | Bound on $\lfloor k/2\rfloor+2u+C(f)$ |
|---:|:---|---:|:---|---:|---:|
| 1 | $d_2+d_3+d_4\ge17$ | 0 | any | 68 | 13 |
| 2 | $d_2+d_4+d_5\ge17$ | 1 | $k\le16$ | 68 | 14 |
| 3 | $d_2+d_5+d_6\ge17$ | 3 | $k\le11$ | 69 | 14 |

For $m=87$ the second line also works at $k=17$. In particular the [seven-triple result](SEVEN-CONTACTS.md) and the first line together force
$$
 d_1\le4,\qquad d_2+d_3+d_4\le16
$$
in every maximizing leave of a counterexample to either profile. There must be at least two vertices of degree at most five, and at least three of degree at most eight. The two profiles remain open outside the sufficient conditions.

## A common range of orders

For $19\le n\le49$ and $u=0$, even $k=n-1$ gives $f\ge Q_2+4$. In fact substituting $n=2a$ or $2a+1$ gives
$$
 T+1-(n-1)-Q_2=\lfloor a/2\rfloor
$$
in both cases. Thus the excess is at least four. Also $Q_1+1-f\le 12$ in this range by the same substitution. Consequently
$$
 r\ge\lfloor(n-1)/2\rfloor+4,\qquad d_2+d_3+d_4\ge n-2
 \quad\Longrightarrow\quad b(J)\le2r
$$
under the degree-test assumptions. For $24\le n\le49$ the excess is at least six, allowing $u=1$ even at $k=n-1$. The deficit is then at most 14, so $r\ge\lfloor(n-1)/2\rfloor+6$ and $d_2+d_4+d_5\ge n-2$ suffice. These give sufficient conditions across the window. They do not settle all graphs of any additional order.
