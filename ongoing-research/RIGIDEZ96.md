# Joint opening histories at order 96

Fix a maximum packing in a hypothetical counterexample. Track the same cumulative opening counts $t,v,u$ after thresholds 12, 6, 3. The [previous bounds](DESCENSO97.md) force $b=2r+1$. Put $w=\lfloor H-\sigma u\rfloor$, $\sigma=2a+c$.

| Test | Input | Output | Upper witness count |
|---|---:|---:|---|
| Terminal | $u$ | $u$ | Zero multiplier |
| 3 | $v$ | $u$ | $w$ |
| 6 | $t$ | $v$ | $w+5(u-v)$ |
| 12 | 0 | $t$ | $w+5(u-v)+11(v-t)$ |

An intact piece opening in the next round had at most five or eleven witnesses before that round. The first-round prices with input zero force a lower bound $l(t)$ on its witness total. Thus the following quantity must be nonnegative
$$
 d=\lfloor H-\sigma u\rfloor+5u+6v-11t-l(t).
$$
Use the three individual caps, then intersect the other price inequalities at these same integers. [The computation](rigidez96.py) and [audit](auditar_rigidez96.py) leave [34 pairs and 63 histories](rigidez96.json), all at $m=2281$. The [final proof](DESCENSO96.md) needs only this intersection. Further restrictions on simultaneous exchanges in the historical note are independent of it.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/RIGIDEZ96.md)
