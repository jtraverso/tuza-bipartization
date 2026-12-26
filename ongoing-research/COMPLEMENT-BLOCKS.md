# Complement matchings and simultaneous triangle reservations

Write $e=e(J)$, $r=\nu_3(J)$, and let $b(J)$ be the minimum number
of internal edges of a cut of an $n$-vertex simple graph $J$.

**Proposition.** If $2(e-r)>\binom n2$, then $b(J)\le 2r$ in the
following ranges. The third column lists the additional profiles
proved here, at the packing size in the second column.

| Order | Packing sizes covered | Additional edge counts | Profiles left in the degree test |
|---:|:---|:---|---:|
| 17 | $r\ge18$ | 87–92 | 99 |
| 18 | $r\ge23$ | 101–108 | 210 |
| 19 | $r=28$ with $e\le126$, or $r\ge29$ | 123–126 | 322 |
| 20 | $r\ge34$ | 147–148 | 425 |

These are counts of pairs $(r,e)$ relative to the
[degree test](DEGREE-BARRIERS.md), including its separate proof for
$r=19$ at order 17. Other arguments can overlap this list. The
remaining pairs need not occur. At 17 the next layer is $r=17$ with
$e\in\{86,87,88,89,90,91,93\}$. At 19 the test still leaves
$e=127,128,129$ for $r=28$.

## Two rules for arbitrary orders

Suppose that $b(J)\ge B=2r+1$. Write $K=e-B$ for the resulting upper
bound on every cut size and $\delta$ for the minimum degree.

### A cut from a matching of nonedges

Take a maximum matching of size $a$ in the complement. Regard its
pairs and the $\ell=n-2a$ unmatched vertices as $h=n-a$ independent
blocks, counting each unmatched vertex separately. Choose a uniformly
random set of $\lfloor h/2\rfloor$ blocks for one side. For $h\ge2$,
every edge has the same crossing probability, so
$$
 e\lfloor h^2/4\rfloor\le K\binom h2. \tag{1}
$$

A second distribution retains the difference between pairs and
singletons. The unmatched vertices form a clique in $J$. Write $w$
for the number of edges from this clique to the paired vertices.
Independently choose $t$ of the $a$ pairs and $u$ of the $\ell$
singletons for the first side, uniformly at fixed sizes. For $a\ge2$
and $\ell>0$,
$$
 \frac{2t(a-t)}{a(a-1)}\left(e-\binom{\ell}2-w\right)
 +\frac{t(\ell-u)+(a-t)u}{a\ell}w+u(\ell-u)\le K. \tag{2}
$$
The three terms count edges between pairs, edges joining the two
classes, and edges of the clique. The same integer $w$ must work for
**every** choice of $(t,u)$. We use the full interval
$0\le w\le e-\binom{\ell}2$.

