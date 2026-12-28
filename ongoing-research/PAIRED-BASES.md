# Reserving two witnesses without a local search

Let $J$ be a finite simple graph and let $\mathcal P$ be a maximum packing of $r$ edge-disjoint triangles. Let $H$ consist of the unused edges. A witness of $ab$ is a common neighbor of $a,b$ in $H$. Opening $abc$ at the base $ab$ puts $ac,bc$ into the free graph and keeps $ab$ out.

We give a direct proof for a matching of bases with two witnesses each. It sharpens the five-clique exception in the [earlier lemma](FIVE-REMAINDER.md). That lemma still has a separate use when one also wants to open strong bases that share vertices.

## The exact obstruction for one opening

Suppose $ab$ in $abc$ has precisely two witnesses $y,z$. Call the base **paired** if $cyz$ is also a member of $\mathcal P$. These two triangles and the four free spokes form a $K_5$. Merely lying in a $K_5$ of $J$ does not suffice for this exception.

**Theorem.** Let $M$ be a matching of unpaired bases with exactly two witnesses each. Suppose no two of the bases have all four edges between them in $H$. Open all of $M$ at once. The resulting free graph $F$ is triangle-free. On each untouched triangle, if two different sides have witnesses in $F$, then all witnesses are the same vertex.

For a single base the exception is necessary. If $cyz$ is packed, opening $abc$ gives distinct witnesses $a,b$ for $cy,cz$, respectively.

**Proof.** A triangle in $F$ requests its three edges. A violation on two sides of an untouched triangle $024$ requests the four edges of a path $0,1,2,3,4$ with distinct vertices. The witnesses cannot be vertices of the protected triangle because its edges are packed. If no opening supplies a request, maximality in size is already contradicted. Otherwise call an opening affected if it supplies a requested edge. Leave all other packed triangles in place except for the protected one in the path case.

We seek one witness for each affected base. We must avoid requested edges of $H$ and avoid reusing a spoke between choices. This repacks the affected bases. The three requests give one extra triangle, or the four requests replace $024$ by $012$ and $234$.

**Blocking both choices.** A requested edge of $H$ blocks a choice when it is one of its two spokes. Suppose both choices for $ab$ in $abc$ are blocked. The requests use $y,z$, the apex $c$, and both $a,b$. Indeed, if just one endpoint appeared, both blocked spokes and a released edge would meet there, requiring degree three. Thus we have the path, and its protected triple contains at most one vertex of $abc$ because the packing does not repeat an edge. It contains $y,z$ and cannot contain $a$ or $b$, whose edges to $y,z$ are free. Hence $cyz$ is packed, contrary to the hypothesis.

**Conflicts between choices.** Two disjoint bases can reuse a spoke only by each choosing an endpoint of the other. This requires three free cross edges. By hypothesis there are exactly three, so only one pair of choices conflicts. Write the bases as $B=b_0b_1$ and $C=c_0c_1$ with $b_1c_1$ the missing free edge. The conflicting choices are $c_0$ for $B$ and $b_0$ for $C$. Their other witnesses $y,z$, respectively, lie outside both bases and are distinct by triangle-freeness of $H$.

Each individual choice conflicts with at most one choice overall, since its witness belongs to at most one base. Join affected bases when they have a conflict, prior to blocking. This graph has maximum degree two. It has no triangle. In a third base conflicting with both $B,C$, one endpoint would see both vertices of $B$ and the other both vertices of $C$ in $H$. The first would also have to see some endpoint of $C$. That endpoint sees a vertex of $B$, forming a triangle in $H$.

We need one further observation. If $u,v$ are the respective apices of $B,C$, then
$$
 \{b_0,b_1,u,y\}\ \cap\ \{c_0,c_1,v,z\}=\varnothing.
$$
Neither apex can belong to the opposite base since every endpoint has a free edge to the opposite base. If $u=v$, replace both packed triangles by $ub_0c_1,ub_1c_0,yb_0b_1,zc_0c_1$. If $v=y$, keep $ub_0b_1$ and replace $vc_0c_1$ by $yb_0c_1,yb_1c_0,zc_0c_1$. All added edges outside the original triangles are free. The case $u=z$ is symmetric. These improvements are impossible.

