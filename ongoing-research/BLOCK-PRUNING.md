# Degree budgets shared by several deleted vertices

The [adaptive pruning argument](PODA80.md) reduces the low-packing range to a bipartite core and a set of deleted vertices. Its main estimates can use the integer placement costs and the order of deletion. The refinement below gives the following ranges for the implication $2(e-r)>\binom n2\Longrightarrow b\le2r$.

| Orders checked | Sufficient range of packing numbers |
|---|---:|
| 17 through 19 | $r\le 2$ |
| 20 through 83 | $r\le\lfloor 0.0085n^2\rfloor$ |
| 31 through 83 | $r\le\lfloor 0.01n^2\rfloor$ |
| 56 through 80 | $r\le\lfloor 0.0106n^2\rfloor$ |

These are portions of the intermediate range. The universal cutoff requires a proof in the higher packing ranges as well.

## Restoring the bipartite core

Let $H$ have $m$ vertices and minimum degree at least $d_*$. In the
temporary second pruning, remove vertices of degree at most two
fifths of the current order. Let the resulting graph $H'$ have order
$v$ and at least $L$ edges. It is bipartite by the shortest odd cycle
argument in [the pruning proof](DESCENSO128.md). Its larger side has
size at most $a(v,L)$, and it misses at most $M'=\lfloor v^2/4\rfloor-L$
cross edges. Every removed vertex has at least $d_*-(m-v)$ neighbors
in $H'$.

