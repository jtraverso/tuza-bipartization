# Exhaustive extension to order 14

Use the [minimum-degree generation](EXTREMO13.md) from the 12,005,168 order-ten representatives. Among vertices of minimum degree delete one with the fewest neighbors of that degree. At insertion of degree $d$ the tied old vertices are the mandatory neighbors of degree $d-1$ and unchosen vertices of degree $d$. The new vertex has as many tied neighbors as there were mandatory vertices. Discard an extension only if another tied vertex has fewer. Omitting this test on small ties allows duplicates.

Apply the same forecast and packing-versus-cut test as at order 13. The complete run at 14 found no counterexample. [The driver](frontier.py) checks file hashes, lengths, and batches. After fetching the catalog run

~~~console
cc -O3 -march=native -shared -fPIC frontier.c -o frontier.so
python -u frontier.py 10 14 8
~~~

On Windows use a DLL. The last integer selects workers. Do not subsample the roots.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/EXTREMO14.md)
