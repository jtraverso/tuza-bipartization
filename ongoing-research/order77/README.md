# Bipartization from order 77

Let $e$, $r$, and $b$ be the edge count, maximum number of edge-disjoint
triangles, and minimum bipartition cost of a finite simple graph on $n$
vertices. Then
$$
n\ge77,\qquad 2(e-r)>\binom n2
\quad\Longrightarrow\quad b\le2r.
$$

Put $m=e-r$. At order 77 the density hypothesis gives $m\ge1464$.
If $m\ge1502$, add an isolated vertex and apply the
[order-78 theorem](../WINDOW78.md). Thus it suffices to rule out
$b\ge2r+1$ for $1464\le m\le1501$. The normalized window at order 76 is
$1426\le m\le1463$.

## Colors on the graph used by the cut

At a stage with $k$ reserved sides the cut comparisons are on the graph
obtained by deleting those sides. It has $m+r-k$ edges and packing number
at most $r$. The four stages use $k=u,u,v,t$, respectively. The color
allowance at threshold twelve thus depends on $t$ alone when the
checker varies $u$. The search may stop when the threshold-twelve witness
budget fails since $W(u)+5u$ is nondecreasing.

The complement of a vertex-critical obstruction of order $h$ and
chromatic number $k+1$ has at most $\lfloor 5d/2\rfloor$ nonisolated
vertices, where $d=h-k-1$. The factors joined together along its
complement components are vertex-critical. A factor of defect $a$
has order at most $2a+1$ by Gallai's theorem. Defect zero contributes
a singleton. A factor of defect one would have order at most three
and chromatic number one or two, whose vertex-critical graphs are
$K_1$ and $K_2$. For $a\ge2$, $2a+1\le5a/2$. Each vertex has at most
$d$ complement neighbors because the original minimum degree is at least
$k$. [Gallai's bound in the required form](https://pagesperso.g-scop.grenoble-inp.fr/~stehlikm/papers/Ste03.pdf).

Balance the missing-edge incidences among the complement support
vertices to lower-bound the number of adjacent pairs of missing edges.
In counting triangles, each triple restores at least two thirds of its
pairs of missing edges. When $4d\le3(h-2)$, the resulting triangle bound
is nonincreasing in the number of missing edges through the largest
permitted value. One additional missing edge adds at most $2d$ to the
balanced pair count and subtracts $h-2$ from the initial triangle
count. Rounding the restoration up preserves the comparison. The earlier
bound using all $h$ vertices remains available in every case.

Permute a maximum triangle packing of $K_h$ to convert the triangle
count into a packing lower bound. The leave sizes for
$h\bmod6=0,1,\dots,5$ are $h/2,0,h/2,0,h/2+1,4$.
[Maximum partial Steiner triple systems, Section 4.2](https://faculty.etsu.edu/gardnerr/Design-Theory/notes-Design-Theory-LR2/Design-Theory-LR2-4-2.pdf).

## Clique augmentation

If the cut graph contains a clique $C$ of order $c$, consider a path
$v,x,u,y,w$ in the bipartite graph between $C$ and its $o$ outside
vertices, with $v,u,w\in C$. Reserve the clique triangle $uvw$ and
replace it by $uvx$ and $uwy$. This gains one triangle. Operations
with disjoint sets of clique vertices may reuse outside vertices.

If the bipartite graph has no such path, two outside vertices with
at least two clique neighbors have disjoint neighborhoods or have the
same two-element neighborhood. Group repeated two-element neighborhoods.
The distinct supports of the groups and the other neighborhoods of size
at least two cost at most $c$ edges. Each further member of a repeated
group costs two, and an outside vertex of degree at most one costs at
most one. The cross count is at most $c+2o$. Each of $j$ operations
deleting its three clique vertices costs at most $3o$ cross edges, so
another path is forced if the original cross count exceeds
$c+2o+3j(o-1)$.

To reserve the clique triangles simultaneously, permute a maximum
clique packing with sufficiently many vertex-disjoint blocks. After
selecting $j$ disjoint blocks, let $h=c-3j$. If no block is wholly
among the $h$ remaining vertices, at most $3j\lfloor h/2\rfloor$ of
their pairs are covered by blocks meeting deleted vertices. For each
deleted vertex the blocks through it pair distinct remaining vertices.
Every other pair is in the leave. Thus one more disjoint block exists
whenever $\binom h2-\text{leave}>3j\lfloor h/2\rfloor$. An
Erdős–Goodman–Pósa packing on the outside vertices can be added to
the clique packing and the gains. Minimizing the resulting lower bound
over compatible outside edge counts strengthens the palette estimate
when the critical obstruction is a clique.

## Stratified three-root cut terms

Assign the $k$ independent color classes bijectively to the $k$ equal
subintervals of $[0,1]$ by a uniform permutation. Sample a point
independently in each assigned interval. A vertex with prescribed
mean $a$ gets sign $+1$ when its point is at most $p=(1+a)/2$. Endpoints
of an edge belong to distinct classes. If $p_i,q_i$ are the fractions
of interval $i$ below the two thresholds, their signs have expected
product
$$
ab-\frac4{k(k-1)}\left(\sum_i p_iq_i-kpq\right).
$$
Sum $p_iq_j$ over ordered distinct slots to obtain the formula.
For $a=x/1000\le b=y/1000$, write $k(1000+x)=2000s+w$.
The exact shared-slot term is
$$
4000000\sum_i p_iq_i
=4000000s+w\min\{2000,k(1000+y)-2000s\}.
$$
The verifier uses this integer expression for a three-root cut of kind
10. Two-root and local comparisons retain paired products. Conditional
squares retain ordinary products.

## Exact verification

| Step | Profiles | Opening histories |
|---|---:|---:|
| Preliminary polarization | 6,771 | |
| Ordinary projection with 1,147 records | 181 | 1,663 |
| Previously verified transfer | 101 | 704 |
| Adaptive combinations on the transferred frontier | 41 | 156 |
| Stage-specific palettes and exact fits before the final round | 3 | 3 |
| Final threshold-twelve comparisons | 0 | 0 |

Projecting the full ordinary frontier with the inherited, transferred,
and adaptive rows left 32 profiles and 95 histories. Each is bounded at
the same $(r,m,t,v)$ by the independently maintained adaptive frontier.
The subsequent stage comparisons therefore also cover that projection.
The final histories all had $(m,t,v,U)=(1464,2,45,171)$, with $r=403,
404,405$. For each of them the final threshold-twelve comparison has
positive integer slack at $U$. Monotonicity of $W(u)+5u$ excludes every
smaller $u$ at the same $t,v$.

Run the complete standard-library verifier from the
`ongoing-research` directory, with these files in its
`order77` subdirectory.

~~~console
python -B -O order77/verify_full77.py .
~~~

The relative verifier also replays the reductions from the older
101-profile frontier.

~~~console
python -B -O order77/check_refinement77.py .
~~~

The [complete independent replay](independent-replay.txt) returned PASS, from the full 6,771-profile domain through an empty final frontier. The [relative replay](independent-refinement.txt) also returned PASS.

The archive uses exact integer and rational arithmetic. The cut
constructions, critical-graph and design theorems, and the opening
argument are mathematical inputs.

## Preliminary transfer to order 76

The transfer starts at 6,825 polarized profiles of the canonical window.
It reprices 252 records with a palette of 56 and retains 2,403 pairs.
The [block-pruning argument](../BLOCK-PRUNING.md) also covers the 53
retained pairs with $r\le61$. The starter frontier and log record the
inherited opening bounds for further work.
