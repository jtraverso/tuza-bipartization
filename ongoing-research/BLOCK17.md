# Reserving triangles across several pivots

Let $e$ be the number of edges of $J$, $r$ its triangle packing number, and $b(J)$ its minimum internal cut cost. We seek $b(J)\le 2r$ when $m=e-r>T_n=\lfloor n(n-1)/4\rfloor$. The reduction below applies at every order. Its concrete applications at 17 use previously proved bounds at 15. They require no new graph search.

## A block induction with a choice of matchings

Write $(h,E,s,B)$ for the assertion that every graph on $h$ vertices with $E$ edges and packing number at most $s$ has internal cost at most $B$. Let $X$ be a set of pivots and $Y$ the remaining vertices. Write $L$ for the number of edges meeting $X$, $D$ for the sum of degrees on $X$, and $C_X$ for the size of any cut of $J[X]$.

First fix $p$ edge-disjoint triangles with at least two vertices in $X$. For each pivot $x$ let $A_x$ be its neighbors in $Y$ on edges unused by this first reservation. Choose integers $k_x\ge0$. In some ordering of the pivots require that, after deleting any at most $\sum_{z<x}k_z$ edges of $Y$, the graph on $A_x$ still has a matching of size $k_x$. Put $j=\sum k_x$. It suffices to prove the child assertion
$$
 \left(|Y|,\ e-L-j,\ s-p-j,\ B-j-\lfloor D/2\rfloor+C_X\right)
$$
to obtain $(n,e,s,B)$ for this parent.

Indeed, inductively forbid the bases already selected on $Y$, and reserve the next matching with apex $x$. Different pivots cannot collide on spokes. The remaining graph on $Y$ loses exactly $j$ edges. Every packing there extends by $p+j$. Restore the $j$ bases at cost at most $j$ and use the cheaper of the two orientations of the specified cut on $X$. The latter costs at most
$$
 e(X)-C_X+\lfloor(D-2e(X))/2\rfloor=\lfloor D/2\rfloor-C_X.
$$
This proves the assertion. At a single pivot it gives the [one-pivot rule](RESERVES16.md). At any block size the child's edge count minus capacity is $e-s-L+p$, independent of $j$. Thus the first reservation increases the density surplus and the subsequent matchings let us choose among several bounds on the cut.

In particular a minimum-order counterexample cannot admit such a block with
$$
 L-p\le m-T_{|Y|}-1,\qquad 2p+j+C_X\ge\lfloor D/2\rfloor .
$$
These two conditions allow the induction to skip every order strictly between the child and the parent. When the second condition is short by $g$, a child bound $2(s-p-j)-g$ suffices. Such savings are essential at order 17.

### A local test independent of the graph catalog

Under $b>2r$, every cut crosses at most $K=e-2r-1$. If the minimum degree is $\delta$, every set of $t$ vertices spans at least
$$
 \left\lceil(t\delta-K)/2\right\rceil
$$
edges, by cutting it from its complement. This lower bound remains useful after earlier reservations, each of which can remove at most one of those edges. For example, if every seven vertices span at least three edges and $8\delta-K>10$, a set of eight vertices still contains two disjoint edges after any two deletions. Otherwise its edges form a star or a triangle. A star leaves a seven-set that had at most two edges before the deletions. In the triangle case the original eight-set had at most five edges, excluded whenever $8\delta-K>10$. We use this last numerical hypothesis below.

## Order 17

**Proposition.** Suppose $n=17$, $\delta\ge9$, and $e-r\ge69$. The following ranges satisfy $b\le2r$.

| $r$ | $e$ |
|---|---|
| 8 through 11 | $69+r\le e\le\min(84,2r+60)$ |
| 12 | $81\le e\le83$ |
| 13 | $82\le e\le85$ |
| 14 | $83\le e\le87$ |

Assume a counterexample. For $e\le81$, at least $170-2e\ge8$ vertices have degree nine. Two are adjacent, since otherwise their cut crosses at least 72 edges. For $82\le e\le85$ and $\delta=9$, a vertex of degree nine has a neighbor of degree at most ten. Otherwise the total degree excess over nine is at least 18, greater than $2e-153$. For $86\le e\le87$ and $\delta=9$ the analogous argument gives a neighbor of degree at most eleven. Finally if $\delta\ge10$, then $e\ge85$ and at least $187-2e\ge13$ vertices have degree ten, so two are adjacent.

Call the resulting edge $xy$ and put $D=d(x)+d(y)$. The pivots have at least $D-17\ge1$ common neighbors. Reserve a triangle $xyz$. Here $L=D-1$, $C_X=1$, $p=1$. The two available sets have sizes $d(x)-2,d(y)-2$, both at least seven. After reserving $j$ more triangles we need a bound on the child with
$$
 E=e-D+1-j,\qquad s'=r-1-j.
$$
A child cut of cost $B'$ gives parent cost at most $B'+j+\lfloor D/2\rfloor-1$.

**Eight through eleven.** Here $D\le19$, $K\le59$, and every seven vertices span at least two edges. Take one edge from each available set, keeping the bases distinct. With $j=2$ we have $5\le s'\le8$. Since $D=18$ at the lower endpoints and $D\le19$ thereafter, $E\ge53+s'$. Use the [capacities five through seven](CINCO16.md) and [capacity eight](OCHO16.md) to obtain $B'=2s'-4$. Restoration costs at most $2+8$, as required.

