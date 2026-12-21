# A common five-vertex test for orders 91 and 92

**Theorem.** In a finite simple graph $J$ let $r$ be the maximum number of edge-disjoint triangles, $e$ the number of edges, and $b$ the minimum number of internal edges over all vertex bipartitions. Then
$$
 n\ge91,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
$$

This extends [the result at 93](THREE-ROOTS.md). The split-graph consequence follows by Lemma 4 of [the preprint](https://doi.org/10.5281/zenodo.25457087). The statement above concerns arbitrary simple graphs.

## Why the same test works twice

The side of a vertex in the cut can depend on its three adjacencies to an ordered triple of roots. In particular, vertices that agree at the first two roots may be separated according to their adjacency to the third. A cut inequality then uses two more vertices to measure the expected contribution of an edge. A conditional square uses the same two positions. This adds information without having to list graphs on 91 or 92 vertices.

The [three-root calculation](THREE-ROOTS.md) used four-vertex averages for certificates with no three-root terms. Here we always minimize over five distinct vertices. If $L(H)$ is the corrected four-site average, the contribution on a five-site type $D$ is
$$
 \frac15\sum_{v\in V(D)}L(D-v).
$$
This has the correct mean because deleting a uniformly chosen vertex from a uniform five-set leaves a uniform four-set. Its minimum is at least the former minimum of $L$. Add the conditional terms **before** minimizing, using the actual $B=m-3r+T-2$ of the stage. Every certificate is checked at its own order, including all collision weights and the inequalities around each fixed triangle or path.

The [domain audit](audit_five.py) starts from all $3^{10}$ labeled words. It retains 43,168 with no free triangle, exhausts these in 567 disjoint orbits, and checks the five deletions and the weights of the root orders against an enumeration by unordered triples. The root sum includes both orders of the outside sites. This audit checks the combinatorial domain independently of the selection of prices.

## Reduction of the integer domain

Write $m=e-r$. First take $n=92$, then $n=91$. If $m>\lfloor n(n+1)/4\rfloor$, add an isolated vertex and use the result for the next order. Neither $r$ nor $b$ changes. In the remaining range, use [low-density pruning](PODA80.md) up to $\lfloor 0.0062 n^2\rfloor$. In a counterexample the expected internal cost of a uniformly balanced partition is at least $2r+1$. Thus, for $T_0=\binom n2$ and $I=T_0-\lfloor n^2/4\rfloor$, we only need
$$
 r\le \left\lfloor\frac{I m-T_0}{2T_0-I}\right\rfloor .
$$
The [window verifier](window93.py) checks the [74-class argument](DESCENSO97.md) at the largest possible $r$, and uses the same [transfer bound](TRANSFER94.md) from 94 and 95 for the preliminary reduction only. The opening thresholds, in order, are 12, 6, 3. Apply [polarization](DESCENSO99.md) to bound each cumulative count, then intersect the inequalities at the [same three integers](RIGIDEZ96.md) using the [integer loop](fast.py).

| Order | Range of $m$ | Pairs after polarization | Joint histories | Final certificates |
|---:|---:|---:|---:|---:|
| 92 | 2094–2139 | 1,680 | 176,764 | [49](dual92.json) |
| 91 | 2048–2093 | 2,328 | 637,350 | [78](dual91.json) |

The nonzero history counts, in increasing order of $m$ from the lower endpoint, are

* at 92, $80\,855,\ 48\,937,\ 26\,931,\ 13\,123,\ 5\,222,\ 1\,477,\ 212,\ 7$,
* at 91, $226\,896,\ 159\,436,\ 107\,142,\ 67\,727,\ 39\,860,\ 21\,328,\ 10\,095,\ 3\,795,\ 961,\ 104,\ 6$.

## Exact exclusion

Use the upper expression $D$ from [the fixed-order calculation](ROOTS.md#3-exact-comparison) and the five-site minimum $g(B)$ above. A counterexample must satisfy
$$
 D\ge \lceil n^4g(B)\rceil
$$
because $D$ is an integer in certificate units. [The final verifier](check_window.py) checks this necessary inequality in file order and discards a history only on a strict violation. Each record specifies its stage. In the order terminal, 3, 6, 12, their counts are $(14,15,8,12)$ at 92 and $(18,22,15,23)$ at 91. The final list is empty in each case. The prices need not be optimal, and floating-point optimization plays no role in verifying them.

~~~console
python -B audit_five.py
python -B -O window93.py 92
python -B -O window93.py 91
certo verify certo_window.cert.json --spec certo_window.py --expect sign --complete
~~~

The [Certo certificate](certo_window.cert.json) checks $P-3R\ge0$ in the [movement argument](DESCENSO97.md) throughout the interval $1/(0.43\cdot93)\le x\le1/(0.43\cdot91)$, where $P=3-6x$ and $R=0.85395-0.932x$. This ensures $1-2R/(P-R)\ge0$ since $P>R$. The other arithmetic checks, the coverage of the integer domain, and the final comparisons use the exact Python verifiers. The new bounds have no complete Lean formalization.
