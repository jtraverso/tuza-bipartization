# Choosing the initial packing

Keep the notation of [linked stages](LINKED-STAGES.md) and of the
[chain of stages](STAGE-CHAIN.md). Every argument so far starts from an
arbitrary maximum triangle packing $\mathcal P$ of $J$. We are free to choose it.
A choice that minimizes some quantity satisfies one inequality for each exchange
that would lower it.

## The exchange

Let $F_0$ be the leave of $\mathcal P$, the graph of the edges in no triangle of
$\mathcal P$, and let $d(x)$ be the degree of $x$ in $F_0$. Put
$$
 S(\mathcal P)=\sum_xd(x)^2 ,\qquad
 C(\mathcal P)=\#\{(xy,z):xy\in J,\ xz,yz\in F_0\}.
$$
In $C$ the pair $xy$ is unordered. It cannot be in $F_0$, which has no triangle,
so $C$ is the total number of witnesses of the sides of the pieces. Choose
$\mathcal P$, among the maximum packings of $J$, with the smallest $S-3C$.

Let $abc\in\mathcal P$ and let $z$ be joined to $a$ and to $b$ by edges of $F_0$.
Replacing $abc$ by $abz$ gives another maximum packing: the edges $az,bz$ are free
and $ab$ belongs to $abc$. The edges $az,bz$ leave $F_0$ and $ac,bc$ enter it.

**Lemma 1.** Write $f(xy)$ and $j(xy)$ for the indicators of $F_0$ and $J$. The
replacement changes $S$ by $4s$ and $C$ by $p$, where
$$
\begin{aligned}
 s&=d(c)-d(z)+2,\\
 p&=2-2j(cz)+\sum_w\Bigl[\bigl(f(aw)+f(bw)\bigr)\bigl(j(cw)-j(zw)\bigr)
   +\bigl(f(cw)-f(zw)\bigr)\bigl(j(aw)+j(bw)\bigr)\Bigr].
\end{aligned}
$$
Hence $4s-3p\ge0$.

**Proof.** The degrees of $a$ and $b$ do not change, $d(z)$ falls by 2 and $d(c)$
grows by 2, so $S$ changes by $(d(z)-2)^2-d(z)^2+(d(c)+2)^2-d(c)^2=4s$. Count $C$ by the
triples of vertices. A triple $\{a,z,w\}$ with $w\notin\{b,c\}$ loses
$f(aw)j(zw)+f(zw)j(aw)$ and $\{a,c,w\}$ with $w\notin\{b,z\}$ gains
$f(aw)j(cw)+f(cw)j(aw)$. The same holds with $b$ in place of $a$. The triple
$\{a,b,z\}$ loses 1 and $\{a,b,c\}$ gains 1. The triple $\{a,c,z\}$ has $f(cz)$ before
and after, and so does $\{b,c,z\}$. So $C$ changes by the sum in $p$ restricted to
$w\notin\{a,b,c,z\}$. The terms $w=a$ and $w=b$ are $-1$ each, the term $w=c$ is
$-2f(cz)$ and the term $w=z$ is $2j(cz)+2f(cz)$. Their sum is $-2+2j(cz)$, which the
constant in $p$ cancels. The last claim is the choice of $\mathcal P$. $\square$

## The graph without the reserved sides

The first stage is the graph $J_t=J\setminus R$ with free graph $F_0$, where $R$ is the
set of the $t$ sides reserved in the first round. Let $p_t$ be the expression $p$
with $J_t$ in place of $J$. At a vertex $x$ let $r(x)$ be its degree in $R$, and let
$$
\begin{aligned}
 h(x)&=\#\{(a,b):xa,xb\in F_0,\ ab\in J_t\setminus F_0\}\\
 &\quad+\#\{(a,b):xa\in J_t\setminus F_0,\ xb,ab\in F_0\},
\end{aligned}
$$
over ordered pairs of vertices.

**Lemma 2.** Sum over the pieces $abc$ not opened in the first round, their sides
$ab$ and the vertices $z$ joined to $a$ and $b$ by free edges. Then
$$
 \sum(4s-3p_t)\ \ge\ -3\sum_xr(x)h(x).
$$

**Proof.** By Lemma 1 it is enough that $\sum(p_t-p)\le\sum_xr(x)h(x)$. With $\rho$ the
indicator of $R$, $j=j_t+\rho$ and
$$
 p_t-p=2\rho(cz)-\sum_w\Bigl[\bigl(f(aw)+f(bw)\bigr)\bigl(\rho(cw)-\rho(zw)\bigr)
   +\bigl(f(cw)-f(zw)\bigr)\bigl(\rho(aw)+\rho(bw)\bigr)\Bigr].