Suppose such a vertex has neighbors on both sides of $H'$. Choosing one
on each side rules out their disjoint neighborhoods in $H'$, since
the original free graph is triangle-free. Both chosen neighbors have
degree greater than $2v/5$ in $H'$, so the removed vertex has fewer
than $v/5$ neighbors there. There is also a bound from the missing
cross pairs. If the removed vertex has $s,t\ge1$ neighbors on the
two sides, then $st\le M'$ and $s+t\le st+1$. Thus one can place every
removed vertex opposite its neighbors in $H'$ as soon as
$$
 d_*-(m-v)\ge \min\{\lfloor v/5\rfloor+1,M'+2\}.
$$

To rule out an edge between two restored vertices on the same side,
use their adjacency. Their neighborhoods among the removed vertices
are disjoint, so together they have at least $2d_*-(m-v)$
neighbors in $H'$, counted with multiplicity. Their neighborhoods in
$H'$ are disjoint as well, by triangle-freeness. This contradicts
$2d_*-(m-v)>a(v,L)$, since both neighborhoods are in the same side.
This joint inequality is weaker than requiring each restored vertex
to see more than half of the opposite side. The restored core is
connected, since $H'$ is connected and each restored vertex sees it.

We open packed triangles with three common neighbors on a side.
[Hicks's one-round opening lemma](https://hexagonmath.org/pdf/2612.03200v1#page=11)
then keeps the enlarged free graph triangle-free. In $H$, two vertices
on the same side have at least $2d_*-a$ common neighbors, where $a$
bounds the larger side. They also have at least $c-M$ common neighbors
when their opposite side has size $c$ and the core misses $M$ cross
edges. For each feasible size of the larger side we use the better
bound and require at least three. Consequently an intact packed side
has at most two common neighbors in the original free graph.
The estimates below use this value.

The first pruning does not have to use one degree threshold
throughout. At each order, the restoration and common-neighbor
inequalities give a minimum usable threshold. If the cut extension
does not close at that threshold, the checker tries up to four
increments. A larger minimum degree strengthens the estimate for a
monochromatic triangle with a core vertex. It also increases the
degree allowance for the next deletion, so the checker always uses
the first threshold that pays for the extension.

This choice depends only on the current integer budgets. When
the graph meets the chosen minimum degree, the core proof applies.
Otherwise a smaller-degree vertex can be deleted, and the chosen
threshold minus one bounds the number of lost edges. The next
step uses that allowance in the new edge lower bound. Mantel's
theorem excludes a pruning sequence once its lower bound exceeds
the number of edges possible in a triangle-free graph of that order.

## The integer cost of one placement

Retain the notation of the pruning argument. There are $k$ deleted vertices with deletion degree allowances $D_i$. Their free neighbors in the original core number $D_i-g_i$. Let $M$ count the absent pairs across the core. The enlarged free graph has $s_i\le t_i$ neighbors of deleted vertex $i$ on the two sides. It is triangle-free, so $s_it_i\le M$. Since $D_i-g_i\le s_i+t_i$, a nonzero choice $s_i=s$ consumes at least
$$
 \max(0,D_i-s-\lfloor M/s\rfloor)
$$
units of the degree deficit $g_i$. The possible values of $s_i$ are between 0 and $\lfloor\sqrt M\rfloor$. Value zero has cost zero in this lower estimate.

Thus, for a given budget on $\sum_i g_i$, a finite dynamic program bounds $\sum_i s_i$. It stores, for each integer sum of the $s_i$ encountered so far, the least allowed cost. This bound also applies to any prefix of the graph pruning whose current core meets the restoration tests. Using the integer budget matters when $M$ is small. For example, if $M=4$ and $D_i=22$, even one internal spoke at $i$ consumes at least 17 units.

## Deficits imposed by bad pairs

Let $P$ consist of the internal free edges among the deleted vertices and one deleted pair from every monochromatic intact triangle. These pairs are distinct. Let $C$ bound the total placement cost, $a$ bound either side of the core, and $G$ bound $\sum g_i$. For an edge $ij$ of $P$, the two deleted vertices were placed on the same side. In the **original** free graph they have at most two common neighbors in the opposite core part. A free edge has no such common neighbor even in the enlarged free graph. A pair from an intact triangle has at most two in the original free graph, since three would have opened the triangle. Each vertex has at least $D_i-g_i-s_i$ original free neighbors across the cut. Inclusion and exclusion therefore gives
$$
 (g_i+s_i)+(g_j+s_j)\ge D_i+D_j-a-2 .
 \tag{1}
$$

Take a subset of $q$ deleted vertices whose allowances are all at least $d$. When $2d-a-2>0$, equation (1) gives a fractional vertex cover on its induced subgraph of $P$, of weight at most $(G+\min(C,q\lfloor\sqrt M\rfloor))/(2d-a-2)$. It can be rounded to weights $0,1/2,1$ with no increase in total weight. In fact first clamp the fractional weights to $[0,1]$, choose $\theta$ uniformly in $(0,1/2)$, assign zero below $\theta$, one above $1-\theta$, and one half between them. Every edge remains covered and the expected weight of each vertex equals its fractional weight. With $u$ vertices of weight one and $v$ of weight one half, the eligible pairs number at most $u(q-u)+\binom u2+\binom v2$. The checker uses each suffix of the sorted list of allowances in this argument.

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

When the loss budget is small, the checker sharpens $K$ by enumerating sorted lists of integer lower bounds on the across degrees. Suppose the allowances are $b_i$ and their possible losses sum to at most $g$. After decreasing the bounds further if needed, the list sums to $\sum b_i-g$. Sorting it gives a list componentwise bounded by the sorted allowances, since such a pairing existed before sorting. All eligible pairs have the sum of their bounds at most $a+2$. For this threshold graph, any side with $l$ vertices meets at least the sum of its $l$ smallest degrees minus $l(l-1)$ crossing edges. Use this in (2) when it improves the bound. Skipping this enumeration when the composition count is large preserves the preceding upper bound.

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
Each of its deleted vertices has at most two common original free
neighbors with $z$, and $z$ has at least $d_*$ such neighbors
on the opposite side. Hence each deleted vertex of the triangle
has at most $c+2-d_*$ original free neighbors across the cut.
In the notation of (1), this requires
$$
 g_i+s_i\ge \max(0,D_i-c-2+d_*) .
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

## Excluding a degree assignment using the old free edges

In a group placed opposite a core side of size $c$, a deleted
vertex whose old across degree exceeds $c/2$ cannot be adjacent
in the original free graph to another such vertex in the group.
Their across neighborhoods intersect and would give a triangle.
To make a vertex's old across degree at most $\lfloor c/2\rfloor$
requires at least $\max(0,D_i-\lfloor c/2\rfloor)$ units of
degree loss including its placed edges. The same statement holds
for the adjusted allowances and their smaller budget. Sorting
these costs bounds how many vertices can have low across degree.
The remaining vertices in the group form an independent set
in the original free graph on the deleted block.

If a triangle-free graph on $k$ vertices has an independent set
of size $h\ge k/2$, it has at most $h(k-h)$ edges. To see this,
let $x_i$ count the nonneighbors in the independent set of a
vertex on the complement. An edge $ij$ of the complement
requires $x_i+x_j\ge h$. Summing over those edges bounds their
number by $\sum_i x_i$, since every complement degree is at
most $k-h-1\le h$. The cross edges number $h(k-h)-\sum_i x_i$.

In a split of the degree budget, if either group forces an
independent set of size $h>k/2$ and $E_0>h(k-h)$, that split
is impossible. This test lets the checker use a large value of
$E_0$ as a restriction on the deleted neighborhoods.

The final comparison is $C+W\le r$. All other pruning and restoration conditions are the same as before. The checker invokes the new estimates on a state left open by the earlier estimates. It enumerates only degree allowances and budgets. Run from this directory with standard-library Python.

~~~console
python -B block_pruning.py
~~~

## Applying the same bound after earlier openings

The running packing budget in the checker can count the triangles
remaining intact rather than all packed triangles. Fix a maximum
packing of size $r$ and use the [threshold-twelve and threshold-six
openings](DESCENSO128.md). If they opened $v$ triangles, the free graph
just before the threshold-three opening has
$$
 e(J)-3r+2v=(e(J)-r)-2(r-v)
$$
edges. It is triangle-free. It also permits six simultaneous free-edge
requests retaining the other packed triangles, which suffices for the
threshold-three opening on any pruned core. The same argument applies
if this preliminary free graph is obtained by a single threshold-six
opening from the original leave.

Put $q=r-v$. Use $q$ as the argument of the pruning checker. Its starting
edge lower bound follows from $e(J)-r>\binom n2/2$. The core and the
extension calculations concern this new free graph and the still-intact
triangles. In the cut count every previously opened triangle contributes
at most one unit for its reserved base. All its arms have already been
included in the free graph. Thus the baseline remains $r$ and the
checker bounds the extra cost by $q$. In each verified range above,
$$
 q=r-v\quad\Longrightarrow\quad b(J)\le r+q=2r-v .
$$
Here the range tests $q$ at the actual order. They may therefore apply
to a larger original packing if enough early pieces open. To turn
this into an all-orders bound would require a lower estimate on $v$
for the still-uncovered profiles.
