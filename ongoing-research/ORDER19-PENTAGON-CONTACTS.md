# Packings around a pentagon

Let $P$ be a maximum triangle packing in $J$, let $H=J-E(P)$, and let $b(H)$ be the minimum number of internal edges of a cut of $H$. A witness of a packed side is a common neighbor of its endpoints in $H$. Assume no packed side is exceptional. That is, each side has at most two witnesses, and when it has two, their common neighbors are exactly the two endpoints of the side. Two sides of the same packed triangle cannot have distinct witnesses, since the two witnessed triangles would replace the original one and increase the packing.

**Proposition.** Suppose $|V(J)|=19$, $|P|=14$, $e(H)\in\{58,59\}$, and $b(H)\ge8$. For every pentagon in $H$, at least two vertices outside the pentagon have at most one neighbor on it. The [odd-cycle argument](ORDER19-ODD-CYCLE.md) ensures that a pentagon exists in the order-19 application.

## Counting missing pairs

Write $c_0,\ldots,c_4$ for the pentagon, with subscripts taken modulo five. Label $c_i$ by $i$. Any outside vertex has at most two neighbors on the pentagon, since its neighbors form an independent set. If it has two, their labels are $i-1,i+1$ for a unique $i$, which we use as the label of the vertex. Call the other vertices unlabelled. Let $s_i$ be the number of outside vertices of label $i$, and put $\Theta=\sum_i s_i s_{i+1}$.

Every edge of $H$ between labelled vertices joins consecutive labels. Same-label vertices or vertices whose labels have distance two share a pentagon neighbor. Every consecutive-label pair containing a pentagon vertex is present in $H$. Thus the only missing pairs of consecutive labels are between outside vertices. Write $M$ for their number.

A packed triangle on labelled vertices uses three different labels. Suppose a side has both endpoints labelled $i$. The two pentagon witnesses have every vertex of label $i$ as a common neighbor. The side is nonexceptional, so its class consists exactly of the two endpoints, including $c_i$. A third vertex with a nonconsecutive label would supply a witness on another side, contrary to the two-side rule because the side within class $i$ already has two witnesses. A third vertex with a consecutive label would be adjacent to $c_i$ in $H$, so could not be in the packed triangle either.

Among three different labels at least one pair is nonconsecutive. If there are two such pairs, their witnesses on the pentagon are distinct, since $c_i$ witnesses only the label pair $\{i-1,i+1\}$ among pairs of different labels. The labels must therefore form a three-vertex path in the pentagon. Both consecutive-label pairs on that path are missing edges of $H$. Every vertex of the triangle participates in such a pair, so none is a pentagon vertex. Each all-labelled triangle consumes two distinct missing pairs. Moreover, if an unlabelled vertex sees both ends of such a missing pair in $H$, the pair cannot be used. Its witness would differ from the pentagon witness on the nonconsecutive side.

More generally, let $U$ be the set of unlabelled vertices, let $r=|P|$, and let $Q$ count the consecutive-label pairs among outside labelled vertices whose endpoints have a common neighbor in $U$ in $H$. The preceding argument gives
$$
M-Q\;\ge\;2\max\left\{0,r-\sum_{z\in U}\left\lfloor\frac{|V(J)|-1-d_H(z)}{2}\right\rfloor\right\}.
$$
The sum bounds the number of packed triangles meeting $U$, since a packed triangle at $z$ uses two nonneighbors of $z$ and those pairs of nonneighbors are disjoint over triangles at $z$. This inequality holds in a graph of any order, with $M$ given by the number of consecutive outside pairs missing from $H$.

## Excluding zero or one unlabelled vertex

Write $h=e(H)$. If every vertex is labelled, then $h=33+\Theta-M$. The complete consecutive-label graph on the 14 outside vertices is triangle-free, so Mantel's bound gives $\Theta\le49$. Hence $M\le82-h<28$, whereas the 14 packed triangles need 28 missing pairs.

