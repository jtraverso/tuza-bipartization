# Twenty-one edge-disjoint triangles at order eighteen

**Theorem.** If a graph $J$ of order 18 satisfies $e(J)-\nu_3(J)\ge77$ and $\nu_3(J)=21$, then $b(J)\le42$.

The [earlier finite reduction](ORDER18-REMAINING.md) and [separator proof](CUT-SEPARATOR.md) leave exactly $(e,\delta)=(98,8),(99,9)$ at this packing number. The elimination below is mathematical. It uses no enumeration of graphs, none of the pending order-14 inequalities, and no new computational certificates. The earlier reduction of the full parameter space is computer-assisted. The new constructions also apply to subgraphs of larger graphs, since a packing can be kept when vertices or edges are added.

## 1. Scope and the shape of the complement

Suppose $b(J)\ge43$. Use $H=\overline J$ and the [Gallai–Edmonds partition from the separator proof](CUT-SEPARATOR.md). Write $P=V(J)\setminus A$, $a=|A|$, $p=e(H[P])$ and $h=e(H[A])$. In the cases still open $6\le a\le8$. There are at least $a+2$ odd components in $H[P]$, each factor-critical. Every even component has a perfect matching. We retain
$$
 h\le a(17-\delta)-(153-e)+p. \tag{1}
$$
This follows by summing complement degrees over $A$. We can omit $a=7$ at 99 edges, and $a=7,h\le5$ at 98 edges, by [the earlier reserves](LARGE-RESERVES.md).

For $a=8$, ten odd components on ten vertices are singletons. The [exposed clique theorem](EXPOSED-CLIQUE.md) gives a contradiction. At $a=7$ there are at least nine odd components on eleven vertices. Besides singletons, the only possibilities are an even pair or an odd triple. The former is the second partition of the exposed clique theorem. An odd triple is a triangle in $H$ by factor-criticality. We handle it in Section 2, and the eleven singletons in Section 3.

At $a=6$ there are at least eight odd components on twelve vertices. After allocating one vertex to each of eight odd components there are at most four spare vertices. An odd component larger than a singleton must therefore have size three or five. If none occurs, the nontrivial even components together use at most four vertices. This includes an even component of size four, which must not be dropped. We deal with the odd components next and the two packing constructions in Sections 4–6.

## 2. Releasing a single vertex

We use the following general version of the free placement bound. Suppose all vertices except $v$ are partitioned into $2k$ independent blocks. Split the blocks uniformly $k$ against $k$ and then optimize $v$. For $d=d_J(v)$ and block neighbor counts $w_i$, the expected cut size is
$$
 \frac{k(e-d)}{2k-1}+\frac d2+
 \frac12\mathbb E\left|\sum_i\epsilon_i w_i\right|. \tag{2}
$$
Each ordinary edge crosses with probability $k/(2k-1)$, and the two choices at $v$ differ by the signed sum. This bound does not require equal block sizes or a particular order. For $k=4$, set $L=d-7\mathbb E|\sum_i\epsilon_i w_i|$. We obtain a contradiction if $L<14$ at 98 edges or $L<8$ at 99 edges. The [balancing formula](FREE-PAIR.md) bounds $L$ by $d-7g(d\bmod8)$.

Suppose there is an odd component $B$ on three or five vertices consisting of a triangle and, in the five-vertex case, a disjoint edge in $H$. Choose a maximum matching leaving $B$ untargeted by $A$. If it has eight edges, there is one other exposed vertex $v$ in another odd component. Use the matching outside $B$ and replace the contents of $B$ by the triangle block and the possible pair. This gives eight independent blocks in $J$ outside $v$, and $v$ sees all three vertices in the triangle block.

At 98 edges and $8\le d\le15$ the loss is at most eight. At 99 edges a five-vertex component or two odd triples are the only possibilities with an odd nonsingleton: by (1), $p\ge6+h$ at $a=6$, and $a=7$ was already settled. For $9\le d\le13$ the loss is at most $24/5$. At $d=14,15$ it is strictly below eight. Indeed the position with at least three neighbors can be kept at three by balancing the remaining entries, moving any excess away first. For $d=14$ the minimizing remaining entries are four twos and three ones. For $d=15$ they are five twos and two ones. Conditioning on a plus at the triple, the mean signed sum is $2(3+3(d-3)/7)-d$, which already exceeds $6/7$ and $1$ respectively. Reversal preserves the absolute value.

