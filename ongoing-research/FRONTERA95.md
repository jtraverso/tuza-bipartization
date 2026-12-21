# The initial reduction at order 95

For $m=e-r\ge2281$ add an isolated vertex and use [the result at 96](DESCENSO96.md). For $m=2233,\ldots,2280$, apply [integer pruning](PODA80.md) directly through $r=58$. A uniformly balanced partition requires $2209(m+r)\ge4465(2r+1)$ under the counterexample hypothesis, hence $r\le752$. This leaves 32,760 pairs. The [coloring proof](DESCENSO97.md) still gives 74 independent classes since the critical subgraph would have order at most 81 and the resulting clique at least 69, with $69\cdot66>6\cdot752$.

Recheck the [terminal](etapa95_0.json), [3](etapa95_1.json), [6](etapa95_2.json), and [12](etapa95_3.json) prices at 95. Start with $U=\min(r,\lfloor(95^2-3-4(m-r))/8\rfloor)$ by the cut inequality in [the integer recurrence](DESCENSO99.md). Use the parameters and diagonal factor of [the 97 proof](DESCENSO97.md). Polarize on the domain with both coordinates doubled and the quadratic multiplied by four so all midpoints have integer coordinates.

Keep [one common history](RIGIDEZ96.md). Denote the upper bounds on $t,v,u$ by $Z,V,U$. At fixed $t$ each threshold-12 price gives a lower bound on its witness count. Take their maximum rounded up, together with zero, and call it $L$. Reject a failed test with zero witness coefficient. Necessarily
$$
 L+11t\le \lfloor H+(5-\sigma)u\rfloor+6v
 \le\lfloor H+(5-\sigma)U\rfloor+6V .
$$
If the slack at the right endpoint is $s$, then $6(V-v)\le s$ and $(5-\sigma)(U-u)<s+1$. Enumerate these ranges with $t\le v\le u$ and impose the three remaining prices on each history. [The verifier](paso95.py) recovers [1,681 histories](pendientes95.json) in the format $[r,m,t,v,u]$.

| $m$ | Distinct packing numbers | Histories |
|---:|---:|---:|
| 2233 | 105 | 1,406 |
| 2234 | 68 | 264 |
| 2235 | 11 | 11 |

[Separate root signs](ROOTS.md) exclude this entire list directly.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/FRONTERA95.md)
