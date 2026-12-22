# Descent through order 79

Let $J$ be any finite simple graph of order $n$, with $e$ edges and triangle packing number $r$. Then
$$
 n\ge79,\qquad 2(e-r)>\binom n2\qquad\Longrightarrow\qquad b(J)\le2r ,
$$
where $b$ is the minimum cost of a bipartition.

The [order-80 theorem](WINDOW80.md) permits adding an isolated vertex whenever $n=79$ and $m=e-r>1580$. Thus the remaining check at 79 is for $m$ between 1,541 and 1,580, inclusive. The balanced-cut inequality and the [low-density bound](PODA80.md) apply as before, with the latter covering $r\le38$. The preliminary polarization leaves 6,568 pairs.

Use the [monotone projection](WINDOW86.md), the [paired movement estimate](PAIRING.md), and the [integer witness counts](INTEGER-MOVEMENT.md). Evaluate the [five-vertex comparisons](WINDOW91.md) at 79, rounding each price cutoff up since its comparison expression is integral. The records include transferred prices, new local inequalities, and nonnegative integer combinations of existing records. For a combination, the verifier adds all contributions pointwise before taking the minimum over sampled types. The palette consists of the same 74 independent classes.

The exact verification started with all 6,568 pairs and closed after [109 passes](window79-passes.tsv). At each pass it kept the pairs with some consistent opening counts under the current set of inequalities. New passes retained the earlier inequalities. Eliminating a pair with a subset of the final inequalities eliminates it under the full set. The [replay](window93.py) checks the full set from the initial state.

| Order | Range of $m$ | Pairs after polarization | Exact records | Survivors |
|---:|---:|---:|---:|---:|
| 79 | 1,541–1,580 | 6,568 | [1,036](dual79.json.gz) | 0 |

~~~console
python -B -O window93.py 79
certo verify certo_pairmove77.cert.json --spec certo_pairmove77.py --expect sign --complete
~~~

The record file uses gzip compression and standard-library Python. The proof enumerates numerical parameters and small sampled types. The Certo certificate checks the scalar movement input. The cut and witness inequalities and their coverage are verified separately.
