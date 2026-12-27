# Order 18 after the sixteen-triangle theorem

**Verified reduction.** Let $J$ have 18 vertices, $e$ edges, packing number $r$, and minimum degree $d$. Write $b$ for the least number of internal edges of a bipartition. If $e-r\ge77$ and $b>2r$, then $(r,e,d)$ occurs in the [list of 70 profiles](order18-higher.txt). Each line lists $r,e$ followed by all retained values of $d$.

| $r$ | Edge counts still possible | Pairs | Profiles |
|---:|:---|---:|---:|
| 17 | 94–98 | 5 | 15 |
| 18 | 95–100 | 6 | 20 |
| 19 | 96–101 | 6 | 19 |
| 20 | 97, 98, 100–102 | 5 | 10 |
| 21 | 98–100 | 3 | 6 |
| Total | | 25 | 70 |

The [sixteen-triangle theorem](ORDER18-SIXTEEN.md) and the [simultaneous reservation bound](SIMULTANEOUS.md) cover $r\le16$ and $r\ge22$, respectively. The preceding [list](order18-sixteen.txt) had 27 pairs and 83 profiles. The two additional tests eliminate 13 profiles, including the last ones for $(19,102)$ and $(20,103)$. In particular the first remaining pair $(17,94)$ has $d\in\{4,5,6,7,8\}$.

## Proof of the reduction

Apply the [same minimum-degree argument](ORDER18-SIXTEEN.md#1-the-minimum-degree-after-a-reservation) to the 83 profiles. In the auxiliary tests, $(e,s,B,d)$ at order $m$ means that **every** graph of that order and exact minimum degree $d$ with $e$ edges and packing number at most $s$ satisfies $b\le B$. For this proof we add 24 inequalities at order 14 and four at order 15.

We tested [25 candidates](order18-later.14) by the [parent cut search](parent_cuts.c). The [64 parts](order18-later-replay.txt) cover all 12,005,168 roots and count 14,393,567,752 extensions. Five failures were found. The [representatives](order18-later-exceptions.txt) have 50 edges, minimum degree 5, packing number 7, and cut cost 9. We discard **every** candidate at $(e,d)=(50,5)$. As before, the program records the first failure for each edge count, minimum degree, and cut cost in each part, so a failure at another key could not be omitted. The verifier recomputes the witnesses and incorporates only the remaining inequalities. Repeating the transfer with just these inequalities leaves [71 profiles](order18-later.txt).

We next verify the [four order-15 inequalities](order18-proposed.15) proposed in the preceding revision. Using the [reusable packing search](reusable_leaves.c), all [16 parts](order18-higher-replay.txt) together cover the 12,005,168 roots and count 8,274,630,554 extensions with zero failures. The four rows are now proved. Adding them rules out $(r,e,d)=(17,94,10)$. The checker repeats the transfer from the 83 profiles with both sets of inequalities and obtains the table above.

## What would finish the proof

It suffices to prove [139 further inequalities at order 14](order18-proposed.14). None enters the verified reduction above. The table below gives the effect of successively assuming prefixes of the [ordered list](order18-stages.14). Both files contain the same set in different orders.

| Additional order-14 assumptions | Pairs left under the assumptions | Profiles left under the assumptions |
|---:|---:|---:|
| 0 | 25 | 70 |
| 42 | 19 | 43 |
| 81 | 7 | 16 |
| 106 | 3 | 7 |
| 108 | 1 | 3 |
| 139 | 0 | 0 |

To check this implication, add each group of inequalities to the base of the recurrence, clear the cached bounds, and apply the same transfer to the 70 profiles. All assumptions refer to smaller orders. The final zero proves sufficiency of this family only. A failed test would require a different reduction of the affected profiles. It would not in itself refute the statement at order 18.

## Reproduction

Use the [same prerequisites and executables](ORDER18-SIXTEEN.md#4-scope-and-reproduction). From this directory, run the [verifier](check_order18_later.py). The first command checks the recorded data and the reduction. The second also checks the conditional table. The third reruns the searches supporting the reduction, including those of the sixteen-triangle theorem.

~~~sh
python -B check_order18_later.py "$BASE"
TUZA_CHECK_PLAN=1 python -B check_order18_later.py "$BASE"
python -B check_order18_later.py "$BASE" ./parent ./reusable roots18.g6
~~~

The [separate search](check_order18_proposed.py) can replay the four order-15 tests and test the open inequalities at order 14. Use a fresh output directory for each new set of inputs or executables. With identical inputs it can resume completed parts. For example, with four workers run

~~~sh
python -B check_order18_proposed.py ./reusable roots18.g6 trials15 4 15
python -B check_order18_proposed.py ./parent roots18.g6 trials14 4 14
~~~

Keep the output separate from the established proof. Inspect any exception before drawing a conclusion. The verified reduction is computer-assisted and has no Lean or Certo certification.

## Partial search record

The [recorded prefix](order18-search-progress.txt) contains parts 0 through 476 of 1,024 for the joint test of all 139 order-14 inequalities. Part $i$ processes exactly the root indices congruent to $i$ modulo 1,024, starting at index zero. These 477 parts processed 5,592,348 of the 12,005,168 roots and 132,758,184,077 extensions with no exceptions. The file records integer counts in the same format as the order-14 replay above. To reproduce a line, compare its integer fields with the corresponding part of the separate search. The partial calculation establishes no additional order-18 exclusions.
