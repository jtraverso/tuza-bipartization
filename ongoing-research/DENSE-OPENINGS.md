# Four simultaneous openings in a dense triangle-free leave

Let $J$ be a simple graph of order $n$. Write $e=e(J)$, let $r$ be the largest number of edge-disjoint triangles, and let $b(J)$ be the smallest number of internal edges of a bipartition. Define
$$
 T=\lfloor n(n-1)/4\rfloor,\qquad M=\lfloor(n-1)^2/4\rfloor,\qquad h=e-3r.
$$

**Claim (computer-assisted).** Suppose $n\in\{18,19,20\}$ and $e-r\ge T+1$. Then
$$
 h\ge T-17\quad\Longrightarrow\quad b(J)\le 2r.
$$
In particular this covers every $r\le9$, since $h\ge T+1-2r$. For the application, $e-r\ge T+1$ is equivalent to $2(e-r)>\binom n2$. The three lower bounds on $h$ are 59, 68, and 78. The proof applies to any choice of maximum packing. It does not require the list of open profiles from the order-17 computation.

## The exchange argument

Fix a maximum packing. Its unused edges form a triangle-free graph $H$ with $h$ edges. A witness of a side $uv$ is a common neighbor in $H$. Two sides of one packed triangle cannot have distinct witnesses, since two triangles would replace one. If two sides have witnesses, a single vertex therefore sees the whole triple and is the only witness of any side.