**Choosing the witnesses.** On a path of conflicts with at most one blocked choice, start at the forced base if any and work outward. On a cycle without blocking, choose at every base the option conflicting with its successor. These choices do not conflict since the predecessor uses a different option at each link. We now check that these rules suffice.

* For one affected base we have already finished. For two with a conflict, both could be forced to take the conflicting choices only if $y$ and $z$ were both blocked. For each base a released request and a blocking request together use at least three vertices of its four-set above. The two sets are disjoint, and the request uses at most five vertices.
* For three affected bases there is at most one request in $H$. It can block two choices only when these conflict with each other, on the very edge requested. The bases at this link are forced to their other choices. Removing the link separates their components since there is no triangle in the conflict graph. The path rule applies in each component.
* For four affected bases there is no blocking. Paths and cycles suffice.

This proves both assertions. $\square$

## Consequences for whole families

For any matching of $m$ unpaired two-witness bases, let $a$ count the pairs of bases with all four free cross edges. Each such pair uses up both witnesses on either base, so these pairs are disjoint. Dropping one of each gives $p=m-a\ge\lceil m/2\rceil$ simultaneous openings. This estimate uses only the matching and the actual free edges.

Let $n\ge19$, $T=\lfloor n(n-1)/4\rfloor$, $h=e(J)-3r$, and $D=\lfloor(n-1)^2/4\rfloor-5$. Assume $e(J)-r>T$ and $r\ge5$. Then
$$
 h+2(m-a)\ge D\qquad\Longrightarrow\qquad b(J)\le2r.
