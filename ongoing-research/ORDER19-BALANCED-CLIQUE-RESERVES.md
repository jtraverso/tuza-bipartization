# Clique reserves for balanced cuts at order 19

Let $J$ have two universal vertices, and let $W$ be its other 17 vertices. Suppose $e(J[W])=74$ and $\delta(J[W])\ge8$. The [clique reserve through ten holes](ORDER19-109-EDGES.md#almost-universal-vertices-at-minimum-degree-ten) excludes a balanced cut with at most 20 crossing edges when $\nu_3(J)\le23$. We extend the exclusion to 25 crossing edges.

Write $X,Y$ for the sides of sizes nine and eight, $c=e(X,Y)$, and $a=36-e(J[X])$, $b=28-e(J[Y])$ for their numbers of holes. Then $h=a+b=c-10$. The degree sums on the two sides give
$$
 72\le 2(36-a)+c,\qquad 64\le 2(28-b)+c.
$$
Consequently $a\le\lfloor(h+10)/2\rfloor$ and $b\le\lfloor(h+2)/2\rfloor$. In particular, $5\le a\le11$ if $h=11$ or 12, $6\le a\le12$ if $h=13$ or 14, and $7\le a\le12$ if $h=15$.

## The local packing checks

On $X$ and the two universal vertices, start with $K_{11}$ and remove the $a$ holes, all within $X$. The first verifier exhibits an edge-disjoint packing for each input whose nine missing degrees are in nonincreasing order. Every input can be relabeled in this order, fixing the two universal vertices. The verifier counts all $\binom{36}{a}$ masks before applying the ordering. Each successful packing deletes exactly the three physical edges of each selected triangle. The greedy choice is followed by an exact search when needed. At a chosen physical edge the exact search either uses a triangle containing it or omits the edge, exhausting both possibilities. The upper bound on the number of edges that can be packed subtracts at least one half of the number of odd-degree vertices, since each such vertex must still be odd in the leave. Bounds at a given number of holes apply to fewer holes by deleting additional edges in $X$ before packing.

On $Y$, allow a packing of its internal triangles and triangles anchored at either universal vertex, using no edge between the universal vertices. Reserve up to two spokes at a single universal vertex when the construction on $X$ requires them. The second verifier counts all masks with the given number of edges on $Y$ and checks the degree-ordered ones. For each it tries every prescribed set of reserved spokes of the given size. It chooses the internal triangles and then two matchings of remaining bases on $Y$, one per anchor. Its search checks that the two matchings use distinct bases and that the first matching avoids the reserved endpoints. Each success gives the stated packing using only edges internal to $Y$ or joining $Y$ to the anchors. Bounds at a given edge count and spoke budget apply at larger edge counts and smaller budgets.

## Eleven or twelve holes

If $5\le a\le8$, the [construction on the eleven-vertex set](ORDER19-109-EDGES.md#almost-universal-vertices-at-minimum-degree-ten) saves four relative to losing one triangle per hole. It either puts two holes in the four-cycle leave and reserves two extra triangles, or puts two holes in the leave, puts a wedge of holes in one packed triangle, and reserves one extra triangle. These constructions need only the holes on $X$ and the condition $d_{J[W]}(x)\ge8$ when a hole at $x$ requires a neighbor across the cut. Neither uses the graph of holes on $Y$. They give at least $21-a$ triangles using at most two spokes to $Y$ at one universal vertex. The two-anchor check avoids those spokes.

If $a=9$, the eleven-vertex check gives twelve triangles without using any spokes to $Y$. For $a=10$ or 11 we use eleven triangles and again need no spokes to $Y$. The lower bound for the number of edges in $Y$ is $16+a$, since $h\le12$.

| Holes in $X$ | Triangles using $X$ | Edges in $Y$ guaranteed | Spokes reserved at one anchor | Triangles on $Y$ with the anchors |
|---:|---:|---:|---:|---:|
| 5 | 16 | 21 | 2 | 8 |
| 6 | 15 | 22 | 2 | 9 |
| 7 | 14 | 23 | 2 | 10 |
| 8 | 13 | 24 | 2 | 11 |
| 9 | 12 | 25 | 0 | 12 |
| 10 or 11 | 11 | 26 | 0 | 13 |

The two packings are edge-disjoint. The only possible common resources are the reserved spokes, and the second packing avoids them. Each line therefore gives at least 24 triangles.

## Thirteen through fifteen holes

Here it suffices to use the two local packings with no cross-part reservation. The first packing uses only $X$ and the universal vertices. The second uses no edge between the universal vertices. The lower bound for the number of edges in $Y$ is $13+a$, and equals at least 20 when $a=6$, since that row can occur only for $h\le14$.

| Holes in $X$ | Triangles on $X$ with the universal vertices | Edges in $Y$ guaranteed | Triangles on $Y$ with the anchors |
|---:|---:|---:|---:|
| 6 | 14 | 20 | 10 |
| 7 | 14 | 20 | 10 |
| 8 | 13 | 21 | 11 |
| 9 | 13 | 22 | 11 |
| 10 | 13 | 23 | 11 |
| 11 | 12 | 24 | 12 |
| 12 | 12 | 25 | 12 |

Every line again gives at least 24 triangles.

## Reproduction

The [replay record](order19-balanced-clique-replay.txt) lists the two checks in the order below. The first counts masks and degree-ordered inputs. Its last column gives the largest number of deterministic greedy attempts needed, with 151 recording that the exact search was used after 150 attempts. The second counts masks and degree-ordered inputs and tests all placements of the specified number of reserved spokes at one universal vertex.

```sh
c++ -std=c++20 -O3 -mpopcnt check-nine-with-universal-edge.cpp -o check-nine-with-universal-edge
./check-nine-with-universal-edge 6 14
./check-nine-with-universal-edge 7 14
./check-nine-with-universal-edge 8 13
./check-nine-with-universal-edge 9 13
./check-nine-with-universal-edge 10 13
./check-nine-with-universal-edge 11 12
./check-nine-with-universal-edge 12 12
c++ -std=c++20 -O3 -mpopcnt check-eight-with-two-anchors.cpp -o check-eight-with-two-anchors
./check-eight-with-two-anchors 21 8 2
./check-eight-with-two-anchors 22 9 2
./check-eight-with-two-anchors 23 10 2
./check-eight-with-two-anchors 24 11 2
./check-eight-with-two-anchors 20 10 0
./check-eight-with-two-anchors 21 11 0
./check-eight-with-two-anchors 22 11 0
./check-eight-with-two-anchors 23 11 0
./check-eight-with-two-anchors 24 12 0
./check-eight-with-two-anchors 25 12 0
./check-eight-with-two-anchors 26 13 0
```

Thus a surviving graph in the two-universal-vertex branch has at least 26 crossings in every balanced cut of $W$. This closes five additional crossing counts, through 25, without an enumeration of graphs on 19 vertices.
