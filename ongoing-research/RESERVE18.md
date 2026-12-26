# Counting compatible reservations at order 18

Let $J$ be a simple graph on 18 vertices with $e$ edges, packing number $r=\nu_3(J)$, and bipartization number $b(J)$. Put $T=\lfloor18\cdot17/4\rfloor=76$ and $h=e-3r$.

**Theorem (computer-assisted).** If $e-r\ge77$ and $h\ge51=T-25$, then $b(J)\le2r$. In particular this holds under the density assumption for all $r\le13$.

The proof combines the [previous reductions](THIRTEEN.md) with an inequality that bounds how many compatible triangles can be reserved in a given free graph. We use it before generating any specific family of triangles.

## 1. A counting lemma for arbitrary orders

Let $F$ be a graph and let $\mathcal S$ be a family of independent triples of $F$, no two sharing a pair. Assume the two-side rule. If two different pairs in a triple have common neighbors, then all three pairs have the same singleton set of common neighbors. Write $Z(F)$ for the number of nonedges with no common neighbor. Call a triple with three identical singleton witness sets a star triple. Let $A$ be any upper bound on the number of pair-disjoint star triples in $F$. Then
$$
 |\mathcal S|\le\lfloor Z(F)/2\rfloor+A. \tag{1}
$$
Indeed, each triple other than a star triple uses at least two of the $Z(F)$ pairs. Each such pair can be released without creating a triangle in $F$, and the two can be released together since the third pair is absent. A collection of these proposals need not be simultaneously feasible. Inequality (1) charges distinct pairs even when different proposals interfere.

Here is a useful choice of $A$ for a triangle-free $F$. Fix a vertex $v$, set $N=N_F(v)$, $P=V(F)\setminus(N\cup\{v\})$, and $B=P\cup\{v\}$. A row $R_x$ for $x\in N$ is its neighborhood in $P$. Write $F[P]$-neighborhoods as $D_i$, with $D_v=\varnothing$.

* Inside $B$ count the independent triples with one common center and no other vertex meeting them twice. In $F[B]$ such a triple either has this property already or has all three witness sets empty. In the latter case it needs exactly one row seeing all three. In either case a row seeing exactly two disqualifies it. The count includes $v$ in the row neighborhood for this test.
* For triples with one vertex in $N$ count **pairs** $i,j\in P$. Neither endpoint can be $v$. Require $ij$ absent, no row seeing both endpoints, and some row $R_x$ avoiding $i,j$ with
  $$
    D_i\cap D_j=D_i\cap R_x=D_j\cap R_x=\{y\}.
  $$
  These are necessary for a star triple $ijx$ since its center must be in $P$. All possible rows for the same pair together contribute at most one to a packing.
* Exactly two vertices in $N$ are impossible. Their common neighbor $v$ cannot also see a vertex of $B$.
* Inside $N$ count triples of pairwise disjoint rows, since $v$ is already a common neighbor. In particular, if the three smallest row sizes sum to more than $|P|$ this count vanishes.

The sum of the three counts is an upper bound $A$. To compute $Z$, count pairs inside $B$ with neither an edge nor a witness in $B$, excluding pairs hit by a row together with its implicit neighbor $v$. Add
$$
 \sum_{x\in N}\left|P\setminus\left(R_x\cup\bigcup_{i\in R_x}D_i\right)\right|.
$$
There are no further zero-witness nonedges. These formulas explain why the test can be updated one row at a time.

## 2. Eight cases suffice for the whole interval

