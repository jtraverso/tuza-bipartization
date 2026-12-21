# Transferring prices between orders

**Partial result.** At order 94 the bipartization bound $b(J)\le2r$ holds whenever $m=e-r\ge2190$. Under the density hypothesis this leaves $2186\le m\le2189$.

For $m\ge2233$ add an isolated vertex and use [order 95](ROOTS.md). For $2186\le m\le2232$ use [the pruning test](PODA80.md) through $r=54$, and thereafter the necessary balanced-cut inequality
$$
\left(\binom n2-\lfloor n^2/4\rfloor\right)(m+r)\ge\binom n2(2r+1).
$$
This leaves 31,521 pairs. It also gives $r\le755$, and the [74-class argument](DESCENSO97.md) applies by the critical-order and clique tests in the verifier.

## A uniform transfer error

Let $n\le n_0=95$ and retain the local triangle and path comparisons verified at $n_0$. The coupling still requires 74 independent classes. Recompute the four-site minimum and all diagonal terms at the actual order $n$. The change in the piece credits is small because triple witnesses and witnesses of surviving triangles are rare.

In the notation of [the price inequalities](DESCENSO97.md), triple detection has probability at most $1/n$ and pair detection at most $(q-1)/n$ for an intact piece in a nonterminal round. The old triangle credit therefore has conditional expectation at least
$$
-\left(\frac1n-\frac1{n_0}\right)
 \left(\frac Cn+E+\frac{(q-1)^2H'}n\right).
$$
Indeed subtract the actual-order expression, whose mean is nonnegative. The terms containing products of indicators cancel. At the terminal stage $H'=0$. The old path credit remains nonnegative in expectation since $q/n\ge q/n_0$.

There are at most $r$ intact pieces. The two edge orientations give factor two, and the $n^4$ scaling leaves $n^2$ times the expected charge per piece. Thus adding
$$
\frac{2r(n_0-n)}{n_0}\left(C+nE+(q-1)^2H'\right)
$$
to the upper bound suffices. In [the verifier](transfer94.py) replace $r$ by 755, divide by $n^4$, round up and add to the constant coefficient of the **upper** bound only. In an old nine-entry cut vector, append the old values at indices $a$ and $3a$ for roots of color $a$. This embeds the earlier tests in [the eleven-entry construction](ROOTS.md).

## Results

Apply [the recurrence and joint-history test](FRONTERA95.md) with the actual order and full diagonal exclusion. The 58 old price sets and five new ones leave 1,196 pairs after polarization. Intersecting the four stages leaves [10,030 histories](next94.json). Ten further [local price sets](prices94.json) checked at 94 itself reduce this to [8,388 histories](left94.json) on 369 parameter pairs.

| $m$ | After transfer | After the additional tests |
|---:|---:|---:|
| 2186 | 7,478 | 6,140 |
| 2187 | 2,111 | 1,844 |
| 2188 | 412 | 380 |
| 2189 | 29 | 24 |

Run `python -B -O transfer94.py` and `python -B refine94.py`. A surviving history is a tuple of necessary counts. Whether any such graph exists remains open.
