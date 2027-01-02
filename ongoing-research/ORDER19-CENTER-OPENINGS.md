# Opening triangles at centers with no unlabelled contacts

Let $P$ be a maximum packing minimizing $\sum_x d_H(x)^2$, where
$H$ is its triangle-free leave. Suppose that each packed side
has at most one common neighbor in $H$. Fix a pentagon $C$ in $H$.
Write $c_i$ for its vertices in cyclic order. As in the
[pentagon analysis](ORDER19-PENTAGON-CONTACTS.md), label every
vertex with two neighbors on $C$ by their common label, and label
the cycle vertices by their positions. Write $L_i$ for the classes
and $U$ for the remaining vertices. An edge between labelled
vertices joins consecutive classes. Each $c_i$ sees all of
$L_{i-1}\cup L_{i+1}$.

A fully labelled packed triangle has labels $i-1,i,i+1$.
All three vertices are outside $C$. We call the vertex of label
$i$ its center. Its outer side has witness $c_i$ in the leave.
Call the opening the release of the two sides at the center,
withholding the outer side.

**Proposition.** Select fully labelled packed triangles whose
centers have no neighbors in $U$. Opening all the selected triangles preserves
triangle-freeness and the two-side witness rule on the untouched
triangles. The latter rule requires that witnesses on distinct
sides of an untouched triangle cannot be distinct.

The [comparison with the pentagon witness](ORDER19-CENTER-NEIGHBORHOODS.md) extends this result to centers whose contacts in the unlabelled set are contained in the corresponding witness contacts.

## The degree constraint at a center

Write $pab$ for a selected triangle, with center $p\in L_i$.
Let $D(p)$ be the number of missing neighbors of $p$ in
$L_{i-1}\cup L_{i+1}$. Then $D(p)\ge2$ because the packed sides
$pa,pb$ are missing from $H$. Replacing $pab$ by $c_iab$ is
possible since $c_i$ witnesses $ab$. Minimality of the squared
degree sum gives $d_H(c_i)\le d_H(p)+2$. In the absence of
contacts from $p$ to $U$, this reads
$$
D(p)+d_H(c_i,U)\le2.
$$
It follows that $c_i$ also has no neighbors in $U$ and the only
missing consecutive-label contacts at $p$ are $a,b$.

No released edge joins two selected centers. Indeed if $p,q$ are
selected centers with consecutive labels and $pq$ is missing from
$H$, each center must use $pq$ as a side of its own packed
triangle, contradicting edge-disjointness. For any subset of the
selected triangles with distinct center labels we can instead replace their respective
centers by their witness vertices $c_i$. The new triangles have
distinct cycle vertices and use fresh edges of $H$ incident with
those cycle vertices. They form a maximum packing together with
the untouched ones. Its leave is exactly $H$ with the respective
centers and their cycle vertices interchanged. In particular all
released edges corresponding to that subset are present in the
new leave. The only deleted edges of $H$ are the two witness
spokes at each exchanged cycle vertex.

## Triangle-freeness

Every released edge is between consecutive labels and lacks
an unlabelled common neighbor in $H$, since one endpoint is a
selected center. The openings add no edges meeting $U$. A
triangle on labelled vertices is impossible in a graph whose
edges all lie on links between consecutive labels of a pentagon.
Thus the enlarged graph $F$ is triangle-free.

## Checking witnesses in the enlarged leave

A fully labelled untouched triangle has only its outer side
witnessed in $H$. Its two consecutive sides cannot gain labelled
witnesses, and its unlabelled witnesses are unchanged. For any
triangle meeting $U$, a new witness on a side $zu$ with $z\in U$
and $u$ labelled can occur only if $u$ is a selected center. In
fact the new edge from $u$ to the witness meets a selected center,
and a witness itself cannot be a selected center because it
must see $z$.

If an untouched triangle meets $U$ in two vertices, swap the
center on its sole labelled vertex when there is one. Its three
witness sets in $F$ are all present in the swapped leave, since
the deleted witness spokes have no endpoint in the triangle.
Maximality gives the two-side rule. For a triangle in $U$ alone,
the witness sets are unchanged.

It remains to consider an untouched triangle $zpq$ with $z\in U$.
The labels of $p,q$ differ because a same-class pair already has
two witnesses on the cycle.

* If the labels are consecutive, the side $pq$ has only
  unlabelled witnesses, which remain unchanged. If a radial side
  gains a witness, say $zp$, then $p$ is a selected center.
  The other endpoint $q$ cannot be another selected center:
  two selected centers of consecutive labels are adjacent in
  $H$. Nor can $q$ be a cycle vertex, since the cycle vertex of
  its class sees $p$. Swapping the one center $p$ preserves
  all witnesses in $F$ on these three sides. In particular no
  old witness is lost through deletion of a spoke incident
  with $c_i$, where $i$ is the label of $p$. The vertex $c_i$
  is outside the triangle and has no neighbor in $U$.
* If the labels are nonconsecutive, write $j$ for their common
  intermediate class on the pentagon. The side $pq$ has the old
  witness $c_j$. A new radial witness, say on $zp$, would be an
  off-cycle endpoint of a released edge from the selected
  center $p$. Swapping just $p$ preserves $c_j$ as a witness
  on $pq$, since the two deleted spokes go from the anchor of
  $p$ to off-cycle endpoints. The new radial witness would
  contradict the two-side rule in this swapped leave.

  Thus radial witnesses stay unchanged and can only be $c_j$.
  If there is a radial witness, $c_j$ sees $z$, so class $j$
  is not a selected center class. A new witness $w$ on $pq$
  then lies in $L_j$ and is not a selected center. To create
  $w$ as a witness in an actual maximum packing, swap the
  centers at $p$ or $q$ whose openings supplied a spoke to
  $w$. When both are needed their labels differ, so the joint
  swap is available. No deleted edge can be either of the required spokes.
  Indeed the exchanged cycle vertices are in the outer classes,
  and within them the outer endpoints of $pq$ that are exchanged
  are centers and not cycle vertices. The old radial witness
  $c_j$ also survives. This would violate the two-side rule.

Every case either preserves the original rule or gives a
contradiction to maximality in a swapped packing. This proves
the proposition.

## The consequence for both order-19 leaves

Take a putative counterexample with packing number 14, 100 or
101 edges, and a minimum-square leave $H$ with no double sides
and $b(H)\ge8$. The proposition shows that **at most one fully labelled
packed triangle has a center missing $U$**. Indeed any two would
give a triangle-free enlargement $F$ with 62 or 63 unused edges
and the two-side witness rule on the untouched triangles. Each
untouched side has at most five witnesses, since only four edges
were added and it had at most one witness originally. Also
$b(F)\ge b(H)\ge8$. These are the hypotheses of the archived
[62-edge](ORDER19-ODD-CYCLE.md#a-four--or-five-vertex-remainder-at-62-edges)
and [63-edge](ORDER19-TWO-PIVOTS.md#a-high-cost-cut-restriction-at-packing-size-14)
exclusions.

The restriction holds for every pentagon in the chosen leave.
It allows openings even when the released sides touch neighbours
of $U$ or a selected triangle shares vertices with packed
triangles meeting $U$. Leaves with at most one such triangle still require a proof. This argument adds no new graph enumeration.