The [twelve-triangle theorem](TWELVE.md) covers $h\ge53$. Assume $h=51$ or 52, so $r\ge13$. Choose a maximum packing minimizing the sum of squared degrees in its leave $H$. Open $p$ triangles with at least three witnesses on a side in $H$, taking as many as possible up to $r-5$. Keep the witnessed side as a base and add the other two edges to $H$. The [reservation lemma](TWELVE.md#1-three-witnesses-suffice) gives a triangle-free graph $F$ with $f=h+2p$ edges and $r-p$ untouched triples obeying the two-side rule in $F$.

We spell out why the [order-18 tests](THIRTEEN.md#the-remaining-window-at-18) work even for $r>13$.

1. Free sizes $f\ge67$ follow from the dense leave argument. This includes $p=r-5$. Thus all untouched triangles are light in $H$ and each untouched pair has at most $2+2p$ witnesses in $F$.
2. If a cut costs $c$ edges in $F$ and leaves $u$ untouched triples monochromatic, it costs at most $c+r+2u$ in $J$. Failure forces $2u\ge r+1-c\ge14-c$. For $b(F)\le5$ the old five-triple check needs only five monochromatic untouched triples and eight more triangles of the original packing. For higher costs the neighborhood checks require only $13-p$ compatible untouched triples, and a cut with $c+2u\le13$ still suffices. The cut tests bound $u$ by counting **all** candidates before any subfamily is chosen.
3. The value $p=\lfloor(f-51)/2\rfloor$ is fixed by $f$. At $55,56$ reconstruction still removes exactly two wedges and requires at least eleven surviving triples. All prior tests therefore apply unchanged.

Only $f\in\{51,52,53,54\}$ and $d=\Delta(F)\in\{7,8\}$ remain. In each case $b(F)\ge6$. The values $51,52$ require thirteen compatible triples. At $53,54$ the two spokes of one opening must be present and twelve compatible triples are required.

## 3. Exhaustion and checks

The [integer verifier](reserve18.cpp) uses the [maximum-degree pivot construction](TWELVE.md#the-high-cost-check-at-order-18). Choose a maximum-degree $v$ minimizing the cost of its neighborhood cut among tied vertices. The graph on $P$ has $k=17-d$ vertices. Enumerate its triangle-free shapes and fill the $d$ independent rows, requiring exactly $f-d-e(F[P])$ entries. The two degree classes have 20,622 and 2,783 shape records before pruning. Labels may repeat isomorphism classes.

Within equal adjacency prefixes we order vertices first by decreasing degree in $P$, then by decreasing sum of degrees of their neighbors in $P$, then by the next adjacency entries. More explicitly, choose the next vertex of maximal degree and then maximal neighbor sum in its prefix class, and refine each remaining class by placing its neighbors first. Rows are ordered by decreasing size and then increasing binary mask. Twin columns can be chosen with the earlier column hit first at their first difference, by taking the lexicographically smallest sorted row list over twin permutations.

The program uses five bits per column for the current degree offset $15-d+d_P(i)$ plus rows already incident to $i$. A value reaching 16 violates the degree bound. For up to eight switches $S\subseteq P$ it uses one byte per switch, initialized to $128-6+e(F[P])-e(S,P\setminus S)$. Each new row adds $\min(|R_x\cap S|,1+|R_x\setminus S|)$. This is the cheaper placement of $x$ after moving $S$ to the side of $N$. If even the largest remaining permitted row contribution repeated for every missing row leaves the byte below 128, the cut costs less than six. Only switches whose initial cost is below six are used here. No field carries into its neighbor. The degree offset is at most 16 at the test, and each byte is at most $128+8\cdot8$.

At the last row apply (1), then the pivot tie condition, the two-side rule, the cap, the cut tests, and pair-disjointness. The code uses the letter $p$ locally for $e(F[P])$, the cost of the pivot cut. A greedy pair cover of size below the required packing size suffices for rejection. For any vertex that occurs with $m$ other vertices in candidate triples, at most $\lfloor m/2\rfloor$ of its triples can be chosen. The rest of the required packing must exist off that vertex. These are necessary tests only. With one opening, try every wedge $ux,xw$ for which $u,w$ have at least four common neighbors including $x$. Removing the spokes must leave three other witnesses. For each witness $y$, minimum degree energy requires $d_H(y)\le d_H(x)+2=d_F(x)$ by the one-triangle exchange. We apply the same energy inequality to every remaining proposal in $H$. A surviving candidate cannot use a pair of the opened triangle. The final recursive search tests that enough proposals are simultaneously possible without reusing pairs. A surviving family would stop the verifier and print the graph.


## 4. Results and reproduction

| $f$ | $d$ | Eligible shapes | Rejected by (1) | Reconstructed | Enough individual triples after the pivot test |
|---:|---:|---:|---:|---:|---:|
| 51 | 7 | 19,988 | 35,905,118,532 | 63,165,308 | 16,985,492 |
| 51 | 8 | 2,674 | 19,133,837,167 | 27,005,529 | 15,126,912 |
| 52 | 7 | 19,708 | 10,720,321,019 | 15,012,532 | 2,143,881 |
| 52 | 8 | 2,556 | 6,840,315,095 | 5,201,349 | 2,354,521 |
| 53 | 7 | 19,345 | 2,933,110,065 | 5,002,425 | 989,082 |
| 53 | 8 | 2,399 | 2,253,672,024 | 2,434,043 | 1,571,417 |
| 54 | 7 | 18,522 | 683,362,805 | 547,789 | 97,985 |
| 54 | 8 | 2,259 | 688,414,587 | 386,724 | 209,273 |

No reconstructed graph survives all the tests. This proves the theorem. In the [preceding list](order18-twelve.txt) the new bound removes $(13,90),(13,91),(14,93),(14,94),(15,96),(15,97),(16,99),(16,100),(17,102)$. The [updated list](order18-thirteen.txt) contains 46 pairs and 206 minimum-degree profiles. Its first two pairs are $(14,91),(14,92)$. Each line gives $r,e$ followed by the possible minimum degrees under the tests so far.

The [15 runs](reserve18.txt) partition the shapes by their one-based index modulo the number of parts. The fields after `PASS` are $f,d$, residue, modulus, number of shapes before partitioning, number eligible in this part, recursive calls, and the last three counts in the table. These are search counts with possible repetitions. For instance the last column precedes the joint packing test.

Run the [previous checks](THIRTEEN.md#5-reproduction) and then, in the same directory, run the following with assertions enabled. Use the platform's usual executable suffix.

~~~sh
python -B check_reserve18.py
g++ -O3 -std=c++20 reserve18.cpp -o reserve18
python -B check_reserve18.py --replay
~~~

The short check verifies coverage of the parts and the profile reduction. Full replay repeats the finite searches and compares every counter. These are integer verifications accompanying the written proof. They do not extend the Lean formalization.
