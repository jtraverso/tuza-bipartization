# Internal edges at the three intersections

Consider a maximum edge-disjoint triangle packing $P$ of size $r$ in a graph $J$. Let $H$ be the unused graph, with $h$ edges. Use [simultaneous openings](OPENING-TOGETHER.md) of all doubles except one per partner pair. The [additional single openings](WITNESS-DEGREES.md) are allowed. Write $F$ for the enlarged triangle-free graph. All sides of remaining triangles are absent from $F$. Contacts in the proof refer to $H$ unless explicitly labeled $F$.

Take a **minimum** internal cost cut of $F$ of cost $c_F\le7$. Suppose exactly four remaining triangles are monochromatic, three of the form $abx,bcy,caz$ on six distinct points $A$ and a fourth on the opposite triple $B$. Write $L=\{x,y,z\}$, call $a,b,c$ the centers, and write the sides as $A\cup U,B\cup V$, with $u=|U|,v=|V|$. Denote the crossing count of $H$ by $X$.

**Result.** At order 19, if $r=14$ and $b(J)>28$, the only possibilities under these cut hypotheses are

| $e(J)$ | $h$ | $X$ | Number of monochromatic opened triangles |
|---:|---:|---:|---:|
| 100 | 58 | 51 or 53 | 0 or 1, respectively |
| 101 | 59 | 52 or 54 | 0 or 1, respectively |

At $X=54$ we additionally exclude a complete $U,V$ rectangle with all $u+8$ contacts to $B$. The proof uses no graph enumeration. The [extended Hall test](HALL-RELEASE.md) can be applied independently to the surviving cuts.

## The cost must be exact

Let $j$ count monochromatic opened triangles. Every such triangle contributes two internal edges to $F$. The cost in $J$ of the given cut is exactly $r+h-X+2j+8$. Thus in a counterexample with $r\ge14$,
$$
 r-7\le h-X+2j\le c_F\le7 .
$$
In particular $r=14$, $c_F=7$ and $X\equiv h-7\pmod 2$. The argument below bounds the internal edges of **all of $F$**, even if several were released by opened triangles.

## Three deficits

Let
$$
 \ell=uv-e_H(U,V),\qquad
 d=3v+2-e_H(A,V),\qquad
 g=u+8-e_H(A\cup U,B).
$$
All are nonnegative by the [six-position contact bound](INTERSECTION-SLOTS.md) and the two extra contacts allowed on $B$. Thus
$$
 X=(u+3)(v+1)+7-\ell-d-g. \tag{1}
$$

**Lemma.** Assume $u\ge3$ and $v\ge5$. Then $c_F\le6$ if $\ell+d+g\le1$. The same holds for $\ell=g=0,d=2$ when $v\ge6$, and for $\ell=d=0,g=2$.

Write $j_s=|N_H(s)\cap A|$. We use three facts proved in the [intersection argument](INTERSECTION-SLOTS.md).

* At most one point outside $A$ has $j_s\ge4$, and it has at most five contacts.
* If $w$ has five contacts, every other point with three contacts sees precisely the leaves.
* Each of the three triples in $A$ permits at most two extra contacts, counting $(k-1)_+$ for $k$ neighbors in that triple. If two different points witness pairs of one triple, the pairs coincide and the two witnesses form a partner base with no third common neighbor in $H$.

A point of $V$ seeing precisely the three leaves will be called regular. A point with at least three contacts that is not regular must witness a pair. If $U,V$ are completely joined in $H$, two points of $V$ cannot witness pairs of the same triple, since they share a neighbor in $U$. A point with four contacts witnesses at least two triples. Indeed, seeing at most one point in each of two triples allows at most three points in their six-position configuration.

Throughout the proof $U$ and $V$ are independent in $F$ since at most one cross pair is missing. Also $B$ is independent in $F$. By minimality of the cut, every point has internal degree at most its crossing degree in $F$.

### When $g=0$

Every point of $A\cup U$ sees $B$, and the two extra contacts are both used. Either a point of $U$ sees all of $B$ in $F$, or a leaf in $L$ sees all of $B$ in $F$, provided some point of $V$ witnesses at least two triples in $A$.

Indeed, two distinct witnesses of the same pair in $B$ both become adjacent in $F$ to its third point, since the other partner is opened. If both witnesses are in $A$, at least one is a leaf, as any two centers are already paired in a different packed triangle. For a single full witness in $A$, suppose it is a center $a$. Both $b$ and $x$ must see $B$. Their contacts must coincide by the two-side rule on $abx$, giving a full witness there. The same applies to $acz$. A point in $V$ witnessing at least two triples would repeat one of these full witnesses, impossible. This last argument also works if different points in $V$ collectively witness at least two triples.

