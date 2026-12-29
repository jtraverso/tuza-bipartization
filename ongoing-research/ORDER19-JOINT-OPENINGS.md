# Joint openings and the paired-base obstruction at order 19

A base of a packed triangle is **double** if its endpoints have at least two common neighbors in the unused graph $H$. It is **strong** if they have at least three. A double base is paired when its triangle and the triangle on its two witnesses have the same apex, as in the [partner rule](OPENING-TOGETHER.md). Packed triangles are edge-disjoint and are always taken from a maximum packing.

## A simultaneous opening lemma

**Lemma.** Take two unpaired double bases in distinct packed triangles. They can be opened simultaneously while preserving triangle-freeness and the two-side witness rule on untouched triangles if either base is strong, the bases meet, or their four cross edges do not all belong to $H$.

**Proof.** As in the [two-witness matching argument](PAIRED-BASES.md), a new triangle in the enlarged graph requests its three edges. A violation of the two-side rule requests the four edges of a path whose alternating vertices form an untouched packed triangle. An affected base supplies at least one released edge to the request. We try to replace each affected triangle by its base with a witness in $H$, with distinct spokes avoiding the requested edges of $H$. This would give the required augmentation.

If just one base is affected, the [single strong opening argument](TWELVE.md#1-three-witnesses-suffice) or the [single unpaired opening argument](PAIRED-BASES.md#the-exact-obstruction-for-one-opening) applies. Assume both bases are affected for the rest of the proof. At most two edges of $H$ are requested, so each base has an unblocked witness unless it has exactly two witnesses and loses both. In that event the request is a path containing the two witnesses, the apex, and both base endpoints. If both blocked spokes meet one base endpoint, the released edge must use the other endpoint to avoid degree three in the path. On these five vertices the protected packed triangle cannot use a base endpoint with either witness, and cannot be the original triangle. It must therefore consist of the apex and the two witnesses, contrary to the assumption of no partner.

With two affected bases, a fixed witness choice conflicts with at most one choice on the other base. Consequently failure requires a single surviving choice on each base and a conflict between these choices.

If the bases are disjoint and do not have all four cross edges in $H$, the [matching argument](PAIRED-BASES.md) already handles the case of two two-witness bases. More generally, if at least one base is strong, the two requested edges of $H$ must block two choices on that base, and one of these edges also blocks a choice on the other base. This produces a second conflict distinct from that between the survivors. For disjoint bases, two conflicts require the full cross rectangle. Denote the strong base by $cd$, the other by $ab$, their apices by $y,x$, and the strong witness outside the bases by $z$. The apices are outside both bases and are distinct, since a common apex would make the bases partners. The point $z$ is also distinct from $x$: otherwise $xac,xbd,ycd$ replace the two triangles. The requested shared spoke between the blocked choices, say $ac$, together with the two released edges and the spoke blocking $z$, must fit on the five vertices $a,c,x,y,z$. The releases must therefore be $ax,cy$, and the other blocked spoke must be $cz$. The requested degree at $c$ is three, which is impossible.

For incident bases write the original triangles as $abx,acy$. Their apices are distinct and neither apex is an endpoint of the other base or a witness of the other base. The surviving conflict requires a common witness $z$. First suppose one requested edge blocks a choice on both bases, so it is $aw$ for a common witness $w\ne z$. If a base is strong, the other edge of $H$ must block another witness distinct from $w,z$. The five path vertices would consist of $a,w,x,y$ and this additional witness. Both releases then use $a$, giving requested degree at least three there. With two two-witness bases, both releases again cannot use $a$, and at most one uses a different endpoint since the path has only five vertices. If that release is $bx$, then $a$ cannot occur in the protected triangle because each other path vertex is joined to $a$ by a free or packed edge. The point $b$ cannot occur either, since the edges to $w,x$ are free or packed. The protected triangle is therefore $wxy$. But
$$
 xay,\qquad bxw,\qquad cyw,\qquad abz
$$
replace the three original triangles. The case with release $cy$ is symmetric.

Finally suppose each requested edge of $H$ blocks a choice on just one of the bases. Both bases must have two witnesses. If their blocked witnesses are different, these and the two apices are four distinct vertices outside the bases. The only available fifth vertex on the path can then be the common endpoint $a$, which forces requested degree four there. If the blocked witnesses coincide at $w$, the requested edges of $H$ must be $bw,cw$. The released edges must be $bx,cy$ to stay within five vertices. We again have protected triangle $wxy$ and the same augmentation. This excludes all failures. $\square$

## No paired base in the two remaining leaves

**Proposition.** Suppose $J$ has order 19 and a maximum packing of at least fourteen triangles leaving at least 58 unused edges. If that packing has at most one strong triangle, it has no paired base.

**Proof.** Suppose it has a paired five-set $W$. As in the [paired-base argument](PAIRED-BASES.md#excluding-even-one-paired-base), each outside vertex has at most one unused contact to $W$. Write $u$ for the number having none. Let $R=H-W$, of order 14, and write $h=e(H)=58+\epsilon$ with $\epsilon\ge0$. Then
$$
 e(R)=40+\epsilon+u.
$$
Of the remaining packed triangles, at least eleven are light, meaning their sides have at most two witnesses in $H$. Each uses at least two vertices of $R$. If the two vertices in a triangle through $W$ share a neighbor in $R$, both must be among the $u$ vertices. Indeed, a free contact to another point of $W$ would provide a second witness on another side after repacking the paired five-clique to leave the corresponding edge of $W$ free. The two distinct witnesses would then augment the packing.

### A bipartite remainder

Use parts of sizes $7+i,7-i$ and let $D$ be the number of missing cross pairs. Thus $D+u=9-\epsilon-i^2$. Put $b=7-i$. A light triangle wholly in $R$ cannot be monochromatic, since it would require at least $2b-2>D$ missing cross pairs. A triangle using both parts consumes a missing cross pair, and a triangle wholly outside $W$ using both parts consumes two.

If $R$ has an isolate, the other thirteen vertices have at most $D-t\le2$ missing cross pairs, where $t$ is the opposite part size of the isolate. Every same-part pair of nonisolates has at least three common neighbors: this follows from $D+u=9-\epsilon-i^2$ by considering $i=0,1,2$ (an isolate is impossible for $i=3$). Thus a light triangle avoiding the isolate uses one of the $D-t$ missing pairs. If $D-t\le1$, there are at most nine triangles through the isolate and at most one other light triangle. If $D-t=2$, the same deficit bound gives $u=0$. The isolate has a free contact in $W$ and can occur in at most eight packed triangles, again giving at most ten light triangles.

Assume there is no isolate. The same-part base of a light triangle through $W$ either has a witness or has none in $R$. A witnessed base uses two of the $u$ vertices and requires at least $b-2$ missing pairs. There are at most $\binom u2$ such bases if $D\ge b-2$ and none otherwise.

An unwitnessed base in one part requires at least one missing pair at every vertex of the other part. Such bases cannot occur in both parts: the two corresponding rows and columns require at least one omission in each row and column of their central $2\times2$ rectangle, plus at least one at each of the other ten vertices. That would require $D\ge12$. Within a part two disjoint bases require at least $2b>D$ omissions. Three bases forming a triangle also require at least $2b$ omissions, since their neighborhoods across the cut would be pairwise disjoint. Thus the unwitnessed bases form a star in one part. If its center has degree $z>0$ in $R$, its $s$ bases require at least $t+(s-1)z$ omissions, with $t$ the opposite part size. In particular $s\le\max(0,1+D-b)$.

The bound
$$
 D+\mathbf 1_{D\ge b-2}\binom u2+\max(0,1+D-b)
$$
is at most ten except at $(i,D,u)=(0,5,4),(0,9,0),(1,8,0)$, all with $\epsilon=0$. These exceptions follow by substituting $i=0,1,2,3$ and $D+u\le9-\epsilon-i^2$.

* At $(0,5,4)$, eleven light triangles require all six pairs on the four uncovered vertices to be witnessed bases. All five omissions would have to be incident to the endpoints of every one of these bases. Two disjoint bases make that impossible.
* At $(0,9,0)$, eleven light triangles require a star with $s=2$ or $3$. If $s=2$, then $z\le2$ and at least five omissions meet its center. All nine cross-pair triangles must use exactly one missing pair and hence pass through $W$. At least five of them, as well as the two same-part triangles, need distinct edges from the center to $W$. If $s=3$, then $z=1$, six omissions meet the center, and at least eight cross-pair triangles occur. At least five use a missing pair at the center and at most one lies wholly in $R$. At least four of these plus the three same-part triangles need distinct edges from the center to $W$. Both counts exceed five.
* At $(1,8,0)$, eleven light triangles require $s=3$ and the star's opposite part to have size six. Then $z=1$ and five omissions meet the center. All eight cross-pair triangles use exactly one missing pair, so five of them plus the three same-part triangles require distinct edges from the center to $W$.

### A nonbipartite remainder

A shortest odd cycle in $R$ has length five. Indeed, for length $g\ge7$ the [shortest-cycle estimate](ORDER19-ODD-CYCLE.md) gives at most $28-g+\lfloor(14-g)^2/4\rfloor\le33$ edges in $R$. Label the pentagon modulo five and label each other vertex seeing two of its vertices by $j$ if its contacts are $j-1,j+1$. Let $l$ be the number left unlabeled and let $Q$ be the exterior of the pentagon in $R$, on nine vertices. The deficit from $5+18+20=43$ is at most $3-\epsilon-u$. In particular $l\le3$.

If $Q$ is nonbipartite, the shortest-cycle bound gives $e(Q)\le17$. Equality is necessary, with $\epsilon=u=l=0$. Edges of $Q$ between labeled vertices require consecutive labels. Since $Q$ is nonbipartite, all five labels occur. Above one vertex of each label there are four further vertices. The maximum possible number of consecutive-label pairs is at most $5+8+4=17$, the last term by Mantel on the four further vertices. Thus every consecutive-label pair is present.

If $Q$ is bipartite, write $d$ for its missing cross pairs and $q$ for the deficit of its part-size product from 20. Then $d+q+l+u\le3-\epsilon$. Each part has size at least three. The number of labeled vertices in each part exceeds $d$: this follows from $d+l\le3-q$, with $q=2$ when the smaller part has size three. Consequently two labeled vertices in one part have a common labeled neighbor across. They cannot have consecutive labels. Hence among labeled vertices of $R$, at most $d$ consecutive-label pairs are missing. In the nonbipartite equality case just treated, the corresponding bound is zero.

Any light triangle wholly on labeled vertices uses a missing consecutive-label pair. Otherwise all three sides have witnesses on the pentagon and must have the same unique witness. The labels then belong to the two neighbors of that witness's label, forcing a repeated label and hence a second witness. For a light triangle through $W$ with two labeled vertices of $R$, either the labels are consecutive and the pair is missing, or the two vertices have a common pentagon neighbor and are both among the $u$ vertices. Thus light triangles avoiding all unlabeled vertices number at most $d+\binom u2$ in the bipartite case and zero in the nonbipartite equality case.

It remains to count light triangles meeting an unlabeled vertex, with $Q$ bipartite.

* If $l=0$, the preceding bound is at most three. If $l=1$, its vertex has a neighbor in $Q$, so at most eight packed triangles meet it. Also $d+\binom u2\le2$, giving at most ten light triangles altogether.
* If $l=2$, the sides of $Q$ have sizes four and five and $d\le1$. Any same-part pair in $Q$ has at least three common neighbors. A light triangle with an unlabeled vertex can therefore use no other vertex of $Q$ unless it uses the single possible missing cross pair. If $d=0$, at most five light triangles meet each unlabeled vertex, using its edges to the pentagon and $W$. There is no light triangle avoiding them since $u\le1$. If $d=1$, each unlabeled vertex has one contact with the pentagon and can therefore occur in at most four light triangles avoiding the missing cross pair. That pair accounts for at most one further light triangle.
* If $l=3$, then $d=q=u=0$ and each unlabeled vertex has one contact on the pentagon. As before it cannot use any other vertex of $Q$ in a light triangle. It has a labeled neighbor across the full bipartition of $Q$. The two pentagon contacts of that neighbor cannot be the unlabeled vertex's own contact, by triangle-freeness. They also cannot pair with the unlabeled vertex in a light triangle through $W$, since this would give a common neighbor in $R$ and $u=0$. Of the four possible pentagon partners, at most two may therefore be used in triangles through $W$. The other light triangles at this vertex each use two pentagon partners. There are at most three light triangles through each unlabeled vertex, and at most nine in all.

In every case there are at most ten light triangles, contradicting the eleven required. $\square$

## Consequences for the high-cost checks

At packing size 14, the [completed high-cost checks](ORDER19-ODD-CYCLE.md) exclude enlarged leaves of size at least 62. Use the strong-opening choice. A counterexample in the high-cost branch therefore has at most one strong triangle, so the proposition eliminates paired bases.

If exactly one strong base is opened, every untouched base has at most one witness in $H$. Otherwise the simultaneous opening lemma adds another base, raising the size to at least 62 while preserving the two-side rule. If there are no strong bases, any two doubles must be disjoint and have all four cross edges in $H$, for the same reason. There cannot be three such bases, since one vertex from each would give a triangle in $H$. Thus in the original leave there are at most two double bases in this branch, and two require the full cross rectangle. These are restrictions on both edge counts.

Thus the high-cost branch admits the following finite separation. If there are no doubles, $F=H$ and every packed side has at most one witness. Otherwise open exactly one double, using the strong base if one exists. The graph $F$ has 60 or 61 edges. If the chosen base is strong, every untouched side has at most one witness in $H$. If it has exactly two witnesses, the only possible exception is the pair of these witnesses. The recovered $H$ is obtained by deleting the two spokes at the opened apex. That pair, when exceptional, has exactly the two endpoints of the opened base as witnesses.

In either case every untouched side has at most three witnesses in $F$. A side which had at most one common neighbor in $H$ can gain at most two when the two spokes are added. The exceptional pair is disjoint from all three vertices of the opened triangle, so it gains no common neighbors. This distinction permits a verifier to filter in $F$, then recover $H$ and apply the exact one-witness bound outside the exceptional pair.

## Verification and scope

The [independent local check](audit_joint_openings.py) enumerates the one- and two-supplier request placements. For each placement it records two witnesses for a double base, or three for a strong base, and realizes new witness labels in order of first appearance. It rejects impossible triangle-free configurations, partner cases known from the occupied triangles, and the full cross rectangle when both bases have exactly two witnesses. The remaining configurations give 465 valid reassignments for triangle requests, and 5,319 reassignments and 28 direct augmentations for path requests. The check uses only integer and set operations.

The paired-base proposition is a separate counting proof. The numerical high-cost checks are applied only to enlargements that satisfy both triangle-freeness and the two-side witness rule. The low-cost checks for the enlargement opening the doubles except one per partner pair have their own hypotheses. The two enlargement choices must be related explicitly before a closure over all cuts can follow.
## Transferring the verified 60-edge layer to 61 edges

Let $F$ be the 61-edge enlargement from a single opening at $c$ on base $xy$. For either released spoke $s$, put $R_s=F-s$ and write $Q(G)=\max_{uv\in E(G)}(d_G(u)+d_G(v))$. The thirteen untouched triangles obey the two-side rule in $R_s$. Their sides have at most two witnesses there: only one new spoke remains for the usual one-witness sides, and the exceptional pair of witnesses of $xy$ is disjoint from the released spoke.

The [verified 60-edge comparisons](high19-60.txt) apply to $R_s$ whenever $Q(R_s)\ge14$ and $b(R_s)\ge8$. Indeed, those comparisons need only triangle-freeness, a remainder of at most five vertices, and thirteen edge-disjoint untouched triangles whose sides obey the two-witness and two-side conditions in $R_s$. They yield a cut of $R_s$ with $c+2m\le13$, where $m$ counts monochromatic untouched triangles. The cost after restoring those triangles is at most 26. Restoring the withheld base and the removed spoke costs at most two more. Thus a counterexample cannot satisfy these two conditions for either spoke.

Consequently, if $b(F)=8$ and $Q(R_s)\ge14$, some minimizing cut of $F$ has $s$ internal. If $b(F)\ge9$, then both deletions have $b(R_s)\ge8$, so both have $Q(R_s)\le13$. As in the [degree-sum reduction](ORDER19-ODD-CYCLE.md), $Q(F)\ge14$. A 15-sum edge would survive at least one deletion and lose at most one from its degree sum. Hence $Q(F)=14$, and every edge attaining 14 must meet the apex $c$: an edge avoiding it would need to meet both $x$ and $y$ to lose degree under both deletions, but $xy$ is absent.

A 60-edge graph with $Q\le13$ has maximum degree at most seven. Otherwise eight neighbors of a vertex of degree at least eight have degrees at most five, so in $\sum(d-6)^2\le24$ the other eleven vertices have deviation sum at least fourteen, requiring a square sum of at least $8+196/11>24$. Thus in $F$ only $c$ can have degree eight, and $d_F(c)$ is either seven or eight.

* If $d_F(c)=7$, at least eight vertices have degree seven. All except $c$ form an independent set. Nine or more would yield a cut crossing at least 56 edges. The only remaining sequence is eight sevens and eleven sixes.
* If $d_F(c)=8$, at least six vertices have degree seven. They are independent and have no edge to $c$. Seven or more together with $c$ would cross at least 57 edges. The only remaining sequence is one eight at the apex, six sevens, and twelve sixes.

This transfer leaves only those two degree sequences in the 61-edge branch when the cut cost is at least nine. At cost eight it supplies the stated constraint on the minimizing cuts.
## A necessary three-witness side after one opening

For $f=60$ or $61$, if $Q(F)\ge14$ and $b(F)\ge8$, the corresponding [60-edge](high19-60.txt) or [61-edge](high19-61.txt) comparison applies directly to $F$ whenever the thirteen untouched triangles obey the two-witness cap there. It gives cost at most 26 on $F$ plus those triangles. The withheld base adds at most one. A counterexample in this range therefore has an untouched triangle with a three-witness side in $F$.

Such a side necessarily has the form $cv$, with $v$ a witness of the opened base $xy$ in $H$. Indeed a third witness in $F$ requires both new spokes, so $x,y$ are two witnesses of $cv$ in $F$, and the third was already present in $H$. Any exceptional original two-witness side is unaffected by the opening. Write $cvw$ for the untouched triangle. The vertex $w$ cannot see either $x$ or $y$ in $H$. If it did, there would be a matching of size two between $\{x,y\}$ and $\{v,w\}$ using unused edges. The two triangles through $c$ could then be replaced by the two triangles through $c$ on that matching and one triangle on $xy$ with a witness outside $\{v,w\}$. Such a witness exists if $xy$ is strong. If $xy$ has two witnesses, failure would make $v,w$ its two witnesses and $cxy,cvw$ a paired configuration, already excluded.

## The 61-edge minimum cut must cost eight

In fact the two degree sequences from the transfer can both be excluded. Assume both spoke deletions have $Q\le13$. The preceding degree argument gives those same two sequences as soon as $b(F)\ge8$.

The untouched triangles are independent triples in $F$. A triangle with a common witness on all three sides has degree sum at most 15: its four vertices with that witness have three free internal edges, each outside vertex has at most one free contact to those four, and the witness has degree at least six. For every other untouched triangle, the two-side rule bounds its degree sum by 19, or by 18 when its sides have at most two witnesses. Since every degree of $F$ is at least six, an untouched triangle avoiding $c,x,y$ must contain the exceptional original two-witness pair, if it exists. There is at most one such triangle. Here we used that a side of such a triangle cannot gain witnesses from either released spoke.

If $d_F(c)=8$, no untouched triangle can contain $c$, since its degree sum would be at least 20. At most five untouched triangles can use each of $x,y$, since the withheld base $xy$ is unavailable and $d_F(x),d_F(y)\ge6$. With the one exceptional triangle this gives at most eleven.

If $d_F(c)=7$, every untouched triangle through $x$ or $y$ has degree sum exactly 18. Indeed it cannot use $c$ or the other base endpoint, so no side of it has three witnesses. It therefore uses two other vertices of degree six and is tight: every vertex outside that triangle has a free contact to it. There are at most nine degree-six vertices other than $x,y$. Let $k_x,k_y$ be the counts through $x,y$, and let $X,Y$ be their respective sets of other vertices. Then $|X|=2k_x$ and $|Y|=2k_y$. A triangle through $y$ cannot use two vertices of $X$: the two corresponding pairs to $x$ are packed and $xy$ is the withheld base, so the outside vertex $x$ would have no free contact to that triangle. The transposed statement also holds. Consequently
$$
 2k_x+2k_y-\min(k_x,k_y)\le |X\cup Y|\le9,
$$
which gives $k_x+k_y\le6$. There are at most five untouched triangles through $c$ and at most one exceptional triangle avoiding $c,x,y$. Again there are fewer than thirteen.

Thus at least one spoke deletion has maximum edge degree sum at least 14. The verified transfer gives a cut of cost at most seven in that deletion. Any counterexample with a 61-edge enlargement from one double therefore has $b(F)=8$, and some minimum cut of $F$ places one of the released spokes internally. The corresponding cut of $H$ costs at most seven and has at least 52 crossing edges. These conclusions apply whether the opened base is strong or has exactly two witnesses.

The [compatible-opening proof](ORDER19-OPENING-BRIDGE.md) closes the 101-edge case when a minimum-square packing contains a double and at most two exceptional bases. It also reduces the 60-edge degree-sum-13 case to the sequence with one degree-five vertex.
