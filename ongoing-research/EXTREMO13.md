# Orders up to 13

[McKay's graph catalogs](https://users.cecs.anu.edu.au/~bdm/data/graphs.html) supply one representative per isomorphism class through order ten. Completeness of the external catalog is an input. The [digests](catalogue.json) identify the files. Orders zero and one fail the density hypothesis. For orders two through ten check the catalogs directly.

Delete minimum-degree vertices from a target of order $N$ until the chosen core order. Transport the subsequent neighborhoods by the isomorphism to its representative. In reverse, with $m$ vertices and $E$ edges, enumerate all neighborhoods of size $d$ containing every old vertex of degree below $d$. Necessarily $d\le\delta+1$ and $d(m-1)\le2E$ by the degree sum on old vertices.

If the core has a packing of size $g$ and a cut of cost $B$, forecast from first degree $d$ by $f=d,E'=E+d,L=\lfloor d/2\rfloor$. At current order $s$ update $f$ to $\min(f+1,\lfloor2E'/(s-1)\rfloor)$ and add $f$ to $E'$ and $\lfloor f/2\rfloor$ to $L$. These bound every continuation. Stop if
$$
g\ge\min\{E'-T_N,\lceil(B+L)/2\rceil\}.
$$
Either density fails or the cut suffices. At target order enumerate cuts with one fixed vertex and branch on an edge, skipping it or taking each available triangle on it. A packing of $g$ triangles requires $\sum\lfloor d_i/2\rfloor\ge3g$.

The runs at 11, 12, and 13 from order ten reached 131, 604, and 1,536 final nodes, respectively, with zero exceptions. For Windows compile [Lift.cs](Lift.cs) with `csc /optimize+ Lift.cs`, run `python small_orders.py --fetch` and `python perfiles.py`. The early exploratory divisor $m$ was discarded. The correct divisor is $m-1$.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/EXTREMO13.md)
