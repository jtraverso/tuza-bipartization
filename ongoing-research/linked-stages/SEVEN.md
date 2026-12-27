# Seven-vertex densities in a chain certificate

Keep the notation of [the chain of stages](STAGE-CHAIN.md) and of the
[certificates without histories](../short-certificates/SHORT.md). The chain uses
the five-vertex statistics of six colored graphs and the numbers $(t,v,u)$. The
short certificates use the seven-vertex densities of $J$ and a packing bound that
the chain does not have. This note adds both into one inequality.

## The common statistics

The first stages see the graph $J_t$, which is $J$ without the $t$ sides reserved
in the first round. For the 34 graphs $H$ on five vertices let $x_H(G)$ be the
proportion of five-vertex sets of a graph $G$ that induce $H$.

**Lemma 1.** Let $\lambda_H$ be real numbers and let $\mu\ge0$ satisfy
$\lambda_H-\lambda_{H'}\le\mu$ whenever $H'$ is $H$ without one edge. Then
$$
 \sum_H\lambda_H\bigl(x_H(J)-x_H(J_t)\bigr)\le\frac{20\,t}{n(n-1)}\,\mu .
 \tag{1}
$$

**Proof.** Fix five vertices and delete, one at a time, the reserved sides inside
them. Each deletion lowers the price by at most $\mu$. A pair lies in a random set
of five vertices with probability $\binom52/\binom n2=20/(n(n-1))$, so the mean
number of deletions is $20t/(n(n-1))$. $\square$

In most open histories $t\le4$, so the two graphs have almost the same statistics.
At $t=0$ they are equal.

## The combined inequality

A short record at $(r,m)$ gives a number $\Phi(K)$ for each of the 1,044 graphs $K$
on seven vertices, with $\sum_Kp_K\Phi(K)\ge0$ in a counterexample, where $p_K$ are
the densities of $J$. Let $\lambda(K)$ be the mean of $\lambda$ over the 21
five-vertex subsets of $K$, so that $\sum_H\lambda_Hx_H(J)=\sum_Kp_K\lambda(K)$.

**Lemma 2.** Subtract $\lambda_{|T|}$ from the prices of stage 3 in inequality (2)
of [STAGE-CHAIN.md](STAGE-CHAIN.md). Every history of a counterexample satisfies
that inequality with
$$
 \min_K\bigl(\lambda(K)-\Phi(K)\bigr)
$$
added on the left and $20t\mu/(n(n-1))$ added on the right.

**Proof.** Add to the sum of the stages the inequality (1) and
$-\sum_Kp_K\Phi(K)\le0$. The terms with $x_H(J_t)$ join stage 3. The terms with
$p_K$ form an average of $\lambda(K)-\Phi(K)$, which is at least its minimum.
$\square$

The surplus bound of $J$ is $m-3r-2$, the one of stage 3. The cuts of the short
record use a number of color classes valid for $J$, which can be larger than the
one of $J_t$.

## Effect

Slacks in edges after four rounds of the search, in floating point, for one
history of each order. A positive slack excludes the history.

| Order | History $(r,m;t,v,u)$ | Short alone | Chain alone | Both |
|---:|---|---:|---:|---:|
| 46 | (120,518;1,10,42) | −1.6 | 1.14 | 1.76 |
| 42 | (100,431;1,9,35) | −2.8 | −2.32 | −1.01 |

The values at order 46 are after three rounds. The gain also makes each
certificate cover more histories. At order 49 the profile (151,589) had 116
histories left after an hour of work with the chain, and one certificate with
both parts closed them.

## The exact check

In [`verify_linked.py`](verify_linked.py) such a certificate has the parts of a
chain certificate, the short record, the 34 integers $\lambda_H$, the common
denominator of the record and its number of color classes. For fixed multipliers
$\Phi(K)$ is affine in $(r,m)$. The verifier computes it with the integer rows of
[`verify_short.py`](../short-certificates/verify_short.py), takes the exact
minimum over the 1,044 graphs at each profile, and computes $\mu$ from the list of
edge deletions. [`audit_joint.py`](audit_joint.py) checks (1) on random graphs and
repeats the comparison in rational arithmetic.

These results have no complete Lean proof and no independent audit.