Suppose the only unlabelled vertex is $z$, of degree $d$. Then $h=31+\Theta-M+d$. If $t_i$ is the number of neighbors of $z$ among the $s_i$ vertices of label $i$, then $Q=\sum_i t_i t_{i+1}$. Substituting in the packing count gives
$$
\Theta-Q\ge h-21\ge37.
$$
If $d\ge11$, at least ten of the 13 outside labelled vertices are neighbors of $z$. A pair counted by $\Theta-Q$ has at least one endpoint among the at most three nonneighbors of $z$. Thus at most $3\cdot10+\binom32=33$ pairs count, a contradiction. Therefore $d\le10$.

For any consecutive label pair $i,i+1$, cut the other four links of the pentagon by alternating the sides of the label classes. Place $z$ on the side that contributes at most $\lfloor d/2\rfloor$ internal edges. The condition $b(H)\ge8$ implies
$$
(1+s_i)(1+s_{i+1})+\lfloor d/2\rfloor\ge8
$$
for every $i$. In particular each size product is at least three.

If some $s_i$ is zero, write the cyclic sequence as $(0,a,b,c,f)$. Then $a,f\ge2$, $a+b+c+f=13$, and
$$
37\le\Theta=(a+c)(b+f)-af\le42-af.
$$
Thus $a=f=2$. The product $(a+c)(b+f)$ is at least 41 and is at most 42. Since its factors sum to 13, it equals 42, and $b,c$ are 4 and 5 in some order. So $\Theta=38$ and $Q\le1$. Among the outside labelled neighbors of $z$, at most one pair is consecutive. Removing one vertex if needed makes their labels an independent set in the four-class path, whose greatest independent weight for class weights $2,4,5,2$ is seven. There are at most eight outside labelled neighbors, and $z$ has at most one pentagon neighbor. This gives $d\le9$. Yet the link from the zero class to a class with two outside vertices has size product three, requiring $d\ge10$.

If every $s_i\ge1$, put $u_i=s_i-1$, so $\sum_i u_i=8$. Then $\Theta=21+\sum_i u_i u_{i+1}\le37$ by Mantel's bound on the complete consecutive-label graph of the eight increments. Equality holds and $Q=0$. The increment graph is $K_{4,4}$ by Mantel's equality case. Since the pentagon has no four-cycle, at least one side of this $K_{4,4}$ has all its vertices in one class. The occupied increment classes thus form either an edge or a three-class path. Two consecutive increment classes are empty, giving a size product of four for the corresponding label classes in $H$. The outside labelled neighbors of $z$ occupy at most two independent labels since $Q=0$, and their increments lie wholly on one side of the $K_{4,4}$. There are at most $4+2=6$ such neighbors. Adding at most one pentagon neighbor gives $d\le7$, whereas the size product four requires $d\ge8$. This completes the proof.

## Two unlabelled vertices with few incident edges

**Proposition.** Retain the hypotheses at order 19, and assume every packed side has at most one witness. If a pentagon has exactly two unlabelled vertices, at least four edges of $H$ meet those two vertices.

Suppose at most three edges meet the two unlabelled vertices. Write $g$ for the number of edges joining them to the labelled vertices and $\eta$ for the indicator of the edge between them. In a cut that crosses all links of the pentagon except $i,i+1$, place the two unlabelled vertices on opposite sides. The two choices have average $g/2$ internal edges incident with them. Hence their extra contribution is at most $\lfloor g/2\rfloor\le1$. Since $b(H)\ge8$, writing $a_i=1+s_i$ for the class sizes gives $a_i a_{i+1}\ge7$ everywhere. Their sum is 17, and counting the edges gives
$$
 h=29+\Theta-M+g+\eta.
$$

No class has size one. Its two neighbors would each have size at least seven, leaving only two vertices for the remaining two classes, whose size product would be one. Suppose a class has size two. In cyclic order the outside class sizes then have the form $(1,3+x,1+z,1+w,3+y)$, where $x,y,z,w$ are nonnegative and sum to three. Put $u=z+w$. Expanding the consecutive products and using $x+y=3-u$ yields
$$
 \Theta=19+2u+xz+zw+wy
 \le 19+2u+u(3-u)+\lfloor u^2/4\rfloor\le27.