### A point $w$ with five contacts in $V$

If $d=0$, every other point in $V$ is regular. For $d\le2$ at most $d$ of the others are exceptional, so at least one is regular. The leaves are independent in $F$ and within $A$ only the three opposite center-leaf pairs are candidates. At most one avoids a common neighbor $w$.

First suppose $\ell=0$. Only a center missed by $w$ could have internal edges to $U$, since all leaves see a regular point. If it has such an edge its crossing neighbors in $F$ lie in $B$, giving internal degree at most three, including its opposite pair. The entire first side therefore costs at most three.

When $g=0$, a full witness in $U$ prevents internal edges from $B$ to $V$. A full leaf prevents them at all regular points. In the latter case each point of $V$ with $j_s\ge3$ has at most one internal edge to $B$ if it misses the full leaf. To justify this, two such edges would force all its contacts in $A$ to see the third point of $B$ in $H$, because every point in $A$ sees $B$. Three common contacts cannot contain a pair of a triple in $A$, by the partner property. They would have to be the three leaves, impossible. A point with fewer contacts has at most two edges to $B$ because it sees $U$ and every point in $U$ sees $B$. Thus $w$ contributes at most one, and the other exceptional points contribute at most $2d$. For $d=2$ sharpen this as follows. If $w$ misses the full leaf, it sees all centers, so the first side costs at most one. Otherwise $w$ contributes zero and, if a center has an internal edge to $U$, it misses at least one point of $B$ in $F$ since its neighbor in $U$ sees $B$. The first side then costs at most two. In either case the total is at most six. For $d\le1$ the bound $3+1+2d$ suffices.

When $g=1$, necessarily $d=0$. At most one point of $B$ can have internal edges to $V$. Otherwise two points of $B$ miss $U$ completely, requiring at least seven contacts from $B$ to $A$. If one of the two sees $w$ internally it has at most one contact in $A$, and the other two cannot both see three leaves, since $B$ permits only two extras. Otherwise both see regular points internally, so they see only centers across the cut. Each sees at most two centers and they cannot both see two. The only center pair that can be repeated is the pair in a triple whose leaf $w$ misses, and that pair already has $w$ as a witness. This again gives fewer than seven contacts. A single point with internal edges has crossing degree at most three in $F$, by disjointness from the neighborhood of its neighbor in $V$.

When $g=2$, we have $\ell=d=0$. A single point of $B$ with internal edges still costs at most three. If two have internal edges, at least six contacts from $B$ to $A$ are needed. All three cannot have internal edges, since that would require $u+6$ contacts and there can be at most seven. If one sees $w$ internally, its crossing degree is at most one. The total number of contacts is at most six, as at most one point of $B$ sees three positions. Thus every point of $U$ sees the third point of $B$, and any center with an internal neighbor in $U$ has crossing degree at most two. The costs are at most two and four. Otherwise the two points with internal edges see only centers across the cut. At least one must see two centers to reach six contacts in all. Those centers form a pair witnessed also by $w$, so opening the partner joins $w$ to the missed leaf in $F$. All of $A\cup U$ then sees $w$ in $F$. The first side costs zero, the second at most six.

Finally if $\ell=1$, then $d=g=0$. Write $ij$ for the missing pair with $i\in U,j\in V$. With a full witness in $U$ or a full leaf, only $j$ or only $w$, respectively, could send edges internally to $B$. In the full witness case $j$ sees another point of $U$ and thus could send at most two, and in the full leaf case the common-contact argument above gives at most one. On the first side every leaf sees at least two regular points. Each center seen by $w$ could see only $i$ internally in $U$, and only if $j=w$. A missed center seeing a point of $U$ other than $i$ has internal degree at most two by the same argument using $B$ as above. If it sees only $i$ in $U$ its internal degree is at most two as well. Hence the first side costs at most four, including the possible opposite pair. This proves the required bound even with two edges on the second side.

### No point of $V$ sees five positions

Here $\ell=g=0$ and $1\le d\le2$. Either a point $w$ sees four and all others see three, with the possible exception of one point seeing two, or all see three. There is a regular point. Indeed at most three points can witness pairs, and at most one additional point sees fewer than three positions.

Let $k$ be the number of centers missed by $V$. The first side costs at most $3+k$. The leaves are independent, only opposite pairs can be internal in $A$, and only missed centers can see $U$ internally. Any such center with an internal edge to $U$ has crossing degree at most two in $F$, because it misses all of $V$ and its internal neighbor sees $B$.

