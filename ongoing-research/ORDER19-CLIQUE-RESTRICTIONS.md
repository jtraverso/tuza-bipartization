# Clique restrictions for the remaining order-19 profiles

Write $r=\nu_3(J)$, $e=e(J)$ and $b(J)$ for the minimum internal
cost of a cut. Suppose $J$ is an order-19 counterexample with
$e-r\ge86$, so $b(J)>2r$. We use the
[direct profile inventory](order19-third-spoke.txt).

**Proposition.** Every surviving profile has clique number at
most eleven. If $r\le19$, the clique number is at most ten.

The [follow-up at packing number 20](ORDER19-ELEVEN-CLIQUE-R20.md) extends the bound of ten by excluding eleven-cliques at 106 and 107 edges.

The individual clique packings used below are recorded in the
[earlier clique constructions](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator)
and the [eleven-clique argument](ORDER19-111-EDGES.md#eleven-clique-vertices).
A packing in the twelve-clique leaves a perfect matching and
has size 20, by deleting a vertex from the 13-point triple system.
A packing of size 17 in the eleven-clique leaves a four-cycle.
We may relabel the clique to place any two disjoint pairs or a
three-edge path on this four-cycle. We may also specify one
packed triangle disjoint from the four-cycle before relabeling.
Such a triangle exists since the four vertices of the leave
account for only sixteen incidences with packed triangles.

## Reserving disjoint pairs in a clique

Suppose vertices outside a clique have a total of $w$ contacts
with it, with at most eight outside vertices. If $w\ge25$,
two distinct outside vertices have disjoint pairs of clique
neighbors. Indeed if at most one vertex has two neighbors, the
total is at most $12+7=19$ for the clique sizes here. If at
least two have two neighbors but no two can choose disjoint
pairs, each row with at least two neighbors has size at most
three. The total is then at most 24.

For a twelve-clique and its complement $S$ of size seven, assume
$\delta(J)\ge8$, $s=e(J[S])\le13$, and $w\ge29$. Three distinct
outside vertices can choose disjoint pairs, unless some cut has
at least $36+w$ crossing edges. To prove this, choose a vertex
of $S$ having the most clique neighbors. If its row has at least
six neighbors, it suffices to find disjoint pairs on two other
rows. These exist, since every row has at least two neighbors
and, if none of those six rows could choose two disjoint pairs,
they would each have at most three neighbors. They would then
have total internal degree at least 30 in $J[S]$, which exceeds
$2s$. The largest row can now avoid the four used vertices.

Otherwise all rows have at most five neighbors. The total $w$
gives one row with five neighbors and a second with at least
four. These two rows and a third admit disjoint pairs by Hall's
theorem for two slots per row whenever their union has at least
six elements. All pairwise unions have size at least four. If
the union of the first two rows has fewer than six elements,
use any third row with a neighbor outside it. If there is no
such row, put all their clique neighbors and enough additional
clique vertices to reach six on one side, with $S$ on the other.
The cut crosses $36+w$ edges.

## Excluding a twelve-clique

Suppose $Q$ is a twelve-clique, $S$ its complement, and
$w=e-66-s$. For $r\le19$ the packing in $Q$ suffices. For $r=20$,
the inventory has $\delta(J)\ge8$. Every vertex of $S$ sees at
least two in $Q$, so one reserved pair gives 21 triangles.

For $r=21$, the only edge count is 107. With a triangle in $S$
and one outside vertex having two clique neighbors we get 22
triangles. Such a vertex exists since $w\ge107-66-21=20$.
When $S$ is triangle-free, Mantel's theorem gives $s\le12$,
so $w\ge29$ and two disjoint pairs give the extra triangles.

For $r=22$, the edge counts are 108 and 109 and $\delta(J)\ge8$.
If $s\ge14$, there are two packed triangles in $S$. In detail,
remove one triangle. If the remaining graph is triangle-free,
it has at least eleven edges and must be bipartite. A nonbipartite
triangle-free graph on seven vertices has at most ten edges:
a shortest odd cycle of length five allows at most four contacts
to the other two vertices and one edge between them, while a
shortest cycle of length seven has no chord. The bipartite graph
with at least eleven edges has parts of sizes three and four
and at most one missing cross pair. The removed triangle is
independent in the leave, so lies in one part. Two sides of
that triangle have distinct common neighbors in the other
part, giving two triangles instead. The two triangles in $S$
and one reserved pair give at least 23 in $J$.

If $s=13$, there is a triangle in $S$ and $w\ge29$, giving two
further triangles from disjoint pairs in $Q$. If $s\le12$, use
the three-pair reservation above. The alternative cut has
at least 65 crossings, exceeding $e-2r-1\le64$.

For $r=23$ and $e=110$, the inventory requires minimum degree
eleven. The degree sum on $S$ would force $s\ge77-(110-66)=33$.
For $e=109$, we have $\delta(J)\ge8$, so $s\ge56-43=13$.
If $s\ge16$, the [seven-vertex packing bound](ORDER19-110-EDGES.md#nine-singletons-and-a-triple-off-the-separator)
gives four triangles in $S$. If $s=14,15$, use two in $S$ and two
disjoint reserved pairs, since $w\ge28$. If $s=13$, use a triangle
in $S$ and three disjoint reserved pairs. The alternative cut
crosses at least $36+30>109-47$. This exhausts the inventory.

## Excluding an eleven-clique through packing number 18

Now let $Q$ have eleven vertices and put $S=V(J)-Q$, $s=e(J[S])$
and $w=e-55-s$. For $r\le16$ the seventeen triangles suffice.
For $r=17$ we have $e\ge103$ and $s\le28$, so $w\ge20$ and there
is a clique pair at some outside vertex. For $r=18$, use a
triangle in $S$ and a clique pair if $S$ contains a triangle.
If $S$ is triangle-free then $s\le16$ and $w\ge33$, giving two
disjoint reserved pairs.

## Excluding an eleven-clique at packing number 19

We have $e\ge105$. If $s\ge19$ then $S$ has two packed triangles.
To see this, remove a triangle. If the leave is triangle-free,
Mantel's bound forces it to be $K_{4,4}$ and all three vertices
of the removed triangle to lie in the same part. Two of its
sides then give triangles with different anchors in the opposite
part. There are at least $105-55-28=22$ contacts to $Q$, so a
reserved pair gives the 20th triangle. If $s\le18$ and $S$ has
a triangle, use it and two disjoint reserved pairs since $w\ge32$.

Suppose then that $S$ is triangle-free and $s\le16$. If an edge of
$S$ has both endpoints adjacent to a vertex of $Q$, use that
triangle first. After reserving its two crossing spokes there
are at least $w-2\ge32$ contacts, enough to give two disjoint
reserved pairs in $Q$. Thus we may assume that the endpoints
of each edge of $S$ have disjoint neighborhoods in $Q$.

### Three pairs forming a path

Three distinct outside vertices can supply a three-edge path
of clique bases if their rows can be ordered $A,B,C$ and we can
choose distinct $u\in A\cap B$ and $v\in B\cap C$, with distinct
representatives of $A-\{u,v\}$ and $C-\{u,v\}$. Such a path fits
in the four-cycle leave and gives the required three triangles.

In particular, take rows of size at least four and connect two
rows if they intersect. In the absence of the required path,
whenever a row meets two other rows, both intersections are
the same singleton. Otherwise the two inner vertices can be
chosen distinctly and the two outer vertices have at least two
choices each. Thus every connected component on at least three
rows has a single common vertex and the rows are disjoint
off that vertex. This follows first for a path of length two
in the intersection graph, whose three rows must be mutually
adjacent with the same singleton intersection. It then follows
for the component by adding rows adjacent to those already seen.
A component of $k\ge3$ rows consequently uses at least
$1+3k$ clique vertices.

If there is such a component on the eleven available clique
vertices, it has exactly three rows and consumes at least ten
vertices. It is the entire set of rows of size at least four.
Their degree sum is at most 13, and all other rows contribute
at most 15. Otherwise each component has at most two rows
and uses at least four vertices. Thus there are at most four
rows of size at least four. If there are four, they contribute
at most 22 contacts and $w\le34$. If there are three, their
components have sizes one and two. The singleton uses at
least four clique vertices, so the three rows contribute
at most $4+2(11-4)=18$ contacts and $w\le33$.

If there are at most two rows of size at least four, then
$w\le40$. To reach $w\ge39$ requires two rows with at least
ten neighbors each, and a further row having at least two
neighbors. These three rows supply the desired path: take
one inner vertex where the small row meets the middle large
row, and the other in the intersection of the two large
rows. If the small row has just two vertices, choose the
second inner vertex outside that row. There is then an outer
endpoint in the small row and a distinct one in the large
end row. Hence $w\ge39$ suffices without a minimum-degree
assumption beyond the inventory.

If $s\le13$ and $w<39$, we must have $\delta(J)\ge7$ by the
inventory, because the degree-six profile has 111 edges.
Every row of size at most three then corresponds to a
vertex of internal degree at least four in $S$. Six such
vertices already force at least $6\cdot4-\lfloor6^2/4\rfloor
=15$ internal edges by Mantel's theorem, impossible. Thus
there are at least three rows of size at least four, and in
the absence of the desired path the previous bound gives
$w\le34$. This contradicts $w\ge105-55-13=37$.

### When the eight outside vertices have 14 to 16 edges

The remaining situation is $\delta(J)\ge7$ and $s=14,15,16$,
since the degree-six profile has $w\ge40$ here. A triangle-free
graph on eight vertices with at least 14 edges is bipartite.
A shortest odd cycle of length five permits at most six edges
to its complement and two edges within that complement. One of
length seven permits only two edges to the last vertex.
The bipartition has sizes three and five or four and four.

For sizes three and five, there is at most one missing cross
pair. Thus two vertices of the smaller part are adjacent to
all five of the larger part. Their rows have at least two
neighbors and are disjoint from all five rows of the larger
part, because no edge of $S$ has a common clique neighbor.
The five larger-part rows have size at least four and use at
most nine clique vertices. The intersection argument above
forces a path: a component of at least three would use at
least ten vertices, whereas three components of size at most
two would use at least twelve.

For sizes four and four, there are at most two missing cross
pairs. Delete one vertex of each part covering the omissions,
leaving a complete bipartite graph on two sets of size three.
Their clique supports are disjoint. Take the set whose
support has size at most five. All three rows have size
at least three. If the rows are not all equal, use two
distinct rows as the end rows of the path. Their intersections
with the middle row cannot be the same singleton. If they
were, both end rows would consist of that singleton and the
two vertices outside the middle row. Choose distinct inner
vertices. The distinct end sets have union of size at least
four, so distinct outer vertices can also be chosen. If the
three rows coincide and have size at least four, the path
is immediate.

In the last case the three rows coincide in a triple. Place
a packed clique triangle disjoint from the four-cycle on
this triple. Remove it and use its three sides as bases at
the three outside vertices. Then use one more pair supplied
by the opposite outside set. This pair is disjoint from the
triple and can be aligned with the four-cycle leave. The
result has $16+3+1=20$ triangles. This completes the proof.

These exclusions are uniform within the stated packing ranges.
They reduce the structural classes represented in the direct
inventory without deleting a numerical profile by themselves.
