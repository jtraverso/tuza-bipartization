# Bipartization at orders 89 and 88

**Theorem.** If a finite simple graph $J$ on $n\ge88$ vertices has $e$ edges and triangle packing number $r$ with $2(e-r)>\binom n2$, then $b(J)\le 2r$. Here $b$ is the minimum number of edges internal to a bipartition. The [published paper](https://doi.org/10.5281/zenodo.25457087) proves the result from 1,153. This note continues the [proof at 90](WINDOW90.md).

## Descending one order at a time

Put $m=e-r$ and $T=\binom n2$. When $m>\lfloor n(n+1)/4\rfloor$, adding an isolated vertex preserves $m,r,b$ and gives the hypothesis at $n+1$. Apply this observation first at 89 and then at 88. A counterexample in the remaining interval has expected internal cost at least $2r+1$ on a uniform balanced partition. With $I=T-\lfloor n^2/4\rfloor$ we obtain
$$
 (2T-I)r\le Im-T .
$$
The [low-density estimate](PODA80.md) handles $r\le\lfloor0.0062 n^2\rfloor$, which is 49 at 89 and 48 at 88.

## The common exclusion test

Use the [five-vertex test](WINDOW91.md) at each actual order. For each $(r,m)$, first bound the cumulative numbers of openings by [polarization](DESCENSO99.md), retaining the [transfer error](TRANSFER94.md) on the preliminary prices. If $t,v,u$ count all openings through thresholds $12,6,3$ respectively, the same triple must pass the [joint filter](fast.py). Write $W$ for the floor of the [movement upper bound](DESCENSO97.md) at $u$. The arguments for the final price comparisons are

| Stage | Open before | Open through | Witness upper bound |
|---|---:|---:|---:|
| Terminal | $u$ | $u$ | Unused |
| 3 | $v$ | $u$ | $W$ |
| 6 | $t$ | $v$ | $W+5(u-v)$ |
| 12 | 0 | $t$ | $W+5(u-v)+11(v-t)$ |

For each record let $k$ count openings through its stage. Compute the minimum $g(m-3r+k-2)$ over the 567 five-vertex types, with the three-root terms evaluated before taking the minimum. The [local comparisons](hybrid.py) on triangles and paths are checked at $n$ itself. The [integer upper bound](ROOTS.md#3-exact-comparison) must satisfy
$$
 D\ge\left\lceil n^4g(m-3r+k-2)\right\rceil .
$$
This inequality allows each record to eliminate many histories, regardless of the graph that would realize them. For example, at 88 the first three records by themselves reduce the list from 3,670,618 to 861,178. The order of the tests affects computation time only.

## Exact counts

| Order | Range of $m$ | Pairs after polarization | Joint histories | Certificates by stage in table order | Remaining |
|---:|---:|---:|---:|---:|---:|
| 89 | 1,959–2,002 | 3,089 | 2,202,514 | [26, 39, 26, 30](dual89.json) | 0 |
| 88 | 1,915–1,958 | 3,507 | 3,670,618 | [31, 34, 31, 19](dual88.json) | 0 |

Nonzero joint counts by consecutive $m$, starting at the indicated lower endpoints, are

~~~text
89   576560 455822 353859 267385 195312 137880 92710 58388
      34019 18173 8370 3127 797 109 3
88   831090 684379 554203 440941 344315 261933 193576 137804
      93599 60100 35746 19155 9082 3513 1009 168 5
~~~

Run the following in this directory. [The domain verifier](window93.py) checks the class-pairing hypothesis and the movement parameters. [The final comparisons](check_window.py) use integers and rational numbers throughout. The [Certo certificate](certo_lower.cert.json) covers the scalar movement inequality only.

~~~console
python -B audit_five.py
python -B -O window93.py 89
python -B -O window93.py 88
certo verify certo_lower.cert.json --spec certo_lower.py --expect sign --complete
~~~

The empty lists prove the two induction steps. The explicit result has no complete Lean formalization.