$$
Drop the terms with a negative sign. What remains is at most
$$
 2\rho(cz)+\sum_w\bigl(f(aw)+f(bw)\bigr)\rho(zw)+\sum_wf(zw)\bigl(\rho(aw)+\rho(bw)\bigr).
$$
Fix $x$ and an edge $xw\in R$. In the first two terms take $z=x$. A side $ab$ with
witness $x$ contributes at most 2: if $c=w$, then $aw$ and $bw$ are not free and
$2\rho(cz)=2$, and otherwise $\rho(cz)$ is counted at another edge of $R$. The number
of such sides is half of the first part of $h(x)$. In the last sum take $a=x$ or
$b=x$. It counts sides $xb$ with a witness $z$, at most the second part of $h(x)$.
Sum over the edges of $R$ at $x$ and over $x$. $\square$

The right side is not a statistic of $J_t$, but $h$ is. Let
$$
 P=\begin{pmatrix}A&B&-q\\B&G&D\\-q&D&U\end{pmatrix}
$$
be positive semidefinite with $q\ge0$. Evaluating it at $(h(x),1,r(x))$ and adding over $x$,
$$
 2q\sum_xr(x)h(x)\le A\sum_xh(x)^2+2B\sum_xh(x)+Gn+4Dt+U(t^2+t).
 \tag{1}
$$
Here $\sum_xr(x)=2t$. Also $\sum_xr(x)^2=\sum_{xy\in R}(r(x)+r(y))\le t(t+1)$, since at
most one edge is counted in both $r(x)$ and $r(y)$.

## In a certificate

The certificates have a [test for a piece and two vertices](../WINDOW91.md) $z,w$
chosen independently and uniformly among the $n$ vertices. It compares the prices
of the three sides of the piece with credits. Both $s$ and $p_t$ are averages over
$w$ of functions of the colors of the pairs among $a,b,c,z,w$. The credit for
$(abc;z,w)$ is $q$ times the sum of these functions over the sides $ab$ with
$az,bz\in F_0$, multiplied by $n$, and the same with $z$ and $w$ interchanged. By
Lemma 2 and (1), the sum of its averages over the pieces is at least
$$
 -\frac3n\Bigl(A\sum_xh(x)^2+2B\sum_xh(x)+Gn+4Dt+U(t^2+t)\Bigr).
$$
The sums $\sum h^2$ and $\sum h$ are averages over the five-vertex types of $J_t$, so
they change the prices of the types. The other three terms are a charge that
depends only on $t$.

These six numbers $q,A,B,G,D,U$ are allowed in the record of the first stage only.
After an opening the free graph is no longer the leave of $\mathcal P$. The bounds
for $t,v,u$ and for the number of witnesses, and the other inequalities, hold for
every maximum packing. So certificates with and without the new price can be used
in the same order.

## Effect

The table gives the slack in edges of the semidefinite programs. These values are
floating point and are not part of a proof. The programs for order 58 have the six
graphs of the chain. The others have the first five, with one round and no
witness cuts.

| Order | History $(r,m;t,v,u)$ | With the new price |
|---:|---|---:|
| 58 | (207,827;0,15,72) | 20.3 |
| 58 | (231,827;1,14,83) | 14.6 |
| 50 | (171,613;0,12,60) | 0.8 |
| 50 | (171,613;2,12,60) | −1.5 |
| 45 | (138,496;2,10,49) | −4.6 |

With $S$ alone in place of $S-3C$ and four of the graphs, the slack at
(171,613;1,12,60) is −6.4.

## The exact check

[`verify_linked.py`](verify_linked.py) checks that $P$ is positive semidefinite by its
principal minors, adds the credit to the archived test of the pieces, and rounds
the prices of the types and the charge against the exclusion. It accepts the six
numbers at the first stage only.

[`audit_swaps.py`](audit_swaps.py) enumerates the maximum packings of random graphs with
seven to nine vertices. It compares Lemma 1 with the two packings of each
replacement, Lemma 2 with random openings, the averages of $h$ and $h^2$ over the
types with the true ones, and the charge of random matrices with the loss. As a
control, it requires that other maximum packings violate $4s-3p\ge0$.

These results have no complete Lean proof and no independent audit.
