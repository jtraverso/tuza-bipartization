# Opening a fully labelled triangle by comparing its center to the pentagon

Let $P$ be a maximum triangle packing minimizing the squared
degree sum of its leave $H$. Assume that every packed side has
at most one witness in $H$. A witness of $ab$ is a common
neighbor of $a,b$ in the graph under discussion.

Use the [pentagon classes](ORDER19-PENTAGON-CONTACTS.md) of a
pentagon $c_0c_1c_2c_3c_4$ of $H$. Write $L_i$ for the class
containing $c_i$, and $U$ for the unlabelled vertices. An edge
among labelled vertices joins consecutive classes. A fully
labelled packed triangle has labels $i-1,i,i+1$, with all three
vertices off the pentagon. Its center $p$ has label $i$, and
the outer side has witness $c_i$.

**Proposition.** Choose any collection of fully labelled packed
triangles in which each center $p\in L_i$ satisfies
$$
N_H(p)\cap U\ \subseteq\ N_H(c_i)\cap U .
$$
Release the two sides incident with each selected center,
keeping the outer bases withheld. The enlarged leave $F$ is
triangle-free. Witnesses on distinct sides of any untouched
packed triangle in $F$ cannot be distinct.

## The centers and their witnesses

Write $pab$ for a selected triangle. If $D(p)$ counts its
missing consecutive-label contacts, then $D(p)\ge2$.
Replacing $pab$ by $c_iab$ gives
$$
D(p)+|N_H(c_i)\cap U|-|N_H(p)\cap U|
=d_H(c_i)-d_H(p)\le2
$$
by minimality of the squared degree sum. The hypothesis gives
equality in both bounds. Thus $p$ and $c_i$ have the same
contacts to $U$, and
$$
N_H(p)=N_H(c_i)\setminus\{a,b\}.
$$
In particular each selected center occurs as center only once.
No released edge joins two selected centers. If their labels
are consecutive and their pair were absent in $H$, it would
be a side of both selected triangles, which cannot occur in
an edge-disjoint packing. Consequently
$$
N_F(p)=N_F(c_i)=N_H(c_i).
$$

For any subset of selected centers with distinct labels,
replace just those triangles by the triangles on the same
outer sides with apex $c_i$. The new edges are fresh edges of
$H$. They do not collide because they go from distinct
pentagon vertices to off-cycle endpoints. This gives a maximum
packing. Its leave has the newly released sides and loses just
the two witness spokes for each substituted triangle.

A released side cannot have an old witness in $U$. Indeed its
triangle already has the pentagon witness on its outer side.
The openings add no edges incident to $U$, so no triangle in
$F$ meets $U$. A triangle on labelled vertices would need
three pairwise consecutive labels, impossible.

## Preserving witnesses

Suppose $T$ is an untouched packed triangle and two of its
sides have distinct witnesses in $F$. Map each witness that
is a selected center $p$ to its pentagon counterpart $c_i$.
The map preserves the incidences in $F$ by the equality of
neighborhoods. A mapped witness cannot lie in $T$, since
the sides of $T$ are absent from $F$.

If the images are distinct, switch the selected centers that
lie on $T$. Their labels are distinct, since a same-class
packed pair would have two witnesses on the pentagon.
Both mapped witnesses remain witnesses in the resulting leave.
Indeed a required edge of $F-H$ joins a center on $T$ to
its released endpoint, since the mapped witnesses are not
selected centers. Thus the switch supplies that edge. For an
old edge to be deleted, one endpoint must be the cycle vertex
of a center switched on $T$. That cycle vertex cannot also
lie in $T$ by the same-class restriction. If it is the mapped
witness, the other endpoint in $T$ would be an outer vertex
of the corresponding switched triangle. Then $T$ would use
one of its packed sides, again impossible. The two distinct
witnesses in the switched leave contradict maximality.

If the images coincide at $c_i$, at least one original
witness was a selected center $p$ with triangle $pab$.
The whole of $T$ lies in $N_H(c_i)$. If $T$ missed both $a,b$,
both $p$ and $c_i$ would have already witnessed all its sides
in $H$, contrary to the no-double hypothesis. It cannot contain
both $a,b$ since the base $ab$ is packed. Say $T=axy$.
Then
$$
c_iab,\qquad pax,\qquad c_i xy
$$
are three edge-disjoint triangles using only the edges of
$pab,T$ and $H$. Here $px$ is in $H$ since $x\ne a,b$ and
$c_i$ sees $x$. This augments the packing, finishing the proof.

## Bounds in the two order-19 leaves

In either high-cost no-double branch at packing number 14,
there can be at most one fully labelled triangle whose center
satisfies the inclusion. Two give the previously excluded
[62-edge](ORDER19-ODD-CYCLE.md#a-four--or-five-vertex-remainder-at-62-edges)
or [63-edge](ORDER19-TWO-PIVOTS.md#a-high-cost-cut-restriction-at-packing-size-14)
enlargement. Each untouched side has at most five witnesses
after two openings, since just four edges have been added.
The proof uses the stated archived eliminations as inputs.

This gives a count even when the inclusion fails. For each
center $p\in L_i$ put $x_p=|(N_H(p)\cap U)\setminus N_H(c_i)|$.
If $p$ centers $t_p$ fully labelled triangles, then
$$
2t_p\le D(p)\le2+x_p.
$$
At an ineligible center $x_p\ge1$, so $t_p\le x_p$.
The total number $q$ of fully labelled triangles therefore satisfies
$$
q\le 1+\sum_{p:\,t_p>0} x_p.
$$
For exactly two unlabelled vertices, let $g$ be their total
number of contacts to the labelled set and $\eta$ indicate
their mutual edge. They can meet at most
$18-\lceil(g+2\eta)/2\rceil$ packed triangles, by counting the
available edges at each vertex separately. Consequently
$$
\sum_{p:\,t_p>0} x_p
\ \ge\ \left\lceil(g+2\eta)/2\right\rceil-5 .
$$
Using the [eleven-contact lower bound](ORDER19-PENTAGON-CONTACTS.md#eight-cross-contacts),
this is positive in both cases. In particular a pentagon with
exactly two unlabelled vertices is excluded if every contact of
an unlabelled vertex lies in classes whose pentagon vertices it
already sees. The count still applies when only some of the
contacts have this property.
