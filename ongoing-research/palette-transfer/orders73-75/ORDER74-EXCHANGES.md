# Five-vertex comparisons at order 74

## Two witnesses for every pair of intact sides

The [simultaneous exchange](../saturation-next-slice.md#excluding-partners-by-a-simultaneous-triangle-exchange)
can test all three pairs of sides of the same packed triangle using five
positions. Let \(x,a,z,w\) be distinct, with \(xa\) of color 1. Require
each of \(z,w\) to have a color-2 edge to \(\{x,a\}\). If \(xa\) is
intact, the third vertex \(b\) of its triangle is outside the four
positions because \(xb\) and \(ab\) both have color 1.

Call a fifth vertex \(b\) admissible if \(xb,ab\) both have color 1
and the two witnesses \(z,w\) cannot be assigned to distinct sides of
\(xab\) with both legs of each assigned triangle in color 2. Such an
assignment would require four distinct color-2 edges. Since two sides
of \(xab\) meet in one vertex, these four edges form a simple path
through that vertex with \(z,w\) as its two internal neighbors.
Freeing the path while keeping \(xab\) intact lets us replace that
triangle by the two triangles just found. Hence the actual partner
is admissible. This argument covers the pair of sides \(xb,ab\) as
well as pairs containing the root side \(xa\).

Let \(D\) be the root condition and \(E\) any event on the first
four positions. Using the same ordered sample and the same path
price as above gives
\[
 \mathbb E\!\left[\mathbf1_D\mathbf1_E
       \big((n-4)\mathbf1_{\{b\text{ admissible}\}}-1\big)\right]
 \ \ge\ -\frac{4(k-y)}{n(n-1)} .
\]
For an intact root side the conditional expectation is nonnegative.
For a root side in a newly opened path it is at least \(-1\).
There are \(4(k-y)\) ordered root sides of the latter kind. This
gives the bound and the terminal correction is zero.

## Conditioning the opening threshold on four positions

At a comparison made just before opening at threshold \(q>0\), keep
the colors of the old leave but omit the reserved bases of the pieces
selected in that round. Every surviving color-1 edge has at most
\(q-1\) common neighbors joined to it by two edges in the old leave.
An intact side with \(q\) witnesses would trigger an opening. A
surviving arm of an opened triangle has no old witness: one witness
on the arm and a different witness on the reserved side would have
enabled the simultaneous two-triangle exchange in the preceding leave.

Fix distinct vertices \(x,a,z,w\) with \(xa\) of color 1. Let \(j\)
count the common color-2 neighbors of \(x,a\) among \(z,w\).
For \(b\) uniform outside the four roots,
\[
 j+(n-4)\Pr(xb,ab\text{ both have color }2\mid x,a,z,w)\le q-1.
\]
One can multiply this inequality by the indicator of any color
pattern on the four roots. It has no path charge. It is used only
for \(q=3,6,12\), since the terminal comparison uses the enlarged
leave after the last opening.
