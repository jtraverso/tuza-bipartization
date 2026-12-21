# The extension to order 15

Every simple graph of order 15 with $e-r>52$ satisfies $b\le2r$. Use the [order-14 rule](EXTREMO14.md), breaking remaining ties by the fewest incident triangles. Twice that number is the sum of degrees inside the neighborhood. Every graph admits at least one such deletion sequence.

Enumerate possible subsequent insertion degrees. During a run of successive increases by one, each earlier vertex of the run must join the new vertex to maintain minimum degree. These vertices form a clique. At step $j$ after the core, an insertion of degree $d$ sees at least $d-j+1$ core neighbors. This lower bound is constant along a rising run. Apply [the block guarantee](BLOQUES.md) to the run. Its triangles meet no core edge, and different runs use disjoint edges. Add their guaranteed counts to the core packing before the forecast test. A limited packing search is used only to find witnesses. A failure to find one does not exclude a branch.

The [full computation](blocks15.c) from 12,005,168 roots tested 1,400,015,313 extensions after tie filtering. It found no exception. Reproduce after obtaining the catalog with

~~~console
cc -O3 -march=native -shared -fPIC blocks15.c -o blocks15.so
python -u blocks15.py 10 15 10
~~~

Use a DLL on Windows. No sampling argument is used.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/EXTREMO15.md)
