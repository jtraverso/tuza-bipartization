# Simultaneous releases and a switch obstruction

Let $P$ be a maximum packing of $r$ edge-disjoint triangles, with unused graph $H$. Open the doubles except one in each [partner pair](OPENING-TOGETHER.md) to obtain $F$. Optional single openings preserving triangle-freeness are allowed. The statements below work in every order.

## A Hall test with small lists

Use the disjoint center, leaf, opposite and reserve sets $C,L,W,U$ of the [occupied-slot lemma](HALL-RELEASE.md). We want to free a triangle on three centers by matching its three packed triangles with distinct leaves to three available slots. For each occupied slot at $i$ in a supplier $ist$, the list of colors for $st$ is $N_H(s)\cap N_H(t)\cap U$. An unused slot needs no supplier.

**Lemma.** Retain suppliers with at least two colors. At any point of $W$ require that no three incident retained bases have the same two-element list. Impose the same restriction on the three edges of any triangle of retained bases. Then Hall's inequalities on the three left vertices suffice for augmentation.

Indeed choose the three slots by Hall. There are at most three distinct suppliers. If their bases pairwise meet they form a star or a triangle when there are three. Their lists admit distinct representatives by Hall again, since each has size at least two and a union of size two for three lists was excluded. If two bases are disjoint, give any third base a color first. The disjoint bases can each avoid that one color independently. This gives exactly the proper list coloring required in the occupied-slot lemma. It is enough to impose the restrictions on the suppliers actually used by one matching.

In particular, for the three packed triangles $abx,bcy,caz$, let $R$ be the points of $W$ seeing all three leaves in $H$. Under these restrictions the [concentration theorem](HALL-RELEASE.md) holds with two colors. Slots to distinct points of $R$ at two different centers already give two triangles in place of their shared triangle, after restoring at most two bases. Three slots at the same point free the intersection triangle by the new lemma. This also identifies the precise list obstruction when all three occupied slots use the same opposite point.

## A dual restriction from a minimum cut

Suppose a cut is optimal in $J$ and **no opened triangle has its withheld base crossing**. For a vertex $i$, let $I_i$ count internal neighbors in $H$ and $k_i$ count monochromatic triangles of $P$ through $i$, including opened ones. On the opposite side mark the points $s$ such that $is$ is unused or belongs to a packed triangle $ist$ with $s,t$ both opposite $i$. Write $S_i$ for the marked set. Switching $i$ in $J$ gives
$$
 |S_i|\ge 2k_i+I_i. \tag{1}
$$
Indeed the change of cost is exactly $|S_i|-2k_i-I_i$. A triangle in which $i$ has exactly one companion across stays nonmonochromatic.

Let $z,z'$ be two internal neighbors of $i$ in $H$ with at least three common neighbors in $H$. Then
$$
 S_i\cap N_H(z)\cap N_H(z')=\varnothing. \tag{2}
$$
For a point $s$ in the intersection, $is$ cannot be unused by triangle-freeness. As a packed side it would have two witnesses. It cannot be opened because its base crosses. If left unopened, the partner rule makes $z,z'$ a partner base with exactly two witnesses, a contradiction.

Here is a useful form for whole rectangles. Let the opposite side be $W$ together with $q$ other points. If $p\ge2$ internal neighbors have pairwise at least three common neighbors, and together miss $D$ pairs to $W$, then
$$
 (p-1)(2k_i+I_i-q)_+\le D. \tag{3}
$$
Each marked point of $W$ misses at least $p-1$ of the chosen neighbors by (2). This argument is simultaneous over all such points and independent of the sizes of the other sets. More generally, if the graph on these $p$ neighbors joining pairs with at least three common neighbors has independence number $\alpha$, one may replace $p-1$ by $p-\alpha$.

For instance a vertex in two monochromatic triangles, facing three points outside $W$, cannot have two internal unused neighbors sharing all but at most two of at least five points in $W$. A vertex on one such triangle cannot have two internal unused neighbors sharing all of $W$ if $|W|\ge3$ and $q=3$.

## The cost of an opened monochromatic triangle

Let the two sides be $C\cup K$ and $B\cup V$, with $|C|=|B|=3$. Suppose each pair in either core $K,V$ has at least three common neighbors in $H$. In an opened monochromatic triangle $ikk'$ with apex $i\in C$ and withheld base $kk'\subset K$, assume $k,k'$ together see all of $V$ in $H$. Then $i$ misses $V$ in $F$ by triangle-freeness. A packed triangle $ist$ on two points of $V$ would have to be opened at $st$, since that pair has at least three witnesses. Its released spokes are impossible. Hence every marked point in $V$ must be paired with a different point in $B$ outside $N_H(i)$. Putting $q_i=|N_H(i)\cap B|$ gives
$$
  2k_i+I_i\le |S_i|\le q_i+2(3-q_i),\qquad
  d_H(i)=q_i+I_i\le6-2k_i . \tag{4}
$$
The argument works verbatim with the sides reversed.

If the packing minimizes $\sum_x d_H(x)^2$ among maximum packings, any witness $w$ of the base of $ikk'$ has $d_H(w)\le d_H(i)+2$. Indeed the exchange to $wkk'$ changes the sum by $4(d_H(i)-d_H(w)+2)$. Thus $k_i\ge2$ and a witness of degree at least five exclude this opening. This is an order-independent obstruction, applied in the [minimum-energy cut proof](MINIMUM-ENERGY-CUT.md).