At $d=17$ use the [universal vertex argument](CUT-SEPARATOR.md). At $d=16$ the vertex $v$ is a singleton in $H[P]$. Its unique nonneighbor is matched to a vertex in another component. At 98 edges the sum of its matched neighbor's pair sum and the exposed pair sum is at least 42. For two triples the lower bounds are $8+9$ and $16+9$. For a single triple at $a=7$ the bounds are $8+10$ and $16+8$. For a five-vertex component the bounds are $8+11$ and $16+8$, since the mate outside that component must be a singleton. At 99 edges the two sums are at least 18 and 25 respectively. Among the other seven pairs we can thus choose one with sum at most 22. The almost universal argument applies, because the two losses total at most 16 at 98 edges and at most $48/5$ at 99 edges.

The only situation here with fewer than eight matching edges is one odd triple and nine singletons at $a=6$. Then $e=98$ and $h\le2$ by (1). It is included in Section 6 below, since all missing edges on $P$ lie on three points.

Finally, an odd five-vertex factor-critical component has minimum degree at least two. Without a triangle it must be a five-cycle: it cannot be bipartite since deletion of any vertex gives a perfect matching, and an odd cycle of length five cannot have a chord. With a triangle, if the other two vertices are not adjacent, each sees at least two vertices of the triangle. We can use two neighbors of the first to make a new triangle and pair the remaining vertex to the second unless both have precisely the same two neighbors. That exception would give three independent vertices remaining after deletion of a common neighbor on four points, impossible. This proves the claim required about $B$.

## 3. Eleven singletons

Here $P$ is an eleven-clique, $a=7$, $e=98$, and $6\le h\le8$. An eleven-clique packs seventeen triangles leaving any prescribed four-cycle. For a construction, take five perfect matchings partitioning the edges of a six-set, use each with its own anchor in the other five vertices and add two triangles sharing just one vertex on the five. Relabel the four exceptional vertices.

**A path reserve.** Seven vertices incident with at least 28 edges to an eleven-set supply a path of three distinct bases on the eleven-set. Consecutive bases have different anchors among the seven, so the three triangles share no edges. To see this, call a neighborhood of size at least four large. In the absence of the path, each large neighborhood has at most one point shared with any other neighborhood of size at least three, even taking their union. Indeed, if one other set contains two points, use those points as the middle edge and two more points of the large set for the outer edges. If two different sets supply distinct shared points, use the large set for the middle edge. The two outer endpoints can be chosen distinct since each supplying set has at least two choices outside the shared pair when its intersection with the large set is just one.

For $l$ large sets, at least $28-3(7-l)-l=7+2l$ points are private to those sets among neighborhoods of size at least three. Thus $l\le2$, and only two or fewer points remain for any other three-set. With at most two points in each small set the private count improves to $28-2(7-l)-l=14+l>11$. This proves the reserve. The argument more generally bounds the number of incidences for any sizes: with $q$ possible anchors and $m$ points, absence of the path implies at most $m+l+3(q-l)$ incidences, and if there are fewer than three nonprivate points one may replace three by two.

There are $22+h$ crossing edges. If $J[A]$ packs two triangles, add the three path triangles and complete the path to the reserved four-cycle, giving $2+3+17=22$.

Otherwise $J[A]$ has $21-h\ge13$ edges and all its triangles share an edge, or lie in a single four-clique. For the dichotomy take two triangles sharing an edge. Any triangle avoiding that edge but meeting both in edges must use the other two vertices and one shared endpoint, forcing all triangles into their four vertices. A four-clique with no further triangles allows at most $6+3+3=12$ edges. In the common-edge case deletion of that edge gives a triangle-free seven-vertex graph, so Mantel's theorem with equality gives exactly $K_{3,4}$ and $h=8$. The added edge is inside one part.

If a pair across the two parts has a common neighbor in $P$, use the corresponding mixed triangle and a triangle on the added edge avoiding that pair. There are still 28 unused crossing edges, and the same path argument finishes. Otherwise the supports in $P$ of the two parts are disjoint. The smaller side has a vertex with at least four crossing neighbors, since one of its vertices misses the added edge. The four vertices on the larger side therefore see at most seven points in total. Two of their neighborhoods $X,Y$ have size at least five and a third $Z$ has size at least four. In $X$ we can choose two disjoint pairs, one contained in $Y$ and the other in $Z$, provided $|(X\cap Y)\cup(X\cap Z)|\ge4$, since the individual sizes are at least three and two. If this fails, $X,Y$ are five-sets meeting in three points on a seven-set, and $X\cap Z\subseteq X\cap Y$. Then $Z$ meets $Y\setminus X$, and we can use $Y$ in place of $X$. Use the two pairs as opposite cycle edges at their respective anchors and the remaining two cycle edges at the central anchor. We obtain four mixed triangles, one triangle in $A$, and seventeen on $P$.