$$
Thus $M\le1$. Otherwise all $a_i\ge3$, and writing $a_i=3+t_i$ gives $\sum t_i=2$ and $\Theta=28+\sum_i t_i t_{i+1}\le29$. In this case $M\le3$ and each class size is at most five.

Call a pair of labelled vertices eligible if it is absent from $H$ and has at most one common neighbor in $H$. The labelled sides of $P$ must be eligible. Same-class pairs are ineligible. With a class of size two and at most one missing pair, same-class vertices share at least four labelled neighbors before omissions and lose at most one. When all classes have size at least three they share at least six before omissions and lose at most three. The number of eligible consecutive-label pairs is at most $M$.

For an eligible pair with nonconsecutive labels, at most one common neighbor can remain in the middle class. If $M\le1$, this needs a middle class of size two and requires the unique missing pair to lie on one of its incident links. Both ends of that link cannot have class size two. Hence the middle class and one outer vertex are determined by the missing pair, leaving at most nine choices in the other outer class. There are at most ten eligible labelled pairs altogether in this case.

When all classes have size at least three, at least two omissions incident with the middle class are needed for an eligible nonconsecutive pair. There are at most three omissions, with the following possibilities.

- If they all lie on one link, at each end of that link at most one vertex is incident with two omissions. The two classes beyond the ends of the link have total size at most eight, giving at most eight eligible nonconsecutive pairs.
- If two lie on one link and one lies on a nonadjacent link, an outer vertex must meet both omissions on the first link. At most one vertex does, giving at most five eligible pairs. If the links are adjacent, their common class is also a possible middle class. When the two omissions share a vertex in that common class, each of the two outer endpoints can be paired only with the outer endpoint of the single omission. The other end of the double link can be the middle class for at most five more pairs. When the two omissions do not share a vertex in the common class, the other end of the double link cannot be the middle class of an eligible pair. In the common class there are at most five eligible pairs if the two omissions share an outer endpoint, and at most two otherwise.
- If each occupied link has just one omission, a middle class needs omissions on both incident links. At most two classes can do so, and their outer endpoints are fixed by those omissions.

These bounds give at most eight eligible nonconsecutive pairs, hence at most eleven eligible labelled pairs including the consecutive ones. Every packed triangle either uses an eligible labelled pair or contains both unlabelled vertices. The latter can happen at most once since those triangles would share the same edge. Thus at most twelve packed triangles are possible, contradicting $|P|=14$. This proves the proposition.

## A finite bound for up to seven cross contacts

With the notation just used, the [exact checker](pentagon-two-partial.cpp) excludes $g\le7$ for both values of $h$ and $\eta$ when $P$ minimizes the sum of squared leave degrees among maximum packings. It first tests the pattern on the labelled vertices and completes the contacts of the two unlabelled vertices only on the surviving patterns.

Fix $h,g,\eta$. Enumerate the cyclic tuples of five positive class sizes summing to 17, up to rotations and reflections. Between consecutive classes all pairs meeting a pentagon vertex are present. Enumerate the remaining omissions, with total $M=29+\Theta+g+\eta-h$. On link $i,i+1$, the cut placing only that link internally and placing the two unlabelled vertices opposite each other gives
$$
 M_i\le a_i a_{i+1}+\lfloor g/2\rfloor-8,
$$
where $M_i$ counts the omissions on that link. This bounds omissions independently of the actual neighborhoods of the two unlabelled vertices.

Form the graph $L$ on the labelled vertices whose edges are absent pairs with at most one common **labelled** neighbor. Every labelled side of a packed triangle belongs to $L$. Enumerate edge-disjoint triangles of $L$ for the fully labelled triangles of the packing. Their number $q$ is at most $\lfloor M/2\rfloor$, since each such triangle uses two missing consecutive pairs. Delete their sides from $L$ before testing the remaining triangles.

