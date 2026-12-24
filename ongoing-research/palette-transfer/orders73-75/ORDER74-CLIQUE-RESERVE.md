# Packing around an embedded triple system

Let \(X\) be a clique of order \(c\) in \(J\), with \(o\) vertices
outside it and \(x\) edges between the two sets. Choose a maximum
packing of triangles with two vertices in \(X\) and one outside.
Write \(B\) for its graph of \(h\) clique bases and \(\omega\)
for the clique number of \(B\). For any outside vertex, its
unused neighbors in \(X\) form a clique in \(B\). Otherwise a
pair of unused neighbors with an unused base adds a triangle.
Therefore \(h\ge\lceil(x-o\omega)/2\rceil\).

Let \(p_j\) be the packing number of \(K_j\) and
\(\ell_c=\binom c2-3p_c\). We compare with a maximum packing of
\(K_c\). Discard every block meeting \(B\), and add the \(h\)
outside triangles. Relative to the lower bound \(p_c\), a block
containing \(j\) edges of \(B\) gives a saving of \((j-1)_+\).
Each edge of \(B\) in the leave also gives one unit of saving.

Suppose \(B\) contains a clique \(S\) of size \(s\) and \(c\ge 2s+1\).
Use the subsystem
embedding from [the clique comparison](critical-core-joint-reserve.md)
to choose a maximum packing of \(K_c\) containing a
maximum packing on \(S\). Randomly permute only the \(d=c-s\)
points outside \(S\).
The blocks in \(S\) give a saving of \(2p_s\). Let
\(\ell_s=\binom s2-3p_s\). A mixed block with two vertices in \(S\)
uses one of these \(\ell_s\) remaining pairs. For each \(i\in S\),
at least
\[
 M=\max\{0,\lceil(d-\ell_c-\ell_s)/2\rceil\}
\]
mixed blocks contain \(i\) and two outside vertices. Every mixed block
uses two crossing edges. At most \(\lfloor sd/2\rfloor\) blocks are
mixed, so at least \(P=\max\{0,p_c-p_s-\lfloor sd/2\rfloor\}\)
blocks lie outside \(S\).

If \(B\) has \(a\) crossing edges from \(S\) to \(X\setminus S\)
and \(b\) edges outside \(S\), write \(d_i\) and \(f_v\) for their
respective degrees. Each mixed block containing \(i\) saves at
least one when its two edges at \(i\) belong to \(B\).
For an outside block with \(j\) edges of \(B\), its saving is
\(\binom j2-\mathbf1_{j=3}\). The neighborhoods of \(B\) are
\(K_{\omega}\)-free. Write \(t_{\omega-1}(f)\) for the maximum
number of edges of a \(K_\omega\)-free graph on \(f\) vertices.
The additional expected saving is at least
\[
 \frac{M}{\binom d2}\sum_{i\in S}\binom{d_i}{2}
 +\frac{P}{3\binom d3}\sum_{v\notin S}
       \left(3\binom{f_v}{2}-t_{\omega-1}(f_v)\right).
\]
Indeed, the triangle count of \(B[X\setminus S]\) is one third
of the sum of the edges in its neighborhoods. The summand
\(3\binom f2-t_{\omega-1}(f)\) has nondecreasing differences,
since its difference at \(f\) is \(2f+\lfloor f/(\omega-1)\rfloor\).
The degree sums are \(a\) and \(2b\). Balancing each sum of
binomial coefficients gives an exact integer bound. We minimize
over the possible \(a,b\), round the resulting expectation up,
and combine with the \(2p_s\) saving.

It suffices to take any subset of \(B\) of size
\(\max\{\binom\omega2,\lceil(x-o\omega)/2\rceil\}\) containing
all the edges of a maximum clique of \(B\). Adding back the
remaining forbidden edges can only increase the saving. The
upper bound on this size is the Turán number for clique number
\(\omega\). For each possible \(\omega\), take the larger of
the subsystem saving and the unrestricted collision bound, using
that \(B\) is \(K_{\omega+1}\)-free. Then minimize over \(\omega\)
and the possible outside edge count. An edge-disjoint packing
entirely outside \(X\) contributes separately by
Erdős–Goodman–Pósa.

The same calculation bounds the packing forced by a critical
core missing at most \(D\) pairs. Add those pairs to complete
the core, use the clique estimate at the original ambient edge
count, and remove at most \(D\) blocks. The estimate can be
applied at that edge count by first ignoring surplus edges
outside the completed core. The original edge count must
therefore be at least \(\binom c2\).


The gain is nondecreasing in the number of forced bases. In the
degree calculation, an admissible allocation at a larger total
can be decreased coordinatewise to any smaller total. A clique
number ruled out by Turán at a given total stays ruled out at
larger totals. Thus the minimization over the outside edge count
can start at the smaller of Mantel's bound and the largest
feasible count, unless the feasible interval lies entirely above
Mantel's bound. Once the outside packing term alone reaches the
best value already found, higher outside counts cannot lower it.
