# Bipartization from order 70

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge70,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-71 theorem](WINDOW71.md) covers \(n\ge71\). Put \(m=e-r\)
at \(n=70\). The density condition gives \(m\ge1208\), since
\(\binom{70}2=2415\). For \(m\ge1243\), add an isolated vertex. This
preserves \(e,r,b\), and \(2m\ge2486>\binom{71}2=2485\). The remaining
window is \(1208\le m\le1242\).

[Block pruning](BLOCK-PRUNING.md) covers \(r\le\lfloor0.0106\,n^2\rfloor=51\).
The [order verifier](palette-transfer/orders73-75/ambient/verify_order.py)
generates every other profile \((r,m)\) of the window with its inherited
opening bounds. There are 6,550, and it excludes all of them.

- The cut records of order 71 and earlier, repriced exactly at order 70,
  exclude all but 441. The survivors have \(1208\le m\le1212\).
- New cut records exclude those 441.

The proofs carried over from order 74, and the range of the integer
movement lemma, are as described in [the order-73 note](WINDOW73.md).

The search is the one described in [the order-71 note](WINDOW71.md).

## Reproduction

From the ongoing-research directory, for each \(i\) from 1 to 4:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 70 . palette-transfer/orders73-75/ambient/order70-continued-i.json.gz
~~~

The last command compares the archives with the generated window.

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 70 . palette-transfer/orders73-75/ambient/order70-continued-1.json.gz --scope
~~~

It prints `PASS 70 6550 6550 0`: profiles in the window, profiles
excluded, profiles left. The result uses written proofs and exact
computation. It has no complete Lean proof and has not had an
independent audit.
