# Bipartization from order 78

Let $J$ be a finite simple graph of order $n$ with $e$ edges, maximum
triangle packing number $r$, and minimum bipartition cost $b$.
Then
$$
 n\ge78,\qquad 2(e-r)>\binom n2
 \quad\Longrightarrow\quad b\le2r.
$$

## Reduction to the order-78 window

Write $m=e-r$. At order 78 the density assumption gives $m\ge1502$.
For $m\ge1541$, adding an isolated vertex invokes the
[order-79 theorem](WINDOW79.md) without changing $e$, $r$, or $b$.
Thus the new verification concerns $1502\le m\le1540$.

Suppose $b\ge2r+1$. Use the balanced-cut restriction, the
[low-packing bound](PODA80.md) through $r=37$, and the
[preliminary polarization](WINDOW91.md). The 6,778 remaining
pairs enter the [ordinary monotone projection](WINDOW86.md).
Its four stages compare the same counts $t,v,u$ of triangles
opened through thresholds twelve, six, and three, respectively.
The initial replay and fixed-order record checks use the
[integer movement estimates](INTEGER-MOVEMENT.md), with the same
cut palette of 74 classes as the order-79 proof.

## Witness prices retained at all stages

Let $a$ count the distinct free witnesses of an intact triangle in
the reference graph of a price comparison at threshold $q$, and
let $I$ indicate that it has a triple witness. If it has a triple
witness, it has just that one, by the two-triangle exchange. The
contact probabilities at independent sites are $a/n$ and $I/n$.
Substitution in the [local prices](DESCENSO97.md) and inclusion
of both edge orientations recover the charge
$$
 H a(q-1-a)+E(1-I),qquad H=2c_{10},quad E=2nc_8 .
$$
These terms can be moved to the lower side of the price
comparison. A witness contributes one unit to the witness count
for each side it sees.

At threshold three let $A,B,S$ count the intact pieces with a triple
witness, two witnesses on a single side, and one witness on a single
side. Then $W=3A+2B+S$ and the aggregate contact quadratic is
$A+S$. At any earlier stage, a piece in these classes has at most
$1,2,1$ distinct witnesses, respectively. Only a final piece of
class $A$ can have had a triple witness earlier. This follows
because free edges are only added during the opening procedure.

For an earlier price with $C=nc_6$, the contribution from an intact
nontriple piece is $Ca-Ha(q-1-a)-E$. It is convex in $a$, so it is
bounded by its maximum at the ends of the allowed integer interval.
A triple witness gives the alternative $3C-H(q-2)$. For pieces
that open at a later stage, the allowance on distinct witnesses is
five before threshold six or eleven before threshold twelve, as
applicable. The check permits the triple alternative for those
pieces as an upper bound. It uses the same final counts $A,B,S$
in each of the three nonterminal stages.

The thirteen movement tangents bound the integer counts. For fixed
$W,A$, replacing two singles with a double helps every price bound
and uses one fewer piece. It is therefore sufficient to test the
largest $B$ that fits the movement budgets. For each projected
opening history, the verifier tries all final counts down to the
previous opening count. It may stop when the ordinary threshold-
twelve witness budget fails, by monotonicity of $W(u)+5u$.

## Smaller color palettes and exact combinations

After retaining the witness charges, the
[critical-component bound](GALLAI-PALETTE.md) gives at most 54
colors for every remaining pair. Use the paired product with
denominator 53. The verifier recomputes both the cut expressions
and the local piece comparisons with this denominator. It retains
the separate [balanced-count comparisons](BALANCED-CUT.md) with
their original checks. Nonnegative combinations of cut records
are checked as ordinary integer records before their local
minimum is taken.

| Phase | Exact evidence | Surviving pairs | Surviving histories |
|---|---|---:|---:|
| Preliminary polarization | [Inherited reduction](WINDOW91.md) | 6,778 | |
| Ordinary projection | 1,208 [exact records](dual78-base.jsonl.gz) | 60 | 240 |
| Retaining witness charges | 153 records | 59 | 233 |
| Smaller palette | 153 seed records and 48 further records in the [exact archive](dual78-gallai.json.gz) | 0 | 0 |

~~~console
python -B -O check_window78.py
certo verify certo_gallai_defects.cert.json --spec certo_gallai_defects.py --expect sign --complete
~~~

The standard-library replay starts at the complete polarized
domain and verifies all arithmetic records. Certo checks the
scalar superadditivity in the color bound. Gallai's theorem and
the written opening and cut arguments are mathematical inputs.
