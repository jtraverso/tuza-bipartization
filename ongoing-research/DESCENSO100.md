# Coupled cuts and repeated roots

For the last admissible order in $100,\ldots,103$, set $N=100$. The density window and cut bound are
$$
 -1/(4N)+1/(2\cdot103^2)\le\epsilon\le1/(4N).
$$
$$
 B=d-4x+t-2/103^2.
$$
Pair the vertices uniformly, adding one dummy vertex if needed. Use an independent uniform random variable per pair, and place the positive intervals for the two endpoints at opposite ends of the unit interval. For means $a,b$, their expected sign product when paired is $|a+b|-1$. Otherwise it is $ab$. The probability of pairing is at least $1/103$. Since $1+ab\ge|a+b|$, the expected product on an edge is bounded above by
$$
 \Phi(a,b)=ab-\frac{1+ab-|a+b|}{103}.
$$
Consequently
$$
 -\tfrac12\mathbb E[1_{ij\in K}\Phi(a_i,a_j)]\le B .
$$
Use this only for cuts. Products in the conditional squares remain unchanged. Weight the two-root tests by
$$
 1-\frac{n}{103}1_{u=v}.
$$
This nonnegative weight removes a mass $1/103$ from the zero-color root probability. On coincident roots both site indices have the form $4c$, so the correction is a three-site expectation.

The [verifier](verificar100.py) and [second evaluation](verdiag.py) use the [terminal step](DESCENSO104.md) and backward stages. The intermediate threshold 102 used 52 bands. For the remaining integer search, each certified strip has the form
$$
 l/10^6\le x\le h/10^6,\qquad -k/10^6\le\epsilon\le1/(4\cdot96).
$$
At a shared endpoint use the widest applicable strip. Intersect with the balanced-cut inequality in [the next step](DESCENSO99.md).

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO100.md)
