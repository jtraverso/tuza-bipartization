# One witness count in the four stages

Keep the notation of [linked stages](LINKED-STAGES.md) and
[witness bounds](WITNESS-CUT.md). The linked certificates combine the terminal
stage with the threshold-three stage. The stages at thresholds 6 and 12 were
still tested one at a time, with the witness count replaced by its largest
value $W(u)$ among all graphs with the given $(r,m,u)$. The count in those
stages is controlled by the same number, so one inequality can use the four
stages together.

## The common number

Let $\omega=3A+2B+S$ be the number of witnesses, in the free graph $F_v$ before
the last round, of the $r-u$ pieces that are never opened. The free graphs
increase, $F_0\subseteq F_t\subseteq F_v$, so these pieces have at most
$\omega$ witnesses in each of the three. A piece opened in the round at
threshold 3 survived the round at threshold 6, so it has at most 5 witnesses in
$F_t$ and in $F_0$. A piece opened in the round at threshold 6 has at most 11
witnesses in $F_0$. The witness counts of the stages at thresholds 3, 6 and 12
are therefore at most
$$
 \omega,\qquad \omega+5(u-v),\qquad \omega+5(u-v)+11(v-t).
 \tag{1}
$$
These are the bounds of the [history table](../RIGIDEZ96.md) before $\omega$ is
replaced by $W(u)$.

## The inequality

Number the stages 0 (terminal), 1, 2, 3 (thresholds 3, 6, 12). For stage $j$
let $x^j_T$ be the proportions of the 567 colored five-vertex types in its
graph. A certificate of stage $j$ gives numbers $g^j_T$ and an inequality
$$
 \sum_Tg^j_Tx^j_T\le D_j+n\,c^j(\omega+\ell_j),\qquad c^j\ge0,\quad c^0=0,
 \tag{2}
$$
with $\ell_1=0$, $\ell_2=5(u-v)$, $\ell_3=5(u-v)+11(v-t)$. Here $D_j$ depends
only on $(r,m,t,v,u)$, and $g^j_T$ depends on the surplus bound
$B_j=m-3r+k_j-2$, where $k_j$ is the number of deleted reserved sides, namely
$u,u,v,t$.

Let $w_i\ge0$ be weights with $\sum_iw_i\le c^1+c^2+c^3$, and let
$$
 \omega\le h_i(m,r,u)+\sum_Tx^0_Tp_{i,T}
 \tag{3}
$$
be the bounds of [WITNESS-CUT.md](WITNESS-CUT.md), with the prices $p_{i,T}$
averaged over the four-vertex subsets of $T$.

**Lemma.** For all real $\lambda_H$, every history of a counterexample satisfies
$$
\begin{aligned}
&\min_T\Bigl(g^0_T+\lambda_{|T|}-n\sum_iw_ip_{i,T}\Bigr)
 +\min_T\bigl(g^1_T-\lambda_{|T|}\bigr)+\min_Tg^2_T+\min_Tg^3_T\\
&\qquad\le\sum_{j=0}^3D_j+n\sum_{j=1}^3c^j\ell_j+n\sum_iw_ih_i(m,r,u)
 +n\Bigl(c^1+c^2+c^3-\sum_iw_i\Bigr)W(u).
\end{aligned}
\tag{4}
$$

**Proof.** Add the four inequalities (2). The total coefficient of $\omega$ is
$n(c^1+c^2+c^3)$. Use (3) for the part $n\sum_iw_i$ and $\omega\le W(u)$ for
the rest, which is nonnegative. Move the terms with $x^0_T$ to the left. Stages
0 and 1 describe the same graph $J_u$, so
$\sum_T\lambda_{|T|}x^0_T=\sum_T\lambda_{|T|}x^1_T$, and the prices $\lambda$
can be added. Each average is at least its minimum. $\square$

A history is excluded when (4) fails. No relation between the graphs $J_u$,
$J_v$ and $J_t$ is used beyond (1). With $g^2=g^3=0$ the lemma is the previous
one.

The proportions $x^2$ and $x^3$ appear in no other term, so a certificate that
uses only one stage gains nothing. The gain comes from (3). The
graph that would satisfy the terminal inequality has a witness bound well below
$W(u)$, and the saving is now spent in the stages at thresholds 6 and 12 too.

## Effect

At order 60 the previous certificates left eight profiles open, all with
$m=886$, the least value allowed. For the history $(t,v,u)=(1,17,88)$ of
$(r,m)=(234,886)$ the linear programs give the following slack in edges. A
positive slack excludes the history. These values are floating point and are not
part of the proof.

| Certificate | Slack |
|---|---:|
| Threshold 12 alone | −0.20 |
| Threshold 6 alone | 0.00 |
| Terminal and threshold 3, linked | −0.63 |
| Four stages | 1.80 |

The eight profiles close with ten joint certificates.

## The exact check

In [`verify_linked.py`](verify_linked.py) a joint certificate has four records,
the 34 integer prices $\lambda_H$ and the integer weights $w_i$. Each record is
evaluated in rational arithmetic at its own threshold. The prices of (3) are
rounded downward and the affine charges upward, and the comparison (4) uses
64-bit integers with every coefficient rounded against the exclusion. The
minimum of each stage is taken at its own $B_j$, and the number of color classes
must be enough for the four graphs.

[`audit_joint.py`](audit_joint.py) evaluates (4) term by term in rational
arithmetic on sampled histories and compares it with the integer exclusion. It
also rewrites two-stage certificates in the joint form with empty records and
compares the excluded histories.

~~~console
python -B audit_joint.py 60 order60.json.gz
~~~

These results have no complete Lean proof and no independent audit.
