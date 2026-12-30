# Low-cost cuts with one unpaired double at 100 edges

Let $J$ have order 19, 100 edges, and triangle packing number 14. Choose a maximum packing minimizing the squared degrees of its 58-edge leave $H$. Suppose an enlargement $F$ obtained by opening packed triangles is triangle-free. Assume every untouched side has at most one witness in $H$, with at most one exception. That side may have exactly two witnesses whose common neighbors in $H$ are precisely the endpoints of the side. These are the properties of the compatible single opening, including the remaining double of the weak rectangle.

A minimum cut of $F$ costing $c\le7$ in a counterexample has at least four monochromatic untouched triangles, by the restoration bound $b(J)\le14+c+2m$. The number $X$ of crossing edges of $H$ is at least 51.

## A minimum-square obstruction for the one-sided cuts

The [101-edge common-center argument](ORDER19-OPENING-BRIDGE.md#all-monochromatic-untouched-triangles-on-one-side) also works here. Each of its contradictory upper bounds on $X$ is at most 50. For four selected triangles without a common vertex use the [100-edge replay](one-side-symmetry-100-prefix.txt). Its checks on repeated witnesses use their common-neighbor property. The only four-triangle pattern left has three arms $xy_i z_i$ and the triangle $y_1y_2y_3$, all on one side, and it is the entire monochromatic untouched family by the [four-triangle selection argument](ORDER19-100-SWITCH.md#the-four-triangles-and-the-remaining-side-sizes).

Let $B$ be the opposite side, $b=|B|$, and let $U$ be the vertices on the arm side outside the seven selected vertices. Write $\ell$ for the missing pairs from $U$ to $B$, $d=d_H(x,B)$, and $p$ for the number of original packed triangles with apex $x$ and a base in $B$. The given cut costs exactly 29 in $J$, so $c=7$. Moving $x$ destroys the three monochromatic arms and creates at most $p$ monochromatic triangles. With $k=d+2p$, the change in cost is at most $k-6-d_H(x,U)$. Hence $6\le k\le b$ and $d_H(x)\le d+k-6$. The checked side sizes and $b\ge6$ leave $b=6,7,8$.

For $u\in U$, if its missing degree into $B$ is less than $p$, it sees both ends of one of the $p$ packed B-bases at $x$. By the minimum-square exchange it then has degree at most $d_H(x)+2$. In either case the missing degree of $u$ into $B$ is at least $\min(p,b-d_H(x)-2)$. Thus
$$
 \ell\ge(12-b)\min\{(k-d)/2,\ b-d-k+4\}.
$$
Also the three arms contribute at most six extra crossing contacts, giving $51\le X\le (15-b)b-\ell-2d+6$.

For $b=8$, these two bounds exclude every $0\le d\le3$ and allowed $k\in\{6,7,8\}$ of the same parity as $d$. For $b=7$ they exclude $d=0,1,2,4$. At $b=7,d=3$, they require $\ell=5$ with one hole per U-row and $d_H(x)=4$. Then $x$ has a neighbor in $U$. That row must miss all three B-neighbors of $x$ to avoid a triangle, impossible. For $b=6$ the parity forces even $d$ and the bounds exclude $d=0,2,6$.

At $b=6,d=4$ and $b=8,d=4,5$, the crossing bound gives $\ell<d$. There is no internal unused neighbor of $x$, since such a row would miss $d$ columns. At $b=8$ some U-row is complete to $B$ because $\ell\le3<|U|$. It witnesses a packed B-base at $x$, contradicting $8>d_H(x)+2$. At $b=6$ there is at most one omission. No arm has two distinct B-witnesses on a side, since their two columns would share a U-neighbor. A full B-witness has degree at least $5+3=8$, greater than $d_H(x)+2=6$. Thus the excess is at most three, giving $X\le49$.

Finally at $b=7,d=5$ the crossing bound gives $\ell\le1$. Again $x$ has no internal unused neighbor and no arm has two distinct B-witnesses on a side. A full B-witness must have degree at most seven, so at least one omission lies in its column, which would otherwise see all five points of $U$ and the three points of its arm. With one omission at most one B-column can supply a full witness, and a degree-seven witness cannot be full on two arms if that same omitted column sees all four U-neighbors still present. The two arms would require five further neighbors. Thus the excess is at most four, giving $X\le50$. This excludes the last one-sided configuration.

## Two triangles on each side

The selected two triangles on either side meet by the [first contact count](TWO-CENTERS.md#1-two-intersecting-pairs). With $u,v$ counting the outside points, $u+v=9$, their crossing budget is $X=uv+28+S-\ell$, $S\le7$. Hence $(u,v)$ is $(3,6)$ or $(4,5)$ up to symmetry. The [two-center bound for larger crossing counts](ORDER19-OPENING-BRIDGE.md#monochromatic-untouched-triangles-on-both-sides) uses only the common-neighbor restriction and excludes $X\ge54$. At $X=51,52,53$ the [same contact enumeration](transfer61-two-two.cpp) with leave size 58 excludes all [18 omission budgets](transfer60-two-two.txt), eight, six, and four, respectively.

## A disjoint pair opposite one triangle

Use the [disjoint-triple count](MONOCHROMATIC-CONTACTS.md#1-three-disjoint-monochromatic-triples-leave-at-most-one-missing-pair) with selected triples $P,Q$ on the first side and $T$ on the second. Write $U,V$ for their outside sets and $a,b$ for the excess contacts of $P,Q$ from $V$ and of $T$ from $U$. That count gives $\ell\le1$, $a\ge3+\ell$, $b\ge1+\ell$, and $(|U|,|V|)=(4,6)$ or $(5,5)$. Two excesses on one triple from the outside rectangle must be a full witness, since $\ell\le1$ excludes two columns with no common neighbor on the other side.

If $\ell=1$, all three triples have full witnesses and the equality argument for one missing pair applies directly. An internal edge into an outside set must meet its missing endpoint, and this requires the opposite missing endpoint to supply the full witness. Such internal contacts cannot occur on both sides since the triples are joined by perfect matchings. No more than five internal edges are possible.

For $\ell=0$, if $a=4$ and $b=2$ all three triples have full witnesses, so the only possible internal edges are a matching between $P,Q$. If $a=3$ and $b=1$, reaching 51 requires a seventh edge between the selected sets on opposite sides. This supplies a second witness for both the partly witnessed first-side triple and $T$, contrary to the single exception. If $a=3,b=2$, one of $P,Q$ and $T$ have full witnesses. The remaining triple can send internal edges into $U$ only at the apex opposite its witnessed base. If it does so, that apex has no crossing neighbor in $V$ in $F$. Local cut optimality leaves at most three such edges, because there are only three vertices of $T$. The full witness of the other first-side triple also sees a vertex in the partly witnessed triple, which excludes that vertex from the internal edges between $P,Q$. Each of the other two vertices has at most one neighbor in the fully witnessed triple. Thus at most two edges run between $P,Q$, so the required seven internal edges cannot occur. If $a=4,b=1$, write $j$ for the size of the internal matching between $P,Q$. Only the apex of $T$ opposite its witnessed base can send internal edges to $V$. If it does so, its crossing neighbors must avoid taking both endpoints of any of the $j$ matching edges and avoid $U$. It contributes at most $6-j$ internal edges. These bounds exclude the last case.

## Three concurrent triangles opposite one triangle

Use the notation of the [concurrent count](THREE-AND-ONE.md#1-the-two-contact-counts), with $p=d_H(x,V)$, $\alpha=e_H(A,V)-3|V|$ and $\delta=42-(|U|+3)(|V|+1)$. Then $3+\ell+\delta\le\alpha\le6-2p$. At $|U|=2$ or 5 the bound forces $p=0,\ell\le1<|U|$. No full witness can see $x$ from $V$, and double witnesses in $V$ cannot share an outside neighbor in $U$. Thus $\alpha\le3$, below the required five. The other possible sizes are $|U|=3,4$. The only case with $\ell\ge |U|$ now requires $\alpha=6$, $p=0$, and two distinct witnesses on every arm, contrary to the single exception. Thus $\ell<|U|$ and $p\le1$.

For $p=1$, the [five-extra](THREE-AND-ONE.md#4-one-contact-at-the-center-and-five-extra-contacts) and [six-extra](THREE-AND-ONE.md#5-three-full-triples) counts apply. In the five-extra case the mixed pair of witnesses merely requires their common-neighbor restriction. The six-extra case uses full witnesses and the same restriction.

For $p=0$, there is one excess at each arm and equality gives $X=51,\ell=0$. Every point of $A\cup U$ meets $T$, and every point of $V$ meets each arm. Let $i$ be the number of neighbors of $x$ in $T$, and write $e_H(A,T)=7+j$. The count with $x$ weighted three times gives $7+j+2i\le10$, since at most one arm can have a further witness in $T$. Hence $i=1,j\le1$. If $j=1$, the opposite triple has one extra witness in $U$ and one in $A$. The latter can only be $x$, since every leaf sees $V$ and $U,V$ are complete across. But $i=1$. Thus $j=0$ and $T$ has a full witness in $U$, which excludes internal edges on its side. The leaves cannot see $U$, at most one edge lies between any two of their pairs, and $x$ misses the full witness of $T$ in $U$. There are at most $3+|U|-1\le6$ internal edges, instead of seven.

## Three distinct intersections opposite one triangle

The [contact inequality and verifier](ORDER19-61-CUTS.md#three-distinct-pairwise-intersections-opposite-one-triangle) apply with $H$ of size 58, $51\le X\le57$, and at most one side with two witnesses. The same omission budgets and minimum-cut checks are necessary. The [completed comparisons](transfer60-three-one.txt) cover $52\le X\le57$. At $X=52$ there are 57 triples of nonnegative deficits over the five possible sizes $u=2,3,4,5,6$. These are precisely the rows satisfying $\ell+g+d=5-(u-4)^2$.

### Using the opened triangle when $X=51$

The cut then has seven internal edges in $H$ and at most seven in $F$. Both added spokes cross. For a vertex $v$ put $s_v=d_H(v,\text{same side})-d_H(v,\text{opposite side})$. An opening centered at $z$ with leaves $x,y$ decreases $s_z$ by two and $s_x,s_y$ by one. Since the cut is minimum in $F$, every positive value of $s_v$ must be paid for this way. In particular a vertex with $s_v=2$ must be the center. The two spokes are absent in $H$ and each has no witness there, since $F$ is triangle-free. The base of a compatible opening has two or more witnesses and is the side of an opened packed triangle, so it cannot belong to any of the selected untouched triangles.

A further necessary condition comes from switching two vertices $v,w$. Before opening, the saving is $s_v+s_w+2$ when $vw$ crosses in $H$, $s_v+s_w-2$ when it is internal in $H$, and $s_v+s_w$ when $vw$ is absent. Each added spoke cancels one unit of this saving if exactly one of its endpoints switches sides. No saving greater than two is possible. In particular, if a crossing edge offers a saving of two, the center must be one of its endpoints and neither leaf can switch. Two vertex-disjoint crossing edges with this property therefore rule out the configuration, independently of the other packed triangles.

The [specialized verifier](transfer60-51.cpp) uses the single-vertex condition and can also test the two-vertex condition. It orders equal rows and columns of the contact rectangles, then considers every compatible contact pattern and internal-edge placement at each omission budget. It checks the selected triangles against the witness and minimum-square constraints and searches for an extension to a packing of fourteen. An extension is rejected if it gives an explicit cut of cost at most 28 or an explicit packing of fifteen. The [single-vertex comparisons](transfer60-51-prefix.txt) cover all 27 budgets with $u=2,3$ and two budgets at $u=4$. The [two-vertex comparisons](transfer60-51-pair-switches.txt) cover all 27 budgets with $u=5,6$ and ten at $u=4$, namely every row with $\ell=0$ and the three rows with $\ell=1$ and $0\le g\le2$.

The [reserved-opening comparisons](transfer60-51-reserve-openers.txt) require the tested opening to occur in the packing being extended. Try each possible triangle $zxy$ that releases two crossing spokes satisfying the single- and two-vertex tests. Its edges must be disjoint from the prescribed untouched triangles. After adding its two spokes, test the two-side witness rule in the enlargement for the prescribed triangles and for every remaining candidate in the extension. These conditions are necessary for a compatible single opening. This covers 17 additional budgets at $u=4$. Only $(u,\ell,g,d)=(4,2,1,3)$ remains after these checks.

### Reserving the opening before completing the internal edges

In a minimum cut of the triangle-free enlargement $F$, write $s(v)=d_\times(v)-d_{\mathrm{in}}(v)\ge0$ and put $Z_i=\{v:s(v)=i\}$. For any $W\subseteq N_\times(v)$, triangle-freeness makes $W$ independent. Switching $v$ and every member of $W$ saves $-s(v)-\sum_{w\in W}s(w)+2|W|$ internal edges. The correction accounts for the crossing edges between the center and the switched neighbors, which stay crossing when both endpoints move. Taking all crossing neighbors with slack zero or one gives the necessary condition
$$
2|N_\times(v)\cap Z_0|+|N_\times(v)\cap Z_1|\le s(v).
$$
The inequality is necessary at every stage of completing the internal edges when the crossing edges of $F$ have been fixed. Each later internal edge can only lower the two endpoint slacks and increase the left side of the tests involving those endpoints.

The [last comparison](transfer60-51-star-reserve.txt) chooses a possible opening before adding any internal edges. It keeps only internal edges that neither belong to the prescribed packed triangles nor create a triangle with two already present crossing edges in $F$. The opening base is also withheld. The branch must leave room for two witnesses of that base. These constraints apply to every compatible single opening of an actual counterexample. Enforcing the displayed inequality during completion leaves no candidate that passes even the test on the four prescribed triangles. Together the records exhaust all 82 budgets at crossing count 51 for a compatible single opening.

To reproduce the recorded comparisons, compile the two transfer sources with a C++20 compiler supporting bit-count builtins. The second argument gives the leave size.

    c++ -std=c++20 -O3 -mpopcnt transfer61-two-two.cpp -o transfer61-two-two
    c++ -std=c++20 -O3 -mpopcnt transfer61-three-one.cpp -o transfer61-three-one
    c++ -std=c++20 -O3 -mpopcnt transfer60-51.cpp -o transfer60-51
    for x in 51 52 53; do ./transfer61-two-two "$x" 58 || exit 1; done
    for x in 52 53 54 55 56 57; do ./transfer61-three-one "$x" 58 || exit 1; done
    for u in 2 3; do
        t=$((6-(u-4)*(u-4)))
        for l in $(seq 0 "$t"); do
            for g in $(seq 0 "$((t-l))"); do ./transfer60-51 51 "$u" "$l" "$g" || exit 1; done
        done
    done
    for g in 0 1; do ./transfer60-51 51 4 0 "$g" || exit 1; done
    for g in $(seq 0 6); do ./transfer60-51 51 4 0 "$g" --two-vertex || exit 1; done
    for g in 0 1 2; do ./transfer60-51 51 4 1 "$g" --two-vertex || exit 1; done
    ./transfer60-51 51 5 --two-vertex
    ./transfer60-51 51 6 --two-vertex
    sed -n 's/^ROW u=\([0-9]*\) l=\([0-9]*\) g=\([0-9]*\) .*/\1 \2 \3/p' transfer60-51-reserve-openers.txt |
        while read -r u l g; do ./transfer60-51 51 "$u" "$l" "$g" --reserve-opener || exit 1; done
    ./transfer60-51 51 4 2 1 --reserve-stars

## Four pairwise intersecting triangles opposite one triangle

Let $h\in\{58,59\}$. Suppose a cut has at most seven internal edges in an enlargement of $H$. On one side choose four pairwise intersecting packed triangles, with no three having a common vertex. On the other side choose one packed triangle. Assume the five triangles are untouched and every side of one of them has at most two witnesses in $H$. If it has two, those witnesses have only the endpoints of the side as common neighbors in $H$. The two-side witness rule also holds in $H$, as it does for any maximum packing. This configuration is impossible for either value of $h$.

Write $A$ for the six vertices of the four triangles and $B$ for the opposite triple. The six vertices of $A$ are the six distinct pairwise intersections. They can be indexed by the pairs of four triangle labels, so each vertex of $A$ belongs to exactly two of the triangles. Write $U,V$ for the other vertices on those respective sides and put $u=|U|$, $v=|V|$. Each of the four triangles sends at most $v+2$ edges to $V$. Counting each contact twice gives $e_H(A,V)\le 2v+4$. The opposite triangle gives $e_H(B,A\cup U)\le u+8$. Thus the crossing count satisfies
$$
h-7\le X\le uv+2v+4+u+8=(u+2)(v+1)+10.
$$
Since $u+v=10$ and $X\ge51$, this leaves $u=4,5$ and $X=51,52$. In either size split the sum of the three deficits in these rectangles is $52-X$. In particular at most one pair is missing in $U\times V$. Two vertices of $V$ share a neighbor in $U$, so they cannot both witness the same side of any of the four triangles. If they were to witness different sides of one of the triangles, the two-side rule would fail.

The [contact verifier](four-to-one-contacts.cpp) enumerates these three rectangles only. In $A\times V$ it orders column masks and tests the witness restrictions. In $U\times V$ it orders rows by their missing pairs. For the last rectangle it orders tied $U$ rows by their masks into $B$ and introduces the labels of $B$ in order of first appearance. Both conventions can be attained by minimizing the sequence of masks into $B$ among all such relabelings. It tests every pair of opposite-side witnesses known at a given step against the restrictions in the first paragraph. In each side an unused edge must avoid the prescribed packed triangles and cannot join vertices with a common crossing neighbor. As more crossing contacts are assigned, the number of possible internal unused edges only decreases. In every case the upper bound falls below $h-X$, the required number of internal edges of $H$.

The [replay](four-to-one-contacts.txt) records all ten rows. The argument applies for any number of opened triangles with the stated witness properties. It uses neither minimum-square degree exchanges nor a search over the internal graphs.

    c++ -std=c++20 -O3 -mpopcnt four-to-one-contacts.cpp -o four-to-one-contacts
    ./four-to-one-contacts 58 51
    ./four-to-one-contacts 58 52
    ./four-to-one-contacts 59 52

### Disjoint pairs and concurrent triples without a bound on the number of openings

The same contact count excludes a disjoint pair opposite one triangle. In this case the first two triangles still occupy six points, and each has at most $v+2$ contacts into $V$. The bound $X\le (u+2)(v+1)+10$ and the three omission budgets are unchanged. The verifier uses two disjoint masks for the selected triangles instead of four overlapping masks. The [disjoint-pair check](disjoint-to-one-contacts.txt) closes the ten rows.

For three triangles through one vertex, the union on that side has seven points and $u+v=9$. The sum of contacts from the three triangles into $V$ bounds $e_H(A,V)$ by $3v+6$, as it counts each contact with their common center three times. The opposite triple gives $e_H(B,A\cup U)\le u+9$. Thus
$$
h-7\le X\le (u+3)(v+1)+12\le54.
$$
Only $2\le u\le5$ survives, and the three deficits sum to $(u+3)(v+1)+12-X$. The [concurrent-triple check](concurrent-to-one-contacts.txt) closes all 70 rows.

In both extensions the verifier uses the minimum-square choice of packing. If a crossing witness $w$ sees a packed side opposite $v$, the ordinary triangle exchange gives $d_H(v)\ge d_H(w)-2$. The already assigned crossing degree of $w$ gives a lower bound on the right-hand side. This requires some additional internal edges at $v$ if its crossing degree is too small. The verifier compares the required degree at each vertex with its available internal pairs, and their sum with $2(h-X)$. The bound on the total number of possible internal edges is retained. No row requires generating the internal graphs.

    for k in 2 3; do
        for h in 58 59; do
            for x in $(seq "$((h-7))" 54); do ./four-to-one-contacts "$h" "$x" "$k" || exit 1; done
        done
    done

## Remaining low-cost configuration after several openings

Assume that $F$ is the triangle-free enlargement of the minimum-square leave $H$ by any collection of openings. In this section $e(J)=100$ and $r=14$. Require that each untouched side has at most two witnesses in $H$. If it has two, their only common neighbors in $H$ must be the endpoints of that side. There is no bound on the number of sides with two witnesses. Opening every exceptional base gives this witness condition.

Take a minimum cut of $F$ of cost at most seven. If $J$ is a counterexample, it has at least four monochromatic untouched triangles and at least 51 crossing edges of $H$.

- For a one-sided distribution, all four-triangle catalog checks use the witness condition just stated. In the checker `partnerRows`, a repeated pair of witnesses only imposes restrictions on their common neighbors. There is no requirement that the corresponding side belong to an opened triangle. The same four-triangle selection argument applies, so the only unchecked type has exactly four monochromatic untouched triangles. In the calculation for this type, $6\le d+2p\le b$ follows by switching the center in the original graph and counting all original packed triangles that could become monochromatic. This calculation uses the common-neighbor condition, the minimum-square choice, and the cut cost. None of the ensuing bounds for $b=6,7,8$ uses a global bound on repeated witnesses. The same-center bounds exclude all their configurations at $X\ge51$.
- If there are two monochromatic untouched triangles on each side, the contact bounds give $X\le53$ using just the common-neighbor condition. The checks for the 58-edge leave keep separate witness counts for each selected triangle and impose that condition where two witnesses occur. They apply without a total bound on the number of sides with two witnesses.
- Otherwise one side has a single monochromatic untouched triangle. On the other side a disjoint pair or a concurrent triple is excluded by the preceding contact tests. Four pairwise intersecting triangles with no concurrent triple are also excluded. Hence that side must have exactly three monochromatic untouched triangles, with three distinct intersections.

For this last pattern, the crossing bound $X\le57-(u-4)^2$ and the deficit budgets are unchanged. The verifier's `--arbitrary-openings` option allows repeated witness pairs on more than one selected triangle, checks the same local common-neighbor restrictions, and omits the tests that require a single opened triangle. The [134 rows at crossing counts 52 through 57](transfer60-arbitrary-52-57.txt) exhaust that range. At $X=51$, the [12 rows for $u=2,6$](transfer60-arbitrary-51-sizes-2-6.txt) are also excluded. The low-cost cases at this stage of the multiple-opening argument therefore have $X=51$ and $u\in\{3,4,5\}$, with exactly three monochromatic untouched triangles on one side and one on the other.

    for x in 57 56 55 54 53 52; do ./transfer60-51 "$x" --arbitrary-openings || exit 1; done
    for u in 2 6; do ./transfer60-51 51 "$u" --arbitrary-openings || exit 1; done

### Reserving the entire collection at crossing count 51

At this crossing count the cut has seven internal edges in $H$. The cost in $F$ is at most seven, so every added spoke crosses the cut. In the remaining multiple-opening case we may choose a compatible collection of between two and eight triangles, including all exceptional bases. The argument for nine exceptional openings settles that case separately. The designated four monochromatic triangles are untouched.

For each completion of $H$ and its packing, the verifier now chooses a whole collection from that packing. It keeps only choices containing every exceptional base. It checks triangle-freeness when inserting the two spokes of each opening and the witness rule on every untouched triangle. The minimum-cut star inequality above must also hold simultaneously at all vertices.

The optional preliminary test takes the union of the possible crossing spokes before extending the packing. Candidates must use disjoint resources from the designated triangles, have two or more witnesses on the base in $H$, and satisfy the minimum-square and two-triangle exchange conditions. The union includes every spoke of a valid collection. Its induced upper bound $s^+(v)$ on the slack of $v$ uses the fixed internal degrees of $H$. A negative upper bound contradicts the single-vertex cut test. On an existing crossing edge $vw$ of $H$, an upper bound zero for $w$ gives an actual slack zero in $F$, and upper bound one gives an actual slack at most one. Thus the necessary star inequality applies with these upper bounds and can reject the candidate before searching for its packing.

The [collection checks](transfer60-collections.txt), the [preliminary slack checks](transfer60-collections-slack.txt), the [early pair reservation](#reserving-two-openings-before-choosing-internal-edges), and the [cut checks along the internal-edge search](#checking-the-cut-before-completing-the-leave) together settle all 70 budgets for $u=3,4,5$. Together with the earlier replay for $u=2,6$, this closes crossing count 51.

    ./transfer60-51 51 u l g --multiple-openings
    ./transfer60-51 51 u l g --multiple-openings-slack

### Reserving two openings before choosing internal edges

The option `--reserve-opening-pair` first fixes the crossing edges of $H$. Every compatible collection in this branch contains two edge-disjoint opened triangles. Each such triangle $zxy$ has its apex $z$ opposite its endpoints $x,y$, and its spokes $zx,zy$ are absent from $H$. Its base has at least two witnesses in $H$.

For each possible pair of these triangles, insert the four spokes into the crossing graph. Neither base can be an internal edge of $H$. An internal pair sharing a crossing neighbor in the enlarged graph is also forbidden, since it would make a triangle in $F$. These restrictions give an upper bound on the available internal edges of $H$. The verifier checks that at least seven remain and that their available degrees meet the minimum-square requirements from the designated untouched triangles.

For a reserved base, every possible witness is either a common crossing neighbor in the original crossing graph or a common neighbor among the available internal edges. The union must contain at least two vertices. A crossing witness $w$ is already present in $H$. The minimum-square inequality $d_H(w)\le d_H(z)+2$ follows by exchanging the packed triangle $zxy$ for $wxy$. Here the known crossing degree of $w$ is a lower bound and the sum of the crossing degree of $z$ and its available internal degree is an upper bound. The upper internal degree can also be capped by seven. Finally, any violation of the two-side witness rule for one of the designated untouched triangles in the graph with the four released spokes persists after adding edges. These tests preserve the pair from any actual compatible collection. A crossing pattern is discarded if no pair passes.

The same option sharpens the preliminary slack bound at a completed leave. At any vertex, an opening contributes two incident crossing spokes if the vertex is the apex, and one if it is an endpoint. The spokes from an actual compatible collection are distinct. Relax the choices to a disjoint family of singletons and pairs of possible opposite endpoints at the vertex. To maximize the number of endpoints used, process a free endpoint by skipping it, using its singleton if available, or using an available pair with another free endpoint. The resulting upper bound on added crossing degree sharpens the upper slack and its necessary star test.

The [replay](transfer60-reserve-opening-pair.txt) excludes the budget $(u,\ell,g,d)=(4,3,0,3)$ before any extension of the prescribed packing.

    ./transfer60-51 51 4 3 0 --reserve-opening-pair

### Checking the cut before completing the leave

The option `--reserve-cut-prefix` uses all individually possible openings to bound which spokes can be added to the fixed crossing graph of $H$. This bound need not itself be achievable by a packing. Along the search over internal edges, let $Q(v)$ be the set of internal neighbors of $v$ already placed. Because $F$ is triangle-free, a crossing neighbor of $v$ cannot be a fixed crossing neighbor of any vertex of $Q(v)$. Delete all such vertices from the upper set of possible crossing neighbors. Subtract the internal degree already placed and the further internal degree still required by the minimum-square tests. This gives an upper bound on the final cut slack of $v$. A negative bound contradicts minimality of the cut. The star test also applies using the fixed crossing neighbors and these upper bounds.

The same option checks switches with up to three centers once the internal part of $H$ is complete. Let $S$ be the set of centers on one side and fix a center $v\in S$. Any set $W$ of its crossing neighbors is independent because $F$ is triangle-free. If $s(x)$ is the crossing degree minus the internal degree in $F$, switching $S\cup W$ changes the internal edge count by
$$
\sum_{x\in S}s(x)+2e_F(S)+\sum_{y\in W}igl(s(y)-2|N_F(y)\cap S|igr).
$$
It follows that the first two terms must be at least the sum of the positive gains $2|N_F(y)\cap S|-s(y)$ over crossing neighbors of $v$. With only the crossing edges of $H$ fixed, the verifier uses upper bounds on the slack and lower bounds on these neighbor counts. The internal edges on $S$ are already fixed because all released spokes cross. With a finished collection, the verifier can use the actual enlarged graph instead.

The [replay](transfer60-reserve-cut-prefix.txt) covers the final seven budgets at outside size four. Run the options below for the rows $(\ell,g)=(0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(2,1)$.

    ./transfer60-51 51 4 l g --reserve-cut-prefix

The [budget-grid checker](check-transfer60-budget-grid.py) compares the replay records with the complete integer grid. It verifies coverage of 82 budgets at 51 crossings and 134 at 52 through 57. Each replay row comes from the indicated C++ search. The grid check verifies that no budget was missed when assembling those searches.

    python3 check-transfer60-budget-grid.py

This completes the low-cost multiple-opening branch at $(r,e)=(14,100)$. The previously established high-cost checks apply when the compatible collection opens at least two triangles and the enlarged leave has at least 62 edges.

The [second-opening argument](ORDER19-SECOND-OPENING.md) completes the high-cost compatible single-opening case as well. Thus all cases with a compatible opening are covered at 100 edges.
