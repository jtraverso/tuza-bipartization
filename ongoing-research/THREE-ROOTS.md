# Three distinct roots and the last three levels at order 93

**Theorem.** Let $J$ be any simple graph of order $n\ge93$. Write $e=e(J)$, let $r$ be the largest number of edge-disjoint triangles and let $b=e-\operatorname{MaxCut}(J)$. Then
$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r.
$$

[The preceding proof](SAMPLING94.md) covers every larger order and $m=e-r\ge2143$ at order 93. We treat the remaining values $2140,2141,2142$. The change in the argument is to let the cut depend on how a vertex sees three specified vertices, and to test the conditional squares on the same sample. Every such cut is a cut of the whole graph. We only need five distinct vertices to compute its expected cost. The construction works at any order at least five under the coloring and opening hypotheses below.

## 1. A cut for each ordered triple

Assume $b\ge 2r+1$. Use the [opening rounds](DESCENSO128.md) at 12, 6 and 3. Let $T$ count the triangles opened through a given round. In the graph $K$ obtained by omitting the $T$ reserved sides, color free edges 2, other edges 1 and missing pairs 0. The free edges form a triangle-free graph. At the terminal evaluation use the final free graph. We have
$$
 e(K)=m+r-T,\qquad \operatorname{MaxCut}(K)\le m-r-1,\qquad B=m-3r+T-2.
$$
Consequently every sign assignment satisfies $\sum_{ij\in E(K)}s_i s_j\ge-B$, counting each edge once.

Choose distinct ordered roots $U,V,W$. Condition on them and prescribe a vector of means in $[-1,1]^{30}$. A vertex $x$ outside the roots uses entry $i(x)=c(U,x)+3c(V,x)+9c(W,x)$. The roots themselves use entries 27, 28, 29. Apply the [pairing of 74 independent classes](DESCENSO97.md), which is available by the [order-93 coloring check](window93.py). Write
$$
 \Phi(a,b)=ab-(1+ab-|a+b|)/73 .
$$
If $X,Y$ are independent uniform vertices of the entire graph, the conditional mean of
$$
 -\tfrac12\,1_{XY\in E(K)}\Phi(a_{i(X)},a_{i(Y)})-B/n^2
$$
is nonpositive. This follows by averaging the sign inequality over the random cut. We may restrict to any specified pattern of root colors. The second family of tests uses arbitrary real $f$ on the 27 outside entries. With $f$ zero at the roots, the conditional mean of $-f(i(X))f(i(Y))$ is the negative square of a mean.

## 2. Two more vertices suffice

Take $x,y$ uniformly ordered and distinct outside the roots. Put $d=n-3$ and $P(s,t)=1_{st\in E(K)}\Phi(a_{i(s)},a_{i(t)})$. In the cut use
$$
 -\frac{d(d-1)P(x,y)+2d\sum_{z\in\{U,V,W\}}P(x,z)
     +2\sum_{\{z,z'\}\subset\{U,V,W\}} P(z,z')+2B}{2n^2}.
$$
Indeed the ordered site pair is either outside with distinct entries, incident to one root, or a pair of distinct roots. A coincident pair contributes zero. For the square, writing $f_x=f(i(x))$, the correct expression is
$$
 -\frac{d(d-1)f_x f_y+d f_x^2}{n^2}.
$$
The second term keeps the diagonal contribution. Both expressions have precisely the conditional means used in Section 1.

Index a root pattern by $a+3b+9c$, where $(a,b,c)$ are the colors on $UV,UW,VW$. Use only $a\le b\le c$ and multiply the test on this event by the number of permutations of the three colors, namely 1, 3 or 6. This is a nonnegative multiplier on an ordered event. It requires no symmetry of the vector.

## 3. Combining the inequalities

Keep the [four-site function and piece inequalities](SAMPLING94.md), with the [two-root corrections](ROOTS.md). For an ordered five-vertex sample, apply the four-site collision mixture to the first four vertices. This preserves its unconditional mean. Add the tests above with nonnegative weights, then average over all 120 permutations. Take the minimum $g(B)$ of the result over the 567 isomorphism classes of complete three-colorings on five vertices with no triangle of color 2. To generate this list, extend every admissible four-site class in all $3^4$ ways, reject a new free triangle, and minimize the color word over permutations. Every admissible coloring occurs, by deleting one vertex and relabeling the remaining four.

The minimum is a lower bound on the mean. The new terms have nonpositive mean, so the [old upper bound](ROOTS.md#3-exact-comparison) $D/n^4$ is unchanged. In particular, **the term involving $B$ is inside the five-site minimum**. Replacing it by a fixed value from the optimization step would not suffice. [The verifier](three.py) groups affine functions of $B$ with equal slope by taking the least intercept. The certificate codes 6 and 7 denote the cut and square respectively. Each record gives the code, root pattern, 30 integers, and multiplier. Divide the entries by 1,000 for cuts and 10,000 for squares. The old codes and the scale $10^{10}$ are unchanged. For certificates without either new code we use the original four-site bound.

## 4. Exact coverage

Keep the [previous polarization](window93.py) and the [joint opening counts](RIGIDEZ96.md). The [joint calculation](joint93.py) gives the following numbers before the final comparisons.

| $m$ | Pairs $(r,m)$ after polarization | Histories $(r,m,t,v,u)$ |
|---:|---:|---:|
| 2140 | 239 | 23,988 |
| 2141 | 205 | 11,230 |
| 2142 | 181 | 4,293 |

[The integer loop](fast.py) applies the same [bounds on the search intervals](FRONTERA95.md). The upper expression is integral, so one may round the required lower bound up before testing. At fixed $t,v$, decreasing $u$ cannot increase $\lfloor H-\sigma u\rfloor+5(u-v)$, since $\sigma<5$. Thus a failed lower bound on this quantity rules out every smaller $u$. No monotonicity in a changing edge count or triangle count is needed.

For every history use the [sixteen certificates](dual93.json) at their indicated stages, with the same movement bound as at order 94. Four of these certificates use three roots. The [exact calculation](finish93.py) gives
$$
 \min_{\text{39,511 histories}}\max_{\text{certificates}}
 \frac{n^4g(B)-D}{10^{10}n^2}
 =\frac{111995045357}{7207500000000}>\frac{3}{200}.
$$
Thus each history contradicts at least one inequality. This proves the theorem. The split-graph consequence follows by Lemma 4 of the preprint.

Run the following commands in this directory. The first reconstructs the order-93 window, including the earlier levels, and tests every history. [Certo](certo93.cert.json) checks the final scalar comparison. The combinatorial implications and the coverage of the finite domain are separate from that comparison. There is no complete Lean formalization of this threshold.

~~~console
python -B -O finish93.py
certo verify certo93.cert.json --spec certo93.py --expect sign --complete
~~~
