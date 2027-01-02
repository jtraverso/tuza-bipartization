# Eleven-cliques at packing number 20

In the [order-19 inventory](order19-third-spoke.txt) at packing
number 20 the edge counts are 106 and 107, and the minimum degree
is at least eight. Suppose a graph in this range contains an
eleven-clique $Q$, put $S=V(J)-Q$, and let $s=e(J[S])$ and
$w=e(Q,S)$.

**Proposition.** There are at least 21 edge-disjoint triangles.
Thus an eleven-clique is excluded at packing number 20 at
both edge counts.

We use the [seventeen triangles in the eleven-clique](ORDER19-CLIQUE-RESTRICTIONS.md),
whose leave is a four-cycle. We can relabel the packing to use
any specified two disjoint pairs, three-edge path, or four-cycle
as part of the leave. Also a packed triangle disjoint from the
four-cycle can be assigned to any disjoint triple. Removing that
triangle and using its three pairs as bases at distinct outside
vertices gains two triangles. Two additional disjoint bases in
the four-cycle leave then give a total of 21.

## Two facts about the crossing graph

Call a row a neighborhood in $Q$ of a vertex in $S$. If at
least three rows have size at least four and the sum of all
eight row sizes is at least 35, there is a six-edge path
alternating between four vertices of $Q$ and three of $S$.
This is the [path argument from the 19-triangle case](ORDER19-CLIQUE-RESTRICTIONS.md#three-pairs-forming-a-path).
Moreover five or more rows of size at least four suffice by
the same argument, since the absence of the path allows at
most four such rows on eleven columns.

We also use a cycle criterion. For four rows of size at least
$k\ge4$ on at most $2k-3$ columns, there is an alternating
eight-cycle. For an ordering of the rows, each consecutive
intersection, including the last with the first, has size
at least three. If their union contains four vertices, Hall's
theorem gives distinct representatives and hence the cycle.
Otherwise the four intersections coincide in a triple.
The parts of consecutive rows off the triple are disjoint
and each has size at least $k-3$ in a set of size at most
$2(k-3)$. Therefore they alternate between two complementary
sets. Put identical rows next to one another to obtain an
intersection of size at least four. Hall's theorem applies
in that order.

Finally three rows of size at least five on at most eight
columns can supply the three pairs of a single triangle at
distinct outside vertices. The same holds for some three out
of five rows of size at least four on at most seven columns.
To see this, consider three rows. Every pair of rows intersects.
If the common intersection is empty,
choose one vertex from each pairwise intersection. These
intersections are disjoint, and each row hosts the pair of
its two chosen vertices. If there is exactly one common vertex,
at least two pairwise intersections containing an additional
vertex suffice. Use one
additional vertex from each of the two intersections along
with the common vertex. If the common intersection has size
two, at least one pairwise intersection contains another
vertex, since otherwise the union has at least eleven or
eight vertices respectively. Use that additional vertex with
the two common vertices. A common intersection of size three
suffices directly.

The only case left is a common vertex and at most one
pairwise intersection having an additional vertex. Two rows
have union of size at least five, or at least four in the
smaller setting, and the third row has no other vertex in
this union. Hence the union has size at least nine, or at
least seven respectively. In the smaller setting, equality
requires two identical four-sets and a third meeting them
in just one vertex. If every triple of five rows failed, there
could be at most two distinct sets and each could occur at
most twice. This is impossible.

## Outside triangles or a triangle on an outside base

We have $w=e(J)-55-s$ and $w+2s\ge64$. In particular
$s\ge13$ at 106 edges and $s\ge12$ at 107 edges.

At $s\ge25$, take an eight-triangle packing of the eight-clique
and discard at most three triangles for missing pairs in $S$.
At $18\le s\le24$, there are two packed triangles in $S$.
Indeed delete a triangle. If the remaining graph has no
triangle, it is bipartite since a nonbipartite triangle-free
graph on eight vertices has at most 13 edges. The last
bound follows from the [shortest odd cycle count](ORDER19-ODD-CYCLE.md):
a pentagon permits at most six contacts to the other three
vertices and two edges there. A seven-cycle permits only
two contacts to the remaining vertex.

The bipartite graph left after the deletion has at least 15
edges, so its part sizes are three and five or four and four
and it is missing at most one cross pair. The removed triangle
cannot straddle the sides because it would require two missing
cross pairs. Two of its sides then have different anchors on
the other side. Use the resulting two packed triangles in $S$
and two disjoint reserves in $Q$. The reserves exist by the
[two-pair count](ORDER19-CLIQUE-RESTRICTIONS.md#reserving-disjoint-pairs-in-a-clique)
since $w\ge27$.

At $s=17$, the same argument gives two triangles unless the
triangle deleted straddles the sides of a bipartite leave with
14 edges. If the deleted triangle lies wholly in one part
and the leave is missing two cross pairs, some pair of the
triangle vertices has at least two common neighbors and every
pair has at least one. This follows from at most two omissions
and an opposite part of size at least three. The straddling
case requires both omissions, so the original $S$ is
$K_{4,4}$ with one internal edge added. The six vertices not
on that edge have crossing degree at least four into $Q$.
Therefore a six-edge path in the crossing graph provides three
more triangles in addition to one in $S$.

For $s\le16$, suppose $S$ contains a triangle but does not have
a packing of size two. There are at least three rows of size
four or more. Otherwise six vertices of $S$ would have
internal degree at least five, so those six would induce at
least $30-s\ge14$ edges. A six-clique with at most one hole
has two packed triangles. With $w\ge35$ we get three bases
on a path in addition to the triangle in $S$.

Now assume $S$ is triangle-free. If an edge of $S$ has a common
clique neighbor, reserve this triangle and remove its two
spokes from the crossing graph. At $s\le15$ there were at most
three rows of size at most three before removal. Four such
vertices would have internal degree at least five and would
induce at most four edges by Mantel's theorem. This would
force $s\ge16$. Thus at least three large rows remain after
removing the two spokes. For $s\le14$, the remaining sum is
at least 35, so the path criterion applies. At $s=15$, the
triangle-free graph is bipartite, and its parts have sizes
four and four or three and five. For four and four, all eight
rows originally have size at least four. For three and five,
the five rows on the larger side have size at least five, and
each loses at most one contact, so those five remain large.
At $s=16$ all eight rows originally have size at least four
since $S=K_{4,4}$. Hence in each case we obtain a path after
reserving the first triangle.

## When adjacent outside vertices have disjoint rows

Assume now that $S$ is triangle-free and the two rows of
every edge in $S$ are disjoint. In particular, any three vertices
completely joined to three others in $S$ have row supports
disjoint from the supports of those three others. If the
six vertices have internal degree at most four, each row
has size at least four. On the side with smaller support
the three rows use at most five columns and can supply
the three bases of a triangle. The opposite three rows
supply two disjoint bases, each being of size at least four.
The triangle reservation in $Q$ gives 21 packed triangles.

### The bipartite cases with at least 13 edges

Write the part sizes as three and five or four and four.
In the four-and-four case with at most three omissions, we
can delete one vertex from each side and leave a complete
three-by-three bipartite graph, except when the three holes
are a matching. For that matching, any column touching both
sides touches just the endpoints of one hole. Write $h$ for
the number of such columns. Then
$38\le w\le44-2h$, so $h\le3$. If $h\le1$, all four rows
on both sides have at least four pure contacts, meaning
contacts to columns that touch only their side. The side
with smaller pure support uses at most five columns and
gives an eight-cycle. If $h\ge2$ and any hole has no mixed
column, both endpoints of that hole need five pure contacts.
The pure supports would then use at least ten columns, which
is impossible. Thus $h=3$ with one mixed column per hole.
Again all rows have at least four pure contacts and the cycle
criterion applies.

For three and five, at most two cross pairs of $S$ are missing.
The rows on the larger part have size at least five. If all
three smaller-part vertices are intact, their supports are
disjoint from the larger-part supports. If two of the smaller
rows can supply disjoint pairs, use them and the triangle
bases from the larger part. Otherwise the three smaller rows
are an identical triple. Use that triple for the triangle
bases and get two disjoint pairs from the larger rows.

In the incomplete case, suppose two vertices $x,y$ on the smaller side have full
internal degree. Their clique supports avoid all larger-part
rows, which together use at most eight columns. If $x,y$
can supply disjoint pairs, use the three bases of a triangle
from the larger-part rows. Otherwise $x,y$ have the same
three-element row $T$. The third vertex $z$ on the small side
has at least four clique neighbors. Its row meets $T$:
otherwise an adjacent larger-part row would have to avoid
$T$ and the entire row of $z$, leaving at most four columns.
Choose a pair from the row of $z$ having one endpoint in $T$,
and choose the remaining pair of $T$ at $x$. This reserves
two disjoint pairs and costs at most one column from the
larger-part support. If a column was removed, the five
larger-part rows still have sizes at least four on at most
seven columns. In either case the three triangle bases are
available.

If exactly one vertex $x$ on the small side has full internal
degree, the other two small vertices each miss only one
neighbor. Choose one of them as $z$. Its row has at least
four neighbors, so the same overlap argument applies with
$T=N_Q(x)$, which has at least three elements. If $|T|>3$,
choose any three elements once the overlap vertex is fixed.
The larger-part support avoids the whole row of $x$, so the
same triangle and two disjoint bases again exist.

### The nonbipartite case with 13 edges

The shortest-cycle bound shows there is a pentagon with
exactly six contacts to the remaining three vertices and
two edges on them. Thus every vertex outside the pentagon
has a label and the extra labelled vertices form a path.
They have their center label and either two copies of a
neighboring label or one copy of each neighboring label.
In the first case the five class sizes are cyclically
$2,3,1,1,1$, up to reversing orientation and rotation.
The independent sets of size four are the size-three class
together with either of its two nonconsecutive singleton
classes. In the second case the sizes are $2,2,2,1,1$ and
there is just one independent set of size four, the two outer
size-two classes.

A clique column of degree four is one of these independent
sets. There are at least five such columns since $w\ge38$
and every column has degree at most four. Three columns have
the same support. A fourth column of degree four shares at
least two vertices of that support. These four columns
give an eight-cycle. To see this, use the two shared rows
as the neighbors of the fourth column and join them by a
six-edge path using the other three columns and the other
two rows of the support.

## At twelve edges

The degree sum gives $e(J)=107$, $w=40$ and degree eight at
every vertex of $S$. If $S=K_{2,6}$, each row on the larger
part has size six and those rows together have at most nine
columns, since they avoid the supports of the smaller part.
Four give an eight-cycle.

If the parts are three and five, there are three omissions.
When one smaller-part vertex $x$ misses no larger-part vertex,
choose a second smaller-part vertex $z$ with a missing
neighbor. Its degree into $Q$ is at least four. The overlap
argument with $T=N_Q(x)$ and the ensuing triangle reservation
apply as in the case of at most two omissions. If no smaller-part
vertex is intact, each misses exactly one vertex. At least
two larger-part vertices are intact. If at least three are
intact, their rows have size at least five on at most seven
columns because they avoid all three smaller-part rows,
each of size four. Thus these intact rows supply the triangle
bases and two smaller-part rows supply the disjoint pairs.

Otherwise the three omissions form a matching. A mixed
column then has exactly two contacts. Write $n$ for the
number of columns touching only the larger part and $h$
for the mixed columns. The larger part has two intact vertices
requiring five pure contacts each and three deficient vertices
requiring six contacts each, so $n\ge5$. If $n=5$, we need
$h\ge3$. The smaller-part degree sum is twelve and is at
most $3(11-n-h)+h=18-2h$, forcing $h=3$. Each deficient
larger-part row has exactly one mixed contact, so all five
larger-part rows have size five on the pure columns. If $n=6$,
the same bound gives $h\le1$ (even $h\le2$ would suffice).
At most one larger-part row has fewer than five pure neighbors,
so four rows of size at least five give a cycle. If $n\ge7$,
the smaller-part sum forces $n=7$ and $h=0$. Four larger-part
rows have size at least five on seven columns, again a cycle.

Now suppose the parts are four and four. If one vertex on
each side covers all four missing pairs, the remaining
three-by-three graph gives the previous reservation. This
includes every case in which a vertex meets three or more
missing pairs. If the missing pairs form a four-cycle, a
mixed column touches only rows incident with those omissions.
The two intact rows on each side have four pure contacts
and force pure supports of size at least four. The incident
rows need six contacts each, so with at most one mixed
column they need at least five pure contacts. If there is
one mixed column, the supports have size five each and
all pure rows have size at least four, giving a cycle. If
there are two mixed columns, one pure support has size
four, and all four rows there have size four. If there
are three, both supports have size four. On either side
the two intact rows see all four pure columns and the
two deficient rows each have at least three pure contacts.
If their pure union has size four, take them separated
by the two intact rows and use Hall's theorem on the four
intersections. If their pure sets coincide in a triple,
they both see every mixed column. Then use one of these
columns between those rows and the common triple of pure
columns around the rest of the cycle. Zero mixed columns
would require two pure supports of size at least six.

### Four-and-four with the other omission patterns

The only omissions left have maximum degree at most two
and do not contain a four-cycle. Write $h$ for the number
of mixed columns, those that touch both sides. A mixed column
has at most three contacts, since its two contact sets form
a rectangle of missing pairs. All other columns have at most
four contacts. Hence $40=w\le44-h$ and $h\le4$.

If $h\le1$, each pure row has at least four contacts: an intact
row has four and cannot meet mixed columns, and a defective
row needs at least five contacts in total. Both pure supports
have at least four columns, so the smaller has at most five.
Use the cycle criterion.

If $h=2$, each pure support has at least four columns. Indeed
if it had at most three, no row there could have omission
degree two, as that row needs six contacts. The four omissions
on that side would then occur one per row. Each row would
require both mixed columns, incompatible with the column
bound. The smaller pure support now has exactly four columns.
Only rows of omission degree one that see both mixed columns
can have just three pure contacts, and there are at most
two such rows. If there is at most one, the other three rows
are full and an eight-cycle exists on the four pure columns.
If two have three contacts, put them opposite each other in
the cyclic row ordering. Hall's theorem applies if their
pure union has size four. If it has size three they share
both mixed columns, so use one mixed column between them
and the common three pure columns on the remaining path.

If $h\ge3$ and both pure supports have size at least four,
then $h=3$ and both have size four. Their maximum possible
contribution is 32 and the mixed columns contribute at most
nine. Thus there is at most one hole among the pure contacts.
One side gives a complete four-by-four incidence and the cycle.

In the remaining case one pure support has at most three
columns. Every row on that side must have positive omission
degree, since an intact row needs four pure contacts. Hence
all four rows have omission degree one and each requires
at least two mixed contacts. No mixed column contributes
more than two on this side, forcing $h=4$. Equality in
$40\le44-h$ then requires all seven pure columns to have
four contacts. The smaller support has three columns, since
two columns would require twelve mixed contacts on its side.
The other side has four full pure columns and gives the cycle.

### The nonbipartite case

The shortest odd cycle must be a pentagon. Outside it are three
vertices. Their contacts to the cycle plus their internal
edges total seven. The possibilities are six contacts and
one internal edge, or five contacts and a two-edge path.
In either case there are at most two independent sets of
size four in $S$. There is no larger independent set.

In the six-contact case all three outside vertices have
labels. They must have distinct labels, since a repeated
label gives zero or at least two edges between the three.
The three labels induce exactly one edge, so the classes
have size two at two consecutive labels and at the label
nonconsecutive to both. The other two classes have size one.
The two independent sets of size four are unions of two
size-two classes and share the class nonconsecutive to both.

In the five-contact case two outside vertices have labels
and one vertex $z$ does not. The latter has one cycle
neighbor. If $z$ is the center of the outside path, an
independent set containing $z$ can add at most two cycle
vertices and neither other outside vertex. The labelled
part has at most two independent sets of size four:
when both extra vertices have the same label, use its
three-vertex class and either nonconsecutive singleton.
When they have distinct labels, the two doubled classes
can be used only if they are nonconsecutive.

If $z$ is an endpoint of the outside path, the two labelled
outside vertices have consecutive labels, so the labelled
part has independence number at most three. A four-set must
contain $z$, the other endpoint $q$ of the outside path,
and two cycle vertices. For the label $j$ of $q$, the
cycle choices nonadjacent to $q$ are
$c_j,c_{j-2},c_{j+2}$. The last two are adjacent. Hence any
four-set consists of $z,q,c_j$ and one of those last two,
subject also to avoiding the cycle neighbor of $z$.

Each clique column of degree four gives one of the independent
four-sets. Since $w=40$, at least seven columns have degree
four, so one support occurs at least four times. These columns
give an eight-cycle, finishing the proof.

No numerical profile is removed from the inventory.
