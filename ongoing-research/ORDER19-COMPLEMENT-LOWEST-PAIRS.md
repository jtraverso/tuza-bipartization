# Complement matchings at the two lowest dense pairs

Consider an order-19 counterexample with $(r,e)=(19,105)$ or
$(20,106)$ and minimum degree at least ten. Its maximum cut
has size at most $e-2r-1\le66$.

**Proposition.** If the complement has no matching of size nine,
then one of the following holds.

* The graph has two universal vertices.
* The graph has 106 edges. There are three mutually adjacent
  vertices complete to a set of fifteen vertices $W$. The
  remaining vertex $z$ has degree ten or eleven and satisfies
  $d_J(z)+d_J(z,U)\le11$, where $U$ consists of the three
  vertices complete to $W$.

In particular at minimum degree eleven a complement matching
of size nine is mandatory at both pairs.

The [subsequent anchor proof](ORDER19-ANCHOR-MATCHINGS.md) excludes all listed exceptions, including at minimum degree ten.

## Bounding the separator

Tutte–Berge in the complement supplies a separator $Z$ of size
$a$ and at least $a+3$ odd components of its complement-side
remainder. We may merge components to obtain exactly $a+3$
odd groups, absorbing even components into odd groups and
merging odd groups in threes. Different groups are completely
joined in $J$. Necessarily $a\le8$.

The edges between groups are minimized when one group has
size $17-2a$ and all other groups have size one. At least
$10a-\binom a2$ edges meet the separator by minimum degree.
Consequently
$$
e\ge (a+2)(17-2a)+\binom{a+2}{2}
   +10a-\binom a2 = 35+25a-2a^2.
$$
For $5\le a\le8$ the right side is at least 107 by concavity,
so these sizes are impossible.

At $a=3$, the minimizing partition is $(11,1^5)$. Any
other partition increases the between-group count by at least
16: the largest sum of squares off this extreme is attained
at $(9,3,1^4)$, by moving the excess vertices into the largest
allowed group first. This gives $e\ge92+16=108$. The minimizing
partition crosses 55 edges by separating the eleven vertices
from the other five. Assign the separator vertices to sides
by independent fair choices. The expected crossing count
is at least $55+(30-3)/2>66$, also impossible.

At $a=4$ the minimizing partition is $(9,1^6)$, and the next
largest sum of squares from $(7,3,1^5)$ increases the edge
lower bound by 12 from 103. The minimizing partition, with
random separator placements, has expected crossing count
at least $54+(40-6)/2>66$.

## Separators of size at most two

At $a=2$, the only possible group pattern is $(13,1^4)$.
If the largest group has size at most eleven, its size is
at least five, so separating it crosses at least 60 edges
among the 17 group vertices. Random placement of the separator
adds at least $(20-1)/2$ in expectation. In the remaining
pattern the four singletons each have degree at least
sixteen. This needs total degree excess of at least 24
above ten, whereas $2e-190\le22$.

At $a=0$, there are three groups. If the largest has size
at most thirteen, it has size at least seven. The cut
separating it has at least 78 edges. The pattern $(15,3,1)$
has 60 edges between its fifteen-set and the other four.
The fifteen-set has internal minimum degree at least six,
and at least three edges lie on the other four vertices.
Together this would give at least 108 edges. The only
remaining partition $(17,1,1)$ gives two universal vertices.

At $a=1$, the largest group has size at least five among
the eighteen vertices off the separator. If it has size
at most thirteen, separating it gives at least 65 crossings,
and placing $z$ randomly adds at least five in expectation.
Thus the partition is $(15,1,1,1)$ with the groups $W,U$ as
in the proposition. Let $d=d_J(z)$ and $t=d_J(z,U)$. Counting
edges gives $e(J[W])=e-48-d$. The degree sum on $W$ is at least
150, so
$$
2(e-48-d)+45+d-t\ge150,
\qquad d+t\le2e-201.
$$
At 105 edges the last bound contradicts $d\ge10$. At 106
edges it gives the stated restriction.

Finally, minimum degree eleven implies maximum degree at
most fourteen, since $2e-18\cdot11\le14$. This precludes
both universal vertices and the three vertices complete
to $W$ and to one another. The conclusion uses only the
order-19 cut cap and the degree sum.