We use the earlier [small packing](https://github.com/jtraverso/tuza-bipartization/blob/81748b19b4279cb63bab2d3e0e4081b04f7b3842/ongoing-research/VENTANA20.md), [four-triangle](https://github.com/jtraverso/tuza-bipartization/blob/81748b19b4279cb63bab2d3e0e4081b04f7b3842/ongoing-research/CUATRO.md), and [dense leave](https://github.com/jtraverso/tuza-bipartization/blob/81748b19b4279cb63bab2d3e0e4081b04f7b3842/ongoing-research/FIVE17.md) arguments for $r\le5$. We also use this precise feature of the dense leave proof. Given at least five edge-disjoint triangles and a disjoint free graph of size at least $M-5$, the cost of a cut of their union is at most twice their number provided the free graph is triangle-free and satisfies the two-side witness restriction above. Indeed the proof uses maximality only to obtain these two properties. Its cycle labels, missing pairs, and final cut counts apply to the designated triangles.

Assume $r\ge6$. A triangle is heavy if a side has at least four witnesses in $H$. That side is unique. Open
$$
 p=\min(4,r-5,\text{number of heavy triangles})
$$
heavy triangles. Reserve their heavy sides as bases and add the two other sides of each to $H$, obtaining $F$ with $f=h+2p$ edges. There are $s=r-p$ untouched triangles.

**Four requests.** Given at most four edges of $F$, there exists a packing of size $r$ retaining every untouched triangle and avoiding every requested edge.

Keep each opened triangle intact unless a request hits one of its two added sides. Suppose $k$ triangles need replacement. There are at most $4-k$ requests in $H$. Each such request forbids at most one witness for any fixed base. Each affected base thus has a list of at least $k$ available witnesses, with both spokes in $H$.

Incident bases conflict only if assigned the same witness. Neither can use the other base's nonshared endpoint, since this would require a packed edge in $H$. Disjoint bases conflict only if each uses an endpoint of the other. We give the details of the simultaneous choice.

* For one base there is nothing to check. Two incident bases can choose distinct witnesses. Two disjoint bases could fail only if both lists were contained in the opposite endpoints. Each originally had at least two witnesses outside the four endpoints. Blocking those witnesses on both sides needs four distinct old requests, whereas at most two are available.
* For three bases with lists of size at least three, choose a base meeting both others last if there is one. The second choice loses at most two options, and the last loses at most two. If just two bases meet, start with the isolated base and avoid the shared endpoint. Choose the possibly affected base next. The other loses at most one option. For three disjoint bases, a witness outside their union can be used first. Otherwise each can point to either other base, so choose the witnesses along a directed three-cycle.
* For four bases with lists of size at least four, use any witness outside the union first if available. Each remaining list loses at most one option and the preceding three-base argument applies. If all witnesses are inside, an incident pair forces at least seven vertices in the union, since one of its bases cannot use any of the pair's three vertices. Seven vertices give one incident pair and two isolated bases. Assign the incident pair distinct endpoints of the first isolated base. That base can use an endpoint of the second, which can in turn use a vertex of the incident pair. With eight vertices all bases are disjoint. Draw a directed arc to each base with an available endpoint. Outdegree is at least two, so the last vertex of a longest simple directed path can close a cycle of length at least three. Choose around this cycle and point any remaining base into it.

All spokes used are old free edges. This proves the assertion. Requesting the edges of a triangle in $F$ would now augment the packing. Requesting the four spokes of two distinct witnesses on different sides of an untouched triangle would likewise augment it. Thus $F$ has both properties required above.

If $f\ge M-5$, the earlier proof gives cost at most $2s$ before restoring the $p$ reserved edges, hence at most $2r$ afterward. This applies whenever $p=4$ or $p=r-5$, since then $f\ge T-9\ge M-5$. In the rest of the proof $p\le3$, $s\ge6$, and every untouched triangle has at most three witnesses per side in $H$.

## A cut with at most two internal edges in F

Let the sides be $A,B$ of sizes $a,l$. Suppose $b(J)>2r$. If $u$ untouched triangles are monochromatic then
$$
 2r+1\le 2+p+s+2u=2+r+2u.
$$
Thus $u\ge3$ for $r=6,7$ and $u\ge4$ for $r\ge8$. Count crossing edges $X$ in the **original** $H$. We have $X\ge h-2$. A monochromatic untouched triple sends at most $z+3$ edges to any $z$ vertices opposite it. Either only one pair has witnesses, at most three of them, or a unique triple witness contributes at most two extra contacts.

Write $Q_i=\lfloor(n-i)^2/4\rfloor$. Here are four upper bounds for $X$.

1. Two disjoint triples in $A$ give $(a-6)l+2(l+3)\le Q_4+6$.
2. Opposite triples give at most $(a-3)(l-3)+(a-3)+(l-3)+6+6\le Q_6+n+6$. The last six count the common three-by-three rectangle.
3. Three triples centered at one vertex $x$ in $A$ give $(a-4)l+9-2d\le Q_4+9-2d$, where $d$ is the crossing degree of $x$ in $H$. Their union has seven vertices and the sum counts $x$ three times.
4. Three pairwise intersecting triples without a common center use six vertices. Add the three private degrees, at most $3l$, to the three contact bounds and divide by two. This gives $X\le Q_3+4$.

For $r=6,7$ these bounds are at most $60,68,76$ at the three orders, respectively, below $T-15\le X$.

For $r\ge8$ we have $X\ge T-19$, respectively $57,66,76$. Select four monochromatic untouched triangles. The first bound excludes a disjoint pair on one side. In a mixed selection two intersecting triples on one side face a triple on the other. Count the five rows outside the opposite triple by the two contact bounds, then count its three columns over all rows. This gives
$$
 X\le(a-5)(l-3)+2(l-3)+6+a+3=(a-3)(l-2)+12\le Q_5+12.
$$
This is too small. All four must therefore lie on one side and intersect pairwise. If no vertex belongs to three of them, their six vertices each occur twice, giving $X\le Q_4+6$. Four concurrent triples give $X\le Q_5+12$. With three concurrent triples the third bound above leaves only $n=18$, $57\le X\le58$, $d=0$, and $6\le l\le8$.

### The remaining center at order 18

The three pairs opposite $x$ have crossing degree sums at most $l+3$ each. Total slack is at most one since $(a-4)l+9-X\le1$. Each sum is at least $l+2$, at least two reach $l+3$, and every endpoint has degree at least two. Any further monochromatic untouched triangle must avoid $x$ and meet each pair once. Two such triangles would differ on at least two pairs. Those pairs contribute at least $2l+5$ to their combined degrees and the third contributes at least four, exceeding $2(l+3)$. Exactly one such triangle exists.

Since $h\ge59$ and $X\le58$, at least one edge of $H$ is internal. At most one added side is internal, so no opened triangle was monochromatic. Move $x$ to $B$. This does not increase the cost in $H$ because $d=0$. Counting all $r$ original triangles again requires at least four monochromatic triangles, at least three through $x$. Their three disjoint bases lie in the original $B$.

The rectangle $(A\setminus\{x\})\times B$ misses at most $72-57=15$ edges. One of these three bases loses at most five contacts over its two columns and has at least $a-1-5\ge4$ common neighbors. Among the two original pairs reaching $l+3$ one has a bridge to those columns, since otherwise eight contacts would be missing. This pair has at least three common neighbors in $B$. Replace the two packed triangles on the chosen bases by three triangles. Use $x$ with the bridge, and each base with a common neighbor avoiding both endpoints of the opposite base. These triangles are edge-disjoint and all new free edges belong to $H$, a contradiction.

## All cuts of F cost at least three

[The integer check](dense_openings.cpp) deals only with this case. For $T-17\le f<M-5$ put
$$
 j=\lfloor(f-T+17)/2\rfloor.
$$
Since $h\ge T-17$, we have $p\le j$. Also $f\ge T+1-2s$, hence $s\ge9-j$. Each side of an untouched triangle has at most $3+2j$ witnesses in $F$. Indeed every new witness uses a new edge incident with an endpoint of the side, and there are only $2p$ added edges.

For an independent triple of $F$ compute its three common-neighbor sets. Keep the triple only if every size is at most $3+2j$ and, whenever two sets are nonempty, their union with the third is a singleton. It suffices to exclude $9-j$ retained triples with no common pair between any two.

### Enumeration and symmetry

Choose a maximum-degree vertex of degree $d\ge\lceil 2f/n\rceil$. Its neighbors form an independent set. The $k=n-1-d\le11$ remaining vertices induce a triangle-free graph $P$ with $m$ edges. We need $f-d-m$ incidences between the neighbors and $P$. The pivot cut puts all of $P$ with the pivot, so $m\ge3$. Incidences cannot exceed $kd-2m$ or $d(d-1)$.

The function `graphs` generates upper adjacency rows of $P$. To justify its ordering, among all labelings maximize lexicographically the sequence
$$
 (\deg_P(0),R_0,\deg_P(1),R_1,\ldots),
$$
where $R_i$ is the upper part of row $i$ read from left to right. For $l<i$ compare their degrees **only when they have identical columns before row $l$**. Otherwise the old rows could change in a swap. When the columns agree a larger degree at $i$ would contradict maximality. In the same way, among future vertices having identical prefixes, the neighbors in the current row come first. The generator also rejects triangles and degrees above $d$. Multiple representatives cause no problem.

The $d$ independent neighborhoods in $P$ are listed in nonincreasing size and, at equal size, increasing binary mask. Among permutations of twin vertices of $P$ choose the lexicographically least such list, with size compared before mask. If two twins have identical incidence prefixes, selecting only the later one would allow a swap reducing the list, even after sorting the remaining rows. This justifies the twin test. The column degrees cannot exceed $d$ and the remaining rows must have enough room for the outstanding incidences.

For every $U\subseteq V(P)$ move $U$ to the neighbor side of the pivot cut. Its internal cost is
$$
 m-e_P(U,P-U)+\sum_{\text{rows }R}|R\cap U|.
$$
If even giving each remaining row the smaller of its size bound and $|U|$ leaves cost below three, discard the branch. These tests need only preserve every possible counterexample.

At a leaf, a cover of the retained triples by fewer than $9-j$ pairs suffices. If the greedy cover fails to do this, the recursion tries each first triple and keeps every later triple sharing at most one vertex with it. The search stops with an error and prints an adjacency list in mask form if a packing survives.

~~~console
g++ -O3 -std=c++20 dense_openings.cpp -o dense_openings
./dense_openings
~~~

An optional argument 18, 19, or 20 selects a single order. [Replay](dense-replay.txt) gives all 23 comparisons. The counts include repeated representatives. This is an exhaustive integer computation with a written coverage argument, without a Lean formalization.

## What remains at order 18

The [simultaneous reserve bounds](SIMULTANEOUS.md) already cover $r\ge22$. In the remaining range $10\le r\le21$ we may now impose $77+r\le e\le58+3r$. A second [degree test](lower_window.py) combines the [order-17 inputs](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17) with the neighborhood cut inequalities.

In a recursive state let the packing number be at most $s$, the cost at least $B$, and the exact minimum degree $d$. For a vertex of degree $h_0$ put $A=e(N(v))$ and $C=e(V\setminus N[v])$. Use the [pivot cut test](pivot_reserve.py) for possible cells $(A,C)$ and the matching bound of the simultaneous reserve proof. If $j$ matching edges exist inside the neighborhood, remove them and the vertex. This leaves packing number at most $s-j$, minimum degree at least $d-1-\mathbf1_{j>0}$ and cost at least
$$
 B-\lfloor h_0/2\rfloor-j+\mathbf1_{\{h_0=2j,\ j\text{ odd}\}}.
$$
For the unit saving, equality in both restoration costs would require all matching edges internal and exactly half the neighbors on each side. That would put an odd number of neighbors on each side even though they occur in pairs. An impossible child bounds the matching number from above. The [odd group bounds](complement_blocks.py) then bound $A$ from above as well.

If $D$ is the largest degree still allowed, the two degree sums obey
$$
 h_0d\le e+A-C\le h_0D,\qquad
 (n-1-h_0)d\le e-h_0-A+C\le(n-1-h_0)D.
$$
Remove degrees with no surviving cell and repeat. The exact minimum must survive, and the allowed degrees must sum to $2e$ with at least one occurrence of that minimum. At orders through eleven the recursion returns to the inherited exact tables. This calculation uses the historical order-17 facts as inputs. It does not regenerate their graph catalogs.

From this directory, with the indicated revision of the research branch checked out separately, run

~~~console
python -B lower_window.py /path/to/checkout/ongoing-research/orden17
~~~

The [first pass](lower-replay.txt) has at most **88** pairs $(r,e)$, with the possible minimum degrees recorded for each. These are necessary conditions only. The first two pairs are $(10,87)$ and $(10,88)$. The order-18 implication remains open.

### Comparison with the earlier recursion

For comparison the [original candidate list](order18-before.txt) has 154 pairs and 806 triples $(r,e,\delta)$. In the same pinned checkout, from the directory containing the order-17 engine, set the parent directory on the Python import path, set `THM=17` and `FACTS=facts/p17`, and run

~~~python
import eng2 as q
for r,e in q.openlist(18):
    print(r,e,*(d for d in range(2*e//18+1) if q.F1(18,e,r,d)>2*r))
~~~

The new dense leave bound removes 42 of these pairs, including all 20 with $6\le r\le9$. The previous upper packing range removes eight others. The degree computation excludes a further 16 in this comparison, leaving 88 pairs and 446 triples. These counts compare the two specified procedures. They need not count every exclusion from other research notes.

### A second pass with two vertices

Use the [two-pivot argument](RESERVE-CHAIN.md#two-pivots-at-the-lower-end) at the root, now testing each child by the degree recursion just described. All that argument requires of a rejected child is that the specified graph cannot exist. Thus the matching guarantees and the placement costs are unchanged. We run this pass on all 47 remaining pairs with $16\le r\le21$.

~~~console
python -B paired_window.py /path/to/checkout/ongoing-research/orden17
~~~

The [two lists on each line](paired-replay.txt) give the allowed minimum degrees before and after this pass. The lists become empty for $(16,102)$, $(20,99)$, and $(20,104)$. In total the second pass eliminates 28 triples, leaving [85 pairs and 418 triples](order18-after.txt). The columns of the final file are $r$, $e$, then the remaining values of $\delta$.

### A further restriction at the next pair with 88 edges

At $(n,r,e)=(18,10,88)$ the original leave has 58 edges. Open up to five heavy triangles. The four-request proof still works since at most four opened triangles need replacement. Five openings give $f=68\ge M-5$ with five untouched triangles, settling that case. Otherwise all heavy triangles have been opened.

In a counterexample every cut of this enlarged leave must cost at least three. Indeed, a cheaper cut requires at least five monochromatic untouched triangles and $X\ge56$. The bounds above exclude a disjoint pair on the same side, a mixed family, four concurrent triangles, and four triangles with multiplicities at most two. Thus three triangles share a center and two others each choose one endpoint from each of the three pairs opposite that center.

Write the degree sums of the three pairs as $l+3-D_i$, where $D_i\ge0$. The same count as before gives $\sum_i D_i\le Q_4+9-X\le2$. The two additional triangles differ on at least two pairs. These contribute at least $2(l+3)-D_1-D_2$ after renumbering. On the third pair each chosen endpoint has degree at least $3-D_3$, since the other endpoint has at most $l$ contacts. Their combined sums therefore exceed $2(l+3)$, a contradiction. The case in which all cuts cost at least three still requires a new argument for this pair.
