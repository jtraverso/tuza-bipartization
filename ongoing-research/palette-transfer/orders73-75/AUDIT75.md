# Recheck of the order-75 closure

The proof revision is [c4ad109](https://github.com/jtraverso/tuza-bipartization/tree/c4ad1092f8e213087132284109e719e021834e28).
The recheck confirms the residual bipartization implication from order 75.

At order 75, \(2(e-r)>\binom{75}{2}=2775\) gives \(m=e-r\ge1388\).
For \(m\ge1426\), an isolated vertex gives
\(2m>\binom{76}{2}=2850\) and preserves \(e,r,b\).
Thus the exact scope needed at 75 is \(1388\le m\le1425\).

The [seed and bridge archives](README.md#linking-the-canonical-and-subsystem-windows)
record the reduction from 6,923 to 1,517 and then to 1,145 profiles.
The next transfers reduce 1,145 to 1,030, then remove 11 and 16
profiles. The scope checker matches the resulting 1,003 profiles to
the input bounds and the continuation certificates, with zero left.
The stored inputs, continuation checks, and final scope agree in
both mirrors. The audit checked 73 digests in each mirror.

The simultaneous exchange comparison uses two distinct witnesses
of an intact triangle \(xab\). The four free sides form the simple
path \(a,z,x,w,b\). The opening request preserves \(xab\) while
freeing the whole path. Removing \(xab\) then permits two
edge-disjoint replacements. This gives the five-position partner
restriction at every stage and a zero charge at the terminal
stage, where every color-1 edge is intact.

All 34 continuation archives were evaluated again with the
independent integer and rational checker. The
[recheck transcript](ambient/order75-recheck.txt) records the
individual profile counts and the final success.
