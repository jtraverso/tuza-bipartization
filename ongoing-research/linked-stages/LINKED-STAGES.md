# Two stages of an opening history see the same graph

Keep the notation of the [opening histories](../WINDOW71.md). A history
$(t,v,u)$ records how many triangles of a maximum packing have been opened
after the rounds at thresholds 12, 6 and 3. The previous proofs refute a
history with one cut inequality at one of its four stages. This note combines
the terminal stage and the threshold-three stage in one inequality.

## The common graph

Let $J_u$ be the graph obtained from $J$ by deleting the $u$ sides reserved
when the first $u$ triangles were opened. Both stages describe this graph. A
present edge is free or not free.

- At the threshold-three stage the free graph is $F_v$, the leave after $v$
  openings. The two released sides of each of the last $u-v$ opened triangles
  are present and not free.
- At the terminal stage the free graph is $F_u$, the leave after all $u$
  openings. Those $2(u-v)$ sides are now free.

The parameters agree with this description. For $k$ removed reserved sides and
$y$ openings counted in the leave, the edge count is $e(J)-k$ and the free edge
count is $e(J)-3r+2y$. The stages have $(y,k)=(v,u)$ and $(y,k)=(u,u)$.

For a colored graph $T$ on five vertices let $x^0_T$ and $x^1_T$ be the
proportions of five-vertex sets of $J_u$ that induce $T$ with the terminal
coloring and with the threshold-three coloring. Write $|T|$ for the graph on
five vertices obtained by forgetting which present edges are free. Each
five-vertex set induces one unlabeled graph, whatever the coloring, so for each
of the 34 graphs $H$ on five vertices
$$
 \sum_{|T|=H}x^0_T=\sum_{|T|=H}x^1_T .
 \tag{1}
$$

## Linked certificates

A [cut certificate](../WINDOW91.md) for a stage $j$ assigns a number
$g^j_T$ to each of the 567 colored types, with
$$
 \sum_T g^j_T\,x^j_T\le D_j ,
 \tag{2}
$$
where $D_j$ is computed from $(r,m,t,v,u)$. The number $g^j_T$ depends on
$B=m-3r+k-2$, which is the same at the two stages. At the threshold-three stage
$D_1$ includes the charge for the integer bound on the number of witnesses.

**Lemma.** For any real numbers $\lambda_H$, every history of a counterexample
satisfies
$$
 \min_T\bigl(g^0_T+\lambda_{|T|}\bigr)+\min_T\bigl(g^1_T-\lambda_{|T|}\bigr)
 \le D_0+D_1 .
 \tag{3}
$$

**Proof.** Add the two inequalities (2). By (1),
$\sum_T\lambda_{|T|}x^0_T-\sum_T\lambda_{|T|}x^1_T=0$, so this quantity can be
added on the left. Each $x^j$ has nonnegative entries with sum one. The two
resulting averages are at least the two minima. $\square$

With $\lambda=0$ the inequality (3) is the sum of the two separate ones and
excludes nothing new. A nonzero $\lambda$ excludes a history as soon as the two
stages can only be satisfied by graphs with different five-vertex statistics.
The minima in (3) cannot be rounded separately, since the inequality holds for
their sum.

The color bound used in the two cuts is the one of $J_u$, so it is also common
to the two stages.

## Orders proved

Every order in the table has its whole density window excluded. Together with
[order 69](../WINDOW69.md) and the earlier notes this proves
$$
 n\ge47,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
$$

