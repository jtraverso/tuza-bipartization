# A monotone reduction of the opening counts

**Theorem.** Let $J$ be any simple graph of order $n\ge86$. Write $e$ for the number of edges, $r$ for the maximum number of edge-disjoint triangles, and $b$ for the minimum number of internal edges over all bipartitions. Then
$$
 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r.
$$

This continues the [result from 88](WINDOW88.md). It applies to arbitrary graphs. The split-graph consequence uses Lemma 4 of the [published preprint](https://doi.org/10.5281/zenodo.25457087).

## Two steps in the descent

Write $m=e-r$. Work first at 87 and then at 86. If $m>\lfloor n(n+1)/4\rfloor$, adding an isolated vertex reduces the assertion to the next order. For the rest, a counterexample has $b\ge2r+1$. With $T=\binom n2$ and $I=T-\lfloor n^2/4\rfloor$, averaging a balanced cut gives
$$
 (2T-I)r\le Im-T.
$$
The [low-density proof](PODA80.md) handles $r\le46$ at 87 and $r\le45$ at 86. For each remaining pair use [the same preliminary inequalities as at 88](WINDOW88.md), with all parameters evaluated at the actual order. In particular, the earlier prices include the [transfer allowance](TRANSFER94.md). The [polarization argument](DESCENSO99.md) gives upper bounds $U,V,Z$ on the cumulative counts $u,v,t$ of triangles opened through thresholds $3,6,12$, respectively. These counts satisfy $0\le t\le v\le u\le r$.

## Keeping just the largest admissible final count

The next argument works at any order with the same witness bounds. After obtaining the preliminary bounds we may use [paired moves](PAIRING.md) in the final comparison. With $N=n^2$, $\mu=43/100$, and $P,Q,R_*,a,c$ as in that note, put
$$
 H=a\left(\frac{m-r-1}{4\mu}+\frac{\mu N}{4}-m+2r\right)+cr,
 \qquad \sigma=2a+c,\qquad W(u)=\lfloor H-\sigma u\rfloor .
$$
A necessary condition at each stage is that the true nonnegative witness count can fit within the following upper bound.

| Test | Before | Through | Witness bound |
|---|---:|---:|---:|
| Terminal | $u$ | $u$ | coefficient zero |
| 3 | $v$ | $u$ | $W(u)$ |
| 6 | $t$ | $v$ | $W(u)+5(u-v)$ |
| 12 | $0$ | $t$ | $W(u)+5(u-v)+11(v-t)$ |

The coefficients 5 and 11 come from the [witness counts before the next opening](RIGIDEZ96.md). Take the [five-vertex comparison](WINDOW91.md) at each stage. For fixed before and through counts $y,k$, write the integer expression in [the cut inequality](ROOTS.md#3-exact-comparison) as $D_0+n c_6 L$, where $L$ is the witness count and $c_6\ge0$. Every record requires
$$
 D_0+n c_6 L\ \ge\ \left\lceil n^4 g(m-3r+k-2)\right\rceil .
$$
A zero coefficient gives a direct test. Otherwise round the resulting lower bound on $L$ up to the next integer. Take the largest of these requirements and zero. Denote it by $L_j(y,k)$ for stage $j$, with infinity for failure of a direct test. This includes both the preliminary and final comparisons.

Fix $v$. Among $v\le u\le U$ passing the terminal and threshold-three tests take the largest $u_v$, if one exists. This choice does not depend on $t$. For every fixed $t\le v$, the two remaining witness bounds are nondecreasing in $u$, because
$$
 W(u)+5u=\lfloor H+(5-\sigma)u\rfloor,\qquad 0<\sigma<5.
$$
The required lower bounds in these two tests are independent of $u$. Thus if any history with this $v,t$ survives, the one with $u_v$ survives too. No compatibility between matchings in two different graphs is assumed. The assertion is about necessary inequalities on the same three counts.

For an additional shortcut, threshold twelve requires
$$
 L_{12}(0,t)+11t\le W(u)+5u+6v\le W(U)+5U+6V .
$$
Discard any $t$ failing the rightmost comparison. As $v$ and then $u$ decrease, stop a search once even the smallest remaining left side is too large. The [projection verifier](envelope.py) uses just these comparisons. If new tests are added, the largest admissible $u_v$ must be recomputed. Testing only the former maximizers could miss smaller counts.

## Reproduction

| Order | $m$ | Pairs after polarization | Records by stage in table order | Survivors |
|---:|---:|---:|---:|---:|
| 87 | 1,871–1,914 | 4,028 | [37, 54, 28, 32](dual87.json) | 0 |
| 86 | 1,828–1,870 | 4,398 | [133, 104, 78, 84](dual86.json) | 0 |

For efficiency the [five-site verifier](three.py) computes the minimum of finitely many affine functions $t-sB$ by keeping their lower envelope. At increasing slopes $a<b<c$ with intercepts $x,y,z$, the middle line can be minimal on a nonempty open interval only if $(y-x)(c-b)<(z-y)(b-a)$. All comparisons are rational, including ties. This optimization changes no minimum.

~~~console
python -B audit_five.py
python -B -O window93.py 87
python -B -O window93.py 86
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
~~~

The two empty sets prove the two induction steps. The certificates verify inequalities on aggregate counts and five sampled vertices. The combinatorial reductions are written proofs. The explicit threshold has no complete Lean formalization.
