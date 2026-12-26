# Monotone prices along a chain of stages

Keep the notation of [linked stages](LINKED-STAGES.md) and
[four stages](FOUR-STAGES.md). The joint certificates use the four stages of an
opening history, and the only relation between their graphs is that stages 0 and
1 have the same edges. In fact the four colored graphs form a chain. A fifth
graph, which keeps the sides that the terminal stage deletes, fits in it. A
sixth graph isolates those sides.

## The five graphs

Let $J_k$ be $J$ without the sides reserved in the first $k$ openings, and let
$F_y$ be the leave after $y$ openings. Color an edge of $J_k$ free if it is in
$F_y$ and packed if it is not. The stages are the colored graphs $(F_y,J_k)$
in the table.

| Stage | 3 | 2 | 1 | 0 | 4 |
|---|---|---|---|---|---|
| Free graph | $F_0$ | $F_t$ | $F_v$ | $F_u$ | $F_u$ |
| Graph | $J_t$ | $J_v$ | $J_u$ | $J_u$ | $J_t$ |

Stage 4 is new. An opening makes two sides of a packed triangle free and
reserves the third. Hence
$$
 F_0\subseteq F_t\subseteq F_v\subseteq F_u,\qquad
 J_t\supseteq J_v\supseteq J_u\supseteq F_u .
$$
Take the steps $3\to2$, $2\to1$, $1\to0$, $3\to4$ and $4\to0$. Along a step a
free edge stays free, an absent pair stays absent, and a packed edge stays
packed or becomes free or absent. In $1\to0$ and $3\to4$ the graph is the same,
so no edge becomes absent. In $4\to0$ the free graph is the same, so no edge
becomes free.

## The inequality of stage 4

The graph $J_t$ has $m+r-t$ edges, and $F_u$ has $m-2r+2u$ edges and no
triangle. Deleting $t$ edges lowers $b$ by at most $t$, so in a counterexample
every cut of $J_t$ misses at least $2r+1-t$ edges. The surplus of a cut,
crossing minus not crossing, is then at most
$$
 (m+r-t)-2(2r+1-t)=m-3r+t-2=B_4 .
$$
This is the bound used at stage 3. The certificates for stage 4 use the two
edge densities, squares, and the cuts rooted at two and at three vertices
([derivation](../THREE-ROOTS.md)). These prices are valid for every graph with a
second color that has no triangle. No property of the packing is used at this
stage: the prices for packed triangles, for the matching around a packed edge
and for the witnesses are required to be zero.

At stage 0 the surplus bound is $B_0=B_4+(u-t)$. It treats the $u-t$ sides
present in $J_t$ and absent in $J_u$ as if none of them crossed the cut. Stage 4
evaluates the cut on the graph that still has them.

## Monotone prices

For colored graphs $S,T$ on five vertices with no free triangle write $S\to T$
if $T$ is obtained from $S$ by making one packed edge free or absent. Among the
567 types there are 2,692 such pairs. The edge becomes free in 1,150 of them and
absent in 1,542. For a step of the chain, call a function $\lambda$ on the types
*monotone* if $\lambda_S\le\lambda_T$ for the pairs $S\to T$ of the kinds that
the step allows.

**Lemma 1.** Let $x^j_T$ be the proportions of the types at stage $j$, and let
$i\to j$ be a step. If $\lambda$ is monotone for it, then
$$
 \sum_T\lambda_T(x^i_T-x^j_T)\le0 .
 \tag{1}
$$

**Proof.** Fix five vertices. Let $S$ and $T$ be the colored graphs induced at
stages $i$ and $j$. Change the packed edges of $S$ on which they differ one at a
time. At every moment the free edges are contained in those of $T$, so there is
no free triangle and the graph is one of the 567 types. Each change is a pair of
a kind allowed by the step. The price does not decrease, so the price of $S$ is
at most the price of $T$. Average over the choices of five vertices. $\square$

For the step $1\to0$, a function of the unlabeled graph obtained by forgetting
the colors is monotone, and so is its negative. The case (1) of these functions
is the equality used in the linked certificates.

## The combined inequality

Let $g^j,D_j,c^j,\ell_j,w_i,p_i,h_i$ be as in FOUR-STAGES.md, and let $g^4,D_4$
be the prices and the charge of a certificate of stage 4. Take a monotone
function for each of the five steps. Let $\delta^j_T$ be the sum of the
functions of the steps that leave stage $j$ minus the sum of those that arrive
at it.

**Lemma 2.** Every history of a counterexample satisfies
$$
\begin{aligned}
&\min_T\Bigl(g^0_T+\delta^0_T-n\sum_iw_ip_{i,T}\Bigr)
 +\sum_{j=1}^4\min_T\bigl(g^j_T+\delta^j_T\bigr)\\