If no packed triangle uses both unlabelled vertices, its $14-q$ remaining labelled bases must split into two matchings in $L$. The two matchings may meet at vertices, but they must use different edges. If a packed triangle uses both unlabelled vertices, then $\eta=0$, and its labelled vertex must be avoided by both matchings. In that case try every choice of such a vertex and ask for $13-q$ bases. The checker tests the possible sizes of the first matching, removes each chosen edge from the resources of the second, and searches for the required size of the second matching. It allows every vertex as an anchor without using any information about the contact edges incident to the two unlabelled vertices. Thus it is an upper bound on the actual packing. Each hypothetical packing of 14 triangles supplies one of the choices tested.

In the second step, each unlabelled vertex is assigned an independent neighborhood in the labelled part, containing at most one cycle vertex. If $\eta=1$, the two neighborhoods must be disjoint, since $H$ is triangle-free. Their total size is $g$. Interchanging the two unlabelled vertices allows their sizes to be tested in nondecreasing order. For each assignment the checker tests all placements of the two unlabelled vertices in each of the five cuts defined by the label classes. If any placement costs at most seven in $H$, the configuration is excluded.

For the remaining assignments the checker constructs the two link graphs for triangles through one unlabelled vertex and the list of triangles through both. A candidate triangle has no edge in $H$. Each side may have at most one witness, all the witnesses must coincide when more than one side has a witness, and each witness $w$ on the side opposite $v$ must satisfy $d_H(w)\le d_H(v)+2$. The last condition follows by replacing the triangle by the one using that side and $w$, and comparing the sums of squared leave degrees. The same tests apply to the fully labelled triangles. After choosing their edge-disjoint packing, the checker searches for simultaneous matchings of the required size in the two remaining link graphs, with distinct physical bases. If a triangle through both unlabelled vertices is used, its labelled endpoint is forbidden in both matchings. These tests are necessary for the original packing of size 14.

The [replay](pentagon-two-partial-replay.txt) closes all 32 parameter rows, encompassing 82,634,600 omission patterns. A row records $h,g,\eta$, the number of size tuples, the number of omission patterns, the number passing the first eligible-edge count, the number passing the labelled packing test, the number of contact assignments passing the cut test, and the number passing the final packing test. The last number is zero in every row.

    c++ -std=c++20 -O3 -mpopcnt pentagon-two-partial.cpp -o pentagon-two-partial
    ./pentagon-two-partial

## Choosing the pentagon

Choose a pentagon in the triangle-free leave that maximizes the number of labelled vertices. Let $L_i$ be its label classes and $U$ its unlabelled vertices. For $p\in L_i$, let $D(p)$ count its missing neighbors in $L_{i-1}\cup L_{i+1}$. Call $p$ intact when $D(p)=0$. Each cycle vertex is intact.

If $p\in L_i$ is outside the cycle, replacing $c_i$ by $p$ gives another pentagon. The old vertex $c_i$ still has the two neighbors $c_{i-1},c_{i+1}$ on the cycle. The only labelled vertices that can lose their labels are in classes $i-1$ and $i+1$, and at most $D(p)$ do. Every $z\in U$ whose one old cycle neighbor differs from $c_i$ gains a label if it is adjacent to $p$. Maximality therefore gives
$$
\bigl|\{z\in U:z\sim p,\ |N_H(z)\cap V(C)|=1,\ c_i\notin N_H(z)\}\bigr|\le D(p).
$$

For each $z\in U$, all its intact neighbors belong to a single label class. When $z$ has one cycle neighbor, this follows from the displayed inequality. When it has none, suppose it has intact neighbors $p\in L_i$ and $q\in L_j$ with $i\ne j$. The labels are nonconsecutive, since consecutive intact neighbors are joined and would form a triangle with $z$. Replace $c_i,c_j$ by $p,q$ simultaneously. The replacements are at nonconsecutive positions and all the required cycle edges are present. Every previously labelled vertex retains the two contacts for its label, including the displaced vertices $c_i,c_j$. The vertex $z$ now has two contacts, contradicting the choice of the pentagon.

