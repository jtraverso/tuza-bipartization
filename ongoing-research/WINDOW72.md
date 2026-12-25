# Bipartization from order 72

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge72,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-73 theorem](WINDOW73.md) covers \(n\ge73\). Put \(m=e-r\)
at \(n=72\). The density condition gives \(m\ge1279\), since
\(\binom{72}2=2556\). For \(m\ge1315\), add an isolated vertex. This
preserves \(e,r,b\), and \(2m\ge2630>\binom{73}2=2628\). The remaining
window is \(1279\le m\le1314\).

[Block pruning](BLOCK-PRUNING.md) covers \(r\le\lfloor0.0106\,n^2\rfloor=54\)
from order 56. The [order verifier](palette-transfer/orders73-75/ambient/verify_order.py)
generates every other profile \((r,m)\) of the window with its inherited
opening bounds. There are 6,630, and it excludes all of them.

- The cut records of order 73 and earlier, repriced exactly at order 72,
  exclude all but 260. The survivors have \(1279\le m\le1283\).
- New cut records exclude those 260. A linear program proposes each
  record in floating point and the verifier recomputes it in integers.

The proofs carried over from order 74, and the range of the integer
movement lemma, are as described in [the order-73 note](WINDOW73.md).

## Reproduction

From the ongoing-research directory, for each \(i\) from 1 to 4:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 72 . palette-transfer/orders73-75/ambient/order72-continued-i.json.gz
~~~

The last command compares the archives with the generated window.

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 72 . palette-transfer/orders73-75/ambient/order72-continued-1.json.gz --scope
~~~

It prints `PASS 72 6630 6630 0`: profiles in the window, profiles
excluded, profiles left. The verifier rejected an archive with changed
opening bounds and one without records. The result uses written proofs
and exact computation. It has no complete Lean proof and has not had an
independent audit.