## 4. Two tools for twelve vertices

From now on $a=6$, $|P|=12$, and $m_x$ is the missing degree of $x$ in $A$. At 98 edges,
$$
 h\le p-1,\qquad d_P(x)\ge3+m_x,\qquad e_J(A,P)=17+p+h .
$$
The graph on $A$ packs four triangles if $h\le1$, three if $h=2$, and two if $h\le4$. For the first two bounds prescribe a perfect matching containing at least one missing edge and use the four parity triples across its three pairs. For the last bound $J[A]$ has at least eleven edges. If the triangles all shared a common edge the count would be at most ten by Mantel. If they lay inside a four-clique with no further triangles the count would be at most $6+2+1=9$, as in Section 3.

Write $P=S\sqcup T$ where $S$ consists of singletons in $H[P]$. We abbreviate the two crossing degrees at $x\in A$ by $s_x,t_x$. Triangles with a base in $P$ and anchor in $A$ are compatible with a packing inside $A$. If they share an anchor, their bases must be disjoint.

## 5. A five-cycle in the complement

Here $|T|=5$, $H[T]$ is a five-cycle, $p=5$, $h\le4$ and $e=98$. We give an eighteen-triangle packing in $P$ with flexible unused edges. The translates modulo thirteen of $\{0,1,4\}$ and $\{0,2,7\}$ partition all pairs, by their six distinct unsigned differences. Delete one point. The twenty surviving triples leave a perfect matching. Label two matched pairs $12,34$, and label the third point of the triple on $14$ by 5. Relabel the five points of the forbidden cycle as $123451$. Delete the triples on $14$ and $23$. They are distinct, and all forbidden edges are now avoided. The leave contains $14$, the matching edge from 5 into $S$, and three disjoint pairs inside $S$. We may freely relabel $S$ and apply any symmetry of the cycle. In particular we can reserve any two disjoint pairs in $S$, an $S$ pair and a disjoint $S,T$ pair, or an $S$ pair together with any available pair in $T$.

It suffices to supply four more triangles. This is immediate for $h\le1$. If $h=2$, we need a single mixed triangle. A vertex seeing two points of $S$ suffices. Otherwise some vertex sees at least three of $T$ since the total is 24, and these three contain an available pair.

For $h=3,4$ the total is at least 25. Suppose some $s_x\ge2$. If any $t_y\ge3$, use an available $T$ pair at $y$ and an $S$ pair at $x$. If some $s_x\ge4$, take two disjoint pairs there. In the remaining situation $s_x\le3,t_x\le2$ for all $x$, and the total forces some vertex with $s_x=3$ and $t_x>0$, since otherwise each contributes at most four. Take disjoint $S,S$ and $S,T$ bases at that vertex.

Finally suppose $s_x\le1$ throughout, so $t_x\ge2+m_x$. There exists a packing of two triangles in $A$ leaving an edge $xy$ with $m_x+m_y\ge2$. In fact a vertex of missing degree two has odd internal degree three and leaves an incident edge. For missing degree three omit the vertex and use two triangles on the other five points, which miss at most one edge. For missing degree four any packing leaves its unique edge. If the maximum missing degree is one then $h=3$ and the missing edges form a perfect matching, so any unused edge works. Now $t_x+t_y\ge6$ gives a common neighbor in $T$ for $xy$. At least three vertices have positive missing degree, so another vertex sees at least three points of $T$ and supplies an available pair there. The four extra triangles are disjoint in edges.

## 6. All missing pairs on at most four points

After dealing with odd components of orders three and five, any remaining nontrivial even components occupy at most four points. Include them in a four-set $T$, padding with singletons when needed. This also includes the single triple with nine singletons deferred above. The eight vertices of $S$ form a clique complete to $T$.

If $p=6$, the four-set is a clique in $H$ and is itself an independent block in $J$. Match the six vertices of $A$ to six singletons in $H$, leave one of the two others as a singleton block, and free the last one. This gives eight independent blocks. The free degree $d$ is at least 11 and the four-set contributes four neighbors. By conditioning on the four-set taking a plus sign, the absolute mean in (2) is at least
$$
 2(4+3(d-4)/7)-d=(32-d)/7 .
$$
Thus $L\le2d-32\le2$ at both edge counts.