In a cut that puts only the link $L_i,L_{i+1}$ inside a side, place each unlabelled vertex with an intact neighbor opposite its class of intact neighbors. This crosses all edges from $U$ to intact vertices for every choice of $i$. If $R$ denotes the number of edges from $U$ to labelled vertices that are missing at least one neighbor on a consecutive link, then
$$
b(H)\le \min_i e_H(L_i,L_{i+1})+R+e(H[U]).
$$
In particular, any such pentagon in a leave of cut cost at least eight needs at least $8-\min_i e_H(L_i,L_{i+1})-e(H[U])$ contacts with these vertices. This restriction and the single-vertex replacement inequality apply to any number of unlabelled vertices.

### Bounding the number of fully labelled triangles by their centers

Suppose every packed side has at most one witness in $H$. A fully labelled packed triangle has a unique middle label $i$ and a unique vertex $p\in L_i$. Any intact vertex in $L_i$ is a witness on the side joining the outer labels $i-1,i+1$. There is already the witness $c_i$, so $L_i$ must have exactly one intact vertex. For $p\in L_i$ let $D_-(p)$ and $D_+(p)$ count the missing pairs from $p$ to $L_{i-1}$ and $L_{i+1}$ respectively. The triangle uses one such pair in each direction. Distinct packed triangles centered at $p$ use distinct pairs. Thus, if $q$ counts the fully labelled packed triangles,
$$
r-\sum_{z\in U}\left\lfloor\frac{|V(J)|-1-d_H(z)}2\right\rfloor
\ \le q\le
\sum_{i:\,L_i\text{ has exactly one intact vertex}}\ \sum_{p\in L_i}\min\{D_-(p),D_+(p)\}.
$$
The lower bound counts how many packed triangles can meet $U$. The upper bound depends only on the pattern of missing consecutive pairs, and in particular discards classes in which the cycle vertex has an intact replacement.

## Opening fully labelled triangles

The label structure also permits some openings at a base with just one witness. From the all-labelled packed triangles, choose any collection whose vertices occur in no packed triangle meeting an unlabelled vertex. In each chosen triangle retain the side joining nonconsecutive labels as its base and release the other two sides. The resulting leave is triangle-free and preserves the two-side witness rule on the untouched triangles.

Indeed a released side lies between consecutive labels. It originally has no witness. The nonconsecutive side has the middle pentagon vertex as a witness, and that vertex does not see the apex in its own label class. A triangle using just one released side would contradict this. One using at least two would have all vertices labelled, with every edge joining consecutive labels, which is impossible. For an untouched all-labelled triangle, a consecutive side still cannot have a labelled witness, and no unlabelled vertex gained an incident edge. Thus only its nonconsecutive side can have witnesses. For an untouched triangle meeting an unlabelled vertex, none of its vertices is incident to a released side, so its witness sets are unchanged.