&\qquad\le\sum_{j=0}^4D_j+n\sum_{j=1}^3c^j\ell_j+n\sum_iw_ih_i(m,r,u)
 +n\Bigl(c^1+c^2+c^3-\sum_iw_i\Bigr)W(u).
\end{aligned}
\tag{2}
$$

**Proof.** The sum of (1) over the five steps is
$\sum_j\sum_T\delta^j_Tx^j_T\le0$. Add it, and the inequality
$\sum_Tg^4_Tx^4_T\le D_4$, to the inequality obtained in the proof of the lemma
of FOUR-STAGES.md before the minima are taken, without the prices $\lambda_H$.
Each average is at least its minimum. $\square$

A history is excluded when (2) fails.

## Effect

The table gives the slack in edges of the semidefinite programs. A positive
slack excludes the history. These values are floating point, they are not part
of the proof, and those at order 55 were still increasing.

| Order | History $(r,m;t,v,u)$ | Stages | Slack |
|---:|---|---|---:|
| 59 | (220,856;0,16,84) | 0–3 without (1) | 0.04 |
| 59 | (220,856;0,16,84) | 0–3 | 1.37 |
| 55 | (193,743;1,15,72) | 0, 1 without (1) | −2.0 |
| 55 | (193,743;1,15,72) | 0, 1, 4 | 0.30 |

## The sixth graph

The packed color of stage 4 mixes two kinds of sides: those of the triangles
that remain intact after all $u$ openings, and the $u-t$ sides reserved after
the first round. The packed color of stage 0 has only the first kind. Let stage
5 be the graph $F_u\cup R$, where $R=E(J_t)\setminus E(J_u)$, with $F_u$ free and
$R$ as the second color.

It has $m-2r+2u$ free edges, with no triangle, and $u-t$ edges of the second
color. No bound for its cuts is known, so its certificates use only the two edge
densities and squares. Their inequality is $\sum_Tg^5_Tx^5_T\le D_5$, where $D_5$
does not depend on $B$.

The squares at stages 4 and 5 are those rooted at none, one, two and three vertices. The
[square rooted at one vertex](../palette-transfer/check_one_root_extension.py) is
$\sum_x\bigl(\sum_{a,b}\phi(xa,xb,ab)\bigr)^2\ge0$, where $\phi$ is any function of the three
colors. It holds for every colored graph, and it is an average over the five-vertex
types. The verifier used to reject it at these two stages without need. In floating point it
adds 0.44 edges at the history (158,565;2,11,55) of order 48, after one round.

**Lemma 3.** The step $4\to5$ makes packed edges absent and changes nothing else.
Let $h$ be a triangle-free graph on five vertices with one marked nonadjacent
pair, up to isomorphism, and let $a_h(T)$ be the number of second-color pairs of
the type $T$ which give $h$ when that pair is marked and the other second-color
pairs are deleted. Then
$$
 \sum_Ta_h(T)\,x^4_T=\sum_Ta_h(T)\,x^0_T+\sum_Ta_h(T)\,x^5_T .
 \tag{3}
$$

**Proof.** The three stages have the same free graph $F_u$. The second colors of
stages 0 and 5 are disjoint, and their union is the second color of stage 4: an
edge of $J_t$ outside $F_u$ is in $J_u$ or in $R$, and not in both. For fixed five
vertices, count the pairs of each second color whose marking gives $h$. This
depends only on the pair and on $F_u$. Average over the choices of five vertices.
$\square$

There are 37 graphs $h$. The step $4\to5$ takes a monotone function as in Lemma 1,
and each equality (3) takes a price of any sign. With both added, Lemma 2 holds
with a sixth minimum on the left and $D_5$ on the right, by the same proof.

The programs give these slacks after two rounds, without witness cuts. They are
floating point.

| Order | History $(r,m;t,v,u)$ | Five graphs | Six graphs |
|---:|---|---:|---:|
| 55 | (207,743;0,14,72) | −3.71 | −1.85 |
| 50 | (171,613;1,12,60) | −5.10 | −3.58 |

## The exact check

In [`verify_linked.py`](verify_linked.py) a chain certificate has five records,
five lists of 567 integers and the witness weights of a joint certificate. The
verifier generates the pairs $S\to T$ from the list of types and requires that
each list is monotone for its step. It rejects a fifth record with a price that
uses the packing. A certificate with six graphs has six records and seven lists.
The sixth list is monotone for $4\to5$ and the seventh has the 37 prices of (3),
whose graphs the verifier also generates. It rejects a sixth record with a cut.
The rest of the evaluation is the one of the joint certificates.

[`audit_joint.py`](audit_joint.py) compares the integer exclusion with (2) in
rational arithmetic on sampled histories. It also averages the prices
$\delta^j$ over random chains of colored graphs with nine vertices, requires a
sum that is not positive, and checks (3) on them.

These results have no complete Lean proof and no independent audit.
