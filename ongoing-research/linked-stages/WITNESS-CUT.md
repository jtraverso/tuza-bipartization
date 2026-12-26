# Witness bounds that depend on the terminal stage

Keep the notation of [linked stages](LINKED-STAGES.md) and of the
[sharper witness bound](MOVEMENT.md). The threshold-three stage pays a charge
proportional to the witness count $W$. So far $W$ was replaced by its largest
value among all graphs with the given $(r,m,u)$. The graph that attains this
value is not the graph that satisfies the terminal stage. This note bounds $W$
by a linear function of the four-vertex statistics of the terminal stage and
uses the same statistics in both inequalities.

## Six colors

Color each pair of vertices of $J$ as follows.

- 0: not an edge.
- 2: an edge of $F_u$, the leave after all $u$ openings.
- 3: one of the $2S$ arms of the pieces counted by $S$.
- 4: one of the $u$ reserved sides of the opened triangles.
- 5: one of the $3A+2B$ edges of $D$ that come from retained pieces, that is,
  the three sides of a piece counted by $A$ and the two arms of a piece counted
  by $B$.
- 1: any other edge.

The graph $D$ consists of the colors 2 and 5, and $F_u$ has no triangle since
the packing is maximum. The facts used in [MOVEMENT.md](MOVEMENT.md) read
$$
 e_3=2S,\quad e_4=u,\quad e_5=3A+2B,\quad
 t_{DDD}\le4A+2B,\quad t_{DD3}\le2S,\quad t_{133}\ge S,\quad A+B+S\le r-u,
 \tag{1}
$$
where the subscripts $D$ stand for either of the colors 2 and 5.

The terminal graph $J_u$ is $J$ without the edges of color 4, and its free edges
are those of color 2. The map $0,1,2,3,4,5\mapsto0,1,2,1,0,1$ therefore sends
the colored graph on $J$ to the terminal coloring of $J_u$. Let $D_j$ be the
proportion of four-element sets of vertices that induce the $j$-th terminal
type.

## The bound

Use the two-root cuts and the squares of [MOVEMENT.md](MOVEMENT.md), with
patterns in the 36 pairs of colors. For each color $c$ of the root pair take
nonnegative weights of strategies with the same sum $\theta$. Let $C_T$ be the
weighted sum of the numbers of the cuts and $Q_T$ that of the squares. There are
2395 types $T$ of six-colored graphs on four vertices without a triangle of
color 2.

**Lemma.** Let $a_3,a_4,a_5$ and $\pi_j$ be real, $b_1,b_2,b_3\ge0$, and
$$
 a_0=\min_T\Bigl(C_T-Q_T+\pi_{j(T)}-\tbinom n2\sum_{i=3}^5a_i\frac{\varepsilon_i(T)}6
 +\tbinom n3\frac{b_1\tau_{DDD}(T)+b_2\tau_{DD3}(T)-b_3\tau_{133}(T)}4\Bigr).
$$
Let $\nu\ge0$ satisfy
$$
 3a_5-4b_1+\nu\ge3,\qquad 2a_5-2b_1+\nu\ge2,\qquad 2a_3-2b_2+b_3+\nu\ge1 .
$$
If $b(J)\ge2r+1$ and $J$ has a proper coloring with $k$ classes, then
$$
 W\le\theta(m-r-1)-a_0-a_4u+\nu(r-u)+\sum_j\pi_jD_j .
 \tag{2}
$$

**Proof.** Average the inequality that defines $a_0$ over the four-element sets.
The squares have nonnegative average, and the average of $C_T$ is at most
$\theta$ times the largest cut, since each root color uses total weight
$\theta$. That cut is at most $m-r-1$. By (1),
$$
 a_0\le\theta(m-r-1)+\sum_j\pi_jD_j-2a_3S-a_4u-a_5(3A+2B)
 +b_1(4A+2B)+2b_2S-b_3S .
$$
Add $\nu(r-u-A-B-S)\ge0$ to the right side. The coefficients of $-A$, $-B$ and
$-S$ are the three left sides of the conditions on $\nu$, so
$3A+2B+S$ is at most the right side of (2). $\square$

## Use in a linked certificate

Let $x^0_T$ be the terminal proportions on five vertices. The number $D_j$ is
the average over $T$ of the proportion $\Lambda_{T,j}$ of the five four-element
subsets of $T$ of type $j$, so $\sum_j\pi_jD_j=\sum_Tx^0_T\sum_j\pi_j\Lambda_{T,j}$.

The inequality of the threshold-three stage contains the term $n\,c\,W$ on its
right side, with $c\ge0$. Write $c=c'+\sum_iw_i$ with nonnegative terms. Use
the bound that depends only on $(r,m,u)$ for the part $c'$, and use a bound (2)
for each $w_i$. The terms with $x^0_T$ move to the left side and join the
numbers $g^0_T$ of the terminal stage in inequality (3) of
[linked stages](LINKED-STAGES.md). The rest is an affine function of $m,r,u$.

The color bound in (2) is that of $J$, while the bound in the stages is that of
$J_u$. Both are checked.

## The exact check

[`witness_cut.py`](witness_cut.py) computes $a_0$ over the 2395 types in exact
arithmetic, takes the least $\nu$, and returns (2) with rational coefficients.
[`verify_linked.py`](verify_linked.py) reads the bounds from the archive of the
order, rounds the prices of the 567 terminal types downward and the affine
charge upward, and replays the histories.

[`audit_witness.py`](audit_witness.py) compares the computation over the types
with a direct evaluation on small random six-colored graphs.

At order 61, with $m=916$, the largest value of (2) at the statistics of the
terminal stage compares as follows with the bound that depends only on
$(r,m,u)$.

| $r$ | $u$ | $W(u)$ | Bound (2) |
|---:|---:|---:|---:|
| 209 | 87 | 153 | 122.1 |
| 228 | 94 | 165 | 145.9 |
| 237 | 88 | 192 | 168.7 |
| 242 | 89 | 197 | 172.5 |

These results have no complete Lean proof and no independent audit.
