# Certificates without histories

A counterexample at order $n$ is a graph $J$ with packing number $r$, exactly
$e=m+r$ edges and bipartization number $b\ge2r+1$, for a profile $(r,m)$ of the
density window. The [linked stages](../linked-stages/LINKED-STAGES.md) exclude a
profile by going through all its opening histories. A short certificate excludes
it at once, from the densities of the seven-vertex subgraphs of $J$ alone.

## The four facts

Let $p_H$ be the fraction of seven-vertex subsets of $V(J)$ that induce $H$, for
the 1,044 graphs $H$ on seven vertices. Each fact below bounds a linear function
of $p$, with coefficients that are exact at order $n$.

**Edges.** Choose five vertices at random and let $T$ be the graph they induce.
For each of the 34 types $T$, the mean of $\mathbf 1_T\cdot e(J)$ is $e$ times the
density of $T$. Counting the edges inside the five vertices, from them to the
rest, and among the rest writes the left side with seven-vertex densities.

**Squares.** Fix $k$ ordered vertices inducing a given labelled graph, and give
a real number to each way of attaching $s$ further vertices, with
$(k,s)=(5,1),(3,2),(1,3)$. The square of the sum over all $s$-subsets of the other
$n-k$ vertices is nonnegative. Its expansion groups the pairs of subsets by the
size of their intersection. Every term involves at most seven vertices, and no
error term appears.

**Packing.** Suppose that a family of blocks in $\{1,\dots,n\}$ covers each pair
at most once. Place the vertices of $J$ on the points at random. Maximum packings
inside different blocks are edge-disjoint, so
$$
 r\ \ge\ \sum_B\mathbb E\,\nu\bigl(J[\text{random }|B|\text{-subset}]\bigr).
$$
The blocks come from one of three spaces, after deleting points:

- the 49 points and 56 lines of the affine plane of order 7, with 7 points each;
- 46 points with 45 blocks of 7 and 15 blocks of 4. The first 45 points and the
  blocks of 7 form an elliptic semiplane, obtained by lifting the points and
  planes of $PG(3,2)$ to $\mathbb Z_3$. Its uncovered pairs form 15 disjoint
  triangles, and the last point joins them all;
- the projective plane of order 5, with 31 points and lines of 6.

The verifier lists the blocks and checks that they cover each pair once.

**Cuts.** Choose five ordered roots inducing a given labelled graph, give them
fixed signs, and give each other vertex a mean side in $\{-1,0,1\}$ that depends
on its adjacency to the roots. Independent color classes are paired as in
[PALETTE.md](../PALETTE.md), with an even number $k$ of classes. The expected sum
of $x_ux_v$ over the edges is twice the number of uncut edges minus $e$. Since
every cut leaves at least $2r+1$ edges, it is at least
$$
 2(2r+1)-e=-(m-3r-2).
$$
This holds for each choice of roots, so it can be averaged over the root tuples
with the given graph.

**Cuts by blocks.** Split the vertices at random into blocks of 7 (or 6) and one
smaller rest. Cut every block in its best way and flip the blocks independently.
Edges between blocks contribute 0 on average. The cut edges minus the uncut ones
then have the expected value $\sum_B E\,s(J[B])$, where $s$ is the greatest such
difference inside a block. It is at most $m-3r-2$. This fact matters only when
$r$ is close to its largest value.

## The certificate

A certificate is a list of integer multipliers, nonnegative for the inequalities
and free for the equalities. They combine the facts into $\sum_H p_H\Phi(H)\ge0$.
If $\Phi(H)<0$ for all 1,044 graphs, the profile is impossible.

[verify_short.py](verify_short.py) enumerates the graphs, builds every
coefficient with integers and checks the 1,044 signs. The only outside input is
the chromatic bound of the archived orders. [test_rows.py](test_rows.py) compares
each kind of coefficient with a direct count on random graphs with nine vertices.

```
python3 -B verify_short.py 49 order49-short.json.gz
```

[search_short.py](search_short.py) finds the multipliers with a linear program
and adds cuts and squares where the current solution violates them. Its
arithmetic is floating point and proves nothing. Neighboring profiles often share
a certificate, and [pack_short.py](pack_short.py) stores each one once.

The verifier of the linked stages accepts such an archive as an extra argument.
It checks the certificates again and enumerates histories only for the remaining
profiles.

## Where it works

The method is strongest at order 49, where every block has seven points. One
more triangle in the packing bound is worth about seven more edges in a cut, so
the design matters. At order 46 the blocks of 7 cover 91% of the pairs, and at
order 45 they cover 95%. Deleting points of the affine plane would leave 69% and
57%.

It fails for large packing numbers with few edges, where the linked stages remain
necessary.

## An independent check

[certo/family.py](certo/family.py) turns one certificate into a linear program
whose coefficients are polynomials in $(r,m)$. The command `certo parametric`
proves with fixed multipliers, for every real $(r,m)$ in
$[74,78]\times[596,600]$, that a counterexample of order 49 has total density at
most 0. Those are 25 profiles at once. It uses exact weak duality and no solver,
but it receives the rows built by the verifier.
