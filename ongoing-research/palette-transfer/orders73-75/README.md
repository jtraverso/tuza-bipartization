# Transport of the order-76 witness comparisons

The same stage-specific palette and the later-opening witness restriction
apply at other orders. Reaudit the coefficients for the new order at both
ends of the palette interval. The paired-sign comparison is affine in
$1/(k-1)$ in each five-vertex type, so the chord between endpoints
bounds the minimum over types. Keep the opening counts $t,v,u$ with
the color allowance for the appropriate stage and keep the nontriple
charge for pieces that open later.

| Order | Input profiles | Retained profiles | Largest retained $m=e-r$ |
|---:|---:|---:|---:|
| 75 | 1,145 | 1,030 | 1,397 |
| 74 | 1,779 | 1,562 | 1,364 |
| 73 | 1,939 | 1,748 | 1,330 |

Relative to the preceding windows, the new checks exclude $m=1398,1399,1400$
at order 75 and $m=1365$ at order 74. The largest retained $m$
at order 73 stays at 1,330. The input at 75 includes the preceding
clique-reserve pass. The [order-75 theorem](../../WINDOW75.md) covers the entire window.

The compressed window files contain the inherited profile bounds and
one retained history per surviving profile. The cut archives contain the
records repriced at the indicated order. The saved logs are from the
exact projection with integer matrix screening. The accompanying verifier
rechecks the underlying cut records at both endpoints before projecting
the profiles. It requires Python 3 and NumPy.

From the public `ongoing-research` directory run, for example:

~~~console
python -B -O palette-transfer/orders73-75/verify_transfer.py 75
~~~

When using a detached archive, pass the path to that directory as the
second argument to the verifier.

## Further order-75 reduction

The [additional order-75 archive](further75/) starts from the 25
remaining profiles with \(m\in\{1396,1397\}\). It excludes all five
profiles at \(m=1397\) and six at \(m=1396\), leaving 14 profiles at
\(m=1396\). Within the canonical order-75 window this proves the implication for \(1397\le m\le1425\).
The other slices in the table were outside this further check.

Use the same verifier, with the public ongoing-research directory as
the second argument and the further75 directory as the third.

## Ambient-edge palettes at orders 73 through 75

The comparison graph has \(m+r-k\) edges when \(k\) sides have been
reserved. In the clique branch of the color proof, use the same clique
in the original graph, with \(m+r\) edges and packing number \(r\).
This gives the ambient-edge color bound without changing the critical
subgraph edge threshold in the comparison graph.

| Order | Additional profiles excluded | Records in the compact replay | New consecutive upper slice of the canonical window |
|---:|---:|---:|---:|
| 73 | 4 | 12 | \(1330\le m\le1350\) |
| 74 | 9 | 23 | \(1364\le m\le1387\) |
| 75 | 16 | 15 | \(1397\le m\le1425\) |

At order 75 these 16 exclusions are below the already verified upper
slice. At that checkpoint the top remaining values at orders 73 and 74 of \(m\) in the
canonical windows are now 1329 and 1363, respectively. The independent
verifier reproduces all three certificate sets.

From the public ongoing-research directory, run for example:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_ambient_lower.py 73
~~~

## The slice \(m=1329\) at order 73

The exact cut-verifier replay excludes packing numbers 356, 357, 358, 359, 360, 361, 362, 363, 364, 365, 366, 368 in this
slice. It uses cut comparisons transferred from order 76 and evaluated
at the order-73 color allowances. This completes the slice at \(m=1329\). The consecutive upper slice of the canonical window at order 73 is now \(1329\le m\le1350\).
The checked output is **PASS 73 12 6**.

From the public ongoing-research directory, run:
~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_ambient_lower.py 73 . palette-transfer/orders73-75/ambient/order73-m1329.json.gz
python -B palette-transfer/orders73-75/ambient/check_73_scope.py
~~~

A joint charge for missing critical-core pairs and exterior bases is developed in the [critical-core reserve note](critical-core-joint-reserve.md).

