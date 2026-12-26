# Fourteen triangles and the bound T minus 27

**Theorem (computer-assisted).** Let $J$ be a finite simple graph with $n\ge21$ vertices, $e$ edges, and maximum edge-disjoint triangle packing number $r$. Write $T=\lfloor n(n-1)/4\rfloor$, $Q_i=\lfloor(n-i)^2/4\rfloor$, and $h=e-3r$. Then
$$
 e-r\ge T+1,\quad h\ge T-27\quad\Longrightarrow\quad b(J)\le 2r,
$$
where $b$ is the minimum number of internal edges in a bipartition. In particular the second hypothesis is automatic for $r\le14$. Indeed $h=(e-r)-2r\ge T+1-2r$. This result concerns arbitrary graphs. The unrestricted sufficient order in this line of work remains 59.

The proof divides the orders according to the cost of a minimum cut of an enlarged leave. The last two columns give the numbers of patterns and parameter tuples checked by the two programs in this note.

| Orders | Low-cost argument | Remaining cuts | Patterns | Tuples $(n,f,k)$ |
|---|---|---|---:|---:|
| 21–24 | Four monochromatic triples | Degree sum and two exceptional cases | 100 | 268 |
| 25 | [Previous proof](TWELVE.md#7-two-further-passes-at-24-and-25) | Same proof | 0 | 0 |
| 26–36 | Four-triple contact bound | Degree sum and three variance exclusions | 0 | 514 |
| 37 and above | Pentagon cuts | No other cases | 0 | 0 |

## 1. Two new leave sizes

The [preceding theorem](THIRTEEN.md) settles $h\ge T-25$. It suffices to consider $h=T-27,T-26$, whence $r\ge14$. Order 25 was already covered in [the earlier two passes](TWELVE.md#7-two-further-passes-at-24-and-25).

Choose a maximum packing minimizing the degree square sum of its leave $H$. Open $p$ triangles with at least three witnesses on a side in $H$, as many as possible up to $r-5$, and call the enlarged triangle-free graph $F$. We use [the reservation lemma and the degree exchange](TWELVE.md#1-three-witnesses-suffice). The untouched triples satisfy the two-side rule in $F$. Here a witness of $uv$ is a common neighbor of $u$ and $v$. If two sides of a triple have witnesses, the rule requires all witnesses on the triple to be the same single vertex. If $f=e(F)=h+2p\ge Q_1-5$, apply the [dense leave argument](DENSE-OPENINGS.md#the-exchange-argument). This includes $p=r-5$, since $h+2r-10\ge T-9\ge Q_1-5$ for $n\ge21$.

Thus each untouched triple is light in $H$, with at most two witnesses per pair and at most $z+2$ contacts with any $z$ vertices outside it. At a cut minimizing the internal cost $c=b(F)$ let $X$ count the crossing edges of $H$ and $u$ the monochromatic untouched triples. Restoring the $p$ bases and $r-p$ untouched triples costs at most $r+2u$. A counterexample requires
$$
 2u\ge15-c,\qquad X\ge T-27-c. \tag{1}
$$

## 2. A uniform pentagon argument

At $37\le n\le44$ we claim $c\le9$. We give the changed constants in the [pentagon proof](THIRTEEN.md#2-pentagon-cuts-from-order-33). Set $A_i=5i^2+2i(n-5i)$. Removing shortest odd cycles successively, $i$ pentagons account for at most $A_i$ edges. A shortest odd cycle is induced and each outside vertex has at most two neighbors on it. The comparisons
$$
 A_i+2(n-5i)-7+Q_{5i+7}<T-27\quad (i=0,1),\qquad
 A_2+Q_{11}+1<T-27
$$
exclude longer cycles at either of the first two steps and a third odd cycle. With two pentagons the total deficit $Q_2+4-f$ is at most four. Each part of the bipartite remainder has a vertex seeing all of the other part and two vertices of each pentagon. Otherwise the missing contacts, missing cross pairs and imbalance would total at least $\lfloor(n-10)/2\rfloor$. Place the two disjoint contact pairs on each cycle opposite their respective vertices. There are no internal edges among those placed so far. Each of the two remaining vertices has exterior degree product at most four. If one exterior degree is at most one, pay one there, one on its own cycle and at most two on the other. Otherwise both exterior degrees are two and the average of the two costs is at most four. Allowing one edge between the final vertices gives nine.

With one pentagon put $z=n-5$, write $a,b$ for the exterior part sizes, $D$ for the number of missing cross pairs, and $U=19-\lfloor z^2/4\rfloor+ab$. The deficit $Q_1+1-f$ is at most 19, so at most $U-D$ contacts are missing. Call a vertex good if it has two contacts and misses at most one opposite vertex. If both parts contain good vertices, adjacent good vertices exist. Indeed, if no such pair exists, every double-contact vertex misses at least one opposite vertex, and there are at least $2(z-U+D)-2D\ge26$ good vertices altogether, impossible without an adjacent good pair. Use the contact pairs of two adjacent good vertices, paying at most four, and place the fifth vertex for at most $1+\lfloor\sqrt D\rfloor\le5$.

If the part of size $a$ has no good vertex and $k$ vertices there have two contacts, then $2k\le D$ and $a-k\le U-D$. Hence $D\le2(U-a)\le6$ and $b>2(U-a)$. The opposite part has a vertex with two contacts that sees the entire first part, since otherwise $b\le U-a+k\le2(U-a)$. Only three cycle vertices can therefore have neighbors in both parts. The sum of squares of their smaller exterior degrees is at most $2D$, since every missing pair has at most two common cycle contacts. Their cheaper placements cost at most $\sqrt{6D}\le6$ in total. They cannot give a constant placement of the cycle, which would cost at least $2\min(a,b)-U+D>\sqrt{6D}$. This adds at most three cycle edges.

Now (1) forces at least two monochromatic triples. The [two-triple contact bounds](TWELVE.md#2-the-common-reduction) give $X\le\max(Q_3+4,Q_6+n+1)<T-36$, a contradiction. At $n\ge45$, $T-27\ge Q_2+5$ and $Q_1+1-f\le28-\lfloor n/4\rfloor\le17$. The [one-pentagon argument](FIVE-RESERVES.md#an-order-independent-way-to-use-the-reserves) gives $c\le5$ and $X\ge T-32>Q_3+6$, again impossible. The three numerical comparisons for $n\ge45$ follow by checking 45 through 48, then increasing $n$ by four. Under this shift $T$ grows by $2n+3$ and $Q_i$ grows by $2(n-i)+4$.

## 3. Inexpensive cuts below order 37

At $n=26$ put $C=7$. At $27\le n\le36$ put $C=8$. If $c\le C$, at least four untouched triples are monochromatic. The [four-triple bound](THIRTEEN.md#3-the-low-cost-cases) gives
$$
 X\le\max(Q_4+6,Q_5+9)<T-27-C.
$$
For $21\le n\le24$ use $C=7$. Again at least four triples are monochromatic. The [crossing matrix verifier](light14.cpp) applies the same 25 patterns as before, taking $X\ge T-34$. After generating the crossing matrix it places between $\max(0,T-27-X)$ and $\min(7,T-26-X)$ internal edges of $H$. Every selected triple has the two-side rule and the witness cap two in $H$. A witness $y$ opposite $x$ must have $d_H(y)\le d_H(x)+2$. At each vertex $v$ its internal degree in $H$ cannot exceed the number of opposite vertices meeting none of its internal $H$-neighbors. Indeed triangle-freeness forbids the other crossing edges in $F$, and switching $v$ cannot decrease the cost in $F$. Finally we require ten further pair-disjoint triangles respecting energy and the two-side rule without the cap. This last test takes place in $H$ and therefore allows the additional triangles to include heavy ones. The [results](light14.txt) exclude every pattern. Of 654,686,714 completed crossing matrices, the internal-edge search reaches 968 completions satisfying the vertex switch test. Only eleven completions reach the final packing test. None supports the ten additional triples. The counts include repeated representatives. See the [matrix proof](TWELVE.md#5-four-light-triangles-at-1821) for the partial row bounds and symmetry conventions.

## 4. The remaining cuts

As in the [degree-sum argument](TWELVE.md#4-an-edge-maximizing-the-sum-of-degrees), choose an edge of $F$ maximizing its endpoint degree sum $q$. Its neighborhoods are disjoint independent sets. The remainder has size $k=n-q\le n-\lceil4f/n\rceil$. We use $k\le5$ at orders 21–24 and $k\le4$ at orders 26–36. The only exceptions to these numerical ceilings are as follows.

* At $(n,f,k)=(22,88,6)$ equality in $\sum_v d_F(v)^2\le qf$ and Cauchy–Schwarz forces regularity of degree eight. Here $p=0$, so every untouched triple has degree sum at most 21, a contradiction.
* At $(21,78,6)$ we have $q=15$, $F=H$, and
  $$
  \sum_v(d_F(v)-7)(d_F(v)-8)\le15\cdot78-15\cdot156+56\cdot21=6.
  $$
  The summands are nonnegative integers. A vertex of degree at least nine would have at least nine neighbors of degree at most six, impossible. The degree-eight vertices are independent, so at most nine exist by the edge count. Reaching degree sum 156 forces nine vertices of degree eight and twelve of degree seven. Even the smallest triple degree sum is 21, exceeding 20.
* At $(26,135,5),(26,136,5),(27,148,5)$ we again have $F=H$. Choose fourteen untouched triples with incidence counts $m_v$. Their sum is 42. If $M=\max m_v\le4$, then $\sum m_v^2\le168$. Otherwise every triple outside a fixed group of $M$ through one vertex misses at least $M-3$ members of the group. Counting intersecting pairs gives
  $$
   \sum m_v^2\le 42+2\left(\binom{14}2-(14-M)(M-3)\right).
  $$
  Let $B$ be the maximum of 168 and this expression over $5\le M\le\lfloor(n-1)/2\rfloor$. Centering both the incidence and the degree vectors, and using $\sum m_vd_F(v)\le14(n-1)$, yields
  $$
   0<84f-14n(n-1)\le\sqrt{(nB-42^2)(nqf-4f^2)}.
  $$
  The left square exceeds the right square by $2\,487\,160$, $4\,551\,248$, and $5\,672\,592$, respectively.

Zero remainder gives a bipartite graph. For clarity, let $A,B$ be the independent neighborhoods of the two pivots, with $|A|=a$, $|B|=b$, and let $R$ be the remaining $k$ vertices. Order the sides so that $e(A,R)\ge e(B,R)$. For each vertex write its neighborhood in $R$ as a mask. Both pivots have empty masks. Two intersecting masks on opposite sides force a missing pair. Also a vertex of $B$ has degree at most $a$ by the edge to the pivot in $A$. Thus if its mask has size $w$ and intersects $j$ masks across the cut, at least $\max(j,w)$ cross pairs at this vertex are missing. Relative to $ab+e(R)+e(A,R)$ this column loses at least $\max(0,j-w)$ edges. The same reasoning bounds the losses on the other side separately. We only add losses over distinct vertices on one side. For each other $k$, the [degree-sum verifier](pairs14.cpp) applies the [same reconstruction](TWELVE.md#reconstructing-the-remaining-graphs) with the larger contact total first, cost floor $C+1$, and
$$
 p=\lfloor(f-(T-27))/2\rfloor,\qquad L=14-p,\qquad D_*=2+2p.
$$
Indeed the parity of $f$ identifies $h$. At least $L$ pair-disjoint independent triples are required with witness cap $D_*$ and the two-side rule in $F$. Each additional witness beyond the original two uses a released edge. For each tested cut, its cost plus twice the number of monochromatic candidates must exceed fourteen by (1), since this count includes every monochromatic untouched triple. At orders above 32 the preliminary tests already reject every rectangle before reconstruction. The program explicitly stops if reconstruction is ever requested there.

### Reserving compatible triples before the cross pairs are fixed

Here is a bound that works for any order. We use it at 21 and 22. Keep $A$ and $B$ opposite and choose the cheapest placement of $R$ with this restriction. Its cost $c'$ is independent of which optional cross pairs between $A$ and $B$ are present. Suppose $D$ further deletions remain. For any completion, the number $u$ of monochromatic untouched triples satisfies
$$
 u\le P+\sum_{v\in R}\left\lfloor m_v/2\right\rfloor+S. \tag{2}
$$
The three terms bound the numbers of triples meeting $R$ in at least two, exactly one, or zero vertices.

* $P$ counts same-side nonedges in $R$ with at most $D_*$ common neighbors. All incidences of $R$ are fixed. Charge one such pair to each triple of the first kind. The charges are distinct.
* For $v\in R$, let $U$ be the neighborhood class on its side, either $A$ or $B$. Count in $m_v$ the vertices $x\in U$ nonadjacent to $v$ with at most $D$ current common neighbors and no permanent common neighbor. Indeed, for a triple $vxy$ the pair $xy$ has the opposite pivot as a witness. That pivot misses $v$. By the two-side rule both $vx$ and $vy$ must have no witnesses in the completion. Each current witness costs a distinct deletion for a fixed pair. For fixed $v$ the choices of $x,y$ consume disjoint pairs of vertices, since reusing $x$ would repeat $vx$.
* For a triple contained in one neighborhood class, the opposite pivot already sees all three vertices. Every other vertex must eventually see at most one. Let $d_z$ be the current number of contacts of $z$ with this triple. Count it in $S$ only if no other vertex has two permanent contacts and
  $$
   \sum_z (d_z-1)_+ -2 \le D .
  $$
  Indeed the pivot accounts for the two subtracted units, and each deletion can remove only one unit. The code computes the sum before subtraction as the number of vertices seeing at least two members plus the number seeing all three.

It is safe to test only some permanent incidences. The program uses contacts in $R$, those of both pivots, and the already fixed rows of $A$. If $c'+2(P+\sum_v\lfloor m_v/2\rfloor+S)\le14$, the whole branch is excluded by (1). This is where compatibility helps even before a single full graph is built. For instance, five individually possible partners of $v$ permit at most two triples containing $v$ and two such partners.

The table compares actual completions reached with and without (2). Both runs give the same exclusion in each of these five cases. These counts measure the reduction in the search, not distinct isomorphism classes.

| $n$ | $f$ | $k$ | Without (2) | With (2) |
|---:|---:|---:|---:|---:|
| 21 | 78 | 2 | 39,405,510 | 79,793 |
| 21 | 78 | 3 | 964,945,691 | 18,752,538 |
| 22 | 88 | 2 | 61,487,391 | 150,588 |
| 22 | 88 | 3 | 577,183,427 | 9,689,029 |
| 22 | 88 | 4 | 610,486,019 | 22,629,491 |

The [saved comparisons](pairs14.txt) cover every $T-27\le f<Q_1-5$ with these remainder sizes. No case passes all tests. This completes the proof.

## 5. Reproduction

Run the [preceding checks](THIRTEEN.md#5-reproduction) and the following commands from this directory, with assertions enabled. Compile the two executables with the usual platform suffix.

~~~sh
python -B check_fourteen.py
g++ -O3 -std=c++20 light14.cpp -o light14
g++ -O3 -std=c++20 pairs14.cpp -o pairs14
python -B check_fourteen.py --replay
~~~

The records in [light14.txt](light14.txt) list order, pattern index, recursive calls, crossing matrices, matrices passing the edge budget, matrices passing the initial degree requirements, completions passing the switch test, and final packing tests. In [pairs14.txt](pairs14.txt) each record gives the packing threshold 14, order, free size, remainder size, first sides tried, rectangles tested, reconstruction calls, completions, completions passing degree sums, and completions with enough individual proposals.

To reproduce a single line of the comparison table, use `./pairs14 21 78 14 3` with the desired order, free size, threshold 14, and remainder size. The completion count is the third number from the right. For the baseline compile the same source with `-DNO_RESERVE_BOUND`. This comparison is optional.

The short check verifies the arithmetic, the two exception arguments by degree and variance, and the exact index ranges. Full replay regenerates the counters from the finite searches. As in the previous proof, the counters include repeated representatives. These are written proofs with integer verification. The frozen preprint and its Lean coverage are unchanged.
