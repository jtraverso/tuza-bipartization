# Ongoing research · Bipartization from order 50

**Juan Pablo Traverso Gianini**

For a finite simple graph $J$ on $n$ vertices let $e$ count edges, $r$ be the maximum number of edge-disjoint triangles, and $b$ the minimum number of edges whose deletion makes $J$ bipartite. The finite-range branch reports the sufficient bound
$$
n\ge50,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r.
$$

The [published preprint](https://doi.org/10.5281/zenodo.25457087) proves this implication from order 1,153. The subsequent research uses results of [Hicks, version 1](https://hexagonmath.org/pdf/2612.03200v1), written proofs, and exact computation. Lemma 4 of the preprint gives a split-graph corollary. The [Palomar entry](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) covers the earlier asymptotic theorem. The explicit bounds have no complete Lean proof.

## How the bound was obtained

Adding isolated vertices preserves $e,r,b$. Work at the largest order still satisfying the hypothesis. Fix a maximum packing and call its unused edges the leave. Opening a packed triangle releases two sides to the leave and reserves the third for a replacement. A counterexample must satisfy cut and witness inequalities at every round of the same opening history.

| Sufficient order | Argument and evidence |
|---:|---|
| 300 | [First reduction](DESCENSO300.md) · [17 bands](trescientos.json) |
| 256, 240, 200 | [Prices and conditional squares](DESCENSO.md) · [audit](auditoria.py) |
| 190, 180 | [Opening thresholds](APERTURAS.md) · [audit](auditar180.py) |
| 160, 128 | [Witness counts](DESCENSO128.md) · [160](verificar160.py) · [128](verificar128.py) |
| 112, 110 | [Adaptive thresholds](DESCENSO112.md) · [low densities](PODA80.md) · [finite corrections](DESCENSO110.md) |
| 104, 102, 100 | [Terminal evaluation](DESCENSO104.md) · [coupled signs](DESCENSO100.md) |
| 99, 97 | [Movement](MOVIMIENTO.md) · [integer bounds](DESCENSO99.md) · [adjustments](AJUSTES.md) · [independent classes](DESCENSO97.md) |
| 96 | [Joint histories](RIGIDEZ96.md) · [proof](DESCENSO96.md) · [45 margins](cierre96.py) · [Certo](certo96.cert.json) |
| 95 | [Initial reduction](FRONTERA95.md) · [separate root signs](ROOTS.md) · [five certificates](root-cuts.json) · [audit](audit_roots.py) · [Certo](certo_roots.cert.json) |
| 94 | [Price transfer](TRANSFER94.md) · [sampling around a fixed piece](SAMPLING94.md) · [eleven certificates](dual94.json) · [audit](audit94.py) · [Certo](certo94.cert.json) |
| 93 | [Three distinct roots](THREE-ROOTS.md) · [sixteen certificates](dual93.json) · [exact verification](finish93.py) · [Certo](certo93.cert.json) |
| 92, 91 | [Five-vertex averages](WINDOW91.md) · [domain audit](audit_five.py) · [order 92](dual92.json) · [order 91](dual91.json) · [exact checks](check_window.py) · [Certo](certo_window.cert.json) |
| 90 | [Five-site proof](WINDOW90.md) · [103 certificates](dual90.json) · [exact checks](check_window.py) · [Certo](certo_lower.cert.json) |
| 89, 88 | [Proof and counts](WINDOW88.md) · [121 certificates at 89](dual89.json) · [115 at 88](dual88.json) · [exact checks](check_window.py) |
| 87, 86 | [Monotone reduction](WINDOW86.md) · [paired moves](PAIRING.md) · [151 records at 87](dual87.json) · [399 at 86](dual86.json) · [projection](envelope.py) · [Certo](certo_pairmove.cert.json) |
| 85 | [Proof](WINDOW85.md) · [534 exact records](dual85.json) · [integer witness counts](INTEGER-MOVEMENT.md) |
| 84 | [Proof](WINDOW84.md) · [707 exact records](dual84.json) |
| 83 | [Proof](WINDOW83.md) · [1049 exact records](dual83.json.gz) |
| 82 | [Proof](WINDOW82.md) · [469 exact records](dual82.json.gz) |
| 81 | [Proof](WINDOW81.md) · [631 exact records](dual81.json.gz) |
| 80 | [Proof](WINDOW80.md) · [819 exact records](dual80.json.gz) |
| 79 | [Proof](WINDOW79.md) · [1036 exact records](dual79.json.gz) |
| 78 | [Proof](WINDOW78.md) · [Exact replay](check_window78.py) |
| 77 | [Stage-specific colors and exact cut comparisons](order77/README.md) · [Exact replay](order77/verify_full77.py) |
| 76 | [Proof](WINDOW76.md) · [Exact replay](palette-transfer/verify_order76.py) |
| 75 | [Proof](WINDOW75.md) · [Independent audit](palette-transfer/orders73-75/AUDIT75.md) |
| 74 | [Proof](WINDOW74.md) · [Exact comparisons](palette-transfer/orders73-75/README.md#continued-order-74-check) |
| 73–69 | [Finite-range research branch](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/README.md) · [Order 73](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/WINDOW73.md) · [Order 69](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/WINDOW69.md) |
| **68–60** | [Linked stages](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/linked-stages/LINKED-STAGES.md) · [Four-stage comparison](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/linked-stages/FOUR-STAGES.md) · [Replay at 60](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/linked-stages/order60-replay.txt) |
| **50** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/583ae19955e495bcec0e1abb1b21f58a6343f832/ongoing-research/linked-stages/LINKED-STAGES.md) · [Order 50](https://github.com/jtraverso/tuza-bipartization/blob/583ae19955e495bcec0e1abb1b21f58a6343f832/ongoing-research/linked-stages/order50-replay.txt) covers 3,246 profiles. The branch reports no independent audit. |
| **51** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/46d8e610fc8bfb29669a35a92f2fc3288737bdb9/ongoing-research/linked-stages/LINKED-STAGES.md) · [Order 52](https://github.com/jtraverso/tuza-bipartization/blob/46d8e610fc8bfb29669a35a92f2fc3288737bdb9/ongoing-research/linked-stages/order52-replay.txt) and [order 51](https://github.com/jtraverso/tuza-bipartization/blob/46d8e610fc8bfb29669a35a92f2fc3288737bdb9/ongoing-research/linked-stages/order51-replay.txt) cover 3,536 and 3,454 profiles, respectively. The branch reports no independent audit. |
| **53** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/6714b2270bfc556324a3f6dbe558a934e511be5d/ongoing-research/linked-stages/LINKED-STAGES.md) · [Four replay records](https://github.com/jtraverso/tuza-bipartization/blob/6714b2270bfc556324a3f6dbe558a934e511be5d/ongoing-research/linked-stages/order53-replay.txt) covering 3,659 profiles. The branch reports no independent audit. |
| **54** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/0dc08163e5b387e3ebfa227e3742ab59dcb0ac41/ongoing-research/linked-stages/LINKED-STAGES.md) · [Replay](https://github.com/jtraverso/tuza-bipartization/blob/0dc08163e5b387e3ebfa227e3742ab59dcb0ac41/ongoing-research/linked-stages/order54-replay.txt). This is a separate argument from the leave-size results below. |
| **55** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/b1556f8311d755bd4a0fbba67f6e0ad8610a16e7/ongoing-research/linked-stages/LINKED-STAGES.md) · [Replay](https://github.com/jtraverso/tuza-bipartization/blob/b1556f8311d755bd4a0fbba67f6e0ad8610a16e7/ongoing-research/linked-stages/order55-replay.txt). This is a separate argument from the leave-size results below. |
| **57** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/7ec060ab7ed5815b8a09ca5f37b74949375efc00/ongoing-research/linked-stages/LINKED-STAGES.md) · [Replay](https://github.com/jtraverso/tuza-bipartization/blob/7ec060ab7ed5815b8a09ca5f37b74949375efc00/ongoing-research/linked-stages/verify_linked.py). This is a separate argument from the leave-size results below. |
| **58** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/7cf5f4b8d544c0c64480db7227a57e7f0360e687/ongoing-research/linked-stages/LINKED-STAGES.md) · [Verifier at 58](https://github.com/jtraverso/tuza-bipartization/blob/7cf5f4b8d544c0c64480db7227a57e7f0360e687/ongoing-research/linked-stages/verify_linked.py). This is a separate result from the leave-size bounds below. |
| **59** | [Finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/43a52df3919994b34226048fd49c528ca31a5d8c/ongoing-research/linked-stages/LINKED-STAGES.md) · [Replay at 59](https://github.com/jtraverso/tuza-bipartization/blob/43a52df3919994b34226048fd49c528ca31a5d8c/ongoing-research/linked-stages/order59-replay.txt) |

The [comparison with Hicks](HICKS.md) explains how the intermediate orders enter both arguments. At 87 and 86 the projection keeps only the largest feasible final opening count for each intermediate count. It excludes all 4,028 and 4,398 parameter pairs left by polarization, respectively. The earlier comparisons exclude 1,384,167 histories at 90, 2,202,514 at 89, and 3,670,618 at 88. At 92 and 91, the same five-vertex test rules out 176,764 and 637,350 histories, respectively. At 93, cuts and conditional squares on five vertices exclude 39,511 histories across the last three edge levels. At 94 the last step checks 8,388 histories. The order-95 proof checks all 1,681 initial histories. The [integer filter](ENTERO95.md), [repeated-label count](COINCIDENCIAS95.md), and [individual tangents](TANGENCIA95.md) record earlier progress and are optional. The notes link to their original revisions for the historical calculations. Cite a commit to identify a fixed version.

## The remaining interval

- **Through 15.** [Up to 13](EXTREMO13.md), [14](EXTREMO14.md), and [15](EXTREMO15.md) use graph catalogs and exhaustive extensions.
- **16.** [Small orders](VENTANA20.md), [four triangles](CUATRO.md), [five to seven](CINCO16.md), [eight and nine](OCHO16.md), and [ten](TEN16.md) cover $r\le10$. [The regular extension](REGULAR16.md) settles eleven and the degree and neighborhood arguments cover twelve with at least 74 edges. [The 62-edge extension](LAYER62.md) settles the last case at twelve. [Reserving a neighborhood matching](RESERVES16.md) reduces the [remaining 126 pairs](degrees62.py) to 152 cut bounds at order 13. The [exhaustive computation](reserve13-record.txt) proves these bounds, completing order 16.
- **17.** The [dense-leave argument](FIVE17.md) settles five packed triangles and all $r\ge5$ with $e-3r\ge59$. The [block induction](BLOCK17.md) handles several intermediate ranges for minimum degree at least nine by reserving matchings at two pivots. The latter proof reuses established bounds at 15. Neither argument enumerates graphs at 17.
- **Bipartite leaves at 17.** The [cut extension](BIPARTITE-LEAVE.md) applies at arbitrary order. The [55-edge bound](LEAVE55.md) settles every density case with $r\le7$ whose maximum packing can be chosen to have a bipartite leave. The proof uses cut counting and packing exchanges.
- **Low-degree leave vertices at 17.** For six packed triangles, [a pentagon argument and a two-triangle exchange](DEGREEONE17.md) prove the claim whenever some maximum packing leaves a vertex of degree at most one. The proof also gives a criterion in terms of the original neighborhood of that vertex.
- **Dense bipartite cores.** A [two-vertex cut extension](DEGREETWO17.md) gives a criterion at every order from 17. At 17 it includes the case of six packed triangles and a degree-two leave vertex whose removal makes the leave bipartite.
- **Blocks in the low-packing range.** [Integer budgets and cut extensions](BLOCK-PRUNING.md) cover $r\le\lfloor 0.0085n^2\rfloor$ from 20 through 83 and $r\le\lfloor 0.01n^2\rfloor$ from 31 through 83. The original free neighborhoods extend this to $r\le\lfloor 0.0106n^2\rfloor$ from 56 through 83.
- **Reserves after deletion.** [The induction and five-vertex constraints](INDUCTION-RESERVE.md) use simultaneous requests in a maximum packing of the smaller graph. They reduce the order-17 neighborhoods to small matching obstructions and verify two full edge-and-packing profiles at 17. The order cutoff at that stage was 74.
- **Degree constraints at 17–20.** [Neighborhood matchings and fixed-set cuts](DEGREE-BARRIERS.md) settle $r\ge20$ at order 17, $r\ge24$ at 18, $r\ge29$ at 19, and $r\ge35$ at 20. The [exact lists](degree-barriers-replay.txt) retain 107 of 250 initial profiles at 17. A [second cut argument](DEGREE-BARRIERS.md#closing-the-last-two-profiles-at-nineteen-triangles) settles both remaining cases at $r=19$, leaving 105 profiles.
- **Complement matchings at 17–20.** [Balanced cuts and simultaneous reservations](COMPLEMENT-BLOCKS.md) exclude [20 more profiles](complement-blocks-replay.txt), including all six with $r=18$ at order 17. This left 99 pairs in the order-17 degree test. That argument proves the implication for $r\ge18$ at 17, $r\ge23$ at 18, and $r\ge34$ at 20. At that stage the remaining pairs at 19 with $r\ge28$ have $r=28$ and $127\le e\le129$.
- **Order 17, complete.** The [finite-range branch](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/ORDEN17.md) uses 698 assertions at orders 13–16. The [deduction](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/check17.py) returns no open profiles. The [underlying search](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/registro.txt) has no second full implementation.
- **Simultaneous reservations at 17–20.** [The proof](SIMULTANEOUS.md) combines [recursive matching bounds](simultaneous-replay.txt), [complement cuts](simultaneous-cuts-replay.txt), and [reservations outside a neighborhood](outside-replay.txt). All 53 selected pairs are excluded. These include four earlier exclusions at 19 and the seven pairs at $n=r=17$, now covered without the 698 assertions. With the preceding upper ranges this gives $r\ge22$ at 18, $r\ge27$ at 19, and $r\ge33$ at 20.
- **Reproduction.** The [finite-range replay](finite-range-replay.txt) checks the deduction at 17 and the 4,938 profiles and 189,913,330 histories of the order-60 window. The intermediate certificates are linked above.
- **Order 59, independent partial transfer.** [Opening histories and pivot cuts](RESERVE-CHAIN.md) gives [43 exact tests](transfer59-replay.txt) excluding 2,319 of 4,878 profiles and 151,178,934 of 176,355,905 histories. The [reserved-side inequality](reserved_codegree.py) sharpens a witness bound at 56–59. [Five further exclusions](pivot-replay.txt) cover individual edge counts at 18, 19 and 20.
- **Orders 18–20, dense leaves.** [Four simultaneous openings](DENSE-OPENINGS.md) cover all $r\le9$ and every leave with at least 59, 68, and 78 edges, respectively. The [23 integer checks](dense-replay.txt) cover the case where every cut of the enlarged leave costs at least three. At order 18 the combined tests reduce the [154 starting pairs](order18-before.txt) to [85 candidates](order18-after.txt) with $10\le r\le21$.
- **The tenth triangle.** [Simultaneous reserves and pentagon cuts](FIVE-RESERVES.md) cover $r\le10$ and, more generally, $e-3r\ge\lfloor n(n-1)/4\rfloor-19$ under the density hypothesis at orders 18–21 and from 27 onward. The former use [38 integer comparisons](five-replay.txt). The latter have a direct proof. The [order-18 list](order18-ten.txt) is down to **74 pairs and 364 minimum-degree profiles**. The same proof gives sufficient conditions at orders 22–26.
- **The eleventh triangle.** [Degree balance and pentagon cuts](ELEVEN.md) give $b\le2r$ under the density hypothesis for $e-3r\ge\lfloor n(n-1)/4\rfloor-21$, in particular for $r\le11$, at orders 18–21 and from 26 onward. The small orders use [four light triangles](light-replay.txt) and [46 dense comparisons](eleven-replay.txt). The proof from 26 is direct. The [order-18 list](order18-eleven.txt) then had **64 pairs and 308 minimum-degree profiles**, starting with $(12,89)$ and $(12,90)$. For orders 22–25 the same method gives a sufficient number of heavy triangles.
- **The twelfth triangle.** [Three witnesses and pentagon cuts](TWELVE.md) give $b\le2r$ for every $n\ge18$ under the density hypothesis when $e-3r\ge\lfloor n(n-1)/4\rfloor-23$. This covers $r\le12$ throughout, including 22–25. The [additional passes](TWELVE.md#7-two-further-passes-at-24-and-25) cover $r\le13$ at 24 and $r\le14$ at 25. The [pentagon test](TWELVE.md#a-direct-pentagon-test-at-2225) gives sufficient opening counts for larger packings. At 18, the argument eliminates nine pairs, including $(12,89)$ and $(12,90)$. At that stage the [remaining list](order18-twelve.txt) contained **55 pairs and 257 minimum-degree profiles**, beginning with $(13,90)$ and $(13,91)$. See the [integer checks](check_twelve.py) and [reproduction instructions](TWELVE.md#8-coverage-and-reproduction).
- **The thirteenth triangle.** The [new bound](THIRTEEN.md) gives $b\le2r$ whenever $n\ge21$ and $e-3r\ge\lfloor n(n-1)/4\rfloor-25$ under the density hypothesis. This includes $r\le13$ throughout that range. The [finite checks](check_thirteen.py) cover 472 degree-sum cases and 264 crossing patterns by order. At 18, [the neighborhood proof](THIRTEEN.md#the-remaining-window-at-18) reduces $(13,90)$ and $(13,91)$ to enlarged leaves of maximum degree seven or eight, at most one heavy opening, and cut cost at least six. [Flexible openings](THIRTEEN.md#flexible-openings-at-order-18) give a further compatibility restriction.
- **Compatible reservations at order 18.** The [pair count and joint packing test](RESERVE18.md) close [all eight cases](reserve18.txt) and prove $b\le2r$ for $e-3r\ge51$ under the density hypothesis. This covers both pairs with $r=13$ and seven further pairs. That [intermediate list](order18-thirteen.txt) had **46 pairs and 206 minimum-degree profiles**, starting at $(14,91)$ and $(14,92)$. See the [replay instructions](RESERVE18.md#4-results-and-reproduction).
- **Fourteen triangles from order 21.** For $n\ge21$ the [new bound](FOURTEEN.md) proves $b\le2r$ under the density hypothesis when $e-3r\ge\lfloor n(n-1)/4\rfloor-27$. This includes every $r\le14$. It combines the earlier order-25 proof, [100 crossing patterns](light14.txt), [782 degree-sum comparisons](pairs14.txt), five arithmetic exclusions, and a pentagon argument from order 37. See [reproduction](FOURTEEN.md#5-reproduction).
- **Fifteen triangles from order 23.** Under the density hypothesis, the [shared deletion budget and centered variance estimate](FIFTEEN.md) give $b\le2r$ whenever $n\ge23$ and $e-3r\ge\lfloor n(n-1)/4\rfloor-29$. This covers every $r\le15$ in that range. See the [100 crossing patterns](light15.txt), [947 degree-sum comparisons](pairs15.txt), and [arithmetic and replay checker](check_fifteen.py).
- **Fourteen triangles at order 18.** The [matching transfer](ORDER18-FOURTEEN.md) proves $b\le28$ for $e=91,92$ and $r\le14$. Together with the previous result this settles the residual implication through $r=14$. See the [118 assertions](o18.15), [32 replay records](order18-replay.txt), and [checker](check_order18.py). That [intermediate list](order18-fourteen.txt) contained **44 pairs and 191 minimum-degree profiles**, starting at $(15,92)$.
- **A bound from pentagon contacts.** The [two-sided contact argument](PENTAGON-DEFICIT.md) gives a sufficient leave size of $\lfloor(n-2)^2/4\rfloor-d$ for $n\ge39$, where $d$ rises from three to nine. At 56 it covers $r\le25$ under the density hypothesis. Only [arithmetic in the order](check_pentagon_deficit.py) is needed for the new comparisons.
- **Sixteen triangles from order 25.** Under the density hypothesis, the [shared deletion bound](SIXTEEN.md) gives $b\le 2r$ for $n\ge25$ and $e-3r\ge\lfloor n(n-1)/4\rfloor-31$. It covers all $r\le16$ in that range. See the [75 crossing cases](light16.txt), [852 degree-sum cases](pairs16.txt), and [checker](check_sixteen.py).
- **Fifteen triangles at order 18.** [Reusing packings across neighborhoods](ORDER18-FIFTEEN.md) closes all four cases $e=92,93,94,95$ at $r=15$. See the [66 assertions](order18-fifteen.15), [32 replay records](order18-fifteen-replay.txt), and [checker](check_order18_fifteen.py). The [intermediate list](order18-fifteen.txt) had **40 candidate pairs and 162 minimum-degree profiles**, starting at $(16,93)$.
- **Seventeen triangles from order 30.** The [leave bound](SEVENTEEN.md) gives $b\le2r$ for $e-3r\ge\lfloor n(n-1)/4\rfloor-33$ under the density hypothesis, in particular for every $r\le17$ in this range. See [713 comparisons](pairs17.txt) and the [checker](check_seventeen.py).
- **Sixteen triangles at order 18.** [Tracking a surviving minimum-degree vertex](ORDER18-SIXTEEN.md) settles all six edge counts $93\le e\le98$ at $r=16$. The [checker](check_order18_sixteen.py) excludes the [failed auxiliary tests](order18-exceptions.txt) from the induction. The [intermediate list](order18-sixteen.txt) had **27 candidate pairs and 83 minimum-degree profiles**, starting at $(17,94)$.
- **Remaining cases at order 18.** The [additional transfer](ORDER18-REMAINING.md) reduces the list to [25 pairs and 70 minimum-degree profiles](order18-higher.txt). A separate conditional calculation identifies a family of smaller-order inequalities that would suffice for a complete proof. These assumptions are excluded from the [verified reduction](check_order18_later.py).
- **Order 18 at 21 triangles.** The [proof](ORDER18-TWENTY-ONE.md) closes both remaining profiles at $r=21$ using [two exposed clique vertices](EXPOSED-CLIQUE.md) and mixed triangle reserves. The [remaining list](order18-twenty-one.txt) has **64 profiles in 22 pairs**, all at $17\le r\le20$. The new steps use no graph enumeration. The earlier global reduction is computer-assisted. A [cycle reserve](CYCLE-RESERVE.md) gives structural exclusions at multiple orders.
- **Order 18 after the degree restrictions.** [Simultaneous reservations and degree gaps](DEGREE-SUPPORT.md) reduce 64 profiles to [25 in 9 pairs](order18-gap.txt). The [degree transfer](check_degree_support.py) retains all three groups of surviving vertices. The [local checks](check_degree_gap.py) supply the hypotheses for the written gap arguments. All cases at $r=17$ are settled. At $r=20$ the cases with at least 100 edges are settled. The earlier graph searches remain inputs.
- **Order 18 is settled.** [Neighborhood matchings after a reservation](ORDER18.md) track both ends of an edge in the same child. The [interval check](check_link_transfer.py) rules out 21 of the last 25 profiles. Three written arguments handle the remaining four. A [second check](check_link_bounds.py) reproduces the [local bounds](order18-links.txt). This step uses the previous finite results and adds no graph search. A [sufficient condition for larger orders](ORDER18.md#a-consequence-above-order-18) uses an ordered set of vertices and bounds on overlapping neighborhoods.
- **Orders 19–21, partial results.** [Degree bounds and simultaneous reservations](ORDERS19-21.md) give $b\le2r$ for all graphs with at least 116, 136 and 154 edges at orders 19, 20 and 21, respectively. Under the density hypothesis the remaining packing ranges are 13–25, 13–29 and 15–33. The [degree and matching verifier](check_19_21.cjs) and [transfer verifier](check_dense_links.cjs) produce the [remaining profiles](open19-21.txt). These are necessary conditions only. The calculations use previous finite results and add no graph enumeration.
- **Two witnesses and the first open layer at 20.** [The new proof](FIVE-REMAINDER.md) allows simultaneous reservations with two witnesses on disjoint bases subject to five-clique and cross-edge restrictions. It proves the bound at order 20 for $e-3r\ge70$, including $r=13$, and gives an order-21 application. The [finite comparisons](five-remainder.txt) and [updated list](after-reservations.txt) leave 495 pairs and 3,942 minimum-degree profiles at orders 19–21. Order 19 still has two pairs at $r=13$.
- **Six remaining triangles.** [A common-neighbor bound and a cut argument](SIX-REMAINING.md) handle both edge counts at order 19 for $r=14$ whenever a maximizing leave has minimum degree at least five and at most five vertices of degree five. A second criterion allows minimum unused degree three. The [simultaneous opening argument](WITNESSED-OPENINGS.md) and [contact parity bound](SEVEN-CONTACTS.md) now remove the restriction on how many vertices have degree five. Both order-19 profiles at $r=14$ remain open only when every square-sum maximizing leave has minimum degree at most four. [Setting aside a common vertex](COMMON-VERTEX.md) further forces $d_2+d_3+d_4\le16$ for the ordered unused degrees in either profile and gives sufficient conditions across orders 19 through 49 without graph enumeration. [Joint restoration](JOINT-RESTORATION.md) extends this to multiple vertices and saves a base for every unopened triangle meeting the set twice or more. [Forced restoration](FORCED-RESTORATION.md) now requires $d_1+d_5+d_6\le16$ in any counterexample at order 19 with $r=14$ and 100 or 101 edges. [Fractional contact counts](FRACTIONAL-CONTACTS.md) allow at most four vertex-disjoint unopened triangles, and [the equality cut](FOUR-DISJOINT.md) rules out four without witnesses. The [witness-degree rule](WITNESS-DEGREES.md) gives a different simultaneous opening choice. In either profile a counterexample then has at most three vertex-disjoint remaining triangles. The [fractional matching bound](STRICT-CONCENTRATION.md) is strictly below 4 at 100 edges and 3.82 at 101 edges, with a uniform consequence for orders 19 through 37 when $r\le n-7$. At cut cost at most seven, at most two [monochromatic triples](MONOCHROMATIC-CONTACTS.md) are vertex-disjoint. For $n\ge19$ and $r\ge14$, a [two-pair exchange](CENTER-EXCHANGE.md) settles cuts of cost at most seven when one vertex meets every monochromatic remaining triangle. Under the cut bound at $r=14$, at most four such triangles can contain any vertex at order 19 and at most three from order 20 on. The [two-center exchange](TWO-CENTERS.md) treats cuts of cost at most seven with two remaining triangles on each side. At $r=14$ this distribution is impossible from order 20 on under the density hypothesis. At order 19 the [crossing bound](TWO-CENTER-BOUNDARY.md) excludes this distribution at 101 edges. At 100 edges a counterexample with this distribution requires exactly 51 crossing unused edges and at least one side with fewer than two ordinary remaining triangles in the cut. The [three-and-one bound](THREE-AND-ONE.md) excludes three remaining triangles through one center and a fourth across the cut for every $n\ge19$ at $r=14$ under the same cost and density bounds. At 101 edges the [Pasch exclusion](PASCH-CUT.md) leaves only a three-to-one distribution with three distinct intersections when a minimum cut of the enlarged graph costs at most seven and both sides contain remaining triangles. A [finite comparison with tripartite decompositions](TRIPARTITE-TRANSFER.md) gives a fifteen-triangle test on three disjoint five-point sets. In the exact three-to-one distribution with distinct intersections, [reserving the intersection triangle](INTERSECTION-SLOTS.md) gives an integral matching test and limits the crossing count of unused edges to 51–55 at 100 edges and 52–55 at 101 edges, under the same cut-cost bound. The [Hall argument with simultaneous releases](HALL-RELEASE.md) allows already occupied spokes. For a minimum cut of the enlarged graph in this same configuration, [parity and the internal edge count](INTERSECTION-DEFICIT.md) narrow these crossing counts to **51 or 53** at 100 edges and **52 or 54** at 101 edges. At 54 with a complete outside rectangle, both contact deficits must equal one.

For a maximum packing minimizing the sum of squared unused degrees, the [Hall and switch bounds](HALL-SWITCH.md) and [degree argument](MINIMUM-ENERGY-CUT.md) leave only **51** at 100 edges and **52** at 101 edges in this three-to-one minimum cut of cost at most seven. In both cases [at least three pairs must be missing](TWO-HOLES.md) between the enlarged core sets. The missing pairs must [occupy three distinct columns at a minimum](COLUMN-SPREAD.md). The [general crossing inequality](SHARED-COLUMNS.md) then excludes **52** entirely in this distribution and restricts **51** to $u=3,4$. Other cut configurations remain. At 51 a [degree-sum and switch argument](FULL-ROW.md) excludes a full witness in $U$ for the opposite triple. At 51 the [paired-witness argument](PAIRED-WITNESSES.md) shows that a paired witness of the opposite triangle must consist of a center and its opposite leaf. The [opposite-pair exclusion](PAIRED-WITNESS-EXCLUSION.md) rules out that last pair using the unused degrees and the cost of switching a center. Both profiles are still open. The general degree criterion holds from order 19 onward.
- **Equality and single witnesses.** [The reservation lemma](SINGLE-RESERVES.md) lowers the degree-sum test by one and handles five unopened triangles from order 19 when $r\ge14$. Nine simultaneous openings suffice for both order-19 cases at $r=14$. The full existence statement remains open.
- **Order 19, thirteen triangles.** [Both edge counts](TWO-LAYERS-19.md) are excluded. The proof covers the same leave sizes for larger packings. The [finite window](FINITE-WINDOW.md) lists the remaining numerical candidates, starting with 14 triangles and 100 or 101 edges.
- **Simultaneous openings.** [The direct proof](OPENING-TOGETHER.md) permits every two-witness opening except one per partner pair when only triangle-freeness is required. Degree bounds give whole families at orders 19 and above. [The matching argument](PAIRED-BASES.md) retains a stronger conclusion on untouched triangles.
- **Large separators.** [Mixed triangles and clique reserves](LARGE-RESERVES.md) cover separators of size seven or eight with at most five missing internal edges. This eliminates size seven altogether at $(r,e,\delta)=(21,99,9)$. The subsequent proof above covers both remaining profiles.
- **Order 18, degree ten.** [Parity on balanced cuts](CUT-PARITY.md) and the [complement decomposition](CUT-SEPARATOR.md) close the remaining degree-ten profiles at $r=21$ without graph enumeration. The [intermediate list](order18-parity.txt) has 24 pairs and **66 profiles**. This left two large-separator profiles for the next step.
- **Two free vertices at order 18.** A [direct proof](FREE-PAIR.md) excludes both $(21,98,9)$ and $(21,98,10)$ and the perfect-matching subclass at 99 edges without using the order-14 searches. The [intermediate list](order18-free-pair.txt) contains 25 pairs and **68 profiles**.
- **19–49** remain open in general. [Compensated induction](INDUCCION.md) and [block extensions](BLOQUES.md) give additional sufficient tests. The order-77 proof and the capacity-ten lemma hold independently of H15.

[Integer witness bounds](INTEGER-MOVEMENT.md) keep whole counts of single, double, and triple pieces and preserve the monotonicity used at 86. The formula was compared with direct minimization in 990 parameter profiles.

[Bounds on the number of color classes](PALETTE.md) improve the cut inputs at orders 80 through 90. At 84 and 85 the uniform bound is 65 colors, hence 66 classes after padding for the pairing.

[Sparse interference among moves](SPARSE-MOVE.md) gives a cut improvement that retains the original free degrees. Its quantitative effect on the high-packing window is under investigation.

[Additional arm exchanges](ARM-INTERFERENCE.md) bound the interference from the last opening and the two-witness pieces, and classify the remaining shared-reporter contributions.

[Pairing the random signs](ACTIVE-PAIRING.md) gives an exact cut inequality on five sites and two additional local exclusions in the order-79 window.

## Reproduction

Run in this directory with Python 3.11 or later. The first command uses a temporary copy and includes deliberate rejection tests. The [historical log](verification.txt) records the earlier arithmetic checks. The last two counts were rerun with English output. The separate graph searches require the catalogs and compilers described in the individual notes.

~~~console
python -B replay.py
python -B -O paso95.py
python -B -O audit_roots.py
python -B -O transfer94.py
python -B refine94.py
python -B -O audit94.py
python -B -O finish93.py
python -B audit_five.py
python -B -O window93.py 92
python -B -O window93.py 91
python -B -O window93.py 90
python -B -O window93.py 89
python -B -O window93.py 88
python -B -O window93.py 87
python -B -O window93.py 86
python -B -O window93.py 85
python -B -O window93.py 84
python -B -O window93.py 83
python -B -O window93.py 82
python -B -O window93.py 81
python -B -O window93.py 80
python -B -O window93.py 79
python -B -O check_window78.py
python -B -O order77/verify_full77.py .
python -B cuatro.py
python -B perfiles_reserva16.py
python -B profiles16.py
python -B degrees16.py
python -B degrees62.py
python -B -O reserve16.py
~~~

To reproduce the optional filters, run `entero95.py`, `coincidencias95.py`, `auditar_coincidencias95.py`, `tangencia95.py`, and `auditar_tangencia95.py` with Python. The H15 extension reconstruction uses `python -B replay16.py`. See the [joint](fast57-record.txt), [capacity-eight](cap8-record.txt), and [capacity-ten](diez-record.txt) search records.

~~~console
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
certo verify certo_lower.cert.json --spec certo_lower.py --expect sign --complete
certo verify certo_window.cert.json --spec certo_window.py --expect sign --complete
certo verify certo_pivot.cert.json --spec certo_pivot.py --expect sign --complete
certo verify certo62.cert.json --spec certo62.py --expect sign --complete
certo verify certo93.cert.json --spec certo93.py --expect sign --complete
certo verify certo94.cert.json --spec certo94.py --expect sign --complete
certo verify certo_roots.cert.json --spec certo_roots.py --expect sign --complete
certo verify certo96.cert.json --spec certo96.py --complete
certo verify certo16.cert.json --spec certo16.py --complete
certo verify certo95.cert.json --spec certo95.py --complete
certo verify certo_parejas95.cert.json --spec certo_parejas95.py --complete
~~~

Certo checks scalar polynomial claims. For the earlier Bernstein polynomials, nonnegativity alone does not certify the signs of all coefficients. The arithmetic verifiers check the separate inequalities and the domain coverage. The included Lean files address auxiliary lemmas.

[Checksums](SHA256SUMS.txt) · [Preprint and release materials](../README.md) · [Original release](https://github.com/jtraverso/tuza-bipartization/tree/v1.0)

[Balanced random counts](BALANCED-CUT.md) give a further five-vertex cut comparison with two exact examples at order 78.

[Critical-component color bounds](GALLAI-PALETTE.md) reduce the uniform palettes to 56 classes at orders 77 and 78.

[Color bounds from clique reserves and paired cut interpolation](palette-transfer/README.md) give simultaneous exclusions in the canonical windows at orders 73 through 75. A colored balanced-count comparison also gives an exact exclusion at order 76.
