# Two-pivot reservations at order 19

Let $J$ have $n$ vertices and $e$ edges, packing number at most $r$, and $b(J)>B$. Write $d$ for its minimum degree. The reduction below tests two pivots in the same graph. At order 19 it applies to the [52 remaining pairs and 256 minimum-degree profiles](order19-next.txt).

Choose distinct vertices $x,y$. Let $\eta$ indicate whether $xy$ is an edge, let their degrees be $k,l$, and let $t$ be their number of common neighbors. The outside neighborhoods have sizes $a=k-\eta$ and $b=l-\eta$. Deleting both pivots removes $k+l-\eta$ edges before any bases are deleted.

## Reserving triangles at the two pivots

Let $m_x,m_y$ be the maximum matching numbers of the two links. Removing one pivot from the other link loses at most one matching edge. The loss is zero when the pivots are nonadjacent or when they are adjacent with no common neighbor. In the latter case the removed neighbor was isolated in the link.

First reserve $p$ disjoint bases in the link of $x$ avoiding $y$. At most $\min(p,\lfloor t/2\rfloor)$ of those edges can belong to the other link, since their ends must both be common neighbors and the reserved edges are a matching. Hence the second link can reserve any number of bases up to its guaranteed matching bound after subtracting that loss. Test both orders. This accounts for the possible sharing of endpoints between the two sets of bases. The bases themselves remain disjoint as sets of edges.

When $\eta=1$ and $t>0$, there is a second option. A maximum matching in the link of $x$ can cover $y$, since $y$ is nonisolated there. If a maximum matching misses $y$, replace the matching edge at any neighbor of $y$ with the edge to $y$. Let $yz$ be its matching edge at $y$. Reserve $xyz$ and remove $y,z$ from the link of $x$, retaining at least $m_x-1$ bases. In the link of $y$, removing $x,z$ leaves at least $m_y-2$ bases. Now the second link loses at most $\min(p,\lfloor(t-1)/2\rfloor)$ to the first reservation. Again either pivot can come first.

Let $q$ be the number of bases chosen in the second link and $\gamma$ indicate the reservation of $xyz$. The graph on the $n-2$ remaining vertices then has exactly $e-k-l+\eta-p-q$ edges and packing number at most $r-p-q-\gamma$. This follows by appending the reserved triangles to any packing in that graph.

## Extending a cut

Fix a cut of the child. Let $c$ of the $t$ common neighbors lie on its first side. Let $i,j$ count the outside neighbors of $x,y$ on the first side. Then $c\le i\le c+a-t$ and $c\le j\le c+b-t$. Among the $p$ reserved bases at $x$, at least
$$
 \left(p-\lfloor i/2\rfloor-\lfloor(a-i)/2\rfloor\right)_+
$$
cross the cut, by the bound on the size of a matching internal to the two sides. Use the corresponding bound with $q,b,j$ at the second pivot.

There are four simultaneous placements of the two pivots. The least cost from their incident edges is
$$
 \min\{i+j+\eta,\ i+b-j,\ a-i+j,\ a-i+b-j+\eta\}.
$$
Add the number of restored bases and subtract the two lower bounds on crossing bases. Maximize over the finitely many allowed triples $(c,i,j)$ to obtain an upper bound $L$ for the total restoration cost. The child then has $b>B-L$.

For a vertex outside the two pivots, the loss of pivot neighbors is at most two when $t>0$ and at most one when $t=0$. Its other degree losses come from the two matchings. With $t=0$ it lies in at most one of the two links, so at most one matching can decrease its degree. These bounds provide the lower bound on the child minimum. If neither pivot has minimum degree, some minimum-degree vertex survives and gives an upper bound on the child minimum as well.

The verifier tries each possible $t$ for the two degree and matching types, with the ordinary common-neighbor bounds and the two possible adjacency states. Each $t$ must allow all children arising from the guaranteed reservation choices in both orders. A type relation is removed if none of its possible overlap counts survives. This is a necessary condition and uses only the established smaller-order verifier, not a generation of graphs of order 19.

## Result

The [new list](order19-two-pivots.txt) still has 52 pairs, but contains 251 rather than 256 minimum-degree profiles. The excluded triples $(r,e,d)$ are
$$
 (17,103,5),\quad(17,110,7),\quad(19,109,10),\quad
 (19,110,7),\quad(19,110,9).
