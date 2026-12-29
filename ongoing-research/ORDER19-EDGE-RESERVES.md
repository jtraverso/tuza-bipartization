# Simultaneous avoidance of edges at order 19

Write $J$ for a putative counterexample, $r=\nu_3(J)$, $e=e(J)$, and $d=\delta(J)$. Then $e-r>85$ and $b(J)>2r$. Let $S$ be a prescribed set of $k$ edges. If removing $S$ reduces the packing number by $\ell$, then
$$
 0\le\ell\le k,\qquad
 b(J-S)\ge2r+1-k,\qquad
 \max(0,d-k)\le\delta(J-S)\le d.
$$
The packing bound holds because at most $k$ triangles of an edge-disjoint packing can meet $S$. If $k\le2\ell$ and $e-k-(r-\ell)>85$, the graph $J-S$ is another counterexample. Its parameters must therefore occur in the surviving [order-19 list](order19-two-pivots.txt). This test applies to every choice of $S$ and also to a comparable finite window at any order.

For $k=1$, the list rules out every positive loss at 61 minimum-degree profiles across 14 pairs $(r,e)$. For those profiles, every single physical edge can be avoided by some maximum packing. For $k=2$, the list rules out both possible positive losses at the following 25 profiles:

| Packing size | Edge count | Minimum degrees |
|---:|---:|---|
| 14 | 101 | 3, 4, 5, 6, 7, 8, 9, 10 |
| 15 | 104 | 4, 5, 6, 7, 8, 9, 10 |
| 16 | 107 | 5, 6, 7, 8, 9, 10 |
| 17 | 110 | 6, 8, 9, 10 |

Thus an arbitrary pair of edges at these profiles is simultaneously unused by some maximum packing. The assertions use the closed range through packing size 13 as well as the displayed list.

In particular, suppose $k$ distinct spokes at a vertex can be prescribed as unused. Delete their other endpoints from the link of that vertex. If the remaining link has matching number at most $m$, a maximum packing avoiding the spokes uses at most $m$ triangles at the vertex. Therefore deleting the vertex leaves packing number at least $r-m$. For example, at $(r,e,d)=(14,101,3)$ one can prescribe two spokes at a minimum-degree vertex, so a maximum packing can be chosen to avoid that vertex altogether. With degree four, if every maximum packing uses a given vertex, every pair of its neighbors must be an edge, since one can prescribe the other two spokes. These conclusions hold simultaneously across the listed profiles. They impose restrictions on counterexamples within those profiles.
