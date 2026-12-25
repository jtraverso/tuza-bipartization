# Bipartization from order 73

Let \(J\) be a finite simple graph of order \(n\). Write \(e\) for
its edge count, \(r\) for its maximum number of edge-disjoint
triangles, and \(b\) for its bipartization number. Then
\[
 n\ge73,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
\]

The [order-74 theorem](WINDOW74.md) covers \(n\ge74\). Put \(m=e-r\)
at \(n=73\). The strict density condition gives \(m\ge1315\), since
\(\binom{73}2=2628\). For \(m\ge1351\), add an isolated vertex. This
preserves \(e,r,b\), and \(2m\ge2702>\binom{74}2=2701\). The remaining
window is \(1315\le m\le1350\).

The [earlier transfer](palette-transfer/orders73-75/README.md) leaves
1,748 profiles there, and the ambient-palette checks exclude sixteen
of them. The other 1,732 have \(1315\le m\le1328\). They are excluded
in two steps.

- The cut records of orders 73 through 75, repriced exactly at order 73,
  exclude all but 195. The survivors have \(1315\le m\le1318\) and
  \(316\le r\le404\).
- New cut records exclude those 195. A column-generation linear program
  proposes each record in floating point. Only the integer record is
  kept, and the exact verifier decides whether it is valid.

## What is used at order 73

The [simultaneous exchange, the four-position opening threshold](palette-transfer/orders73-75/ORDER74-EXCHANGES.md)
and the [clique-reserve palette](palette-transfer/orders73-75/ORDER74-CLIQUE-RESERVE.md)
were introduced at order 74. Their proofs use no property of that
order. The code enabled them by a literal test on \(n\), which the
order-73 verifier widens in memory. The audited modules are unchanged.

The note on [integer witness bounds](INTEGER-MOVEMENT.md) states its
coefficient signs for \(77\le n\le90\). With \(x=1/(\mu n)\) every
difference it needs is affine in \(x\). The
[Certo certificate](certo_movement_range.cert.json) proves all nine on
\(0\le x\le5/74\), that is, for \(\mu\ge2/5\) and every \(n\ge37\).

## Reproduction

From the ongoing-research directory, for each \(i\) from 1 to 4:

~~~console
python -B -O palette-transfer/orders73-75/ambient/verify_batch73.py 73 . palette-transfer/orders73-75/ambient/order73-continued-i.json.gz
python -B palette-transfer/orders73-75/ambient/check_73_window.py
certo verify certo_movement_range.cert.json --spec certo_movement_range.py --expect sign --complete
~~~

The verifier rejected an archive with half of its records removed, one
with an altered coefficient, and one with changed opening bounds.
Separate [Certo certificates](palette-transfer/orders73-75/certo73/README.md)
check the 101 numerical exclusions used to accept the new records. The
result uses a written proof and exact certificates. It has no complete
Lean proof and has not had an independent audit.
