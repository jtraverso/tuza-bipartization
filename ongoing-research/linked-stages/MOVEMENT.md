# A sharper bound for the number of witnesses

Keep the notation of the [opening histories](../WINDOW86.md) and of the
[movement inequality](../DESCENSO97.md). After the round at threshold three,
$u$ triangles of a maximum packing have been opened. The other $r-u$ are the
retained pieces. Let $A$, $B$, $S$ be the numbers of retained pieces with a
common triple witness, with two witnesses on one side, and with one witness.
The witness count is $W=3A+2B+S$, and $A+B+S\le r-u$.

The previous [integer bound](../INTEGER-MOVEMENT.md) for $W$ cuts at the
neighborhood of one pivot and then moves some of its neighbors. Here the side
of a vertex may depend on two roots, and the best combination of such cuts is
found by a linear program. The result is again a linear inequality in
$A,B,S,u,m,r$, checked over 276 types of colored graphs on four vertices.

## What is used about the graph

Let $D$ be the auxiliary graph of the movement inequality. It consists of the
free graph before the last round, the new arms, both arms of each piece counted
by $B$ and the three sides of each piece counted by $A$. The following facts
are the ones already used there. They come from
[Hicks, (51)–(53)](https://hexagonmath.org/pdf/2612.03200v1#page=45), as in
[the singleton construction](../DESCENSO128.md).

1. $e(D)=e(J)-3r+2u+2B+3A=m-2r+2u+2B+3A$, where $m=e(J)-r$.
2. $D$ has at most $4A+2B$ triangles.
3. The $2S$ arms of the pieces counted by $S$ are edges of $J$ outside $D$. The
   ends of each arm have at most one common neighbor in $D$.

The reserved side of a piece counted by $S$ is neither in $D$ nor an arm, so
the piece itself is a triangle with exactly two arms and one other edge.

Color each pair of vertices of $J$ with 0 if it is not an edge, 2 if it is an
edge of $D$, 3 if it is an arm of a piece counted by $S$, and 1 if it is any
other edge. Let $e_i$ be the number of pairs of color $i$ and $t_{ijk}$ the
number of triangles with colors $i,j,k$. Then
$$
 e_1+e_2+e_3=m+r,\quad e_3=2S,\quad t_{222}\le4A+2B,\quad t_{223}\le2S,\quad
 t_{133}\ge S .
 \tag{1}
$$

## The cuts

Suppose that $J$ is properly colored with $k$ classes, where $k$ is even and
empty classes are allowed. Choose an ordered pair $(p,q)$ of distinct vertices
uniformly. Given the color $c$ of $pq$, choose a strategy: a function $f$ from
the sixteen patterns (color of $pv$, color of $qv$) to $[-1,1]$ and two signs
$s_p,s_q\in\{-1,0,1\}$. Pair the $k$ classes uniformly at random. As in
[the pairing of color classes](../DESCENSO97.md#1-pairing-color-classes), put
every vertex $v\ne p,q$ on the positive side with probability $(1+f(v))/2$,
using one uniform variable per pair of classes and placing the positive
intervals of the two classes at opposite ends. The roots are placed
independently, with means $s_p,s_q$.

Two adjacent vertices are in different classes, which are paired with
probability $1/(k-1)$. Hence an edge $vw$ avoiding the roots crosses with
probability $(1-\Phi)/2$, where
$$
 \Phi=ab-\frac{1+ab-|a+b|}{k-1},\qquad a=f(v),\ b=f(w).
$$
An edge $pv$ crosses with probability $(1-s_pf(v))/2$, and the same holds at
$q$. The edge $pq$, if present, crosses with probability $(1-s_ps_q)/2$.

For fixed roots, sum over the $\binom{n-2}2$ pairs $vw$ and the $n-2$ vertices
$v$. Averaging over the ordered pairs of roots expresses the expected cut as
the average, over the four-element sets of vertices, of a number $C_T$ that
depends only on the colored graph $T$ induced on the set. The number $C_T$ is
an average over the 24 orders of the four vertices. Any mixture of strategies
for each $c$ is allowed.

For any function $g$ on the sixteen patterns, and any $c$,
$$
 \Bigl(\sum_{v\ne p,q}g(v)\Bigr)^2
 =\sum_{v\ne w}g(v)g(w)+\sum_vg(v)^2\ \ge\ 0
$$
for each pair of roots of color $c$. The average over the roots is in the same
way an average of numbers $Q_T$. One root and the four patterns of a single
adjacency give squares of the same kind.

## The inequality

**Lemma.** Let $a_1,a_2,a_3$ be real and $b_1,b_2,b_3\ge0$. Let $C_T$ come from
a mixture of strategies and $Q_T$ from a nonnegative combination of squares.
Write $\varepsilon_i(T)$ and $\tau_{ijk}(T)$ for the numbers of pairs and
triangles of the given colors in $T$, and put
$$
 a_0=\min_T\Bigl(C_T-Q_T-\tbinom n2\sum_ia_i\frac{\varepsilon_i(T)}6
 +\tbinom n3\frac{b_1\tau_{222}(T)+b_2\tau_{223}(T)-b_3\tau_{133}(T)}4\Bigr).
$$
If $b(J)\ge2r+1$, then
$$
 m-r-1\ \ge\ a_0+a_1e_1+a_2e_2+a_3e_3-b_1(4A+2B)-2b_2S+b_3S .
 \tag{2}
$$

**Proof.** Average the inequality defining $a_0$ over all four-element sets.
The average of $\binom n2\varepsilon_i/6$ is $e_i$, and that of
$\binom n3\tau_{ijk}/4$ is $t_{ijk}$. The average of $Q_T$ is nonnegative.
Thus the expected cut is at least
$a_0+\sum a_ie_i-b_1t_{222}-b_2t_{223}+b_3t_{133}$. Use (1). The expected cut
is at most the maximum cut, which is $e(J)-b(J)\le m+r-2r-1$. $\square$

Substitute $e_2=m-2r+2u+3A+2B$, $e_3=2S$ and $e_1=m+r-e_2-e_3$ in (2). It
becomes
$$
 p_AA+p_BB+p_SS\le g(m,r)-g_uu
 \tag{3}
$$
with $g$ affine. If $\lambda,\mu\ge0$ satisfy $\lambda p_A+\mu\ge3$,
$\lambda p_B+\mu\ge2$ and $\lambda p_S+\mu\ge1$, then
$$
 W\le\bigl\lfloor\lambda(g(m,r)-g_uu)+\mu(r-u)\bigr\rfloor .
$$
The minimum of these bounds and the previous one replaces $W(u)$ in the four
stages. Nothing else in the argument changes.

A certificate computed for $k$ classes applies to every profile whose graph
has a proper coloring with at most $k$ classes. The palette bound for $e(J)=m+r$
is the one already used by the verifier.

## The exact check

[`movement_lp.py`](movement_lp.py) recomputes $a_0$ over the 276 types in
rational arithmetic, derives (3), chooses $\lambda$ and $\mu$, and rounds the
affine bound upward before the integer comparisons. The certificates of order
$n$ are in `movement<n>.json`. [`verify_linked.py`](verify_linked.py) uses them
when the file exists, from order 62 down. The linear program that proposed them
is not part of the proof. [`audit_movement.py`](audit_movement.py) compares the
type computation with a direct evaluation of the expected cut and of the squares
on small random colored graphs.

~~~console
python -B audit_movement.py movement62.json
~~~

At $n=62$, $m=946$ and $u\approx0.37r$ the bounds compare as follows.

| $r$ | $u$ | Previous $W(u)$ | New $W(u)$ |
|---:|---:|---:|---:|
| 230 | 85 | 200 | 190 |
| 242 | 89 | 210 | 198 |
| 265 | 98 | 227 | 210 |
| 300 | 111 | 255 | 205 |

These results have no complete Lean proof and no independent audit.