**Twelve.** Here $K\le58$, so every seven vertices span at least three edges. The neighborhood of $x$ contains a matching of size three. To see this, choose $x$ of degree nine as above. Its neighborhood has minimum degree at least one. If a maximum matching has at most two edges, at least five vertices are unmatched and independent. For each matched edge, either one endpoint has no unmatched neighbor or both have just the same single unmatched neighbor, by augmentation. The second possibility cannot hold for both matched edges, since all unmatched vertices have a neighbor. Take the unmatched vertices and one endpoint of each pair, preferring endpoints with no unmatched neighbor. This gives at least seven vertices spanning at most two edges, impossible.

Choose the common neighbor $z$ **after** finding this matching. If it covers $y$, take its partner. Otherwise take any common neighbor. Two disjoint pairs survive in the available set for $x$. The available set for $y$ has at least three edges, so one survives both deletions. Take $j=3$. Now $s'=8$ and $E\ge61$. The bound $B'=12$ gives cost at most $12+3+8=23$.

**Thirteen.** If $D\le19$, take $j=2$ as above, giving $s'=10$ and $E\ge62$. Use the [capacity-ten bound](LAYER62.md) to obtain $16+2+8=26$. The only remaining choice in the construction has $e=85$ and two degree-ten pivots. Both available sets have size eight, and $K\le58$. The local test gives two matching edges at each pivot, even after the first two deletions. With $j=4$ we have $s'=8$, $E=62$, and the restored cost is at most $12+4+9=25$.

**Fourteen.** Here $K\le58$. If a pivot has degree nine, use it as $x$ and take $j=3$ by the construction for twelve. Otherwise both have degree ten and the eight-vertex test also allows $j=3$. Now $s'=10$ and $E\ge62$ since $D\le19$ at 83 and $D\le20$ thereafter. Restoration gives at most $16+3+9=28$.

This proves the proposition. The order-15 bounds used here have computational proofs. The argument at order 17 is combinatorial. Neither the degree hypothesis nor the restrictions on $e,r$ have been removed.

## More than two reserved bases at the first pivot

The choice of $z$ also works at higher capacities. We first give a general criterion for the size of a reserve prior to the choice of $z$.

Suppose an available set of size $d$ induces a graph with no isolated vertices and maximum matching of size $a$, where $d>3a$. There is a set of $d-a$ vertices spanning at most
$$
 \binom a2+a-1
$$
edges. Indeed the $d-2a>a$ unmatched vertices are independent. Take one endpoint from each matched pair, preferring an endpoint with no unmatched neighbors. If this is not possible for a pair, its endpoints have the same unique unmatched neighbor by augmentation. At most $a-1$ pairs are of this kind, since all unmatched vertices must have a neighbor. The selected endpoints add at most $\binom a2$ edges among themselves, proving the bound. Thus the preceding cut test can force a larger initial matching. If the pivot's partner is covered by that matching, reserve its edge first. If it is uncovered, any common neighbor can destroy at most one matching edge. Either way the other pivot now faces at most the number of deletions prescribed by the block induction.

**Further ranges at order 17.** With minimum degree at least ten the conclusion holds also at
$$
 r=15,\quad 85\le e\le93,\qquad
 r=16,\quad 86\le e\le92 .
$$
There is a degree-ten vertex $x$, since $2e<187$. It has a neighbor $y$ of degree at most eleven, since otherwise the excess of the degree sum over 170 is at least twenty. At $e=85,86$ take two adjacent degree-ten vertices, possible since at least fifteen vertices have degree ten. Thus $D\le21$, improved to 20 when $e=85$ or $86$.

For fifteen packed triangles, $K\le62$, so every seven vertices span at least four edges and every eight at least nine. After reserving $xyz$, both available sets have at least eight vertices. The local test gives two disjoint bases at each pivot, with the second choice avoiding the first. Thus $j=4$, $s'=10$, $E=e-D-3\ge62$. The cost is at most $16+4+9=29$.

For sixteen packed triangles, $K\le59$, so every seven vertices span at least six edges. The ten neighbors of $x$ induce a graph of minimum degree at least three. A maximum matching of size at most three would give at least seven vertices spanning at most five edges by the criterion above. Choose $z$ to retain three disjoint bases for $x$. Any eight vertices of the second available set still contain two disjoint edges after deleting these three bases. Otherwise a star leaves a seven-set that originally spanned at most three edges, or a triangle accounts for at most six original edges among eight vertices. Both contradict the cut test. We obtain $j=5$, $s'=10$, $E=e-D-4\ge62$, with cost at most $16+5+9=30$.

The same argument gives a conditional extension at $r=17$, $88\le e\le92$, with minimum degree ten, whenever a degree-ten vertex has a neighbor of degree eleven. Choose these as $x,y$. Every seven vertices span at least seven edges since $K\le57$. After the three reservations at $x$, the nine available vertices for $y$ still span a matching of size three. Otherwise choose the unmatched vertices and one endpoint of each pair as above. Even allowing **every** pair one extra incidence gives at least seven vertices with at most $\binom22+2=3$ surviving edges, hence at most six original edges. Thus $j=6$, $s'=10$, $E=e-26\ge62$, and the cost is at most $16+6+9=31$.
