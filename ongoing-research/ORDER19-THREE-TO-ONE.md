# The three-to-one cut at order 19

Let $J$ have 19 vertices and packing number 14. Among its maximum triangle packings, choose one whose unused graph $H$ minimizes the sum of squared degrees. Let $F$ be obtained by the [simultaneous openings](OPENING-TOGETHER.md), with the [permitted single openings](WITNESS-DEGREES.md). Suppose a minimum cut of $F$ costs at most seven and leaves exactly three remaining monochromatic triangles on one side, with three distinct pairwise intersections, and one on the other side. Then $b(J)\le28$ at either 100 or 101 edges.

## Reduction to 25 contact budgets

The [crossing inequality](SHARED-COLUMNS.md) excludes the distribution at 101 edges. At 100 edges, the [internal-count and parity argument](INTERSECTION-DEFICIT.md) and the [minimum-square argument](MINIMUM-ENERGY-CUT.md) leave 51 crossing edges in $H$. The cut then has seven internal edges in $H$ and all ten other packed triangles are mixed.

Write the first side as $A\cup U$, where $A$ consists of the six points of the intersecting triangles. The other side is $B\cup V$, where $B$ is the opposite triangle. Set $u=|U|$ and $v=|V|$. The [crossing inequality](SHARED-COLUMNS.md) leaves $u=3$ or $4$ and $v=10-u$. Put
$$
\ell=uv-e_H(U,V),\qquad d=3v+2-e_H(A,V),\qquad g=u+8-e_H(A\cup U,B).
$$
These are nonnegative integers. The [contact bounds](INTERSECTION-DEFICIT.md) and the absence of a [full witness in $U$](FULL-ROW.md) or a [paired witness on $B$](PAIRED-WITNESS-EXCLUSION.md) give $d\ge1$, no column of $V$ with five contacts in $A$, at most one with four, and at most one vertex in $A\cup U$ with two or more contacts in $B$. At least [three different columns](COLUMN-SPREAD.md) have a missing entry into $U$ and the three leaves taken together. Summing the three rectangles gives $\ell+d+g=u+1$. This gives ten budgets at $u=3$ and fifteen at $u=4$.

## Exact completion

The verifier generates the contacts on $A\times V$, then those on $U\times V$, and finally those into $B$. It orders the $V$ columns by their masks on $A$. Once they are fixed, it orders the $U$ rows by their masks on $V$. It orders rows tied on that mask by their contacts into $B$ and introduces the labels of $B$ in order of first appearance. These latter two requirements can be imposed together by minimizing the sequence of $B$ masks over all relabelings of $B$ and all permutations of tied rows. If a segment is out of order, swapping tied rows decreases the sequence. If the used labels do not form an initial segment, exchanging a used label with a smaller unused label also decreases the sequence at the first affected row.

Repeated witnesses of one of the three triangles on $A$ must be on the same base and have only the two endpoints of that base as common unused neighbors, by the partner rule. If $\ell<u$, any two columns in $V$ already have a common neighbor in $U$, so repetition is impossible among those columns. These tests concern the whole contact rectangle. They precede the reconstruction of the seven internal edges.

Every internal edge of $H$ must avoid the prescribed triangles and cannot join two vertices with a common crossing neighbor. The verifier selects all sets of seven compatible internal edges, keeping $H$ triangle-free. For a base with a witness $w$ and third vertex $x$, the minimum-square exchange gives $d_H(w)\le d_H(x)+2$. In particular the number of crossing neighbors of $w$ gives a necessary lower bound on the degree of $x$ during completion. At a minimum cut of $F$, the internal neighbors of a vertex cannot outnumber its crossing neighbors. Since $F$ is triangle-free and contains $H$, a crossing neighbor of that vertex in $F$ cannot be adjacent in $H$ to any of its internal neighbors in $H$. This provides another necessary check using $H$ alone.

For each surviving completion the verifier tries to extend the four prescribed triangles to an edge-disjoint packing of 14, using the two-side witness rule and rejecting any pair with a witnessed augmentation from two triangles to three. All ten added triangles must be mixed. For each resulting graph, the verifier explicitly obtains either a cut with at most 28 internal edges or a packing of 15 triangles. The search reports failure if a graph reaches this last step and neither witness is found. It completed all 25 budgets. This finite check exhausts the specified cut configuration.

## Reproduction

```sh
c++ -std=c++20 -O3 -mpopcnt three-to-one19.cpp -o three-to-one19
./three-to-one19
```

The [source](three-to-one19.cpp) and [completed run](three-to-one19.txt) accompany this note. This proves the low-cost three-to-one branch. The one-sided branch and the two-to-two branch at 100 edges require separate arguments.
