# Monotone prices along the four stages

Keep the notation of [linked stages](LINKED-STAGES.md) and
[four stages](FOUR-STAGES.md). The joint certificates use the four stages of an
opening history, and the only relation between their graphs is that stages 0 and
1 have the same edges. In fact the four colored graphs form a chain.

## The chain

Let $J_k$ be $J$ without the sides reserved in the first $k$ openings, and let
$F_y$ be the leave after $y$ openings. Color an edge of $J_k$ free if it is in
$F_y$ and packed if it is not. The stages 3, 2, 1, 0 are the colored graphs
$$
 (F_0,J_t),\qquad(F_t,J_v),\qquad(F_v,J_u),\qquad(F_u,J_u).
 \tag{1}
$$
An opening makes two sides of a packed triangle free and reserves the third.
Hence $F_0\subseteq F_t\subseteq F_v\subseteq F_u$ and
$J_t\supseteq J_v\supseteq J_u$. From one stage to the next in (1), a free edge
stays free, an absent pair stays absent, and a packed edge stays packed or
becomes free or absent. Between stages 1 and 0 no edge becomes absent.

## Monotone prices

For colored graphs $S,T$ on five vertices with no free triangle write
$S\to T$ if $T$ is obtained from $S$ by making one packed edge free or absent,
and $S\to_1T$ if that edge becomes free. There are 2,692 pairs $S\to T$ among
the 567 types, of which 1,150 are pairs $S\to_1T$. Call a function $\lambda$ on
the types *monotone* if $\lambda_S\le\lambda_T$ whenever $S\to T$, and
*free-monotone* if this holds whenever $S\to_1T$.

**Lemma 1.** Let $x^j_T$ be the proportions of the types at stage $j$. If
$\alpha$ is free-monotone and $\beta,\gamma$ are monotone, then
$$
 \sum_T\alpha_T(x^1_T-x^0_T)\le0,\qquad
 \sum_T\beta_T(x^2_T-x^1_T)\le0,\qquad
 \sum_T\gamma_T(x^3_T-x^2_T)\le0 .
 \tag{2}
$$

**Proof.** Fix five vertices and two consecutive stages. Let $S$ and $T$ be the
colored graphs induced at the earlier and at the later stage. Change the packed
edges of $S$ on which they differ one at a time. At every step the free edges
are contained in those of $T$, so there is no free triangle and the graph is one
of the 567 types. Each step is a pair $S'\to T'$, and a pair $S'\to_1T'$ between
stages 1 and 0. The price does not decrease along the steps, so the price of
$S$ is at most the price of $T$. Average over the choices of five vertices.
$\square$

A function that depends only on the unlabeled graph obtained by forgetting the
colors is free-monotone, and so is its negative. The first inequality of (2)
therefore contains the equality used in the linked certificates.

## The inequality

Let $g^j,D_j,c^j,\ell_j,w_i,p_i,h_i$ be as in FOUR-STAGES.md, and put
$$
 \delta^0=-\alpha,\qquad\delta^1=\alpha-\beta,\qquad
 \delta^2=\beta-\gamma,\qquad\delta^3=\gamma .
$$

**Lemma 2.** Every history of a counterexample satisfies
$$
\begin{aligned}
&\min_T\Bigl(g^0_T+\delta^0_T-n\sum_iw_ip_{i,T}\Bigr)
 +\sum_{j=1}^3\min_T\bigl(g^j_T+\delta^j_T\bigr)\\
&\qquad\le\sum_{j=0}^3D_j+n\sum_{j=1}^3c^j\ell_j+n\sum_iw_ih_i(m,r,u)
 +n\Bigl(c^1+c^2+c^3-\sum_iw_i\Bigr)W(u).
\end{aligned}
\tag{3}
$$

**Proof.** The sum of the three inequalities (2) is
$\sum_j\sum_T\delta^j_Tx^j_T\le0$. Add it to the inequality obtained in the
proof of the lemma of FOUR-STAGES.md before the minima are taken, without the
prices $\lambda_H$. Each average is at least its minimum. $\square$

A history is excluded when (3) fails.

## Effect

The table gives the slack in edges of the linear and semidefinite programs. A
positive slack excludes the history. These values are floating point and are not
part of the proof.

| Order | History $(r,m;t,v,u)$ | Four stages | With the prices of (2) |
|---:|---|---:|---:|
| 59 | (220,856;0,16,84) | 0.04 | 1.37 |
| 55 | (193,743;1,15,72), without witness cuts | −4.8 | −3.8 |

## The exact check

In [`verify_linked.py`](verify_linked.py) a chain certificate has the four
records and the witness weights of a joint one, and three lists of 567 integers
in place of the 34 prices. The verifier generates the pairs $S\to T$ from the
list of types and requires the monotonicity of the three lists. The rest of the
evaluation is the one of the joint certificates.

[`audit_joint.py`](audit_joint.py) compares the integer exclusion with (3) in
rational arithmetic on sampled histories. It also averages the prices
$\delta^j$ over random chains of colored graphs with nine vertices and requires
a sum that is not positive.

These results have no complete Lean proof and no independent audit.
