# Bipartization from order 69

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge69,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-70 theorem](WINDOW70.md) covers \(n\ge70\). Put \(m=e-r\)
at \(n=69\). The density condition gives \(m\ge1174\), since
\(\binom{69}2=2346\). For \(m\ge1208\), add an isolated vertex. This
preserves \(e,r,b\), and \(2m\ge2416>\binom{70}2=2415\). The remaining
window is \(1174\le m\le1207\).

[Block pruning](BLOCK-PRUNING.md) covers \(r\le\lfloor0.0106\,n^2\rfloor=50\).
The [order verifier](palette-transfer/orders73-75/ambient/verify_order.py)
generates every other profile \((r,m)\) of the window with its inherited
opening bounds. There are 6,273, and it excludes all of them.

- The cut records of order 70 and earlier, repriced exactly at order 69,
  exclude all but 365. The survivors have \(1174\le m\le1178\).
- New cut records exclude those 365.

The proofs carried over from order 74, and the range of the integer
movement lemma, are as described in [the order-73 note](WINDOW73.md).

The search is the one described in [the order-71 note](WINDOW71.md).

## Reproduction

From the ongoing-research directory, for each \(i\) from 1 to 4:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 69 . palette-transfer/orders73-75/ambient/order69-continued-i.json.gz
~~~

The last command compares the archives with the generated window.

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 69 . palette-transfer/orders73-75/ambient/order69-continued-1.json.gz --scope
~~~

It prints `PASS 69 6273 6273 0`: profiles in the window, profiles
excluded, profiles left. The result uses written proofs and exact
computation. It has no complete Lean proof and has not had an
independent audit.
