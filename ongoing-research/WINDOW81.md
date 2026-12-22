# Descent through order 81

Let $J$ be any finite simple graph of order $n$, with $e$ edges and triangle packing number $r$. Then
$$
 n\ge81,\qquad 2(e-r)>\binom n2\qquad\Longrightarrow\qquad b(J)\le2r ,
$$
where $b$ is the minimum cost of a bipartition.

The [order-82 theorem](WINDOW82.md) permits adding an isolated vertex whenever $n=81$ and $m=e-r>1660$. Thus the remaining check at 81 is for $m$ between 1,621 and 1,660, inclusive. The balanced-cut inequality and the [low-density bound](PODA80.md) apply as before, with the latter covering $r\le40$. The preliminary polarization leaves 5,886 pairs.

Use the [monotone projection](WINDOW86.md), the [paired movement estimate](PAIRING.md), and the [integer witness counts](INTEGER-MOVEMENT.md). Evaluate the [five-vertex comparisons](WINDOW91.md) at 81, rounding each price cutoff up since its comparison expression is integral. The records include transferred prices, new local inequalities, and nonnegative integer combinations of existing records. For a combination, the verifier adds all contributions pointwise before taking the minimum over sampled types. The palette consists of the same 74 independent classes.

The exact verification started with all 5,886 pairs. At each pass it kept the pairs with some consistent opening counts under the current set of inequalities. New passes retained the earlier inequalities. Eliminating a pair with a subset of the final inequalities eliminates it under the full set. The [replay](window93.py) checks the full set from the initial state.

| Order | Range of $m$ | Pairs after polarization | Exact records | Survivors |
|---:|---:|---:|---:|---:|
| 81 | 1,621–1,660 | 5,886 | [631](dual81.json.gz) | 0 |

~~~console
python -B -O window93.py 81
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
~~~

The record file uses gzip compression and standard-library Python. The proof enumerates numerical parameters and small sampled types. The Certo certificate checks the scalar movement input. The cut and witness inequalities and their coverage are verified separately.