## Boundary reserve replay

An exact comparison uses the [five-position reserve inequality](../saturation-next-slice.md#conditioning-on-a-fourth-vertex)
with \(m_{\min}=1394\), at the minimum packing number in the
counterexample selection. At \(r=320\), the comparison excludes
the two opening histories \((t,v,u)=(1,24,146)\) and \((1,23,146)\).
The verifier also checks both histories with the corresponding
multiplier set to zero. Both pass that ordinary comparison.
At \(m=1393\), take \(m_{\min}=1391\) for the extremal selection
and use the [rooted diamond inequality](../saturation-next-slice.md#a-five-vertex-inequality-rooted-at-two-triangles).
With the diamond terms, the verifier excludes the histories
\((r,t,v,u)=(318,0,49,145)\) and \((319,0,49,145)\).
Deleting just the diamond multipliers makes both comparisons feasible
in the verifier. These are conditional history exclusions and do not
enter the unconditional profile totals.

From the public ongoing-research directory run

~~~console
python -B palette-transfer/orders73-75/ambient/check_reserve75.py .
~~~

The same verifier in the private mirror accepts the public ongoing-research
directory as its argument. See the [exact output](ambient/check-reserve75-replay.txt).

## Five-position comparisons from the intact packing

The [link-matching proof](../saturation-next-slice.md#matchings-in-the-links-of-the-intact-packing) supplies an unconditional
comparison. The intact triangles pair the neighbors of a vertex
along edges of color 1. For a designated set of \(p\le3\) such
neighbors, at least \(p-2\nu_2(P[X])\) distinct partners lie
outside the designated set. Conditioning on the first four
colored vertices turns this into an inequality on five positions.
The terminal price has no error term. At earlier comparisons
the verifier charges the spokes of the newly opened paths.

The [exact evaluator](ambient/check_packed_link.py) reenumerates
all 567 five-position colored types and evaluates the matching
terms with integer coefficients. The conditional link expansion
in the proof note gives an additional constraint for the
minimum-packing selection across several densities.

The same record can combine these matching inequalities with conditional
squares. The exact checker evaluates both contributions before checking
the prices on each five-vertex type.

The [simultaneous exchange](../saturation-next-slice.md#excluding-partners-by-a-simultaneous-triangle-exchange)
rules out a candidate partner when the four free sides form a simple
path that supports a two-triangle replacement. This comparison has no
charge at the terminal stage.

## Linking the canonical and subsystem windows

The [seed inputs](seed75/window-75.json.gz) record the 1,517 profiles
retained after block pruning, polarization, and the initial cut
transfer. Their opening bounds match the [canonical replay](seed75/seed-replay.txt).
The [subsystem cut records](seed75/cut-records-75.jsonl.gz) reduce
them to the 1,145 inputs of the next transfer. The [subsystem replay](seed75/bridge-replay.txt)
checks the cuts and the inclusion of its remaining profiles.

Run these commands from the public ongoing-research directory.

~~~console
python -B -O palette-transfer/check_seed_windows.py --compare75 palette-transfer/orders73-75/seed75/window-75.json.gz
python -B -O palette-transfer/orders73-75/verify_transfer.py 75 . palette-transfer/orders73-75/seed75 --scope-only
~~~

## Continued order-75 check

The independent replay excludes 6 further profiles (6 at 1388).
The cumulative check excludes every profile in the canonical order-75
window, \(1388\le m\le1425\).

From the public ongoing-research directory run

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_batch75.py 75 . palette-transfer/orders73-75/ambient/order75-continued-e88e.json.gz
~~~

Together with the previous upper slices, the replay proves the
order-75 implication for every \(m\ge1388\). When \(m\ge1426\),
the order-76 theorem also applies after adjoining an isolated vertex.

A proper coloring with fewer colors can be padded with empty classes.
A cut record with its own certified allowance therefore applies to
any smaller palette. Records shared across an interval of allowances
are checked at both endpoints. The independent replay verifies the
allowance at each opening stage and scans all admissible final
opening counts.

The exact archives and their replay outputs cover the cumulative exclusions.

- [Certificate 1](ambient/order75-continued-band.json.gz) · [Replay](ambient/order75-continued-band-replay.txt)
- [Certificate 2](ambient/order75-continued-close1393.json.gz) · [Replay](ambient/order75-continued-close1393-replay.txt)
- [Certificate 3](ambient/order75-continued-close1394.json.gz) · [Replay](ambient/order75-continued-close1394-replay.txt)
- [Certificate 4](ambient/order75-continued-direct.json.gz) · [Replay](ambient/order75-continued-direct-replay.txt)
- [Certificate 5](ambient/order75-continued-e88a.json.gz) · [Replay](ambient/order75-continued-e88a-replay.txt)
- [Certificate 6](ambient/order75-continued-e88b.json.gz) · [Replay](ambient/order75-continued-e88b-replay.txt)
- [Certificate 7](ambient/order75-continued-e88c.json.gz) · [Replay](ambient/order75-continued-e88c-replay.txt)
- [Certificate 8](ambient/order75-continued-e88d.json.gz) · [Replay](ambient/order75-continued-e88d-replay.txt)
- [Certificate 9](ambient/order75-continued-e89a.json.gz) · [Replay](ambient/order75-continued-e89a-replay.txt)
- [Certificate 10](ambient/order75-continued-e89b.json.gz) · [Replay](ambient/order75-continued-e89b-replay.txt)
- [Certificate 11](ambient/order75-continued-edge1393.json.gz) · [Replay](ambient/order75-continued-edge1393-replay.txt)
- [Certificate 12](ambient/order75-continued-first.json.gz) · [Replay](ambient/order75-continued-first-replay.txt)
- [Certificate 13](ambient/order75-continued-joint.json.gz) · [Replay](ambient/order75-continued-joint-replay.txt)
- [Certificate 14](ambient/order75-continued-lower.json.gz) · [Replay](ambient/order75-continued-lower-replay.txt)
- [Certificate 15](ambient/order75-continued-lower2.json.gz) · [Replay](ambient/order75-continued-lower2-replay.txt)
- [Certificate 16](ambient/order75-continued-native.json.gz) · [Replay](ambient/order75-continued-native-replay.txt)
- [Certificate 17](ambient/order75-continued-neighbor.json.gz) · [Replay](ambient/order75-continued-neighbor-replay.txt)
- [Certificate 18](ambient/order75-continued-next-slice.json.gz) · [Replay](ambient/order75-continued-next-slice-replay.txt)
- [Certificate 19](ambient/order75-continued-opening.json.gz) · [Replay](ambient/order75-continued-opening-replay.txt)
- [Certificate 20](ambient/order75-continued-pack1388.json.gz) · [Replay](ambient/order75-continued-pack1388-replay.txt)
- [Certificate 21](ambient/order75-continued-pack1389.json.gz) · [Replay](ambient/order75-continued-pack1389-replay.txt)
- [Certificate 22](ambient/order75-continued-pack1390.json.gz) · [Replay](ambient/order75-continued-pack1390-replay.txt)
- [Certificate 23](ambient/order75-continued-pack1390b.json.gz) · [Replay](ambient/order75-continued-pack1390b-replay.txt)
- [Certificate 24](ambient/order75-continued-pack1390c.json.gz) · [Replay](ambient/order75-continued-pack1390c-replay.txt)
- [Certificate 25](ambient/order75-continued-pack1391.json.gz) · [Replay](ambient/order75-continued-pack1391-replay.txt)
- [Certificate 26](ambient/order75-continued-pack1392.json.gz) · [Replay](ambient/order75-continued-pack1392-replay.txt)
- [Certificate 27](ambient/order75-continued-packlow2.json.gz) · [Replay](ambient/order75-continued-packlow2-replay.txt)
- [Certificate 28](ambient/order75-continued-packlower.json.gz) · [Replay](ambient/order75-continued-packlower-replay.txt)
- [Certificate 29](ambient/order75-continued-slim.json.gz) · [Replay](ambient/order75-continued-slim-replay.txt)
- [Certificate 30](ambient/order75-continued-terminal-lower.json.gz) · [Replay](ambient/order75-continued-terminal-lower-replay.txt)
- [Certificate 31](ambient/order75-continued-terminal1394-second.json.gz) · [Replay](ambient/order75-continued-terminal1394-second-replay.txt)
- [Certificate 32](ambient/order75-continued-terminal1394.json.gz) · [Replay](ambient/order75-continued-terminal1394-replay.txt)
- [Certificate 33](ambient/order75-continued-width.json.gz) · [Replay](ambient/order75-continued-width-replay.txt)
- [Certificate 34](ambient/order75-continued-e88e.json.gz) · [Replay](ambient/order75-continued-e88e-replay.txt)

The [scope check](ambient/check_75_scope.py) combines the verified
profiles and confirms the consecutive upper slice. Run it with
Python 3 from either archive.

## Continued order-74 check

Write \(m=e-r\). The strict density hypothesis at order 74 gives
\(m\ge1351\). For \(m\ge1388\) the order-75 theorem applies after
adjoining an isolated vertex. The earlier archives cover the upper
part of the canonical window and leave 1,553 profiles.

The continuation recalculates the prices at order 74. It uses the
[five-position exchange](../saturation-next-slice.md#excluding-partners-by-a-simultaneous-triangle-exchange), including the simultaneous
request for a simple four-edge path. Only after rechecking the
prices and the opening histories do the exclusions enter the scope.

The exact replays exclude all 1,553 profiles. They close the
order-74 density window \(1351\le m\le1387\). The
[clique reserve calculation](ORDER74-CLIQUE-RESERVE.md) counts
collisions within and outside an embedded maximum packing.
[The order-74 theorem](WINDOW74.md) combines these checks with
the order-75 result.

| Profiles excluded | Exact check |
|---:|---|
| 349 | [Replay](ambient/order74-continued-upper-replay.txt) |
| 754 | [Replay](ambient/order74-continued-floor-replay.txt) |
| 271 | [Replay](ambient/order74-continued-fit-replay.txt) |
| 64 | [Replay](ambient/order74-continued-local-replay.txt) |
| 52 | [Replay](ambient/order74-continued-two-witness-replay.txt) |
| 27 | [Replay](ambient/order74-continued-upper-closed-replay.txt) |
| 20 | [Replay](ambient/order74-continued-clique-reserve-replay.txt) |
| 16 | [Replay](ambient/order74-continued-final-replay.txt) |

From the public ongoing-research directory, use the exact verifier and
then check the combined scope.

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_batch74.py 74 . palette-transfer/orders73-75/ambient/order74-continued-final.json.gz
python -B palette-transfer/orders73-75/ambient/check_74_scope.py
~~~

- [Certificate 1](ambient/order74-continued-clique-reserve.json.gz) · [Replay](ambient/order74-continued-clique-reserve-replay.txt)
- [Certificate 2](ambient/order74-continued-fit.json.gz) · [Replay](ambient/order74-continued-fit-replay.txt)
- [Certificate 3](ambient/order74-continued-floor.json.gz) · [Replay](ambient/order74-continued-floor-replay.txt)
- [Certificate 4](ambient/order74-continued-local.json.gz) · [Replay](ambient/order74-continued-local-replay.txt)
- [Certificate 5](ambient/order74-continued-two-witness.json.gz) · [Replay](ambient/order74-continued-two-witness-replay.txt)
- [Certificate 6](ambient/order74-continued-up.json.gz) · [Replay](ambient/order74-continued-up-replay.txt)
- [Certificate 7](ambient/order74-continued-upper-closed.json.gz) · [Replay](ambient/order74-continued-upper-closed-replay.txt)
- [Certificate 8](ambient/order74-continued-final.json.gz) · [Replay](ambient/order74-continued-final-replay.txt)
