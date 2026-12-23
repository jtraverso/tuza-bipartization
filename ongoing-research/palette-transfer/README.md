# Clique reserves for the color bound

Let \(J\) have \(n\) vertices and contain a clique \(C\) of order \(c\). Write
\(O=V(J)\setminus C\), \(o=|O|\), and \(x=e(C,O)\). Let \(p_c=\nu_3(K_c)\)
and \(\ell_c=\binom c2-3p_c\). Take a maximum packing of triangles with
one vertex in \(O\) and two vertices in \(C\), with size \(h\) and set of
clique bases \(F\). For each \(z\in O\), the clique neighbors for which
\(zv\) is unused constitute a clique in \(F\). If a pair of those
neighbors were missing from \(F\), its triangle through \(z\) could be
added. The total number of unused spokes is \(x-2h\).

Fix \(s\ge3\) with \(c\ge2s+1\). There is a maximum triangle packing of
\(K_c\) containing a maximum triangle packing of a prescribed
\(s\)-set. The numerical condition is sufficient by the embedding
theorem of Fu, Lindner, and Rodger. [Theorem 5.1](https://doi.org/10.1016/S0012-365X(97)81817-1).

If \(F\) contains \(K_s\), use that set for the embedded packing.
Remove the \(p_s\) embedded blocks and pay at most one more removed block
per base of \(F\) outside those \(3p_s\) edges. Adding the exterior
triangles gives a packing of size at least \(p_c+2p_s\). It uses no edges
internal to \(O\).

Otherwise every exterior vertex has at most \(s-1\) unused spokes, so
$$
h\ge h_0=\max\{0,\lceil(x-o(s-1))/2\rceil\}.
$$
Uniformly permute a maximum triangle packing of \(K_c\), and remove
each block meeting \(F\). If a block contains \(j>0\) bases of \(F\),
the saving relative to one removal per base is
\(j-1=\binom j2-\mathbf1_{\{j=3\}}\). Bases in the leave cost nothing.
Writing \(P(F)=\sum_v\binom{d_F(v)}2\) and \(T(F)\) for the triangle
count, the expected gain after adjoining the exterior triangles is
$$
\frac{\ell_c h}{\binom c2}
+\frac{p_c}{\binom c3}\bigl(P(F)-T(F)\bigr).
$$
The probability of a fixed triple being a block is
\(p_c/\binom c3\), and the probability of a fixed pair landing in the
leave is \(\ell_c/\binom c2\). This gives the two terms independently of
the distribution of \(F\).

Let \(t_j(d)\) denote the edge count of the Turán graph on \(d\) vertices
with \(j\) parts. Each neighborhood in \(F\) is \(K_{s-1}\)-free, giving
$$
3\bigl(P(F)-T(F)\bigr)
\ge \sum_{v\in C}
   \left[3\binom{d_F(v)}2-t_{s-2}\bigl(d_F(v)\bigr)\right].
$$
The summand is a nondecreasing discrete-convex function of its argument.
In fact \(t_j(d+1)-t_j(d)=d-\lfloor d/j\rfloor\). Thus the increment of
the summand is \(2d+\lfloor d/j\rfloor\). Its sum is bounded below by
balancing \(2h_0\) among the \(c\) vertices. Taking a ceiling in the
expected gain gives the integer bound in the checker.

For each \(s\), take the smaller gain from the two branches and then
maximize over \(s\). An Erdős–Goodman–Pósa packing internal to \(O\) is
disjoint from both constructions. Minimizing the resulting total over
the compatible counts \(e(J[O])\) gives a bound using only \(n,e,c\).
It replaces the packing bound for a pure clique obstruction in the
critical-graph palette test and may be combined with the previous
two-host path bound by taking the maximum.

## Interpolating paired cut records

Fix an order and stage, and suppose the auxiliary local price has been
checked with the original 74-color product. The local price comparison
remains valid at any smaller even palette. The paired product equals
$$
ab-\lambda(1+ab-|a+b|),\qquad \lambda=1/(k-1).
$$
Its coefficient of \(\lambda\) is nonpositive. In the local price
verification these products have nonnegative multipliers and the
quadrature also has nonnegative coefficients.

For a fixed cut excess \(B\), every five-position lower-bound expression
of an ordinary paired record is affine in \(\lambda\). The other
coefficients of the scalar test remain fixed. The minimum over the
five-position expressions is concave in \(\lambda\), so its chord
between two checked palettes is a certified lower bound at every
intermediate palette. Consequently one can carry each transferred
record through several density bands with just its two endpoint
evaluations. A numerical fit can use these chords for search, and the
verification uses rational interpolation throughout.

The certified palette can be computed for the graph after deleting the
reserved sides. Thus the terminal and threshold-three stages use
\(m+r-u\) edges, threshold six uses \(m+r-v\), and threshold twelve
uses \(m+r-t\). In the latter two stages the palette remains fixed while
the last count \(u\) decreases. The same extremal-history projection
therefore applies with these smaller stage palettes.

## Simultaneous checks on three canonical windows

Write $m=e-r$. Start with all pairs left by preliminary polarization
and the public block-pruning bound in the window
$\lfloor n(n-1)/4\rfloor+1\le m\le\lfloor n(n+1)/4\rfloor$.
Reprice the same set of paired records from orders 77 and 78.
The line interpolation uses the profile color bound from the order-77
proof. The subsystem argument above can be applied to this frontier in
a further pass.

| Order | Input profiles | Remaining profiles | Values of $m$ excluded at the upper end of the window |
|---:|---:|---:|---:|
| 73 | 6,645 | 1,939 | 1,331–1,350 |
| 74 | 6,863 | 1,779 | 1,366–1,387 |
| 75 | 6,923 | 1,517 | 1,401–1,425 |

The retained profiles include the lower end of each window. The
[current universal cutoff is 76](../WINDOW76.md).

Run the paired transfer for one order, or omit the order to check all three.

~~~console
python -B -O palette-transfer/check_seed_windows.py 75
~~~

## Balance on the selected color classes

The [balanced-count cut](../BALANCED-CUT.md) can be applied to
independent color classes. Fix a proper coloring of the graph used
in the cut. A class is selected when it contains a vertex in the
root-dependent selected set. If there are \(s\) selected classes,
choose the balanced random count over these classes and use each
class's membership indicator for all its selected vertices. Sample
the signs conditionally as in the balanced-count cut. Both endpoints
of every edge have different colors, so the covariance formula for
two distinct selected classes applies on each selected edge.

If \(a\) is the number of selected vertices and the palette is bounded
by \(k\), then \(s\le\min(a,k,n-2)\). For a nonnegative slope \(\mu\)
we may use the lower bound
$$
D d_{j/4}(s)\ge\lambda-\mu a,\qquad
\lambda=\min_{2\le i\le\min(k,n-2)}
             \left(\lfloor Dd_{j/4}(i)\rfloor+\mu i\right).
$$
On edges with both endpoints outside the selected set, use the
ordinary paired product on the proper coloring there. Use independent
randomizations for the two sets, so their crossing edges have the
ordinary product of their sign means. The unconditional sign means
in all parts are unchanged. This gives a valid cut comparison in
the same five-position enumeration as the balanced-count cut.

The checked example uses a 52-color palette at order 76, with
\((r,m,t,v,u)=(441,1426,1,52,189)\). The threshold-twelve test
has positive integer slack \(537113968935522\) at \(u=189\).
Removing the new cut terms from the same record yields negative slack
\(-44427966646216180\). The plain verifier recomputes both quantities.

~~~console
python -B -O palette-transfer/check_colored_example.py
~~~

## A witness restriction on triangles that open later

Suppose that one vertex witnesses all three sides of an intact packed
triangle. The free graphs grow with the opening rounds, so this
witness persists while the triangle stays intact. The triangle cannot
open in a later round. Before its alleged opening at threshold twelve,
six, or three, it would have a second witness on the side that triggers
the opening. Use that witness on that side and the persistent witness on
a different side. The two resulting triangles require four distinct
free edges. Those edges can be freed together in the reference graph
before the alleged opening, while preserving the intact triangle.
Replacing it by the two triangles increases the maximum packing.

In the [joint witness comparison](../WINDOW78.md), write \(a\) for the
number of distinct witnesses, and \(C,H,E\) for the nonnegative price
coefficients. A nontriple piece contributes
\(Ca-Ha(q-1-a)-E\) in the threshold-\(q\) comparison. A piece that
opens later may have at most five or eleven witnesses in the earlier
reference graph, depending on its opening round. The convex bound
for its reward after adding back \(E\) is therefore
\(\max\{0,5C-5H(q-6)\}\) or
\(\max\{0,11C-11H(q-12)\}\), respectively.
Every piece between the earlier opening count \(k\) and the final
opening count \(u\) pays the nontriple charge at the earlier stage.
This adds \(u-k\) to the earlier lower bound on the number of
nontriple pieces when fitting a cut record.

## Six further order-76 profile exclusions

Starting from the strengthened order-76 frontier, the six profiles
with $m=1429$ had twenty retained opening histories. All twenty are
excluded by seventeen records with stage-specific palettes and the
later-opened-piece witness charge. The archive records the input
histories and the exact rows. The replay checks every admissible
integer value of the final opening count.

~~~console
python -B -O palette-transfer/check_late_histories76.py .
~~~

## The next density slice

The same method excludes the 24 profiles and all 91 histories at
$m=1428$. The archive supplies 47 cut records, with the color bound
and the witness charge checked separately at each opening stage.
The order-76 implication therefore holds whenever $m\ge1428$.
The values 1,426 and 1,427 remain under study.

From the public `ongoing-research` directory run:

~~~console
python -B -O palette-transfer/check_late_histories76.py . palette-transfer/late-m1428.json.gz
~~~

The exact replay returned `PASS 24 91 47 0 0`.

## The 120-record check

The retained witness charge, combined with the stage-specific palette,
reduces the original 172 profiles and 1,268 histories to 98 profiles
and 497 histories. The 65 profiles at $m=1426$ have 432 histories.
The 33 at $m=1427$ have 65 histories. The exact replayer starts
with the full 172-profile frontier and tests every admissible integer
value of the last opening count.

~~~console
python -B -O palette-transfer/check_late_histories76.py . palette-transfer/order76-frontier-120.json.gz
~~~

The exact replay returned `PASS 172 1268 120 98 497`.

The [transfer at orders 73 through 75](orders73-75/README.md) gives the surviving profiles and the repriced cut comparisons.

## Color bounds from the ambient graph

Let \(K\) be the comparison graph after deleting \(k\) reserved sides
from the original graph \(J\). It has \(m+r-k\) edges, and \(J\) has
\(m+r\) edges and packing number \(r\). In the critical-graph argument
the lower edge threshold for a critical subgraph is tested in \(K\).
If the obstruction is a clique of order \(c\), that same clique is
present in \(J\). The packing lower bound with clique reserves may
therefore use \(m+r\) edges and compare the result with \(r\).
One can also retain the lower bound in \(K\), whose packing number
is at most \(r\). The maximum of these two lower bounds is valid.

Two records with these color bounds exclude the three remaining
histories of the profiles \((r,m)=(360,1427)\) and \((381,1427)\).
This leaves 31 profiles in the slice \(m=1427\).
The independent checker returned **PASS 2 3 2 0**. From the public
ongoing-research directory run the following command.

~~~console
python -B -O palette-transfer/check_ambient76.py .
~~~

## Reusing cut vectors across the remaining profiles

Refitting verified cut vectors at neighboring profiles gives compact
certificates for 24 of the original 33 profiles at $m=1427$
and 5 of the original 65 profiles at $m=1426$. The two archives
exclude 48 and 33 opening histories using 14 and
4 records, respectively. The checker permits a record only
when its color allowance covers that opening stage.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-1427.json.gz
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-1426.json.gz
~~~

## The full slice \(m=1427\) is covered

The two compact archives close all 33 profiles at \(m=1427\).
The first contains 31 profiles, 61 histories, and 20 cut records.
The second closes the four histories of the last two profiles,
\(r=388\) and \(r=406\), using two cut records. Both checks returned
PASS in the independent verifier.

Thus the order-76 implication holds for \(m\ge1427\). The only
remaining density in the order-76 window is \(m=1426\). The
companion certificate for that density closes ten of its 65
profiles. The [next-slice saturation lemma](saturation-next-slice.md)
applies to every remaining counterexample in this density slice.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-latest-1427.json.gz
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-final-two1427.json.gz
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-latest-1426.json.gz
~~~

## Further exclusions at \(m=1426\)

The additional archive verifies eight more excluded profiles and
70 of their opening histories using fifteen cut records. Together
with the preceding archive this covers all 133 original histories
of eighteen profiles at \(m=1426\). Forty-seven profiles at that
value remain. The independent check returned **PASS 8 70 15 0**.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-extra1426.json.gz
~~~

## Four further profile exclusions at \(m=1426\)

The exact verifier excludes \(r=359,360,366,377\). The certificate
covers all 28 original opening histories of these four profiles with
11 cut records. This leaves 43 of the original 65 profiles at \(m=1426\).
The independent replay returned **PASS 4 28 11 0**.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-next1426.json.gz
~~~

## Exact terminal witness constraints

The terminal comparison uses the joint feasible values of the witness
count and the single- and triple-contact terms. A cut record may
exclude these joint values even when separate worst-case bounds leave
the history open. The archive below excludes all 36 original
opening histories of 8 further profiles at $m=1426$ using
12 cut records. There are 35 profiles still open in this
slice. The independent replay returned **PASS 8 36 12 0**.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-terminal1426.json.gz
~~~

## Ten further profiles

The terminal comparison uses the joint feasible values of the witness
count and the single- and triple-contact terms. A cut record may
exclude these joint values even when separate worst-case bounds leave
the history open. The archive below excludes all 32 original
opening histories of 10 further profiles at $m=1426$ using
17 cut records. There are 25 profiles still open in this
slice. The independent replay returned **PASS 10 32 17 0**.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-updated1426.json.gz
~~~

## Cross-stage comparison

Together the two new archives exclude packing numbers \(r=397,401,408\)
at \(m=1426\). The compact replay for \(r=401,408\) uses five cut
records. The second replay combines 36 records and excludes 158
original opening histories, including all histories at \(r=397\).
Across the archives, 387 of the original 432 histories are excluded.
The remaining 45 histories belong to 22 profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-cut76last.json.gz
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-crossed1426.json.gz
~~~

The [additional cut constraints](order76-next-constraints.md) give
further comparisons for the remaining histories.

## Two more completed profiles

Three exact cut records exclude the remaining opening histories at
\(r=363\) and \(r=364\) in the slice \(m=1426\). The verified union
of archives now excludes 389 of 432 original histories. The 43
remaining histories belong to 20 profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-two-more1426.json.gz
~~~

## One-root conditional squares

The additional comparison uses a pair of vertices as each extension
of a fixed root. It certifies the remaining histories for
\(r=374,376,389\) at \(m=1426\). The independent verifier expands
the equality partitions of the four extension positions using exact
integers. Together the archives cover 393 of the original 432
opening histories. The 39 remaining histories belong to 17 profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-squares1426.json.gz
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-square376.json.gz
~~~

## Two further histories at \(r=372\)

The independent replay excludes two of the three remaining opening
histories at \(r=372\). There are now 37 histories across the 17
open profiles at \(m=1426\).

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-square372.json.gz
~~~

## Closing the packing numbers 372 and 399

One bank of exact inequalities excludes all four remaining histories at
\(r=372\) and \(r=399\). The bank uses conditional squares with one fixed
vertex to separate feasible terminal witness counts. The independent
verifier checks all four inequalities and their collective coverage of the
four original histories. At \(m=1426\), 33 histories across 15 of the
original 65 profiles remain.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-last-plain.json.gz
~~~

## Closing the packing profiles 379

The independent verifier checks 4 inequalities and excludes
2 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 31 histories across 14 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-followup-faces.json.gz
~~~

[Two additional cut comparisons](stratified-color76.md) give a common inequality for further use at this order.

## Closing the packing profiles 370

The independent verifier checks 6 inequalities and excludes
1 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 30 histories across 13 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-face370.json.gz
~~~

## Closing the packing profiles 373, 375

The independent verifier checks 1 inequalities and excludes
2 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 28 histories across 11 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-joint-stage6.json.gz
~~~

## Closing the packing profiles 380

The independent verifier checks 1 inequalities and excludes
2 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 26 histories across 10 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-threshold12-380.json.gz
~~~

## Closing the packing profiles 381, 382, 383

The independent verifier checks 3 inequalities and excludes
3 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 23 histories across 7 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-threshold6-range.json.gz
~~~

## Closing the packing profiles 392

The independent verifier checks 5 inequalities and excludes
6 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 17 histories across 6 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-early-high.json.gz
~~~

## Closing the packing profiles 385

The independent verifier checks 3 inequalities and excludes
9 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 8 histories across 5 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-stage12-batch.json.gz
~~~

## Closing the packing profiles 391, 398

The independent verifier checks 3 inequalities and excludes
5 further opening histories at \(m=1426\). The same bank of
conditional-square inequalities was tested across all remaining profiles.
There are now 3 histories across 3 open profiles.

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-first-three.json.gz
~~~

## Closing the packing profiles 384, 386, 390

All three histories have first-opening counts \(t=3\) and \(v=43\).
Three threshold-twelve comparisons exclude them with strict rational
margins. This exhausts all 432 histories at \(m=1426\).

~~~console
python -B -O palette-transfer/check_ambient76.py . palette-transfer/warm76-final1426.json.gz
~~~

The [order-76 proof and combined replay](../WINDOW76.md)
record the resulting universal sufficient order.