$$
Indeed stop after $j=\min(m-a,r-5)$ openings. If the second limit is reached, $h+2j\ge T-9\ge D$. There are at least five untouched triangles. The [dense leave proof](https://github.com/jtraverso/tuza-bipartization/blob/26bb1ae00e359e3ee1780b077a004378843f8d62/ongoing-research/FIVE17.md) uses optimality only for triangle-freeness and the two-side rule, as explained in [the opening argument](DENSE-OPENINGS.md#the-exchange-argument). Both hold by the theorem. The cut costs at most $2(r-j)$ before restoring the $j$ bases, hence at most $2r-j$ in $J$.

Equivalently, if $e-r=T+1+s$, then a counterexample necessarily has
$$
 r-m+a\ge\left\lfloor\frac{T-\lfloor(n-1)^2/4\rfloor+6+s}{2}\right\rfloor+1 .
$$
This excludes families at every order from 19 to 49 without generating graphs. It is a condition on the packing, not a claim that every graph admits such a matching.

**Paired bases also have a cost.** If $U$ is the five-set of a paired base, any outside vertex sees at most one vertex of $U$ in $H$. Otherwise use its two spokes and their connecting edge, then two edge-disjoint triangles in $K_5$ avoiding that edge. For the latter take the fifth vertex as common apex and pair the other four so the specified edge is avoided. This replaces two triangles by three. For $l$ vertex-disjoint such five-sets, Mantel's theorem on the remainder gives
$$
 h\le 4l+5\binom l2+l(n-5l)+\lfloor(n-5l)^2/4\rfloor .
$$
Indeed each pair of five-sets exchanges at most five free edges. For $l=2$ the right side is 51 at order 19, 58 at 20 and 65 at 21. Thus above those values all paired five-sets intersect one another.

## Excluding even one paired base

The next argument deals with a five-clique that is actually paired in the packing. It needs no catalog of graphs.

**Proposition.** Let $n\ge19$, $m=n-5$, $k=\lfloor m/2\rfloor$, and $L=\lfloor(m-1)^2/4\rfloor$. Suppose
$$
 h\ge n-1+L,\qquad r\ge k+5.
$$
If every packed side has at most two witnesses in $H$, no base is paired.

**Proof.** Suppose there is such a five-set $U$. Let $R=H-U$, $g=e(R)$, and let $u$ be the number of outside vertices with no free contact in $U$. Every other outside vertex has exactly one, as proved above. Hence $g=h-4-m+u\ge L+u$. There are $r-2\ge k+3$ remaining triangles, each containing at least two vertices outside $U$, since every pair in $U$ is either packed in the two triangles or free.

Consider a remaining triangle $xyz$ with $x\in U$. If $y,z$ have a common neighbor in $R$, **both** must be among the $u$ vertices. Indeed, a contact of $y$ in $U$ would be some $w\ne x$. Repack the five-clique with two triangles leaving $xw$ free. This is possible by choosing a common apex off $x,w$ and placing $x,w$ in different pairs. The edges outside the clique have not changed. The side $xy$ now has witness $w$ while $yz$ still has its witness outside, contradicting maximality in size. The same argument applies to $z$.

**Bipartite remainder.** Let the part sizes be $a\ge b$, and put $D=ab-g$. Writing $b=k-i$ gives
$$
 D+u\le k-i(i+m-2k)\le b.
$$
In particular $b\ge5$, since $4(m-4)<L$ for $m\ge14$. A remaining triangle wholly in $R$'s vertex set cannot be monochromatic. If the opposite part has size $t$, three vertices in one part receive at most $t+2$ free contacts from it by the two-side rule and the witness cap. This would cost $2t-2>D$ missing pairs. Every split triangle wholly outside $U$ uses two missing cross pairs. Every triangle through $U$ with its other vertices in different parts uses one. Together these account for at most $D$ triangles.

For a triangle through $U$ using a same-part pair, first suppose the pair has a common neighbor in $R$. It needs two of the $u$ vertices and costs at least $b-2$ missing pairs because it has at most two witnesses. Thus $u=2$ and there is at most one such pair. If the pair has no common neighbor in $R$, it costs at least $b$ missing pairs, so $u=0$ and $D=b$. In the absence of an isolated vertex there can be only one such pair. In fact all missing edges have to meet its two endpoints and exactly one goes to each vertex on the other side. Both endpoints have positive missing degree and every other vertex of their part has missing degree zero. This identifies the pair uniquely, and no opposite pair can account for all the losses because $b\ge5$. Thus we have at most $D+1\le k+1$ triangles.

If a vertex is isolated in $R$, the other $m-1$ vertices already attain Mantel's bound $L$ and induce a balanced complete bipartite graph. Every remaining triangle must use the isolate, since the other same-part pairs have more than two witnesses and all opposite pairs are free. There are at most $\lfloor(n-1)/2\rfloor=k+2$ triangles through that vertex. This too is impossible.

**Nonbipartite remainder.** A shortest odd cycle of length $j$ gives
$$
 g\le 2m-j+\lfloor(m-j)^2/4\rfloor .
$$
It is induced and every outside vertex has at most two contacts on it, by the shortest odd cycle property. The right side is below $L$ for $j\ge7$ and equals $L+1$ for $j=5$. Thus we have a pentagon, $u\le1$, and a total deficit of at most one in the contacts and in the edges on its exterior. The exterior is bipartite. Indeed its order $m-5$ is at least nine, and the same odd-cycle bound would cost at least three edges from Mantel's bound.

Label the cycle cyclically modulo five and give a vertex with two contacts label $i$ if it sees $i-1,i+1$. Among labeled vertices, nonconsecutive labels have a common neighbor on the cycle, and equal labels have two. A triangle through $U$ with both other vertices labeled must therefore use a missing consecutive pair, since $u\le1$. So must a triangle wholly on labeled vertices. Otherwise all its pairs have witnesses on the cycle, necessarily the same unique witness. Their three labels then lie in the two labels adjacent to this witness, forcing a repetition.

At most one consecutive pair of labeled vertices is missing. Cycle contacts of labeled vertices are complete in the prescribed positions. Two vertices in one exterior part have a common exterior neighbor, as each part has at least three vertices and at most one cross pair is missing. They cannot have consecutive labels since a common **labeled** exterior neighbor would need a label adjacent to both. Such a neighbor exists even after omitting the at most one unlabeled vertex. Between exterior parts there is at most one missing pair. If a vertex is unlabeled, its lost contact consumes the whole deficit, leaving no missing consecutive pair. In that event every remaining triangle must use this one vertex, again allowing at most $k+2$. Otherwise there is at most one remaining triangle. This completes the proof. $\square$

## The two layers at 19

For $n=19$, $h=60,61$ and $r\ge13$, we have $L=42$ and $k=7$. Choose the packing as in [the five-vertex reduction](FIVE-REMAINDER.md). If its enlarged leave after the strong openings has minimum cut cost at least eight, the previous argument implies there are no strong bases. The proposition now excludes paired bases. Consequently **every** two-witness base can be opened individually by the theorem above, raising the free size to 62 or 63. This preserves the cost floor, and the [completed comparisons](five-remainder.txt) exclude the resulting graph.

It follows that in the high-cost case every packed side has at most **one** witness. For a triple not having a common witness on all three sides, the degree sum is therefore at most $n-2=17$. The alternative is a packed triangle with a single common witness on all sides.

**The high-cost case is excluded at $h=61$.** This last assertion uses a computation. In the absence of strong openings the free size is 61. The maximum degree-sum proof in [the preceding note](FIVE-REMAINDER.md) gives $q\ge14$, hence at most five vertices outside the two pivot neighborhoods. With zero remaining vertices the graph is bipartite. At each positive remainder size use the same [verification algorithm](pairs1920.cpp) with $L=13$ and pair cap two. This even allows a second witness on any one pair. The [five additional comparisons](high19-61.txt) all pass. For a complete replay compile as in the preceding note and run `./pairs1920 19 61 13`. The exact cut budget is 13, so the computation also applies to larger $r$ with $h=61$. In particular for $(r,e)=(13,100)$ only the low-cost branch remains.

## Partial check for the low costs

This part is separate from the two written proofs above. At cost six or seven in the enlarged leave after the strong openings, at least four untouched triangles are monochromatic. For $h=60,61$ the number $X$ of crossing edges of the original leave is at least 53. The [old low-cost argument](THIRTEEN.md#3-the-low-cost-cases) applies through cost five at 19.

The [new verifier](light19.cpp) specializes [the four-triple construction](light13.cpp) to $n=19$ and $X\ge53$. The [input](four.txt) contains 25 patterns, indexed from zero. The [partial output](light19-partial.txt) records completed tests for indices 0 through 10. None admits a completion. These are patterns of four selected triples, not eleven different edge counts.

Here are the two additional pruning steps. Suppose the rows are vertices in a part of size $a$ and the other side has size $b$. With $l$ rows unwritten and $x$ crossing edges entered, at most $D=x+lb-53$ entries may be missing from the remaining rows.

* For a written vertex with row $R$, possible internal neighbors among other written vertices must have disjoint rows and share no selected triple with it. A full row cannot have any internal neighbor. Indeed the neighbor could then have no opposite neighbor even in the enlarged triangle-free graph, contradicting minimality of its cut. Each internal neighbor in a future row costs $|R|$ missing entries. Hence there are at most $\min(l,\lfloor D/|R|\rfloor)$ of them for $R\ne\varnothing$, and at most $l$ otherwise. This bounds the original degree of the apex in the degree-square exchange inequality.
* If $D<l$, every pair of columns has a common neighbor among the future rows. If also $D<b$, every two future rows intersect. Thus every internal edge of the original leave has at least one endpoint among the written rows. The preceding count, charging written pairs only once, must allow at least $60-x-lb$ such edges.

The program orders equal-mask rows by decreasing size, and equal-mask columns lexicographically. It completes the crossing matrix, then adds between $\max(0,60-X)$ and $\min(7,61-X)$ internal edges. It checks the four triples, the necessary single-vertex cut constraints and the possibility of nine further pair-disjoint packed triangles. Column and row restrictions use only necessary conditions, so the test also applies when $r>13$ in the two layers. The six counters after the index count recursive calls, crossing matrices, matrices with enough internal positions, matrices passing the initial degree tests, completions passing the vertex cut test, and completions passing the selected-triple test. A surviving packing stops the program with an open case.

Reproduce one index with a C++20 compiler supporting the Clang or GCC bit-count builtins.

~~~sh
clang++ -std=c++20 -O3 light19.cpp -o light19
./light19 8 < four.txt
~~~

Omit the index for the full run. The search is expensive. The partial output does not establish either $(r,e)=(13,99)$ or $(13,100)$. At this checkpoint the unchecked low-cost patterns and the high-cost case at $h=60$ with at most one witness per side remain open. No new Lean or Certo verification is claimed.
