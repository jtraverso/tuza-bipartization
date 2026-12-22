# Pairing the vertices whose signs remain random

The [paired cut tests](THREE-ROOTS.md) use signed means in $[-1,1]$.
A vertex with mean $1$ or $-1$ already has a fixed sign. A uniform
pairing can therefore be restricted to the other vertices.

## The cut inequality

Put $p_i=(1+a_i)/2$, where $a_i$ is the prescribed sign mean at
vertex $i$. Let $s$ count the vertices with $0<p_i<1$. Pair them
uniformly, leaving one uniformly chosen vertex unpaired if $s$ is
odd. Within a pair use opposite ends of a common uniform interval
to implement the prescribed signs. Use independent uniforms for
different pairs and for the possible unpaired vertex.

For a paired edge with endpoint means $a,b$ the expected sign
product is $|a+b|-1$. For endpoints in different pairs it is $ab$.
Write $c(a,b)=1+ab-|a+b|$. This is nonnegative, and it vanishes
when either endpoint mean is $1$ or $-1$. If two endpoints are
both random, the probability they are paired is $1/(s-1)$ for
even $s$ and $1/s$ for odd $s$. This gives an upper bound on
their expected product of $ab-c(a,b)/s$. When $s<2$ there are
no edges with two random signs and the ordinary product suffices.

For any positive anchor $A$ use the affine lower bound
$$
 \frac1s\ge\frac{2A-s}{A^2},
 \qquad
 A^2-s(2A-s)=(A-s)^2\ge0 .
$$
For example, at order 79 and $s=40$, the anchor $A=39$ gives
the coefficient $38/1521$. The [Certo specification](certo_active_pairing.py)
checks the sign of the completed square used here.

Suppose every cut of the stage graph crosses at most $K$ edges,
and that this graph has $e$ edges. Every sign assignment satisfies
$\sum_{ij\in E}\sigma_i\sigma_j\ge e-2K$. Taking expectations
under the pairing above proves
$$
 \sum_{ij\in E}\left[a_i a_j-
 \frac{2A-s}{A^2}c(a_i,a_j)\right]\ge e-2K.
$$
This compares the same cut cost with a different choice of
dependence of the signs.

## Evaluation on five distinct vertices

Fix two ordered distinct roots. Give them deterministic signs.
Prescribe the mean of every other vertex by its two edge colors
to the roots. Let $z$ be a third uniformly sampled distinct
vertex. Then
$$
 \frac{2A-s}{A^2}
 = \mathbb E_z\frac{2A-(n-2)\mathbf 1_{\{|a_z|<1\}}}{A^2}.
$$
Use the coefficient inside this expectation when evaluating
each five-vertex type. Conditional on the first two roots the
coefficient is averaged over all choices of $z$. This is why the
test prescribes the first two roots' signs and the remaining
means together. The individual values for $z$ do not need to
be valid correlation coefficients by themselves.

For a fixed $z$, the expected sum over stage edges has three
parts. Both endpoints may lie outside the three sampled roots,
one endpoint may equal a root, or both endpoints may equal
roots. Their enumeration has the same coefficients
$(n-3)(n-4)$, $2(n-3)$, and $2$ as the [three-root tests](WINDOW91.md).
The only change is the contribution $a_i a_j-\gamma_z c(a_i,a_j)$,
with $\gamma_z$ the coefficient above. The exact implementation
uses integer means in units of $1/1000$ and anchor $\lfloor n/2\rfloor$.

## Exact examples at order 79

Two records obtained by the linear search are included with
their numerical opening histories. The exact checks compare the
same record with its active pairing column deleted and present.
In each case the original expression is nonpositive with the
column deleted, and strictly positive with it present.
Thus the new column can exclude a history at an earlier cut stage.

~~~console
python -B check_active_examples.py
certo verify certo_active_pairing.cert.json --spec certo_active_pairing.py --expect sign --complete
~~~

These are local exclusions at order 79. A universal cutoff at that
order requires checking all the profiles in its density window.
