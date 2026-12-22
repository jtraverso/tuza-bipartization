# Descent through order 85

Let $J$ be any finite simple graph of order $n$ with $e$ edges, triangle packing number $r$, and bipartization number $b$. This step proves
$$
 n\ge85,\qquad 2(e-r)>\binom n2\qquad\Longrightarrow\qquad b\le2r .
$$

Use the [result at 86](WINDOW86.md) when $n\ge86$. At order 85 put $m=e-r$. If $m>1827$, add an isolated vertex and use the result at 86. The remaining range is $1786\le m\le1827$. A counterexample satisfies the balanced-cut constraint in the order-86 argument. The [low-density proof](PODA80.md) handles $r\le44$, and the polarization of the previous prices leaves 4,594 pairs.

Use the [paired movement coefficient](PAIRING.md) in the final comparisons. For each opening count use the [integer witness upper bound](INTEGER-MOVEMENT.md), evaluated at thirteen tangents. The initial caps still use the preceding, weaker movement bound and the same transfer allowance as before. The proof of the [monotone projection](WINDOW86.md) only requires that $W(u)+5u$ be nondecreasing. The integer witness bound preserves this property.

At the final stages use the [five-vertex comparisons](WINDOW91.md). For each stage the local inequalities are evaluated at order 85, including the contact corrections and all diagonal terms. The exact comparison is the same $D\ge\lceil n^4 g(B)\rceil$ as at 86. The final records are sufficient to reject all remaining pairs. The separate [chromatic bound](PALETTE.md) is not required if the records are evaluated with the same 74 independent classes as in the preceding proof.

| Order | Range of $m$ | Pairs after polarization | Exact records | Survivors |
|---:|---:|---:|---:|---:|
| 85 | 1,786–1,827 | 4,594 | [534](dual85.json) | 0 |

~~~console
python -B -O window93.py 85
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
~~~

The second command checks only the scalar movement inequality. The certificate comparison and the finite parameter coverage are verified by the first command. The step does not enumerate graphs on 85 vertices.
