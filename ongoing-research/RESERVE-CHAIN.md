# A transfer to order 59 and simultaneous reservations

For a finite simple graph $J$ write $n=|V(J)|$, $e=|E(J)|$, $r=\nu_3(J)$,
$m=e-r$, and let $b$ be the minimum internal edge count of a cut. We ask
whether $2m>\binom n2$ implies $b\le 2r$. The upper bound established
before this calculation is 60. The order-59 calculation below is partial.

## Projecting an opening history

Use the [four stages](https://github.com/jtraverso/tuza-bipartization/blob/656582c0f430bd9510fd3093eb00e67e5d972cd3/ongoing-research/linked-stages/FOUR-STAGES.md) at the pinned revision of
the finite-range branch. The [monotone prices](https://github.com/jtraverso/tuza-bipartization/blob/656582c0f430bd9510fd3093eb00e67e5d972cd3/ongoing-research/linked-stages/STAGE-CHAIN.md)
at that revision improve a numerical example at 59. That example alone
does not certify the order. Here we reuse selected individual records of
the [order-60 archive](https://github.com/jtraverso/tuza-bipartization/blob/656582c0f430bd9510fd3093eb00e67e5d972cd3/ongoing-research/linked-stages/order60.json.gz), checking them anew at 59.

For a profile $(r,m)$ the window gives upper bounds $(T,V,U)$ for
$t\le v\le u$, the cumulative numbers of openings at thresholds
$12,6,3$. Fix $t,v$. With the witness bound $W$ and deficiency bound
$g$ of the [exact verifier](https://github.com/jtraverso/tuza-bipartization/blob/656582c0f430bd9510fd3093eb00e67e5d972cd3/ongoing-research/linked-stages/verify_linked.py), set
$$
 L_v=\max_{v\le u\le U}\{W(u)+5(u-v)\},\qquad
 G_v=\min_{v\le u\le U}\{g(u)+u-v\}.
$$
One backward scan computes both sequences. For the threshold-six
certificate use $(L_v,G_v)$. For threshold twelve use
$(L_v+11(v-t),G_v+v-t)$. Indeed the two entries enter the right side
of the certificate with coefficients $nc_6\ge0$ and $-2nc_8\le0$,
respectively, indexing from zero. All other features, the surplus,
and the coloring test for either stage are fixed given $r,m,t,v$.
Thus a strict contradiction at these two extrema excludes every
admissible $u$ at once, even when the two extrema occur at different
indices. A retained group may contain histories that a pointwise test
would exclude.

For a fixed $v$ there are $\min(v,T)+1$ choices of $t$, each with
$U-v+1$ choices of $u$. The resulting 2,132,465 groups represent
176,355,905 histories across 4,878 profiles in the order-59 window.
This count concerns necessary conditions on a potential counterexample
at the largest admissible order. It is not a count of graphs.

**Transfer.** The local inequalities on the pieces depend on $n$.
For six records we raise every ordinary side price by the integer
$\lceil d/3\rceil$ specified in [the script](transfer59.py). On
triangles this adds at least $d$ in total. The path fees stay fixed.
The choice of prices needs no optimality assumption. The original
local tests at $n=59$ check every adjusted record, including the path
tests. We then use the new minima over the five-vertex types, rounding
down on the left and up on the right. The feature bounds and scale of
the original verifier bound the integer products. The width constraint
is evaluated at the actual number of reserved edges of the stage.

**Result.** The 43 tests exclude 2,319 profiles in full and 151,178,934
histories in total, including histories in partially excluded profiles.
There remain 2,559 profiles and 25,176,971 histories under this test.
In particular the profile $(r,m)=(220,856)$ remains open here.
The [full output](transfer59-replay.txt) lists inclusive packing intervals
for each $m$. The counts are for this transfer alone and should not be
added to exclusions from other branches. The [projection check](projection-replay.txt)
compares selected projected tests with individual evaluations on complete
grids.

## A credit from the reserved sides in all four stages

Use the colors of the [witness inequality](https://github.com/jtraverso/tuza-bipartization/blob/656582c0f430bd9510fd3093eb00e67e5d972cd3/ongoing-research/linked-stages/WITNESS-CUT.md).
Let $R$ be the reserved sides (color 4) and let $F_u$ be the terminal
free graph (color 2). Write $t_{224}$ for the number of triangles with
two free arms and one reserved side, counted without orientations.

**Lemma.** Every opening history satisfies
$$
 t_{224}=\sum_{xy\in R}|N_{F_u}(x)\cap N_{F_u}(y)|
 \ \ge\ 13t+7(v-t)+4(u-v)=4u+3v+6t.
$$

**Proof.** When $xy$ is reserved at threshold $q$, it has at least $q$
common free neighbors. The third vertex of its packed triangle is
distinct from all of them since its two arms are still packed. The
opening releases both arms. The free graphs are nested, so at least
$q+1$ common neighbors survive at the terminal stage. A triangle of
colors $2,2,4$ has a unique reserved side. Summing creates no duplicate
charge, even if several openings share a witness. $\square$

For a four-vertex type $T$ let $Y_T$ be the priced expression inside the
minimum defining $a_0$ in the witness inequality. Put
$E_T=\binom n2\varepsilon_4(T)/6$ and
$H_T=\binom n3\tau_{224}(T)/4$. The averages of $E_T,H_T$ are $u,t_{224}$.
Whenever
$$
 Y_T\ge a+pE_T+\delta H_T\quad\text{for every }T,\qquad \delta\ge0,
$$
replace $a_0$ in that proof by $a+pu+\delta(4u+3v+6t)$.
Consequently a witness multiplier $w$ in the four-stage inequality
decreases its right side by $nw\delta(4u+3v+6t)$ compared with the
same line without the triangle credit. The coefficient of the
remaining witness allowance must still be nonnegative. The coloring
hypothesis for the full graph also remains necessary.

[Exact calculation](reserved_codegree.py). Take witness record 3,
numbered from zero, in the order-60 archive. For orders 56 through 59
and width 38 the checker proves the displayed inequality on all 2,395
types with $\delta=19/50000$. The supporting line without the triangle
credit is tight at both $E=0$ and $E=\binom n2$, so no other affine
minorant using just this edge count improves it anywhere in between.
At $(t,v,u)=(0,16,84)$ the additional witness credit is
$384\delta=456/3125$. This is a gain in one bound on the common
witness count. No exclusion in the transfer result relies on this gain.

## Two pivots at the lower end

Here the state variables and matching lower bound $M(h,q,D,E)$ are those
of [the simultaneous reservation proof](SIMULTANEOUS.md). This argument
works for adjacent and nonadjacent pivots and allows a perfect matching
in the first neighborhood. It uses no classification of graphs of order
18 or larger.

Let $d$ be a candidate minimum degree and $x$ a vertex of degree $h$.
Write $H=N(x)$ and $O=V\setminus(H\cup\{x\})$. Put $o=|O|$, $A=e(H)$,
$Z=e(O)$ and $X=e-h-A-Z$. Fix $x$ on the first side of a cut. Choose
$i$ vertices uniformly in $H$ and $j$ independently in $O$ for the
second side. For every such choice of sizes the expected cut gives
$$
 i+\frac{2i(h-i)}{h(h-1)}A+\frac{2j(o-j)}{o(o-1)}Z
   +\frac{i(o-j)+j(h-i)}{ho}X\le e-B.
$$
A term with zero denominator vanishes. For fixed $A$ this gives an
integer interval for $Z$. Intersect with $A+Z\ge B$, the fixed-set
bounds, the elementary edge capacities, and
$2A+X\ge h(d-1)$, $2Z+X\ge od$. Discard a degree when the minimum $A$
already forces more matching edges than the single-pivot induction allows.

Take a second pivot of degree $y$. Let $a$ indicate adjacency to $x$
and $c$ count common neighbors. Then
$\max(0,h+y-n+2-2a)\le c\le\min(h,y)-a$.
Reserve the triangle through the pivots and one common neighbor if
$a=1$ and $c>0$. Let $p$ indicate this event. There remain $h-a-p$
available neighbors at the first pivot. Deleting the second pivot
loses $ac$ edges in $H$. Deleting the chosen common neighbor costs
at most another $p(h-2)$ edges. Put $L(h)=ac+p(h-2)$.

For each of the following matching bounds on $z$ vertices after $q$
prior matchings, use minimum degree $(d+z-n-q)_+$ in $M$.

* In either order, choose bases at the first pivot, then at the second.
  For a pivot of degree $h$ the edge lower bound is
  $\min A-L(h)-q\lfloor(c-p)/2\rfloor$, with $q=0,1$ respectively.
  A prior matching can remove bases only on the $c-p$ shared vertices.
* Alternatively keep the second matching entirely in $O$. It has
  $z=y-a-c$ available vertices. Among the $\binom o2-Z$ missing
  pairs of $O$, at least $(1-a)(o-1-z)$ are incident with the second
  pivot and therefore irrelevant. Use the edge lower bound
  $\binom z2-\binom o2+Z+(1-a)(o-1-z)$. Add the first matching bound
  with $A-L(h)$ edges. Minimize the **sum** over the allowed cells
  $(A,Z)$, taking the lowest $Z$ for each $A$. Repeat in the other order.

Use the largest of these four guarantees. For every $j$ up to this
number, removing both pivots and $j$ bases leaves a necessary child
$$
 \left(n-2,e-h-y+a-j,s-p-j,B-C-j,
 \big[d-1-\mathbf1_{c>0}-\min(j,1+\mathbf1_{c>p})\big]_+\right).
$$
Here $C=\lfloor(h+y)/2\rfloor-1$ for adjacent pivots, by placing
them opposite in the cheaper orientation. Otherwise
$C=\lfloor h/2\rfloor+\lfloor y/2\rfloor$ by placing each separately.
A remaining vertex loses two spokes only if it was common. It loses
two bases only if it was common and still available after the triangle
reservation. The child packing extends by $p+j$ triangles since all
chosen bases and spokes are disjoint as edge resources.

For each degree $h$ retain the other degrees compatible with at least
one common-neighbor count for each adjacency choice. The $h$ neighbor
degrees and $o$ other degrees must sum to $2e-h$. Their separate sums
are $e+A-Z$ and $e-h-A+Z$. Test the total by integer subset sums with
repetition, and the separate sums against the smallest and largest
compatible degrees for the same cell. Iterate deletions until stable.
All tests are necessary for an actual graph, so losing $d$ excludes
that candidate minimum.

| Order | Packing number | Edges excluded | Minimum degrees entering the test |
|---:|---:|---:|:---|
| 18 | 21 | 113 | 8 |
| 19 | 26 | 113 | 8 |
| 19 | 26 | 114 | 8, 9, 10 |
| 19 | 26 | 130 | 12 |
| 20 | 32 | 139 | 12 |

These five exclusions go beyond the preceding simultaneous test. Other
edge counts in each of the three packing ranges still require work.

## Reproduction

Use Python 3.11 or later and NumPy. Run from the directory containing
these scripts in the public repository. For the linked stages use a
separate checkout of the public repository at
`656582c0f430bd9510fd3093eb00e67e5d972cd3`. The commands below call
that checkout `/path/to/finite`. Its archived modules, movement prices
and order-60 archive are inputs to the verification. Keep the directory
layout intact. The lower-order check instead imports the preceding
simultaneous-reservation files in this directory.

```sh
base=/path/to/finite/ongoing-research/linked-stages
python -B transfer59.py "$base"
python -B audit_projection.py "$base"
python -B reserved_codegree.py "$base"
python -B pivot_reserve.py
```

The [transfer output](transfer59-replay.txt) gives the zero-based record
index and the price increment per side in its first two columns. The
[codegree output](codegree-replay.txt) gives the supporting lines.
The [pivot output](pivot-replay.txt) records the minimum degrees.
These are written deductions and exact checks. There is no Lean
formalization of this step.