If $U$ has a full witness in $F$ the second side costs zero. Before using the full leaf argument, consider the possibility of a center $a$ seeing all of $B$ in $H$. As proved above this requires full witnesses in $B$ on $abx,acz$, so every point of $V$ meets each of these triples at most once. In particular all points of $V$ see exactly three positions, and each meets both triples, since missing one leaves at most two available positions. Neither full witness can have an internal edge to $V$. If the witnesses coincide, they see five positions, so every point of $V$ is regular and the point in $B$ seeing $y$ cannot have an internal edge either. Thus at most one point of $B$ has internal edges. Its crossing degree in $F$ is at most three because its neighbor sees $U$ and three positions. On the first side $a$ sees neither $U$ internally nor $y$ internally, since every point of $U$ and $y$ sees $B$. The first side costs at most four. Equality in both bounds would require internal degree two at $b$ and $c$ and three at the exceptional point in $B$. This point sees a regular point internally, since at most one point in $V$ can witness a pair on $bcy$. Hence its three crossing neighbors are precisely the centers. The ends of its edge to $b$ both have equal internal and crossing degrees. Moving them together saves two, contradicting minimality.

It remains to treat a full leaf in $F$, say $x$. If the full contact comes from two witnesses in $A$, both see all of $B$ in $F$. In either case every point of $V$ with an internal edge to $B$ misses $x$, and one seeing at least three positions has at most one such edge, by the common-contact argument above.

If all of $V$ see three positions, each nonregular point must witness a pair, so the second side costs at most three. For $k=0$ this suffices. For $k=1$, a first-side cost of four requires both active centers to have an internal opposite pair. A nonregular point then cannot see a center and its opposite leaf. Its three positions must contain a center and both incident leaves, or two centers with their shared leaf. Either choice spends at least two extras. Moreover if three nonregular points existed they would each have to witness just one triple, because no two can witness the same triple. The first choice witnesses two triples. The second choice uses both active centers, so only one point can make it. Thus the second side costs at most two. For $k=2$ each nonregular point witnesses a triple through the only active center, giving at most two such points. If there are two, that center cannot have its opposite pair internal, since each of those points must see just one incident leaf and the opposite leaf. This gives a total of at most six. For $k=3$ all points are regular.

Finally suppose $w$ sees four. There is at most one other nonregular point seeing three positions, since $w$ witnesses at least two triples. The possible two-contact point can cost at most two. If $w$ sees $x$, the second side therefore costs at most three. For $k=2$, $w$ sees the only active center and all leaves, so no three-contact point can use the active center, as both triples through it already have a witness. The first side costs at most four and the second at most two. For $k\le1$, at least one opposite pair is seen by $w$, by the pigeonhole principle on the three opposite pairs. Thus the first side costs at most $2+k$. The only possible excess requires $k=1$, cost three on the first side and four on the second. In this event $w$ misses $x$ and sees both active centers and $y,z$. For one active opposite pair to be internal, its center must be $c$, opposite $x$. Say the other active center is $a$. Then $w$ already witnesses pairs on $acz,bcy$. A further three-contact point missing $x$ would have to witness a pair on $abx$, which requires both $a,b$. But $b$ is missed by $V$. This contradiction completes the lemma. $\square$

## Consequences

At order 19, $u+v=10$ and $(u+3)(v+1)=49-(u-4)^2$. Thus $X\ge55$ forces $3\le u\le5$, $5\le v\le7$ and $\ell+d+g\le1$, impossible at cost seven. At $X=54$, with $\ell=0$, only $d=g=1$ can survive. Indeed $d+g=2$ is necessary and then $u=4,v=6$. The lower bound $X\ge h-7$ and parity now give the table.

More generally, for $n\ge19$ the same argument forces
$$
 X\le \lfloor(n-5)^2/4\rfloor+5
$$
in this configuration. Indeed $(u+3)+(v+1)=n-5$, and a product within one of its maximum forces both factors at least six. Hence $u\ge3,v\ge5$. For $n=20$ the bound is 61, ruling out this configuration whenever $h\ge69$. For $n\ge21$ it excludes the configuration whenever $h\ge T-27$, where $T=\lfloor n(n-1)/4\rfloor$, since $T-34>\lfloor(n-5)^2/4\rfloor+5$ at 21 and the difference is nondecreasing. These are exclusions of a family of cuts. They do not settle either entire order-19 profile or improve the unconditional cutoff.
