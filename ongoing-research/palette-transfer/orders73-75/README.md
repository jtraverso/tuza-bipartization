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
clique-reserve pass. The order-77 theorem is still the universal cutoff.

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
