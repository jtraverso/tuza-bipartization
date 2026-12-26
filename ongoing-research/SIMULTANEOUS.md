# Reserving two neighborhood matchings in the same induction

Let $J$ be a finite simple graph with $n$ vertices, $e$ edges, maximum
edge-disjoint triangle packing size $r$, and minimum internal edge count
$b(J)$ over all cuts. We study the implication
$$
  2(e-r)>\binom n2\quad\Longrightarrow\quad b(J)\le 2r.
$$

**Result.** The same induction excludes all seven remaining degree
profiles at $(n,r)=(17,17)$ and all three at $(19,28)$. In particular,
the implication holds at order 19 for every $r\ge28$ by the
[previous degree bounds](DEGREE-BARRIERS.md). The argument also treats
parts of the adjacent packing ranges. It uses the earlier results through
order 16. It does not use the 698 assertions of the
[separate proof for all of order 17](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/ORDEN17.md).

## What survives the first reservation

A state $(n,e,s,B,L)$ requests a graph of order $n$ with exactly $e$
edges, packing number at most $s$, internal cost at least $B$, and
minimum degree at least $L$. At the root take $s=r$, $B=2r+1$, $L=0$.
Fix a candidate actual minimum degree $d$ and put $K=e-B$. Every cut
crosses at most $K$ edges. Write $F(z)$ for the
[fixed-set lower bound](DEGREE-BARRIERS.md#a-cut-with-one-set-fixed)
on the number of edges induced by **any** $z$ vertices, using these
values of $n,e,B,d$.

**Lemma.** Take an induced graph on $h$ vertices and remove the
restrictions of at most $q$ matchings of $J$. Suppose the resulting
graph $H$ has at least $E$ edges and minimum degree at least $D$.
If its matching number is at most $k<\lfloor h/2\rfloor$, there are
$t\in[0,k]$ and $h-2k+t$ positive odd integers $v_i$ summing to $h-t$
such that
$$
 D\le t+\min_i v_i-1,\qquad
 E\le \binom t2+t(h-t)+\sum_i\binom{v_i}2.
$$
Let $P(z)$ be the sum of the $z$ smallest entries of the multiset
union of the lists $(0,1,\ldots,v_i-1)$. Then
$$
 F(z)\le P(z)+q\lfloor z/2\rfloor
 \quad (1\le z\le h-t). \tag{1}
$$

**Proof.** By [Tutte–Berge](https://users.eecs.northwestern.edu/~nickle/combOpt/lec2.pdf)
one can remove $t$ vertices leaving at least $h-2k+t$ odd components.
Merge even components into an odd one and then merge triples of odd
groups to reach the required count. Parity permits this, and the total
size implies $t\le k$. Different groups have no edges between them in
$H$, giving the first two bounds. For $z$ vertices taken from the groups,
the minimum of $\sum_i\binom{x_i}2$ over their occupancies is $P(z)$
by increasing marginal costs. On a minimizing set the original graph
has at most $P(z)$ surviving edges and at most $\lfloor z/2\rfloor$
more per removed matching. This proves (1). $\square$

Write $M(h,q,D,E)$ for the first $k$ whose tests admit a partition,
or $\lfloor h/2\rfloor$ if none does. This is a lower bound on the
matching number. The important feature of (1) is that the second
reservation can be justified **after any choice of the first**. A
six-set loses at most three edges even if the first matching has
many more edges.

## The recursion

For a vertex of degree $u$, cutting its neighborhood from the rest
gives at least $B-\binom{n-1-u}2$ edges in that neighborhood, since
the vertex is isolated on its own side. The internal minimum degree
is at least $d+u-n$. Thus its matching number is at least
$$
 A(u)=M\left(u,0,(d+u-n)_+,B-\binom{n-1-u}2\right).
$$
For each $j$ up to the actual matching number, remove the vertex and
$j$ matching edges. The required child is
$$
 (n-1,e-u-j,s-j,B-\lfloor u/2\rfloor-j+\epsilon,
        (d-1-\mathbf1_{j>0})_+), \tag{2}
$$
where $\epsilon=1$ if $u=2j$ and $j$ is odd, and zero otherwise.
In the exceptional case either the neighborhood splits unevenly or
a restored base crosses. This is the
[single-vertex extension](DEGREE-BARRIERS.md#keeping-the-degree-information-in-the-induction).
The first impossible child yields the upper bound $U(u)=j-1$.
If none fails use $U(u)=\lfloor u/2\rfloor$.

Discard degrees with $A(u)>U(u)$. Degree $d$ must remain, and $2e-d$
must be a sum of $n-1$ remaining degrees with repetitions. We also
use $u\le\min(n-1,2e-(n-1)d)$. The following additional tests are
used for $d\ge2$.

### Two adjacent vertices

Fix a vertex $x$ of degree $d$. Try each remaining degree $y$ for a
neighbor $v$ of $x$. Write $S=d+y$.

* If $x,v$ have no common neighbor, then $S\le n$. The two available
  sets $N(x)-v$ and $N(v)-x$ are disjoint. In either neighborhood
  the opposite vertex was isolated, so the matching guarantee for
  a pivot of degree $u$ is
  $M(u-1,0,(d+u-n)_+,B-\binom{n-1-u}2)$. Add these guarantees
  for $u=d,y$ and set $p=0$.
* Otherwise reserve a triangle $xvw$ and set $p=1$. For each apex
  there are $u-2$ remaining neighbors. If we have already reserved
  $q$ matchings at other apices, use
  $R(u,q)=M(u-2,q,(d+u-n-2-q)_+,0)$.
  Two neighbors have been removed and each earlier matching costs
  at most one degree per vertex. Apply (1) in both orders to obtain
  the guarantee
  $$
     \max\{R(d,0)+R(y,1),R(y,0)+R(d,1)\}.
  $$
  Spokes at different apices are distinct. The later matching
  avoids all earlier bases, even if it uses some of their vertices.

For each $j$ from zero through the relevant guarantee, retain any
$j$ bases. The state
$$
 (n-2,e-S+1-j,s-p-j,B-\lfloor S/2\rfloor+1-j,
                 (d-2-\min(2,j))_+) \tag{3}
$$
must be possible. Every packing of the child extends by $p+j$
triangles. Restoring the bases costs at most $j$. Put $x,v$ on
opposite sides in the cheaper orientation to pay at most
$\lfloor(S-2)/2\rfloor$ additional internal edges. A remaining
vertex loses at most two spokes and at most one base per apex.
These are the [simultaneous reservation inequalities](COMPLEMENT-BLOCKS.md).
A degree $y$ survives if **some** admissible common-neighbor case
passes **all** its child tests.

### Propagating the degree bound

If no neighbor degree survives, discard this minimum degree. Otherwise
let $g$ be the least surviving neighbor degree. This conclusion holds
for **every** degree-$d$ vertex. Cutting $N(x)$ from its complement
now gives
$$
 e(N(x))\ge\max\left\{B-\binom{n-1-d}2,\left\lceil(dg-K)/2\right\rceil\right\}.
$$
Its minimum internal degree is at least $(d+g-n)_+$. Use these
stronger inputs in the lemma and compare again with $U(d)$.

If $g>d$, all vertices of degree $d$ are independent. In
$S=V\setminus N(x)$, of size $m=n-d$, let $a\ge1$ count them and
let $c$ count vertices of degree at least $g$. The degree sum in
$S$ is at least $P=ad+(m-a-c)(d+1)+cg$. The vertex $x$ is isolated
in $S$, and the other $a-1$ minimum-degree vertices can meet only
the $c$ high-degree vertices. Thus
$$
 F(a)=0,\qquad P+dg\le2e,\qquad
 P-2\left(\binom{m-a}2+(a-1)c\right)\le K. \tag{4}
$$
If no such counts exist, discard $d$.

The [verifier](simultaneous_reserve.py) starts each state with the
[degree test](DEGREE-BARRIERS.md) and stops there for $n\le14$ or
$B\le0$. For larger states it tries every possible minimum degree
from $\max(L,e-\operatorname{cap}(n-1,s))$ to $\lfloor2e/n\rfloor$.
The lower bound follows by deleting a minimum-degree vertex. At
$d<2$ it skips the pair tests. All calls in (2) and (3) decrease the
order. No inference uses the conclusion at an unresolved smaller order.

### Example at order 19

At $r=28$, $127\le e\le129$, the inherited pivot test leaves minimum
degrees ten and twelve. Consider degree twelve. Here $F(6)\ge5$.
If a neighbor has degree twelve or thirteen, first reserve a common
triangle. The available sets have sizes ten or eleven. Even after one
matching has been removed their internal minimum degrees are at least
two or three respectively. If four disjoint edges are unavailable,
the only possible odd group sizes allowed by these degree bounds are
$(1,1,1,1,1,3)$ or seven singletons at size ten, and eight singletons
at size eleven. Each would give six vertices with no surviving edge
between them. Restoring the earlier matching gives at most three
edges on those six vertices, contradicting $F(6)\ge5$. Hence both
apices can reserve four bases each. This is the loss term in (1)
in the case $q=1$. Eight bases with the common triangle fail (3).

## Results of the recursion and a second cut

The inputs below are the [retained degree profiles](degree-barriers-replay.txt).
All entries in the last two columns are edge counts.

| $n$ | $r$ | Input count | After (1)–(4) | After the complement cuts below |
|---:|---:|---:|:---|:---|
| 17 | 17 | 7 | none | none |
| 18 | 22 | 13 | 99, 100, 101, 107, 109, 110 | 107, 109, 110 |
| 19 | 28 | 7 | none | none |
| 19 | 27 | 16 | 119, 128, 129 | 128, 129 |
| 20 | 33 | 10 | 146, 147 | none |

The first two tests exclude 48 of 53 input pairs. Four exclusions at $(19,28)$
were already covered by [complement blocks](COMPLEMENT-BLOCKS.md), and
the separate order-17 search covers the entire first row. The counts
measure the scope of this argument. A retained pair need not be realizable.

For the six additional exclusions use the two cut distributions and
the missing-edge, degree and subset-sum tests in
[the complement matching rule](COMPLEMENT-BLOCKS.md#a-cut-from-a-matching-of-nonedges).
Write $a$ for the maximum matching size in the complement and
$\ell=n-2a$. The table gives a lower bound $d_0$ on the minimum degree
from the pivot test and (1)–(4), and a threshold $k$. For $a<k$
we test the odd groups, writing $t$ for the number removed. For
$a\ge k$ we use the balanced cut on $n-a$ blocks and then the cuts
choosing a fixed number of pairs and singletons. The variable $w$
counts edges from the $\ell$ singletons to the paired vertices.

| $n$ | $e$ | $d_0$ | $k$ | Groups still possible below $k$ | $(a,w)$ still possible at or above $k$ |
|---:|---:|---:|---:|:---|:---|
| 18 | 99 | 8 | 6 | none | none |
| 18 | 100 | 8 | 7 | $t=6$, twelve singletons | none |
| 18 | 101 | 10 | 8 | $t=0$, sizes $1,1,1,15$ | none |
| 19 | 119 | 6 | 5 | none | none |
| 20 | 146 | 12 | 7 | none | none |
| 20 | 147 | 12 | 7 | none | $(7,72)$ |

At 100 edges a 12-clique packs 20 triangles by the
[clique witnesses](testigos20.json). The other six vertices span at
least $6\cdot8-(100-66)=14$ edges, exceeding the [capacity](ventana20.py)
of 12 edges for packing number at most two.

At 101 edges the three singleton groups are universal vertices of
$J$. Testing $k=7$ gives no exceptional partition, so the remaining
15 vertices admit seven nonedge pairs and one singleton. Put the three
universal vertices together. Choose six of the eight blocks uniformly
for the other side. The expected cut is
$45\cdot6/8+53\cdot24/56>56=K$.

### Equality at 147 edges

There are seven pairs, six singletons forming a clique, 72 edges
joining the two classes, and 60 edges between pairs. Selecting three
pairs and four singletons uniformly for one side gives expected cut
80. Selecting two pairs and all six singletons also gives 80. Since
$K=80$, **every** cut in each of these two families has size 80.

For two singletons let $z_i$ be the difference of their numbers of
neighbors in pair $i$. Swapping them in the first family yields
$2\sum_{i\in T}z_i=\sum_i z_i$ for every three-subset $T$ of the
seven pairs. Exchanging one index shows that all $z_i$ are equal.
Since $2\cdot3\ne7$, all are zero. The total $x_i$ from pair $i$
to the six singletons therefore belongs to $\{0,6,12\}$.
As $\sum_i x_i=72$, at least five pairs have $x_i=12$.

Write $w_{ij}$ for the number of edges between pairs $i,j$ and
$q_i=\sum_{j\ne i}w_{ij}$. The second family gives
$$
 72-x_i-x_j+q_i+q_j-2w_{ij}=80.
$$
Summing over the six partners of $i$, using $\sum q_i=120$,
gives $3q_i=5x_i$. For two pairs with $x_i=x_j=12$ the equality
therefore forces $w_{ij}=4$. Five such pairs together with the
singletons induce $K_{16}$ minus five disjoint edges.

The [37-triangle packing of $K_{16}$](testigos20.json) leaves nine
edges. Every vertex of the leave has odd degree and the degree sum is
18, so one vertex has degree three and the others have degree one.
The six edges avoiding the degree-three vertex are disjoint. Relabel
the packing to put the five missing edges among these six. This gives
37 triangles where only 33 were allowed, a contradiction.

## Using the vertices outside the closed neighborhood

The last five profiles admit a different choice of the second matching.
Here the two sets of bases are disjoint by construction. The argument
works at any order when (2) gives $k=U(d)<\lfloor d/2\rfloor$.

Let $A=N(x)$, $O=V\setminus(A\cup\{x\})$, and $o=|O|$. By cutting
$A$ from the rest,
$
 e(A)+e(O)\ge B,\qquad e(A)\ge A_0=B-\binom o2.
$
Apply the odd grouping of the lemma to $A$ with matching cap $k$.
A grouping with $t$ removed vertices and sizes $v_i$ permits at most
$U=\binom t2+t(d-t)+\sum_i\binom{v_i}2$ edges in $A$. In particular,
$O$ is missing at most
$
 H=\binom o2-B+U
$
edges. Discard groupings that fail the minimum degree or edge bound
in the lemma. The singleton groups form an independent set, so
$F$ must vanish at their count.

Take a vertex $v$ of a smallest group. Let $i$ be its degree in $A$
and $y$ its total degree. Necessarily
$
 (2d-n)_+\le i\le t+\min_j v_j-1,\qquad
 d\le y\le\min(n-1,1+i+o).
$
Test $y$ by (2). If $i>0$, choose a neighbor $w$ of $v$ within $A$
and reserve $xvw$, putting $p=1$. If $i=0$, put $p=0$.
The available set for $x$ has size $d-1-p$. Removing $v$ and, when
needed, $w$ costs at most $p(i+d-2)$ edges in $A$, since the edge
$vw$ counts only once. At $v$ restrict the second reservation to its
$h=y-1-i$ neighbors in $O$. Together the two matchings supply at least
$
 M(d-1-p,0,0,A_0-p(i+d-2))+
 M(h,0,0,\tbinom h2-H)
$
bases. The first uses only edges in $A$, the second only edges in $O$.
Apply (3) for every count up to this sum.

| $n$ | $r$ | $e$ | Minimum degree $d$ | $k$ | Pair tests after preliminary exclusions |
|---:|---:|---:|---:|---:|---:|
| 18 | 22 | 107 | 10 | 4 | 4 |
| 18 | 22 | 109 | 8 | 2 | 16 |
| 18 | 22 | 110 | 8 | 2 | 16 |
| 19 | 27 | 128 | 8 | 2 | 22 |
| 19 | 27 | 128 | 10 | 4 | 14 |
| 19 | 27 | 129 | 10 | 4 | 14 |

For example, at $n=19,r=27,d=10$ the eight vertices of $O$ span
at least $55-30=25$ edges. The smallest group gives $1\le i\le4$.
After the common triangle is reserved the remaining eight vertices
in $A$ span at least $27-(4+10-2)=15$ edges, enough for three disjoint
edges. For $y=12$ at least seven vertices of $O$ are available, with
at most three missing edges among them. They supply three more bases.
No base conflict needs to be repaired. The [outside reservation check](outside_reserve.py)
tests all the alternatives in the table. Its [replay](outside-replay.txt)
excludes all five profiles.

Thus all 53 selected pairs are covered. Combined with the earlier
upper ranges this gives $r\ge22$ at 18, $r\ge27$ at 19 and $r\ge33$
at 20. The general sufficient order 60 and the full order-17 result
come from the [finite-range research branch](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/README.md).
The interval from 18 through 59 remains open in general.

## Reproduction

~~~console
python -B simultaneous_reserve.py
python -B audit_simultaneous.py
python -B simultaneous_cuts.py
python -B outside_reserve.py
~~~

The [first replay](simultaneous-replay.txt) records all five layers.
The [alternate check](audit_simultaneous.py) uses the second inherited
state recursion, a different enumeration of odd groups, and dynamic
programming over occupancies in (1). It shares the new recursion and
the historical inputs. The [complement checker](simultaneous_cuts.py)
replays the minimum-degree exclusions and the two numerical alternatives
in the [second table](simultaneous-cuts-replay.txt). The equality
argument is a written proof. These checks do not enumerate graphs of
orders 17–20 or constitute a Lean formalization.
