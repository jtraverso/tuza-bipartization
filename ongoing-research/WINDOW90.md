# Five-vertex certificates below 91

For every finite simple graph $J$ on $n\ge90$ vertices,
$$
2(e(J)-r)>\binom n2\quad\Longrightarrow\quad b(J)\le2r,
$$
where $r$ is the maximum size of an edge-disjoint triangle packing and $b$ the minimum number of internal edges in a bipartition.

## The calculation at 90

[The preceding theorem](WINDOW91.md) deals with larger orders. If $m=e-r\ge2048$, add an isolated vertex to reach 91 without changing $m,r,b$. The remaining orders and counts in this note are checked separately. At 90 we have $2003\le m\le2047$. The [low-density lemma](PODA80.md) handles $r\le50$. In a counterexample a balanced random cut has expected internal cost at least $2r+1$. Thus, with $T=\binom n2$ and $I=T-\lfloor n^2/4\rfloor$, we may restrict to $r(2T-I)\le Im-T$.

Use [the same reduction](WINDOW91.md#reduction-of-the-integer-domain) on this interval. The independent-class pairing and the transfer bound are checked at the new order. The integer capacities after polarization leave **2,791** pairs. Intersecting all four stages at the same cumulative opening counts leaves **1,384,167** histories. The nonzero counts, by consecutive $m$ starting at 2003, are

~~~text
411222 312436 229987 163978 111104 71769 42760
23626 11336 4472 1272 195 10
~~~

## Using the prices at a different order

A price chosen on a larger graph need not be feasible at the new order. For the final tests one can increase every entry in the common pair-price table by the same integer, keeping the last three path fees fixed. Each triangle comparison contains three of these prices and each path comparison contains two. Thus one can cover the largest local deficit, recompute the five-vertex minimum, and test where the corrected inequality still gives a strict contradiction. This repair is only a way of finding candidates. The [local verifier](hybrid.py) checks the submitted prices from scratch.

For each surviving history and the stage of a certificate, use its actual $B=m-3r+T'-2$, with $T'$ the number already opened at that stage. The [three-root calculation](THREE-ROOTS.md) and [five-vertex averaging](WINDOW91.md) give the necessary inequality
$$
D\ge\lceil n^4 g(B)\rceil
$$
in integral certificate units, with $D$ as in [the exact comparison](ROOTS.md#3-exact-comparison). Discard only strict violations. Of the [103 certificates](dual90.json), 26 are terminal tests, 31 concern threshold 3, 21 concern threshold 6, and 25 concern threshold 12. The first 64 leave 15,338 histories. The full list leaves zero.

## Reproduction

~~~console
python -B audit_five.py
python -B -O window93.py 90
certo verify certo_lower.cert.json --spec certo_lower.py --expect sign --complete
~~~

[The domain calculation](window93.py) and [the integer comparisons](check_window.py) use exact arithmetic. [Certo](certo_lower.cert.json) verifies only $P-3R\ge0$ for the [movement estimate](DESCENSO97.md) over the full interval $80\le n\le90$. This scalar check alone does not establish any order. The explicit result has no complete Lean formalization.
