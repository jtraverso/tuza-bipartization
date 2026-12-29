# Two-sided cuts after the 61-edge transfer

Use the [one-opening reduction](ORDER19-JOINT-OPENINGS.md) for the pair $(r,e)=(14,101)$. In its 61-edge high-cost branch there is a minimum cut of the enlarged graph $F$ that costs eight, with one released spoke internal. Let $H$ be the original 59-edge leave. On this cut $H$ has exactly 52 or 53 crossing edges, according as one or both released spokes are internal. At least four untouched packed triangles must be monochromatic: otherwise restoring the base and the untouched triangles would give $b(J)\le 8+14+6=28$.

In the strong opening case no untouched base has two witnesses in $H$. In the two-witness opening case the only possible exception is the base consisting of the two witnesses of the opened base. Its witnesses are the endpoints of the opened base, which have no third common neighbor in $H$. Thus whenever two distinct vertices witness a selected base in $H$, those two vertices have exactly the endpoints of that base as common neighbors in $H$. This property is sufficient for the contact restrictions below.

## Two triangles on each side

If each side has at least two monochromatic untouched triangles, choose two on each side. They intersect on each side by the [first contact count](TWO-CENTERS.md#1-two-intersecting-pairs). Use $u,v$ for the numbers of points outside their respective five-point unions, and $\ell$ for the number of missing entries between the outside sets. By symmetry $u\le v$. The [two-center contact bounds](TWO-CENTERS.md#2-the-contact-budget) give
$$
 S=X-uv-28+\ell\le7.
$$
Thus $(u,v)$ is $(3,6)$ or $(4,5)$ and $0\le\ell\le uv+35-X$. The same contact enumeration as in the [51-crossing-edge proof](ORDER19-TWO-TO-TWO.md) now gives six rows at $X=52$ and four at $X=53$. It uses the common-neighbor property stated above, the maximal two-witness budgets, and the minimum-cut condition in $F$. When completing $H$ the internal budget is $59-X$.

The [source](transfer61-two-two.cpp) and [outputs at 52](transfer61-two-two-52.txt) and [53](transfer61-two-two-53.txt) exhaust the ten rows. None reached an internal completion. To replay:

```sh
c++ -std=c++20 -O3 -mpopcnt transfer61-two-two.cpp -o transfer61-two-two
./transfer61-two-two 52
./transfer61-two-two 53
```

## A disjoint or concurrent triple selection opposite one triangle

Suppose one side has a single monochromatic untouched triangle and the other has at least three. If two of the triangles on the latter side are disjoint, call them $P,Q$, and call the opposite triangle $T$. Use the notation of the [disjoint-triple count](MONOCHROMATIC-CONTACTS.md#1-three-disjoint-monochromatic-triples-leave-at-most-one-missing-pair). In particular $u+v=10$, and $a,b$ count the extra contacts into the selected triples from the opposite outside sets. The bound is
$$
 X\le (u+2)(v+1)+4-\ell+\min(4+b,2+a)\le52-\ell.
$$
Equality forces $X=52$, $\ell=0$, $a=4$, and $b=2$. Each of the three triples receives two extras from the opposite outside set. Since the outside rectangle is complete, these cannot be two distinct witnesses with a common neighbor in that rectangle. Thus each triple has a full witness there. Triangle-freeness forbids internal contacts from any of the triples to its own outside set. Only the edges between $P,Q$ can remain internal in $H$, at most five. This contradicts the required seven.

If three triangles on the larger side share a center $x$, use the [concurrent contact count](THREE-AND-ONE.md#1-the-two-contact-counts). In its notation set $\delta=42-(u+3)(v+1)$, $p=d_H(x,V)$, and $\alpha=e_H(A,V)-3v$. The count gives
$$
 4+\ell+\delta\le\alpha\le6-2p .
$$
If $(u,v)$ is not $(3,6)$ or $(4,5)$, the only possibilities with $\delta\le2$ are $u=2,5$, where $\delta=2$. This forces $p=\ell=0$ and $\alpha=6$. A triple then cannot receive two extra contacts from $V$: a full witness would see $x$, and two distinct witnesses would share a point of $U$. Hence this case is impossible. For $u=3,4$, we have $\ell\le2<u$. The same argument with $p=0$ would give $\alpha\le3$, so $p=1$. The inequalities force $X=52$, $\alpha=4$, and $\ell=0$. The unique neighbor of $x$ in $V$ is a full witness of all three triangles and sees $A\cup U$. Thus that side is independent in $H$.

The opposite triple receives exactly $u+9$ crossing contacts, so every vertex of $A\cup U$ sees it. Each of its vertices meets each triangle in $A$ at most once, since a full witness is already present in $V$. Counting the center three times bounds the contacts between the selected sets by seven. Therefore the opposite triple receives exactly $u+2$ contacts from $U$. As the outside rectangle is complete, these must be supplied by one full witness. That witness sees the whole second side, which is also independent in $H$. This contradicts the required internal edges.

It follows that any remaining two-sided cut in the 61-edge transfer has one monochromatic triangle opposite a choice of three whose pairwise intersections are all distinct.
