# Sampling around a fixed triangle or path

**Theorem.** Let $J$ be a finite simple graph of order $n\ge94$. Write $e=e(J)$, $r=\nu_3(J)$ and $b=e-\operatorname{MaxCut}(J)$. Then
$$
 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r .
$$

The [order-95 theorem](ROOTS.md) leaves $n=94$. The [first reduction](TRANSFER94.md) leaves [8,388 histories](left94.json). We strengthen the two local averages in the price argument. Both changes work at every order $n\ge5$. They preserve the independent sampling used in the cut and square inequalities, including all coincidences.

## The four vertices

Write $c$ for the edge coloring of [the opening argument](DESCENSO97.md), with zero on the diagonal. For a function $F$ on four labeled sites let $\overline F$ denote its average over all permutations. Previously we bounded its mean from below by the smallest $\overline F$ on the 56 admissible four-vertex types. This allowed a type to have arbitrarily little mass on the configurations obtained by identifying some of its vertices.

Take four **distinct** uniformly ordered vertices $D$. Independently draw a map $f:[4]\to[4]$ with probability
$$
 \frac{(n)_k}{(4)_k n^4},\qquad k=|\operatorname{im}f|,
$$
where $(n)_k$ is a falling factorial. Every fixed ordered tuple with $k$ distinct entries has probability $n^{-4}$, since there are $(4)_k$ compatible maps and each prescribes $k$ entries of $D$. Thus a valid lower bound is
$$
 g=\min_D\sum_f\frac{(n)_k}{(4)_k n^4}\overline F(D\circ f).
$$
A collapsed pair receives color zero. The free graph remains triangle-free, so this minimum is at least the previous one **for the same prices**. We also optimize the prices anew. The [first calculation](diagonal.py) uses 256 maps. The [second](audit94.py) uses the 15 equality partitions and 24 permutations.

## A fixed piece

Keep the inequalities for [triangles and paths](DESCENSO.md) with the [witness credits](DESCENSO97.md). Fix one such piece $P$ with three vertices. Inside it the three colors are $1,1,1$ for a triangle and $1,1,0$ for a newly opened path, with the missing side joining its endpoints. Let $L(x,y)$ be the local slack, namely the sum of edge prices and any path fee, less the witness credit and the auxiliary cut and square terms averaged over piece orders. This function is symmetric in the two test sites. The proof needs its mean to be nonnegative for this particular piece.

Put $d=n-3$. Take a uniformly ordered pair $x,y$ of distinct vertices outside $P$. For every admissible pattern of their contacts require
$$
\begin{aligned}
0\le {}& d(d-1)L(x,y)+\tfrac d2[L(x,x)+L(y,y)]\\
 &+d\sum_{a\in P}[L(x,a)+L(y,a)]
 +\sum_{a,b\in P}L(a,b).
\end{aligned}
$$
Taking expectations gives the sum of $L$ over all $n^2$ ordered pairs. The first term counts distinct outside sites, the second counts the outside diagonal, the third counts both orders of a mixed pair, and the last counts the nine internal pairs. All new terms are determined by the contacts already recorded. This permits a negative slack on a single pattern if the forced contributions compensate it.

The [contact table](contacts.py) groups the outside patterns up to piece symmetry. A free edge between the sites forbids a shared free neighbor. On a path a site cannot see both ends of an arm by free edges. On an intact triangle two sites each seeing a pair must see the same set, and two triple witnesses cannot be distinct. Retaining extra patterns only strengthens the test. The second computation expands the ordered roles directly. All coefficients in the [price file](dual94.json) are integers. Floating-point linear optimization selected candidates and plays no role in verification.

## Closing order 94

Use [the two-root formula](ROOTS.md) for $F$ and its upper bound $D_0$ in the notation of that proof. Only the local minimum and the piece comparison change. For each $[r,m,t,v,u]$ take the four input and output counts and witness budgets of [the joint history](RIGIDEZ96.md) at order 94, with $m=e-r$. A certificate of stage index $0,1,2,3$ tests the terminal state or threshold $3,6,12$, respectively. Its gap is
$$
 (g n^4-D_0)/(10^{10} n^2).
$$
A positive gap contradicts $b\ge2r+1$. After each of the eleven tests in file order the counts remaining are
$$
3241,\ 1021,\ 382,\ 168,\ 92,\ 35,\ 13,\ 8,\ 5,\ 2,\ 0.
$$
The minimum over histories of the largest gap is
$$
 \frac{219927206093}{2761250000000}>\frac{79}{1000}.
$$

Run the commands below in order. The [audit](audit94.py) compares both ways of computing the local inequalities and all history gaps. The two calculations share the history list and earlier mathematical inputs. [Certo](certo94.cert.json) verifies the scalar reserve from [this specification](certo94.py). The full proof combines the counting arguments with exact arithmetic. It has no complete Lean formalization.

~~~console
python -B -O transfer94.py
python -B refine94.py
python -B -O audit94.py
certo verify certo94.cert.json --spec certo94.py --expect sign --complete
~~~

## Continuing at order 93

For $m\ge2186$ add an isolated vertex and apply the theorem. For $2140\le m\le2185$ the [low-density test](PODA80.md) applies through $r=53$. The balanced cut gives $r\le755$ and the same 74-color test passes. Use the [transfer estimate](TRANSFER94.md) with the actual reference order of each certificate. Its original pointwise piece constraints imply the averaged ones at that reference order. Evaluate the four-site minimum at 93. Among 30,194 pairs the [polarization check](window93.py) leaves 1,203, distributed as follows.

| $m$ | 2140 | 2141 | 2142 | 2143 | 2144 | 2145 | 2146 | 2147 | 2148 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Pairs |239|205|181|153|134|125|108|55|3|

For $m\ge2143$, intersect all four stages at the same integers using [the joint-history test](FRONTERA95.md). This leaves 1,107 histories at 2143, 138 at 2144 and one at 2145. The [seven local certificates](prices93.json) are evaluated at 93 itself. They reduce 1,246 histories successively to 886, 364, 158, 44, 34, 30, and zero. Thus **$m\ge2143$ suffices at order 93**. This leaves the three values 2140, 2141 and 2142 under the density hypothesis.

Run `python -B -O window93.py`.