$$
The 17 profiles at packing size 14 all survive this particular test. Run the [verifier](check_19_21.cjs) with the [same pinned base](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) and the option `--order19-two-pivot` to reproduce the list.

## Matching guarantees after reserving bases

At the second pivot, let $W$ be the remaining neighborhood after excluding the first pivot and, if a triangle through both pivots was reserved, that triangle's third vertex. Put $k=|W|$. The first reservation forbids a matching $D$ of at most $s$ physical edges of $J[W]$. Set $L=J[W]-D$.

Let $a(t)$ be a lower bound on the number of edges induced by each $t$-vertex subset of $J$. The existing cut calculation `need` supplies this bound from $n,e,d$ and the maximum-cut upper bound $K$. For every $U\subseteq W$,
$$
e_L(U)\ge a(|U|)-\min(s,\lfloor |U|/2\rfloor),\qquad
\delta(L)\ge\max\{0,d+k-n-\boldsymbol{1}_{s>0}\}.
$$
The first inequality uses that deleting a matching destroys at most one edge per two vertices. The second uses that at most $n-k$ neighbors lie outside $W$ and at most one lost edge is incident to any given vertex.

Apply the same Tutte–Berge barrier test used for the original link, with these two bounds. For a proposed matching number $m<\lfloor k/2\rfloor$, a barrier has a separator of size $j$ and $k-2m+j$ odd components. Making the separator complete and universal, and making each component complete, only adds edges. Any even components may be merged into one odd component, also adding edges. Each component must have size at least $\delta(L)-j+1$. If the least possible induced edge count of a $t$-subset in this enlarged graph is below the displayed lower bound, the barrier is impossible. Test all barrier shapes and take the first matching number admitting one, or $\lfloor k/2\rfloor$ if none do. The result is a lower bound valid for every first reservation with the indicated limit on the number of forbidden edges.

Use the larger of this bound and the guarantee obtained by subtracting $s$ from the matching number before deleting the reserved bases. At the first pivot the same argument applies with $s=0$. This can guarantee additional reservation sizes. The child edge count, its packing upper bound, and the cost of extending its cut are unchanged. The [order-19 closure list](ORDER19-CLOSURE.md) records the resulting exclusions.

## A high-cost cut restriction at packing size 14

At either edge count 100 or 101, choose the minimum-square leave and open the strong bases as in [the five-vertex remainder argument](FIVE-REMAINDER.md). Write $p$ for the number opened, $h=e-42$ and $f=h+2p$ for the size of the enlarged triangle-free graph $F$. A counterexample with $b(F)\ge8$ must now have
$$
 f\le62 .
$$
In particular it has at most two strong openings at 100 edges and at most one at 101 edges.

Here is the finite check. A maximum degree-sum edge in $F$ has degree sum at least $\lceil4f/19\rceil$, so at every $f\ge63$ there are at most five vertices outside its two neighborhoods. Reconstruct $F$ on the two independent neighborhoods and this remainder exactly as in the five-vertex argument. Retain only graphs where every checked placement costs at least eight. This is a necessary condition for $b(F)\ge8$. The remaining $14-p$ triangles have the two-side rule in $F$, and each pair in one of them has at most $2+2p$ witnesses, because the triangles were light in the original leave. If the cut in $F$ costs $c$ and at most $u$ of the remaining triangles can be monochromatic, the restoration gives $b(J)\le14+c+2u$. In particular a tested placement with $c+2u\le14$ excludes that candidate. Otherwise the verifier requires $14-p$ edge-disjoint admissible triples.

The [C++ verifier](pairs19-r14.cpp) specializes the same enumeration to $r=14$. For each $63\le f\le75$ the original leave size is fixed by its parity, so $p=\lfloor(f-58)/2\rfloor$. The [52 completed comparisons](high19-r14.txt) cover every positive remainder size allowed by the degree-sum bound. A zero remainder is bipartite and is excluded by the cost assumption. For $f\ge76$ the prior dense-opening argument applies. The comparisons therefore exclude all $f\ge63$ in this high-cost branch, without assuming either of the two edge-count pairs is closed. To replay the checked range:

```sh
c++ -std=c++20 -O3 -mpopcnt pairs19-r14.cpp -o pairs19-r14
for f in $(seq 75 -1 63); do ./pairs19-r14 19 "$f" 14; done
```
