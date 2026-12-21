# Reserving a matching before deleting the pivot

**Theorem.** Let $J$ be any simple graph on 16 vertices. Write $e=e(J)$, $r=\nu_3(J)$, and let $b(J)$ be the least number of internal edges in a bipartition. If $e-r\ge61$, then $b(J)\le2r$.

The [previous result](LAYER62.md) leaves 126 pairs $(r,e)$ starting with $(13,74)$. The key is to change the statement in the induction. A child need not satisfy the density hypothesis of the parent theorem. Instead, for each order $n$, keep several assertions
$$
 (E,s,B)\colon\qquad e(H)=E,\quad \nu_3(H)\le s\quad\Longrightarrow\quad b(H)\le B.
$$
For example, the deletion of a degree-nine vertex from $(75,14,28)$ with three reserved edges requires $(63,11,21)$ at order 15. Here $63-11=52$, one unit short of the usual density hypothesis at 15. Moreover the required cut saves one edge over twice the capacity.

## 1. The pivot

Fix a vertex $v$ of minimum degree $d$. Let $M$ be the largest size of a matching inside $N(v)$. The minimum degree there is at least $2d-n$, so
$$
 M\ge\min(\lfloor d/2\rfloor,\max(0,2d-n)).
$$
Indeed, unless the matching leaves at most one vertex uncovered, take two uncovered vertices. They are nonadjacent and together send at most two edges to the ends of each matching edge, since otherwise that edge could be replaced by two.

For $0\le j<\lfloor d/2\rfloor$, if $M\le j$, then
$$
 e(H[N(v)])\le U(d,j)=\max\left\{\binom{2j+1}{2},\binom j2+j(d-j)\right\}.
$$
Here is a short proof of the Erdős–Gallai matching bound. Label the $d$ vertices from 1 to $d$. For $a<b$ shift each edge $bx$ to $ax$ if $x\ne a$ and the new edge is absent. This does not increase the matching number. A matching using a new edge $ax$ can switch back to $bx$ if $b$ is unused. If it also uses $by$, then $ay$ was originally present, and $bx,ay$ suffice instead. Repeating shifts terminates by decrease of the sum of endpoint labels. In the resulting graph one of the $j+1$ disjoint pairs $(i,2j+3-i)$ is absent. With $h=i-1$, every edge either touches the first $h$ vertices or is contained in the interval from $h+1$ to $2j+1-h$. Otherwise it could be shifted to the missing pair. The upper bound
$$
 \binom h2+h(d-h)+\binom{2j+1-2h}{2}
$$
is convex in $h$ on $[0,j]$, giving the two endpoint values. Writing $k=j-h$, the interpolation difference $kf(0)+hf(j)-jf(h)$ for this quadratic is $3hk(h+k)/2$. The [Certo certificate](certo_pivot.cert.json) checks this scalar inequality. For $j=0$ the interval is a singleton.

The cut at $N(v)$ crosses at least $d^2-2U(d,j)$ edges. If this reaches $E-B$, a counterexample must have $M\ge j+1$. Repeat this test starting at the minimum-degree guarantee. For each $k$ up to the resulting guarantee we may reserve $k$ matching edges, delete them and $v$, and use the child assertion
$$
 (E-d-k,\ s-k,\ B-k-\lfloor d/2\rfloor).
$$
Every child packing extends by $k$ triangles. Restore the $k$ edges, then place $v$ on its cheaper side. This proves the implication even when the child's actual packing number is strictly smaller than its capacity.

## 2. Three successive reductions

Run over all $0\le d\le\lfloor2E/n\rfloor$. It suffices that one admissible child per degree be known. Use the [profile estimates](VENTANA20.md) and the [capacity-ten lemma](LAYER62.md) first. For an unresolved degree keep the largest admissible reservation. At a fixed edge count retain only undominated assertions. A larger capacity at a smaller or equal cut cost implies the requested assertion. The [arithmetic verifier](reserve16.py) checks the following reduction and compares the last list directly with the initialization in the C source.