To force a matching of size at least $k$, suppose there is none.
By [Tutte–Berge](https://users.eecs.northwestern.edu/~nickle/combOpt/lec2.pdf),
after deleting $t<k$ vertices of the complement there are at least
$n-2k+2+t$ odd components. Merge even components into an odd one,
then merge triples of odd groups until exactly $n-2k+2+t$ remain.
Parity permits this. Their positive odd sizes $v_i$ sum to $n-t$.
All edges between groups are present in $J$. For any degree lower
bound $d\le\delta$ put $D=n-1-d$. Necessarily
$$
\begin{aligned}
\binom n2-e&\le tD+\sum_i\min\{\tbinom{v_i}2,\lfloor v_iD/2\rfloor\},\\
2e-nd&\ge\sum_i v_i(n-t-v_i-d)_+,\\
2K&\ge 2x(n-t-x)+td-\tbinom t2
\quad\text{for every subset sum }x\text{ of the }v_i.
\end{aligned}\tag{3}
$$
These count missing edges, excess degrees, and a cut separating whole
groups. In the cut, put the deleted vertices on independent random
sides. At least $td-\binom t2$ edges meet those vertices.

### Reserving triangles at several vertices

Fix a set $X$ of $t$ vertices of degree sum $D$, inducing $m$ edges.
Fix a cut of $X$ crossing $C$ of them. Reserve an edge-disjoint
family containing $p$ triangles using at least two vertices of $X$
and $j$ triangles using exactly one. Remove $X$ and the $j$ distinct
bases of the latter triangles. The child must admit the state
$$
 \left(n-t,\ e-D+m-j,\ r-p-j,\ B-\lfloor D/2\rfloor+C-j,\
 \max(0,\delta-t-\min(t,j))\right). \tag{4}
$$
The entries mean order, exact edge count, upper bound on packing,
lower bound on internal cost, and lower bound on minimum degree.
Every child packing extends by the reservations. Restore the $j$
bases, then use the cheaper orientation of the fixed cut of $X$.
The added internal cost is at most
$j+m-C+\lfloor(D-2m)/2\rfloor$. Each remaining vertex loses at most
$t$ edges into $X$ and at most one base per apex, proving (4).

We use [the earlier state recursion](DEGREE-BARRIERS.md#keeping-the-degree-information-in-the-induction)
to exclude the indicated children. For adjacent pivots $x,y$ take
$t=2,m=C=1$ and denote a reservation by $(D,p,j)$. When $p=1$,
first use $xyz$ for a common neighbor $z$. At each apex the available
set then has size equal to its degree minus two. Matchings at different
apices may share vertices but must avoid previously reserved bases.
Write $F(h)$ for the lower bound on edges in every $h$-set from
[the fixed-set cut](DEGREE-BARRIERS.md#a-cut-with-one-set-fixed).
A graph with no two disjoint edges is a star, a triangle, or a
subgraph of one of these, as is seen by fixing two incident edges.

## Ten profiles by the complement rule

The minimum-degree pivot test gives the following lower bounds $d$.
The table gives $k$ for the two alternatives $a\ge k$ and $a<k$.

| $n$ | $r$ | $e$ in order | $d$ in order | $k$ in order |
|---:|---:|:---|:---|:---|
| 18 | 23 | 101, 102, 103, 104 | 8, 9, 10, 11 | 4, 6, 6, 8 |
| 19 | 28 | 123, 124, 125, 126 | 10, 11, 10, 10 | 5, 7, 7, 7 |
| 20 | 34 | 147, 148 | 12, 13 | 4, 6 |

For $a\ge k$, (1) fails except at $n=19,e=126$ for $a=7,8$.
For $a=7$, (2) with $(3,3)$ forces $w\ge58$ and $(2,5)$ forces
$w\le57$. For $a=8$, $(4,1)$ forces $w\ge46$ and $(3,3)$ forces
$w\le34$.

For $a<k$, enumerating the odd sizes in (3) leaves only $n=19$,
$e=125,126$, $t=6$ and thirteen singleton groups. The resulting
13-clique packs 26 triangles by the [explicit witnesses](testigos20.json).
Its six remaining vertices span at most 12 edges by the
[inherited capacity bound](ventana20.py) for two triangles. They
span at least $60-(e-78)$ edges by summing their degrees. Thus
$e=126$, they span exactly 12 edges, and all six have degree ten.
Choose an adjacent pair among them. They have a common neighbor
since $20>19$. After reserving this triangle, both available eight-sets
span at least ten edges by $F(8)$. Choose two disjoint edges in the
first, then one unused edge in the second. The child for $(20,1,3)$
is excluded by (4).

## Six profiles at order 17 and the other four at order 18

The following lists include every minimum degree left by the
single-pivot test. Only the displayed packing sizes are under consideration.

| $n$ | $r$ | $e$ | Candidate minimum degrees |
|---:|---:|:---|:---|
| 17 | 18 | 87 | 6, 8, 9, 10 |
| 17 | 18 | 88 | 6, 8, 10 |
| 17 | 18 | 89, 92 | 6, 8 |
| 17 | 18 | 90, 91 | 8 |
| 18 | 23 | 105, 106 | 6 |
| 18 | 23 | 107 | 6, 8 |
| 18 | 23 | 108 | 9 |

For a vertex $x$ of degree $d$, its neighborhood $A$ spans at least
$B-\binom{n-1-d}2$ edges. Indeed, cut $A$ from the rest, where $x$
is isolated. We also use odd groups as in (3) **in the neighborhood
itself** if it has no matching of size $k$. The same grouping on
$d$ vertices gives the bounds
$$
 e(A)\le\binom t2+t(d-t)+\sum_i\binom{v_i}2,\qquad
 \delta(J[A])\le t+\min_i v_i-1. \tag{5}
$$
Here no edges run between groups.

### Minimum degree six at either order

Every degree-six vertex $x$ has an independent neighborhood, since
(4) excludes even one reserved triangle there. The pivot test forbids
degree seven. Two adjacent degree-six vertices would have disjoint
independent neighborhoods. Place them on opposite sides and distribute
the other $n-12$ vertices independently. Each of these misses both
pivots, so the expected internal cost is at most
$(10(n-12)+\binom{n-12}2)/2<B$.

Consequently all six neighbors have degree at least eight. Keep them
together, place $x$ opposite them and put $t=n-10$ of the $m=n-7$
remaining vertices with $x$, uniformly. At least $c=42$ edges run
from the six neighbors to those $m$ vertices. For every possible
count $c\ge42$ the expected cut
$$
 6+\frac{tc}m+\frac{2t(m-t)}{m(m-1)}(e-6-c)
$$
exceeds $K$.

### Order 17, minimum degree eight

Fix a vertex $x$ of degree eight. Its neighborhood $A$ spans at least
nine edges. Applying (4) at $x$ rules out a matching of size four
for $e=87,88$, and of size three for $89\le e\le92$.

We claim that every neighbor $y$ has degree at least eleven. If
$d(y)=8$ or $9$ and there is no common neighbor, the two neighborhoods
after removing the opposite apex are disjoint. They span at least
nine and nine edges respectively, with the second bound improving
to 16 at degree nine. Each contains two disjoint edges. This gives
the excluded reservations $(16,0,4)$ or $(17,0,4)$.

If there is a common neighbor, use it first. For degree eight,
$(16,1,0)$ suffices. For degree nine use $(17,1,1)$ since $F(7)\ge3$.
At degree ten a common neighbor is automatic. For $e=87,88$ we
have $F(6)\ge2,F(7)\ge5,F(8)\ge8$. Choose one edge on the remaining
six neighbors of $x$, then two disjoint edges on the remaining
eight neighbors of $y$, avoiding the first base. Indeed, after its
deletion at least seven edges remain, and every seven-set still
spans an edge, ruling out a star. This gives $(18,1,3)$.
For $89\le e\le92$, $F(7)\ge3,F(8)\ge6$, so already two disjoint
edges at $y$ give $(18,1,2)$. Each listed child fails (4).

Now $2e(A)\ge88-K$ by cutting $A$ from its complement, and every
vertex of $A$ has at least two neighbors there. For $e=87,88$
this requires at least 19 edges, whereas (5) with $k=4$ and internal
minimum degree two permits at most 18. For the larger edge counts
we need at least 17 edges, whereas (5) with $k=3$ permits at most 13.

### Order 17, minimum degree nine or ten

For minimum degree nine we have $e=87$. Some degree-nine vertex
has a neighbor of degree nine or ten. Otherwise the degree-nine
vertices are independent, hence at most four in number by $F(5)>0$,
and at least nine other vertices have degree at least eleven.
The degree sum is then at least $170-4+9>174$. For such an adjacent
pair take a common neighbor. Both available sets have size at least
seven. Since $F(7)\ge8$ and $F(6)\ge4$, even deleting two edges
leaves two disjoint edges on any seven vertices. Choose two bases
at each apex in turn. This gives $(18,1,4)$ or $(19,1,4)$, both excluded.

For minimum degree ten, at least eleven vertices have degree ten
because $2e-170\le6$. They contain a triangle $X$. Otherwise each
has at most four neighbors among them by $F(5)>0$, and the cut
separating these vertices crosses at least $11\cdot6>K$ edges.
Each pair in $X$ has at least two common neighbors outside $X$,
since the two outside neighborhoods have size eight in a set of
fourteen. The three lists of common neighbors together have at least
three elements. Otherwise the 24 outside incidences would number at
most $2\cdot3+12=18$. Hall's condition gives three distinct witnesses.
Reserve the three corresponding triangles, one per edge of $X$.
At each apex six unused neighbors remain outside $X$, spanning at
least six edges by $F(6)$. Choose a different base for each apex.
This gives $(t,D,m,C,p,j)=(3,30,3,2,3,3)$ in (4), another excluded
child. This finishes all six profiles at 17.

### Order 18, minimum degree eight or nine

At $e=107$ and minimum degree eight, take a degree-eight vertex $x$.
Its neighborhood $A$ spans at least eleven edges and cannot contain
four disjoint edges by (4). The pivot test rules out degree nine.
For a neighbor $y$ of degree eight, ten or eleven sharing a common
neighbor with $x$, use $(16,1,0)$, $(18,1,1)$ or $(19,1,2)$.
Here $F(8)\ge6$ and $F(9)\ge9$ give the required bases.

Without a common neighbor, degree eleven is impossible. At degree
eight take two disjoint edges in $A$ for $(16,0,2)$. At degree ten
the nine neighbors of $y$ other than $x$ are disjoint from $A$.
They span at least $47-\binom72=26$ edges by the neighborhood cut
at $y$. By (5) they contain four disjoint edges. One more base in
$A$ gives $(18,0,5)$. All five reservations are excluded by (4).

Thus every neighbor of $x$ has degree at least twelve. Consequently
$e(A)\ge(96-60)/2=18$ and the internal minimum degree is at least
two. Formula (5) with $k=4$ leaves only three deleted vertices and
five singleton groups. The five form an independent set whose cut
crosses at least 60 edges. Moving one of the three deleted vertices
to their side increases the cut by at least $12-2\cdot5=2$, exceeding
$K=60$.

Finally at $e=108$ take a degree-nine vertex. Its neighborhood spans
at least 19 edges but cannot have a matching of size four by (4).
Formula (5) permits either three deleted vertices and six singletons
or no deleted vertices and groups of sizes $1,1,7$. The first case
contradicts $F(6)\ge2$. In the second case a singleton is isolated
within the neighborhood, so it has degree exactly nine and sees all
eight vertices outside the closed neighborhood. Those eight span
at least $47-\binom72=26$ edges since the original neighborhood spans
at most 21. They have a matching of size four by (5), contradicting
the same single-pivot bound at the singleton. This proves the proposition.

## Reproduction and scope

Run the following commands with Python 3.10 or later in this directory.

~~~console
python -B complement_blocks.py
python -B complement_blocks.py --audit
~~~

The [verifier](complement_blocks.py) recomputes the input layers,
minimum-degree restrictions, matching barriers, cut comparisons and
child exclusions. The [recorded output](complement-blocks-replay.txt)
gives the candidate minimum degrees and, when used, $k$ from (3).
Audit mode uses the [second recursion](audit_degree_barriers.py),
a different enumeration of odd sizes and direct cut comparisons
for the induced-edge floors. Both runs share the profile argument
above and the [historical inputs](DEGREE-BARRIERS.md#input-bounds-and-exact-replay).
The choices of triangles and the cut arguments are written proofs.
This computation neither generates all graphs nor formalizes the
proof in Lean. The general sufficient order remains 74.
