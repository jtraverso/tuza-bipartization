# Sixteen edge-disjoint triangles at order 18

**Theorem (computer-assisted).** Suppose $J$ is a simple graph of order 18, $e$ is its edge count, $r$ is the maximum number of edge-disjoint triangles, and $b$ is the minimum number of internal edges of a bipartition. If $e-r\ge77$ and $r\le16$, then $b\le 2r$.

The [previous theorem](ORDER18-FIFTEEN.md) handles $r\le15$. Suppose $r=16$. The density condition gives $e\ge93$. As soon as $e\ge99$, the leave of a maximum packing has size $e-48\ge51$, so the [reservation argument](RESERVE18.md) applies. We prove the six remaining cases, starting with $e=93$, using one set of auxiliary inequalities.

## 1. The minimum degree after a reservation

Write $(n,e,s,B,d)$ for the assertion that every graph with the indicated order, edge count, and **exact** minimum degree $d$ and with packing number at most $s$ has $b\le B$. Assume a counterexample. Its maximum cut has size at most $e-B-1$. For any vertex $v$ of degree $k$, use this bound and the minimum degree in the [neighborhood matching bound](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/eng2.py) to obtain a guaranteed matching size $g$ in its neighborhood.

Choose any $0\le j\le\min(s,g)$. Delete $v$ and $j$ edges of this matching. The resulting graph has $E=e-k-j$ edges and packing number at most $s-j$, since the $j$ triangles through $v$ can be restored simultaneously. As in the [parity argument](ORDER18-FIFTEEN.md#1-transferring-all-four-edge-counts), it suffices to prove the child bound
$$
 b'\le B-\lfloor k/2\rfloor-j+\mathbf 1_{\{2j=k,\ j\ \mathrm{odd}\}}.
$$
Indeed, we can restore the $j$ edges and place $v$ on its cheaper side. If $2j=k$ with $j$ odd, equality in the ordinary cost estimate would put an odd number of neighbors on each side with every matching edge internal, which is impossible.

The useful observation is that the child can also have a *known upper bound* on its minimum degree. Suppose that among the vertices other than $v$ the smallest original degree is in $[l,h]$. Every surviving vertex loses at most one edge to $v$ and at most one matching edge. At least one survivor had degree at most $h$. Thus the child minimum degree lies in
$$
 \max(0,l-1-\mathbf 1_{\{j>0\}})\le d'\le
 \min(h,\lfloor 2E/(n-1)\rfloor).
$$
For a given $k,l,h$, we rule out a counterexample with such a vertex if **one** choice of $j$ proves the bound for **every** $d'$ in this interval. The matching used for a different deletion need not be compatible with this one.

First try a minimum-degree vertex with $[l,h]=[d,n]$. If this does not suffice, consider each $k>d$ with $[l,h]=[d,d]$, since a minimum-degree vertex survives. Let $D$ contain the higher degrees that remain possible. There are two cases.

* If the minimum occurs at least twice, use $[d,d]$ also when deleting a minimum. If this deletion is still possible, the remaining $n-2$ degrees after setting aside two minima must sum to $2e-2d$ using values in $D\cup\{d\}$.
* If the minimum is unique, use $[d+1,n]$ when deleting it. The other $n-1$ degrees must sum to $2e-d$ using values in $D$.

For an allowed set $U$, start with $S_0=\{0\}$ and set $S_{i+1}=\bigcup_{u\in U}(S_i+u)$. This implements both sum tests exactly. Membership is only a necessary condition. If neither case survives, the assertion follows. The recursive calls always reduce the order. At each step we may also use the earlier bounds and the auxiliary assertions below.

## 2. Why two terminal orders help

At order 14 the tempting assertion $(14,49,6,6,5)$ is false. Here is a graph in zero-based row masks, with bit $i$ indicating adjacency to vertex $i$.

~~~text
1bf0 bf0 bf0 bf0 268f 270f 260f 241f 142f 147f bf0 140f 2b01 10f0
~~~

The six edges $\{4,7\},\{4,9\},\{5,8\},\{5,9\},\{6,9\},\{0,12\}$ meet every triangle, and the [checker](check_order18_sixteen.py) exhibits a packing of six. Inspecting $2^{13}$ cuts up to reversal gives $b=7$. This only rules out a proposed intermediate inequality. We stop the corresponding branches earlier, using the following assertions at order 15.

| Edges | Packing at most | Cut cost at most | Minimum degree | Extensions checked |
|---:|---:|---:|:---|---:|
| [57](order18-57.15) | 7 | 10 | 6 or 7 | [595,546,500](order18-57-replay.txt) |
| [60](order18-60.15) | 9 | 13 | 8 | [106,318,472](order18-60-replay.txt) |

The order-14 search tested [96 rows](order18-core.14). Each row gives $e,s,B,d$. These are **search inputs**. Only rows that survive the exception check are used as lemmas. Seven failures occurred in parts 79 and 80, all at $(e,d)=(51,5)$. We discard that entire key. The two [recorded representatives](order18-exceptions.txt) have packing number 7 and cut cost 8. The checker verifies both numbers by branching on triangle inclusion and inspecting all cuts. The 95 remaining rows enter the induction.

The program records the first failure at each edge count, minimum degree, and cut cost in a part. It records a further representative if the observed packing number drops. Thus the count of failures may exceed the number of lines. A failure at another key would necessarily produce a line of its own. Each line gives the run, part, edge count, packing number, minimum degree, cut cost, and hexadecimal row masks.

## 3. Reusing all cuts of a parent

Both searches use the [minimum-degree construction](ORDER18-FOURTEEN.md#verifying-the-order-15-assertions) and the [packing witnesses](ORDER18-FIFTEEN.md#2-reusing-a-packing-across-neighborhoods). The order-15 runs use the [previous program](reusable_leaves.c). The [order-14 program](parent_cuts.c) also reuses cuts across different choices of a new neighborhood.

Fix a parent $H$ and add $x$ with neighborhood $S$. For one representative $A$ of each cut of $H$ up to reversal, let $c_A$ be its internal cost. Then
$$
 b(H+x)=\min_A \bigl(c_A+\min(|A\cap S|,|S\setminus A|)\bigr).
$$
For fixed $A$ the second term is exactly the cheaper placement of $x$. We compute the $c_A$ once per parent by changing one vertex at a time, grouping cuts by cost. On moving a vertex into $A$, the change is twice its old number of neighbors in $A$ minus its degree in $H$. Moving it out reverses the sign. All edges to $x$ are ignored in this computation. The buckets are rebuilt at a new parent.

Inspect the buckets in increasing order. A bucket of cost at least the best value already obtained cannot improve it. We may also stop as soon as the cut suffices for the current packing witness. In that case only an upper bound is used. In the [separate audit](audit_parent_cuts.c) we compared every returned cut with its direct cost and the exact optimum on all 32,768 labeled six-vertex graphs, for 17 stopping thresholds each. All 557,056 comparisons passed.

## 4. Scope and reproduction

Each run partitions the same 12,005,168 order-10 roots by index. Counts of extensions can include repeated representatives. The [order-14 run](order18-core-replay.txt) used 128 parts and 22,684,216,811 extensions. Every part read the full stream. The order-15 runs used 8 and 16 parts, respectively.

Use the [pinned tree](https://github.com/jtraverso/tuza-bipartization/tree/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research) and the [previous checks](ORDER18-FIFTEEN.md#4-reproduction), including the results through order 17, [118](o18.15) and [66](order18-fifteen.15) earlier assertions. Set BASE to the absolute path of the pinned ongoing-research directory. Use nauty 2.9.3 for the indicated order of the roots.

~~~sh
python -B check_order18_sixteen.py "$BASE"
gcc -O3 -march=native audit_parent_cuts.c -o audit_parent
./audit_parent
gcc -O3 -march=native parent_cuts.c -o parent
gcc -O3 -march=native reusable_leaves.c -o reusable
geng -q 10 roots18.g6
python -B check_order18_sixteen.py "$BASE" ./parent ./reusable roots18.g6
~~~

The first command checks the inputs, the obstruction, the transfer, and the structure of the records. The final command repeats the full searches sequentially, comparing every integer counter and the exception records. The original runs used disjoint workers. This is an integer computation with a written proof. It has not been formalized in Lean.

The transfer tests every minimum degree from 0 through 10 at each of the six edge counts for $r=16$. For larger $r$ it starts with the [previous list](order18-fifteen.txt). Of the 40 pairs and 162 minimum-degree profiles, 27 pairs and 83 profiles remain. In addition to the six cases at 16 this excludes $e=99,100,101$ at $r=17$, $e=101,102,103$ at $r=18$, and $e=103$ at $r=19$. The [remaining profiles](order18-sixteen.txt) give $r,e$ followed by the possible minimum degrees in this calculation. A surviving profile need not be realizable. The unrestricted threshold is unchanged.