| Order | Assertions required |
|---:|---:|
| 16 | 126 |
| 15 | 138 |
| 14 | 164 |
| 13 | 152 |

Only the 152 assertions require a new graph search. No interpolation between consecutive edge counts is used.

## 3. Exhausting the order-13 assertions

Use [minimum-degree generation](EXTREMO13.md) and the [two tie rules](EXTREMO15.md) starting from McKay's order-ten catalog. Completeness of this catalog is an external input. At the target edge count $E$ and cut cost $b$, set the required packing to the maximum of $s+1$ over assertions with $B<b$, taking zero for an empty set. The boundary is nondecreasing in $b$.

On a core of order $m$ with $e$ edges and a cut of cost $b$, consider all future insertion degrees $d_1,\ldots,d_{13-m}$ satisfying the degree-sum bounds and $d_{i+1}\le d_i+1$. Write $E=e+\sum_i d_i$ and $L=\sum_i\lfloor d_i/2\rfloor$. The cut extends at cost at most $b+L$. Compute a packing gain $p$ on new edges alone, as follows.

Split the sequence into maximal runs of successive increases by one. If a run begins with degree $t$ after $h$ vertices, every earlier vertex of that run must be adjacent to each later one. Indeed its degree must rise by one at every step to keep up with the minimum degree. The new vertices form a clique and each has at least $t$ neighbors among those $h$ vertices. Use [the block bound](BLOQUES.md) with these values. **Recompute the set of available vertices at the beginning of each run.** Even a vertex inserted during an earlier run can serve as a common neighbor, since its edges to the new run are fresh. No edge with both ends among the first $h$ is consumed. Thus the guarantees add across runs. Within one run the implementation adds consecutive differences of the same bound with fixed $t,h$.

For each degree sequence subtract $p$ from the target packing requirement at $(E,b+L)$. Take the maximum with zero and over all sequences allowed by the upper bound on the first insertion degree. A packing reaching this number on the core suffices for every completion. The forecast retains the dependence between $E,L,p$.

[The search](reserve13.c) first tries explicit packing witnesses. With $g$ triangles still required, a necessary condition is $\sum_x\lfloor d_x/2\rfloor\ge3g$. If equality holds, each edge at an even-degree vertex is mandatory. Skipping an edge lowers the sum by one per even-degree endpoint. The search branches on triangles containing a chosen edge and on skipping it when possible. A node-limited branch at an intermediate order can only supply a witness. No failed attempt excludes a graph. At the final order the packing search is unlimited and cut enumeration fixes just one sign. When extending a witness, extra triangles at the new vertex use a matching of its neighbors on unused edges.

A [separate enumeration](audit_reserve.py) generated all degree tuples for the last one, two, or three insertions, then filtered them and computed each run guarantee directly. It agreed on all 60,657 entries with the [forecast table used in the search](audit_reserve.c). This checks the numerical pruning rule independently of the order in which graphs are visited.

The [complete run](reserve13-record.txt) covered 480 batches and 12,005,168 catalog entries. It tested 12,236,076,689 extensions after tie filtering. Node counts at orders 10 through 13 were 12,005,168, 64,206,353, 1,885,004,707, and 1,113,790,698, respectively. Histories can repeat isomorphic graphs. Every batch passed, so the 152 assertions hold. Applying the three reductions in reverse proves the remaining 126 cases and completes order 16.

## Reproduction

Obtain the order-ten file as in [the catalog instructions](EXTREMO13.md). Run from this directory with Python 3.10 or later and a C compiler.

~~~console
python -B -O reserve16.py
certo verify certo_pivot.cert.json --spec certo_pivot.py --expect sign --complete
cc -O3 -march=native -shared -fPIC audit_reserve.c -o audit_reserve.so
python -B -O audit_reserve.py
cc -O3 -march=native -shared -fPIC reserve13.c -o reserve13.so
python -B -u reserve13.py 10 13 10
~~~

Use a DLL on Windows. The [driver](reserve13.py) checks the compressed hash, the number and width of the graph6 records, and every batch. The optional fourth argument subsamples the catalog and cannot certify the theorem. This computation has no complete Lean formalization.
