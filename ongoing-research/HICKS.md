# What transfers from the intermediate orders in Hicks

We use [Hicks, *Tuza's conjecture for split graphs*, version 1](https://hexagonmath.org/pdf/2612.03200v1). The order in the split problem counts clique vertices. The order here counts all vertices of an arbitrary graph $J$.

## The role of the order intervals

[Section 14.1, pp. 68–69](https://hexagonmath.org/pdf/2612.03200v1#page=68) uses ten intervals meeting the range 16–95. They are 16–19, 20–23, 24–27, 28–31, 32–35, 36–39, 40–47, 48–63, 64–89, and 90–149. The last interval extends beyond 95. The table specifies interval-dependent constants for the pressure inequality (3), density breakpoints, and a threshold for choosing the observation. Within each interval Hicks bounds the reciprocal order and its square by affine functions, then rules out feasible numerical profiles. There is no catalog of all graphs of those orders in that step.

| Ingredient | Use for the residual theorem |
|---|---|
| Sections 2–5, including vacancy pairs | The host information controls how cheaply a cover can be lifted. This input is specific to a split presentation. |
| [Sections 6–8](https://hexagonmath.org/pdf/2612.03200v1#page=35), replacement requests | Assign one physical edge per class. Retain the 12, 6, 3 schedule and the four-edge-path alternative in (47). See [the singleton proof](DESCENSO128.md). |
| [Sections 9–10](https://hexagonmath.org/pdf/2612.03200v1#page=45), the auxiliary graph | The triangle count and contact bounds give [the movement estimate](DESCENSO97.md) on the residual graph. |
| [Sections 11–13](https://hexagonmath.org/pdf/2612.03200v1#page=59), joint observations and signed cuts | Every cut of a counterexample has cost at least $2r+1$. We test several cuts on the same history. The split-specific right sides of the cover bounds, including (89), cannot simply be copied. |
| Section 14, final separation | Replace the two inventories by the balanced-cut constraint, opening counts, and exact conditional moment inequalities. Retain the dependence on the order when pricing collisions. |

## Why a host construction does not settle the interval

Given $J$, complete its vertex set to a clique and introduce one degree-two host per missing edge. Each host has just one possible triangle. A maximum host packing leaves $J$ exactly. Writing $h$ for the missing-edge count, one has $\nu_3(G)=h+r$. Indeed replacing any clique triangle that uses a missing edge by the corresponding host triangle never decreases the packing size, and then every unused host triangle can be added. The same replacement on a cover replaces a selected spoke by its base, so $\tau_3(G)=h+\tau_3(J)$. Consequently even a proof of Tuza for this presentation gives only $\tau_3(J)\le h+2r$. Moreover a triangle cover of $J$ need not make $J$ bipartite. A five-cycle already distinguishes the two notions. This is where the split argument ceases to imply the residual theorem.

## The replacement used here

Use the pre-opening and post-opening tests simultaneously. A history fixes the number of edges in each color at each stage. A local comparison then samples four sites for cut costs and two sites around a fixed three-vertex piece for its price. The [order-94 proof](SAMPLING94.md) forces the frequencies of every equality pattern in the first sample and every contact with the fixed piece in the second. Both formulas depend on the order through falling factorials of degree at most four. They can be tested at smaller orders without any assumption on the exterior vertices. Extending the interval requires new positive margins or a separate structural exclusion for the remaining profiles.
