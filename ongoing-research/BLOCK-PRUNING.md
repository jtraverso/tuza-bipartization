# Degree budgets shared by several deleted vertices

The [adaptive pruning argument](PODA80.md) reduces the low-packing range to a bipartite core and a set of deleted vertices. Its main estimates can use the integer placement costs and the order of deletion. The refinement below gives the following ranges for the implication $2(e-r)>\binom n2\Longrightarrow b\le2r$.

| Orders checked | Sufficient range of packing numbers |
|---|---:|
| 20 through 83 | $r\le\lfloor 0.004n^2\rfloor$ |
| 23 through 83 | $r\le\lfloor 0.005n^2\rfloor$ |
| 28 through 83 | $r\le\lfloor 0.0055n^2\rfloor$ |
| 31 through 83 | $r\le\lfloor 0.0065n^2\rfloor$ |
| 36 through 83 | $r\le\lfloor 0.007n^2\rfloor$ |
| 44 through 83 | $r\le\lfloor 0.0075n^2\rfloor$ |
| 48 through 83 | $r\le\lfloor 0.008n^2\rfloor$ |

These are portions of the intermediate range. The universal cutoff requires a proof in the higher packing ranges as well.

## The integer cost of one placement

Retain the notation of the pruning argument. There are $k$ deleted vertices with deletion degree allowances $D_i$. Their free neighbors in the original core number $D_i-g_i$. Let $M$ count the absent pairs across the core. The enlarged free graph has $s_i\le t_i$ neighbors of deleted vertex $i$ on the two sides. It is triangle-free, so $s_it_i\le M$. Since $D_i-g_i\le s_i+t_i$, a nonzero choice $s_i=s$ consumes at least
$$
 \max(0,D_i-s-\lfloor M/s\rfloor)
$$
units of the degree deficit $g_i$. The possible values of $s_i$ are between 0 and $\lfloor\sqrt M\rfloor$. Value zero has cost zero in this lower estimate.

Thus, for a given budget on $\sum_i g_i$, a finite dynamic program bounds $\sum_i s_i$. It stores, for each integer sum of the $s_i$ encountered so far, the least allowed cost. This bound also applies to any prefix of the graph pruning whose current core meets the restoration tests. Using the integer budget matters when $M$ is small. For example, if $M=4$ and $D_i=22$, even one internal spoke at $i$ consumes at least 17 units.

## Deficits imposed by bad pairs

Let $P$ consist of the internal free edges among the deleted vertices and one deleted pair from every monochromatic intact triangle. These pairs are distinct. Let $C$ bound the total placement cost, $a$ bound either side of the core, and $G$ bound $\sum g_i$. For an edge $ij$ of $P$, the two deleted vertices were placed on the same side. In the **original** free graph they have at most three common neighbors in the opposite core part. A free edge has no such common neighbor even in the enlarged free graph. A pair from an intact triangle has at most three in the original free graph, since four would have opened the triangle. Each vertex has at least $D_i-g_i-s_i$ original free neighbors across the cut. Inclusion and exclusion therefore gives
$$
 (g_i+s_i)+(g_j+s_j)\ge D_i+D_j-a-3 .
 \tag{1}
$$

Take a subset of $q$ deleted vertices whose allowances are all at least $d$. When $2d-a-3>0$, equation (1) gives a fractional vertex cover on its induced subgraph of $P$, of weight at most $(G+\min(C,q\lfloor\sqrt M\rfloor))/(2d-a-3)$. It can be rounded to weights $0,1/2,1$ with no increase in total weight. In fact first clamp the fractional weights to $[0,1]$, choose $\theta$ uniformly in $(0,1/2)$, assign zero below $\theta$, one above $1-\theta$, and one half between them. Every edge remains covered and the expected weight of each vertex equals its fractional weight. With $u$ vertices of weight one and $v$ of weight one half, the eligible pairs number at most $u(q-u)+\binom u2+\binom v2$. The checker uses each suffix of the sorted list of allowances in this argument.

Now count $E_0$ original free edges with both endpoints in the deleted set. Orient them from the vertex deleted first to the vertex deleted later. If $h_i$ is the outdegree of $i$ in this orientation, then $\sum h_i=E_0$, $h_i\le\min(E_0,k-i)$ when positions start at one, and $h_i\le g_i$. The last inequality holds because the recorded allowance at deletion also included those later neighbors. The actual unused degree budget is
$$
 \sum_i(g_i-h_i)\le B-M ,
