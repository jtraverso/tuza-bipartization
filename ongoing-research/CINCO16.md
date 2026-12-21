# Packing numbers five through seven at order 16

For each $s\in\{5,6,7\}$ and every graph of order 15 the joint check proves
$$
 e(G)\ge53+s,\quad \nu_3(G)\le s\quad\Longrightarrow\quad b(G)\le2s-4.
$$
For order 16 and $r=s$ we may assume $61+s\le e\le52+3s$ by [the dense-leave lemma](CUATRO.md). Delete a minimum-degree vertex of degree $d\le9$. At least $\lceil7e/8\rceil$ edges remain, giving respectively 58, 59, and 60. Restore it on the cheaper side for at most four. This proves the desired bound without H15.

## Reproduction

Use [the order-15 enumeration](EXTREMO15.md), with the [block guarantees](BLOQUES.md) on runs of increasing degrees. Ignore continuations with fewer than 58 final edges. At final size $E$ the largest applicable capacity is $\min(7,E-53)$. Each continuation either exceeds its packing capacity after the guaranteed gain or admits a sufficiently cheap extension of the current cut. The [joint checker](fast57.c) takes the worst thresholds over admissible degree sequences. Its [record](fast57-record.txt) covers all 432 batches, 12,005,168 roots, and 369,357,224 extensions after tie checks.

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC fast57.c -o fast57.so
python -B -u fast57.py 10 15 5
~~~

On Windows replace the shared library suffix with `.dll`.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/CINCO16.md)
