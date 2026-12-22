# Descent through order 84

Let $J$ be any finite simple graph of order $n$, with $e$ edges and triangle packing number $r$. Then
$$
 n\ge84,\qquad 2(e-r)>\binom n2\qquad\Longrightarrow\qquad b(J)\le2r ,
$$
where $b$ is the minimum cost of a bipartition.

The [order-85 theorem](WINDOW85.md) permits adding an isolated vertex whenever $n=84$ and $m=e-r>1785$. Thus only $1744\le m\le1785$ needs a check at 84. The balanced-cut inequality and the [low-density bound](PODA80.md) apply as before, with the latter covering $r\le43$. The preliminary polarization leaves 4,929 pairs.

Use the [same monotone projection](WINDOW86.md) as at 85. The [paired movement estimate](PAIRING.md) and [integer witness counts](INTEGER-MOVEMENT.md) bound the witnesses from above. Evaluate the [five-vertex comparisons](WINDOW91.md) at 84. The cutoff for each price is rounded up since its comparison expression is integral. The records include both transferred and newly selected inequalities. Every inequality is checked at the actual order. The palette consists of the same 74 independent classes as in the earlier proof.

The exact verification started with all 4,929 pairs. It discarded a pair only when the projection found no consistent opening counts for it. As more verified inequalities were added, each pass retained all the earlier inequalities. This gives an exact check of coverage since discarding a pair under a subset of the final inequalities suffices. The [replay](window93.py) uses the entire set of records in one pass.

| Order | Range of $m$ | Pairs after polarization | Exact records | Survivors |
|---:|---:|---:|---:|---:|
| 84 | 1,744–1,785 | 4,929 | [707](dual84.json) | 0 |

~~~console
python -B -O window93.py 84
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
~~~

The proof enumerates numerical parameters and small sampled types. The Certo certificate checks the scalar movement input. The cut and witness inequalities and their coverage are verified separately.
