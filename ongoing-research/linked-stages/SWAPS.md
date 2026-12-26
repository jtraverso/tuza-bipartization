# Choosing the initial packing

Keep the notation of [linked stages](LINKED-STAGES.md) and of the
[chain of stages](STAGE-CHAIN.md). Every argument so far starts from an
arbitrary maximum triangle packing $\mathcal P$ of $J$. We are free to choose it,
and a choice that is extremal for some quantity satisfies one inequality for
each exchange that would improve it.

## The inequality

Let $F_0$ be the leave of $\mathcal P$, that is, the graph of the edges in no
triangle of $\mathcal P$, and let $d(x)$ be the degree of $x$ in $F_0$. Choose
$\mathcal P$, among the maximum packings, with the smallest $\sum_xd(x)^2$.

**Lemma.** Let $abc\in\mathcal P$ and let $z$ be joined to $a$ and to $b$ by edges
of $F_0$. Then
$$
 d(z)\le d(c)+2 .
 \tag{1}
$$

**Proof.** Replace $abc$ by $abz$. The edges $az$, $bz$ are free and $ab$ belongs to
$abc$, so the result is a packing of the same size. The edges $az,bz$ leave $F_0$
and $ac,bc$ enter it. The degrees of $a$ and $b$ do not change, $d(z)$ decreases
by 2 and $d(c)$ increases by 2. By the choice of $\mathcal P$,
$$
 0\le (d(z)-2)^2-d(z)^2+(d(c)+2)^2-d(c)^2=4\,(d(c)-d(z)+2).
 \qquad\square
$$

The argument does not use the color of $cz$, which may be free.

## In a certificate

The first stage is the graph $J_t$ with free graph $F_0$. Its $r-t$ intact pieces
belong to $\mathcal P$. For $i\in\{0,1,2\}$ let $s_i\ge0$ be a price for the
triples in (1) for which $cz$ is absent, packed or free in $J_t$. For a piece $P$,
$$
 \sum_{(ab,z)}s_{cz}\bigl(d(c)-d(z)+2\bigr)\ge0,
 \tag{2}
$$
over the sides $ab$ of $P$ and the vertices $z$ joined to both ends by free edges.

The certificates already contain a [test for a piece and two vertices](../WINDOW91.md)
$z,w$ chosen independently and uniformly among the $n$ vertices. It compares the
prices of the three sides of the piece with credits which have nonnegative
average for each piece. The left side of (2) is such an average, since
$$
 d(c)-d(z)=n\,\mathbb E_w\bigl(1_{cw\in F_0}-1_{zw\in F_0}\bigr).
$$
The new credit for $(P;z,w)$ is the sum over the sides $ab$ with $az,bz\in F_0$ of
$s_{cz}\bigl(n(1_{cw\in F_0}-1_{zw\in F_0})+2\bigr)$, and the same with $z$ and $w$
interchanged. It has no charge on the other side of the certificate.

These prices are allowed in the record of the first stage only. After an opening
the free graph is no longer the leave of $\mathcal P$, and (1) can fail.

The upper bounds for $t,v,u$, the bounds for the number of witnesses and the
other inequalities hold for every maximum packing, so they hold for the chosen
one. Certificates with and without the new prices can be used in the same order.

## Effect

At order 55, for the history $(207,743;0,14,72)$ and stages 0, 1, 3 and 4 of the
chain, the slack after two rounds goes from −3.91 to −3.18 edges. With the largest
sum of squares instead of the smallest it is −3.88. These values are floating
point and are not part of a proof.

## The exact check

[`verify_linked.py`](verify_linked.py) adds the credit to the archived test of the
pieces and requires three nonnegative integers, at the first stage only.
[`audit_swaps.py`](audit_swaps.py) enumerates all the maximum packings of random
graphs with seven and eight vertices. It checks (1) for those that minimize the
sum of squares, checks that the credit of the verifier averages to (2), and
checks that other maximum packings violate (1).

These results have no complete Lean proof and no independent audit.