| Order | Profiles | Histories | Single-stage certificates | Linked certificates | Data |
|---:|---:|---:|---:|---:|---|
| 68 | 6,217 | 398,970,664 | 269 | 1 | [archive](order68.json.gz) · [replay](order68-replay.txt) |
| 67 | 6,248 | 376,565,315 | 321 | 47 | [archive](order67.json.gz) · [replay](order67-replay.txt) |
| 66 | 6,050 | 342,598,134 | 151 | 57 | [archive](order66.json.gz) · [replay](order66-replay.txt) |
| 65 | 5,731 | 305,405,905 | 124 | 47 | [archive](order65.json.gz) · [replay](order65-replay.txt) |
| 64 | 5,630 | 280,346,086 | 111 | 95 | [archive](order64.json.gz) · [replay](order64-replay.txt) |
| 63 | 5,599 | 262,523,724 | 139 | 85 | [archive](order63.json.gz) · [replay](order63-replay.txt) |
| 62 | 5,374 | 236,377,414 | 132 | 94 | [archive](order62.json.gz) · [replay](order62-replay.txt) |
| 61 | 5,060 | 208,359,290 | 128 | 116 | [archive](order61.json.gz) · [replay](order61-replay.txt) |
| 60 | 4,938 | 189,913,330 | 196 | 143 | [archive](order60.json.gz) · [replay](order60-replay.txt) |
| 59 | 4,878 | 176,355,905 | 97 | 297 | [archive](order59.json.gz) · [replay](order59-replay.txt) |
| 58 | 4,646 | 157,116,298 | 79 | 89 | [archive](order58.json.gz) · [replay](order58-replay.txt) |
| 57 | 4,350 | 137,114,212 | 44 | 58 | [archive](order57.json.gz) · [replay](order57-replay.txt) |
| 56 | 4,223 | 123,987,113 | 37 | 81 | [archive](order56.json.gz) · [replay](order56-replay.txt) |
| 55 | 4,160 | 113,798,534 | 30 | 119 | [archive](order55.json.gz) · [replay](order55-replay.txt) |
| 54 | 3,923 | 100,253,569 | 22 | 148 | [archive](order54.json.gz) · [replay](order54-replay.txt) |
| 53 | 3,659 | 86,387,545 | 19 | 152 | [archive](order53.json.gz) · [replay](order53-replay.txt) |
| 52 | 3,536 | 77,366,265 | 18 | 156 | [archive](order52.json.gz) · [replay](order52-replay.txt) |
| 51 | 3,454 | 70,394,676 | 15 | 193 | [archive](order51.json.gz) · [replay](order51-replay.txt) |
| 50 | 3,246 | 61,125,699 | 14 | 305 | [archive](order50.json.gz) · [replay](order50-replay.txt) |
| 49 | 2,996 | 31,174,574 | 12 | 246 | [archive](order49.json.gz) · [1,556 profiles without histories](../short-certificates/order49-short.json.gz) · [replay](order49-replay.txt) |
| 48 | 2,887 | 29,481,009 | 7 | 259 | [archive](order48.json.gz) · [1,899 profiles without histories](../short-certificates/order48-short.json.gz) · [replay](order48-replay.txt) |
| 47 | 2,800 | 32,333,222 | 5 | 278 | [archive](order47.json.gz) · [118 certificates of the second scheme](../one-round/round47.json.gz) · [1,488 profiles without histories](../short-certificates/order47-short.json.gz) · [replay](../one-round/order47-replay.txt) |

At order 47 the archive leaves histories open in 67 profiles. [One round of openings](../one-round/ONE-ROUND.md) excludes them. That
note has the proof and the command of the replay.

## The exact replay

[`verify_linked.py`](verify_linked.py) generates the density window and the
opening caps from the archived reductions. Lower packing numbers are covered by
[block pruning](../BLOCK-PRUNING.md), and the signs in the movement bound by a
[Certo certificate](../certo_movement_range.cert.json) for $n\ge37$. It evaluates each certificate in
rational arithmetic with the archived five-vertex evaluator, adding
$\pm\lambda_{|T|}$ to the type totals. The comparison over the histories uses
64-bit integers after rounding every coefficient against the exclusion. The
archive also lists which certificates to apply to each profile. This list only
saves time, because every history must still be excluded by a comparison.

From order 62 down the verifier also uses the [sharper witness bound](MOVEMENT.md).
From order 61 down a certificate may also bound the witness count by the
four-vertex statistics of the terminal stage, as in [WITNESS-CUT.md](WITNESS-CUT.md).
From order 60 down one certificate may combine the four stages, as in
[FOUR-STAGES.md](FOUR-STAGES.md). The table counts it as linked.
From order 59 down such a certificate may also use a fifth graph and monotone
prices between the stages, and from order 58 down a sixth graph, as in
[STAGE-CHAIN.md](STAGE-CHAIN.md).
Their first stage may also use an inequality for the choice of the initial packing,
as in [SWAPS.md](SWAPS.md).
At order 49 a certificate may also use the seven-vertex densities of the original
graph, as in [SEVEN.md](SEVEN.md).

~~~console
python -B verify_linked.py 48 order48.json.gz
~~~

These results have no complete Lean proof and no independent audit.
