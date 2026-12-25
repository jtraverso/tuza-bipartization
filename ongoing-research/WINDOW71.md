# Bipartization from order 71

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge71,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-72 theorem](WINDOW72.md) covers \(n\ge72\). Put \(m=e-r\)
at \(n=71\). The density condition gives \(m\ge1243\), since
\(\binom{71}2=2485\). For \(m\ge1279\), add an isolated vertex. This
preserves \(e,r,b\), and \(2m\ge2558>\binom{72}2=2556\). The remaining
window is \(1243\le m\le1278\).

[Block pruning](BLOCK-PRUNING.md) covers \(r\le\lfloor0.0106\,n^2\rfloor=53\).
The [order verifier](palette-transfer/orders73-75/ambient/verify_order.py)
generates every other profile \((r,m)\) of the window with its inherited
opening bounds. There are 6,704, and it excludes all of them.

- The cut records of order 72 and earlier, repriced exactly at order 71,
  exclude all but 358. The survivors have \(1243\le m\le1247\).
- New cut records exclude those 358.

The proofs carried over from order 74, and the range of the integer
movement lemma, are as described in [the order-73 note](WINDOW73.md).

## Search

The search is not part of the proof. It fixes the total weight of the
random cuts at one, so the objective of the linear program counts edges:
it is the amount by which the expected cut exceeds the maximum cut
allowed. Each step takes a surviving opening history \((t,v,u)\) near
the center of those left, finds a record that excludes it, and removes
every history that the integer row of the record excludes. The hardest
profile, \((r,m)=(332,1243)\), has 154,368 histories and needed ten
records when no other record was used.

## Reproduction

From the ongoing-research directory, for each \(i\) from 1 to 4:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 71 . palette-transfer/orders73-75/ambient/order71-continued-i.json.gz
~~~

The last command compares the archives with the generated window.

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_order.py 71 . palette-transfer/orders73-75/ambient/order71-continued-1.json.gz --scope
~~~

It prints `PASS 71 6704 6704 0`: profiles in the window, profiles
excluded, profiles left. The result uses written proofs and exact
computation. It has no complete Lean proof and has not had an
independent audit.