In the high-cost order-19 branch with 58 or 59 unused edges, two such openings would give 62 or 63 edges. Every side of an untouched triangle gains at most four witnesses, so the [existing high-cost checks](ORDER19-ODD-CYCLE.md#a-four--or-five-vertex-remainder-at-62-edges) apply. A counterexample can therefore contain at most one all-labelled packed triangle that is disjoint from every packed triangle meeting an unlabelled vertex.

### Opening without vertex-disjointness from the unlabelled triangles

Assume every packed side has at most one witness in $H$. We can allow more openings by checking the **released edges**. Put $S=\bigcup_{z\in U}(N_H(z)\setminus U)$ and $I=\{i:c_i\in S\}$. Choose fully labelled packed triangles in which both released edges avoid $S$ and avoid every class with label in $I$. These openings preserve triangle-freeness and the witness rule on untouched triangles even if they share vertices with triangles meeting $U$.

As in the preceding proof, an originally absent consecutive-label side of a fully labelled packed triangle has no witness in $H$, and a triangle made with at least two new sides would lie in the cycle of label classes. This proves triangle-freeness. The two-side rule for untouched fully labelled triangles follows from that same label structure. For an untouched triangle meeting $U$, a side $zu$ with $z\in U$ cannot gain a witness. A new witness would have to be a labelled neighbor of $z$ made adjacent to $u$ by a released edge, which would meet $S$. A side with both endpoints in $U$ also cannot gain a witness, because no new edge meets $U$.

It remains to consider an untouched triangle $zuv$ with $z\in U$ and $u,v$ labelled. The labels of $u,v$ differ, since a same-label pair already has two cycle witnesses. For consecutive labels the pair has no labelled witness even after the openings, and unlabelled witnesses are unchanged. For nonconsecutive labels the cycle vertex $c_i$ between them is an original witness. If either side at $z$ has a witness, it must be $c_i$ by the two-side rule in $H$. Then $i\in I$. Any new labelled witness of $uv$ would belong to $L_i$ and would require a released edge meeting $L_i$, which was excluded. If neither side at $z$ has a witness, gaining witnesses only on $uv$ preserves the two-side rule. This exhausts all untouched triangles.

Consequently, in the high-cost order-19 leaves at 58 and 59 edges, at most one fully labelled packed triangle can satisfy this test. The earlier vertex-disjoint test and this test may each be applied to the same packing.

## Eight cross contacts

Suppose an order-19 leave in the one-witness branch has a pentagon with exactly two unlabelled vertices and at most eight edges from them to labelled vertices. Choose a pentagon maximizing the number of labels, breaking ties by minimizing the number of cross contacts from the unlabelled vertices. The earlier proof excludes zero or one unlabelled vertex. The preceding replay excludes seven or fewer contacts. It therefore suffices to test a maximally labelled pentagon with two unlabelled vertices and $g=8$.

The [new verifier](pentagon-quotient.cpp) enumerates the same five class sizes and omission budgets as the earlier check. It processes the five links in order. On the current link it groups rows that have identical omissions in the links already processed. These rows can be permuted without changing those links. It also uses the unused symmetry among columns whose omissions agree on all previously fixed pairs, including earlier rows of the current link. Take the lexicographically least sequence of omission masks in the current link over these permutations. Within a group of rows with identical past, the masks are nondecreasing. A chosen column must include every lower column with identical past, since exchanging one selected column with an unselected lower column would decrease the sequence. Thus the search retains a representative at every link. The remaining contact and packing tests are invariant under these relabelings.

After placing the contacts, the verifier checks the single-class restriction on intact neighbors and the single-vertex pentagon replacement bound. It tests each of the five cuts of the labelled classes with all four placements of the two unlabelled vertices. It also checks each cut after switching one or two vertices. Finally it searches for the prescribed packing, omitting branches with two fully labelled triangles that can both be opened by the preceding released-edge criterion. Such openings contradict the high-cost condition by the verified 62- and 63-edge checks. All the packing tests from the earlier replay remain necessary.

The [four comparison rows](pentagon-quotient-8.txt) exclude both values of the leave size and both possibilities for the edge between the unlabelled vertices. They enumerate 1,998,916 omission patterns after applying the link symmetries. No contact assignment passes the final packing check. Consequently every pentagon with exactly two unlabelled vertices in either high-cost no-double leave has at least nine cross contacts.

    c++ -std=c++20 -O3 -mpopcnt pentagon-quotient.cpp -o pentagon-quotient
    ./pentagon-quotient 8

The same argument and verifier exclude nine cross contacts. If such a pentagon exists, a maximally labelled pentagon with the fewest cross contacts has exactly nine, since the smaller counts have already been excluded. The [four rows at nine contacts](pentagon-quotient-9.txt) test 3,644,249 omission patterns and give no surviving assignment. The required number of cross contacts is therefore at least ten.

    ./pentagon-quotient 9

At ten contacts the same verifier excludes all four combinations of leave size and the edge between the two unlabelled vertices. The [replay](pentagon-quotient-10.txt) counts 11,074,278 omission patterns, and no contact assignment passes the packing test. Thus a pentagon with exactly two unlabelled vertices requires at least eleven cross contacts.

    ./pentagon-quotient 10