$$
where $B$ bounds the core deficit. Apply (1) again with allowances $D_i-\min(E_0,k-i)$ and losses $g_i-h_i+s_i$. The budget on the first term is now $B-M$ rather than $B-M+E_0$. The checker also uses the triangle-free bound $E_0\le\lfloor k^2/4\rfloor$.

## The cut of the exceptional set

If the two sizes of the cut on the deleted vertices are $l,k-l$, there are $Z=l(k-l)$ crossing pairs. Every edge of $P$ is internal, and at least $\max(0,E_0-Z)$ of them are original free edges. Write $K$ for an upper bound on $e(P)$. The extra cut cost $W$ among deleted vertices is at most
$$
 2\min\left(K,\binom k2-Z\right)-\max(0,E_0-Z).
 \tag{2}
$$
Indeed only the pairs charged to monochromatic triangles can contribute two units. The other pairs contribute at most one.

When the loss budget is small, the checker sharpens $K$ by enumerating sorted lists of integer lower bounds on the across degrees. Suppose the allowances are $b_i$ and their possible losses sum to at most $g$. After decreasing the bounds further if needed, the list sums to $\sum b_i-g$. Sorting it gives a list componentwise bounded by the sorted allowances, since such a pairing existed before sorting. All eligible pairs have the sum of their bounds at most $a+3$. For this threshold graph, any side with $l$ vertices meets at least the sum of its $l$ smallest degrees minus $l(l-1)$ crossing edges. Use this in (2) when it improves the bound. Skipping this enumeration when the composition count is large preserves the preceding upper bound.

## Keeping the two sides of the core separate

Let the actual core sides have sizes $a,b$ with $a\ge b$. If $E_k$ is
the lower bound on the edges of the core, its budget is $ab-E_k$.
This replaces $\lfloor(a+b)^2/4\rfloor-E_k$ in the placement and
bad-pair calculations. The checker considers each feasible size $a$.

If a deleted vertex is placed opposite a core side of size $c$, then
$t_i\le c$. The dynamic program for that side uses the cost
$$
 \max\{0,D_i-s_i-\min(c,\lfloor M/s_i\rfloor)\}
$$
for $s_i>0$, and $\max(0,D_i-c)$ for $s_i=0$. The checker considers
the assignments of the deleted vertices to the two sides. For each
assignment it splits the degree-deficit budget between the two groups,
computes a placement cap for each group, and bounds their bad pairs
separately using (1) with the relevant opposite side size. The sum of
the pair bounds is another upper bound on $K$ in (2). The checker can
do this with either the original or the adjusted allowances because
each set has its own valid deficit budget. This only examines binary
assignments of the deleted vertices and splits of an integer budget.

## Retaining the core vertex of a monochromatic triangle

Write $d_*$ for the minimum degree guaranteed in the pruned core.
If an intact monochromatic triangle has two deleted vertices and one
core vertex $z$, let $c$ be the size of the opposite core side.
Each of its deleted vertices has at most three common original free
neighbors with $z$, and $z$ has at least $d_*$ such neighbors
on the opposite side. Hence each deleted vertex of the triangle
has at most $c+3-d_*$ original free neighbors across the cut.
In the notation of (1), this requires
$$
 g_i+s_i\ge \max(0,D_i-c-3+d_*) .
$$
For each of the two groups in the side-budget test, sort these
individual costs and pay for as many vertices as the group's loss
budget allows. If at most $h$ vertices can pay, at most $\binom h2$
pairs from that group can belong to such triangles.

Now let the graph of charged pairs include all three sides of
each entirely deleted monochromatic triangle. Every such side
still satisfies (1), and the charged pairs across all the pieces
are still distinct. An entirely deleted triangle contributes two
units across three charged pairs. Other pairs contribute one unit
each, with an extra unit only for a triangle with a core vertex.
If $K$ bounds the total number of eligible pairs and $H$ bounds
the eligible pairs that can meet a core vertex in this way, then
$$
 W\le K+\min(K,H).
$$
This can be combined with (2). It applies to the earlier
one-budget estimate and to each split of the budgets between the
two groups.

The final comparison is $C+W\le r$. All other pruning and restoration conditions are the same as before. The checker invokes the new estimates on a state left open by the earlier estimates. It enumerates only degree allowances and budgets. Run from this directory with standard-library Python.

~~~console
python -B block_pruning.py
~~~