We may now suppose $p\le5$, so $e=98$ and $h\le4$. We give two packings of eighteen triangles avoiding all pairs inside $T$.

* Split $S$ into two fours. Four perfect matchings of the complete bipartite graph between them use the four anchors of $T$. They may be obtained by cyclic shifts. One triangle in each four leaves two disjoint three-edge stars. Hence any two distinct pairs of $S$ can be reserved, incident or disjoint.
* Label $S$ by $a,b,c,d,e,f,g,i$. Use the triples $abc,ade,fgi$. For each of four successive anchors in $T$, use an internal pair and three pairs to $\{f,g,i\}$, omitting the internal pair at the fourth anchor. The internal pairs are $bd,be,cd$. The respective sets of three vertices to match to $\{f,g,i\}$ are
$$
 \{a,c,e\},\quad\{a,c,d\},\quad\{a,b,e\},\quad\{b,c,d\}.
$$
These matches can be chosen without repeating any pair. The incidence graph of the four positions against the five letters is bipartite of maximum degree three, so a proper three-edge-coloring assigns the partners $f,g,i$. Equivalently, pad to a regular bipartite graph and successively remove perfect matchings by Hall's theorem. This gives $3+3+12=18$ triangles. The edge $ce$ is unused, and the fourth anchor is unused at $e$. By relabeling, we can reserve an $S,S$ pair and an incident $S,T$ pair at any specified common point.

For $h\le1$ nothing more is needed. For $h=2$ an $S,S$ pair suffices. If none can be supplied, every $s_x\le1$. We handle that situation below. For $h=3,4$ we need two mixed triangles beyond the two in $A$. If the available $S,S$ pairs include two from distinct anchors with distinct bases, or two disjoint pairs from the same anchor, use the first construction. If at least two anchors can supply pairs but the only available base is the same pair at both, then each of the two anchors also sees $T$, since $d_P(x)\ge3$. Use the second construction with the common base at one anchor and the incident $S,T$ pair at the other.

It remains to treat at least five vertices in $A$ with $s_x\le1$. Let $B$ consist of five of these, so $t_x\ge2+m_x$ there. When $h=2$ and no $S,S$ pair is available, choose $B$ to contain all endpoints of the two missing edges. We show how to add four triangles using only edges in $B$ and from $B$ to $T$. A base $xy$ inside $B$ has a list of at least $m_x+m_y$ common neighbors in $T$. Incident bases must use distinct entries.

* If two disjoint edges are missing inside $B$, their four endpoints all have lists of neighbors in $T$ of size at least three. If exactly the two indicated edges are missing among these four vertices, the four cross pairs form a cycle with lists of size at least two. Such lists color an even cycle: restrict to two entries each, alternate if all are equal, and otherwise start with an entry absent from the preceding list and proceed greedily. If there is another missing edge among these vertices, there are two incident missing edges and the next argument applies.
* Suppose $xy,xz$ are missing, and write $u,v$ for the other two vertices. Since $m_x\le2$, both $xu,xv$ are available with lists of size at least two. If $yz$ is missing, all three of $x,y,z$ have missing degree two. Use the cycle on $x,u,y,v$. Otherwise $y$ sees at least one of $u,v$, say $v$. Color $yv,yz,vx,xu$ in that order. The first list has at least one entry and each later list has at least two, with at most one forbidden.
* If only $xy$ is missing inside $B$, then $h\ge3$. If $m_x=2$ or $m_y=2$, say $m_x=2$, take two distinct edges from $x$ to the three remaining vertices and one edge from $y$ to the third. These three bases can be colored. For a fourth triangle, use the three remaining vertices themselves. If instead $m_x=m_y=1$, at least two more vertices have positive missing degree from the edges to $A\setminus B$. Use the cycle between those two and $\{x,y\}$.
* If $B$ is complete, again $h\ge3$. There are three vertices $x,y,z$ with positive missing degree. With $u,v$ the other two, take the triangle $xuv$ and color $zu,zy,yx$ in sequence, from lists of sizes at least one, two and two.

This settles the four-point case.

## Conclusion

All possible sizes and component shapes for the separator have now been covered. Either a cut has size at least $e-42$ or the constructed triangles show $\nu_3(J)\ge22$. Neither is possible in a counterexample with packing number 21. The [updated list](order18-twenty-one.txt) has 64 profiles in 22 edge-count pairs, all with $17\le r\le20$. The full order-18 assertion remains open. The count above refers to the explicit list after the earlier computational reductions, while the arguments in this note and its [companion](EXPOSED-CLIQUE.md) are written proofs.
