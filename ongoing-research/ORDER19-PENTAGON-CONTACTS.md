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
