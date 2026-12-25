# Certo certificates for the new order-73 records

Each file certifies one numerical exclusion made by a new order-73 cut
record. The variables are \(r,m,y,k,L\) and convex weights on the
lower-hull lines of the diagonal cost. The certified
polynomial is the weighted sum of the scaled margins minus \(10^{-6}\).
It is nonnegative on the box printed by certo, so every margin is
strictly positive there and the record excludes that opening history. The movement fees are at most their caps, which is why \(L\)
runs over \([0,L_0]\).

~~~console
certo verify a0_1000000.cert.json
~~~

All 101 files verify with certo 0.40.0 at degree `complete`.

These certificates do not cover three things. They take the integer row
of each record as given; `verify_batch73.py` recomputes that row from the
cut matrices. They do not cover the archived records inherited from orders
73 through 75. They do not prove the combinatorial lemmas. The
exclusion of order 73 rests on `verify_batch73.py`, not on these files.

`make_boxes.py.txt` is the generator as it was run. It reads working files
of the search that are not in this repository.
