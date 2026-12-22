# Sparse interference among moves from the centers of triangles

Use the [opening construction](DESCENSO128.md) and [the movement estimate](DESCENSO97.md). Write $F$ for the free graph after the round at threshold six. Every set of at most six edges of $F$ can be left unused simultaneously in a maximum packing retaining the intact triangles. For each final single-witness triangle, call its witnessed side its base and orient its other edges from the opposite vertex, called the center. Let $B$ be the graph of these two arms per triangle and let $L$ be the graph of their bases. The auxiliary graph $D$ is built as in the movement estimate, with $F\subseteq D$, and $D,B,L$ are edge-disjoint. Section 9 of [Hicks's paper](https://hexagonmath.org/pdf/2612.03200v1#page=45) supplies the triangle and arm bounds for this construction.

For a vertex $j$ let $C_j$ be its outgoing arm neighbors and $I_j$ its incoming arm neighbors. These sets are disjoint because the physical arms are distinct.

## Free edges at a fixed pivot

Every edge of $F$ in $C_j\cup I_j$ with an endpoint in $C_j$ is a spoke from the sole witness of a triangle centered at $j$ to an endpoint of its base. In particular,
$$
 e_F(C_j)+e_F(C_j,I_j)\le |C_j| .
 \tag{1}
$$
Also, an edge of $F$ between two members of $I_j$ requires the two triangles to have the same witness.

To see this, take two different arms $ji,jk$ with $ik\in E(F)$. Reserve the triangle $jik$ and try to replace the two old triangles by their bases with their sole witnesses. If the two replacement wedges are edge-disjoint and avoid $ik$, five requests in $F$ suffice. The three triangles would augment the packing. Thus some wedge uses $ik$ or the wedges collide.

When both triangles are centered at $j$, their two bases are disjoint. Any use of $ik$ by a wedge gives precisely a spoke counted in (1). For a wedge collision each witness must be an endpoint of the other base. Their four spokes then give three cross edges between the bases. The remaining cross edge cannot be in $F$, since it would supply another witness. Thus all free cross edges are already counted in (1). When the two arms come from the same triangle, their remaining pair is the base and does not lie in $F$.

Next let $i\in C_j$ and $k\in I_j$. The first base consists of $i$ and its mate, both arms from $j$. The other base consists of $j$ and another vertex. The triangles share just $j$, since they are edge-disjoint and two common vertices would force a shared edge. The witness of the other base cannot be an endpoint of the first base, since the two arms at $j$ are occupied. This rules out a wedge collision. The wedge of the second base cannot use $ik$ since neither $i$ nor $k$ is one of its endpoints. Thus $ik$ belongs to the first wedge. Finally when both $i,k\in I_j$, the bases share $j$, and neither witness can be a vertex on the other triangle. Distinct witnesses would give disjoint wedges avoiding $ik$. These are all possibilities. There are two spokes per triangle centered at $j$, and $|C_j|$ such spokes in total.

## A cut inequality using the sparse interactions

Keep the degree notation $d_i,w_i,q_i$ and $h_i=d_i+w_i+q_i$ of the movement estimate, with normalization by $n$. Let $f_i=d_F(i)/n$, $\eta=1/n$, and $S$ be the number of single-witness pieces divided by $n^2$. Put $p=0.303$, $b=0.2112$. At pivot $j$ start with its neighborhood in $D$ and move vertices of $C_j$ with probability $p$ and of $I_j$ with probability $b$ as in the [coupled placements](PAIRING.md). Let $G_v(j,i)$ be the per-arm bound from the movement estimate. For each directed arm $j\to i$ fix
$$
 z=\min(d_j,w_i),\qquad
 \Delta(j,i)=\left[\min(w_j,h_i-z)-(h_i-f_i)\right]_+ .
$$
Let $K$ be the normalized upper cut bound. In addition to the usual bound, we obtain
$$
\begin{aligned}
 K\ \ge\ &
 \mathbb E(d_i^2+d_i w_i)-6\#K_3(D)/n^3-4\eta S\\
 &+\frac1{n^2}\sum_{j\to i\text{ in }B}
 \left[G_p(j,i)+G_b(i,j)+p^2\bigl(\Delta(j,i)-\eta\bigr)\right].
 \tag{2}
\end{aligned}
$$

In the previous argument, an edge between neighbors scheduled to move has a two-move cost charged as the sum of the squares of their move probabilities. For edges of $F$ meeting $C_j$, discard this charge from the local degree bound and pay the total separately. Each such edge costs at most $2p^2$, and by (1) their number is at most $|C_j|$. A vertex $i\in C_j$ now has at most
$$
 n\min(w_j,h_i-z',h_i-f_i)-1
$$
neighbors counted for that local bound, with $z'$ its actual proportion of contacts in the pivot neighborhood. The pivot itself is excluded from each count, including the count in the nonfree degree because $ji$ is an arm. The local gain as a function of $z'$ is nonincreasing, with slopes between $-2p$ and $0$. The argument paying for contacts on reserved sides therefore permits replacing $z'$ by $z$ exactly as before. The resulting decrease in the upper charge is $p^2\Delta(j,i)$. The reverse moves retain the old bound. Coupling the two arm moves in each centered triangle saves $p^2\eta$ per outgoing arm, on its base in $L$. This is a different set of edges from those paid for by (1). Subtracting the separate charge $2p^2\eta$ per outgoing arm proves (2).

In particular the previous *coupled* bound can be increased by
$$
 \frac{p^2}{n^2}
 \max\left(0,\sum_{j\to i\text{ in }B}\bigl(\Delta(j,i)-2/n\bigr)\right).
 \tag{3}
$$
This retains the local difference between the degrees before and after the last opening. The improvement is potentially of order $n^2$ in the unnormalized cut. A uniform positive bound on the sum in (3) for the remaining numerical ranges still needs a proof. The existing certified threshold does not depend on it.

## Coupling a matching of witness blocks

At a fixed pivot $j$, split the outgoing movers into their base pairs and
take the incoming movers as singleton blocks. Join a base pair to the
block of its sole witness if that witness is also a mover. The pair sends
at most one such request. For any matching of these requests one can
recover an additional
$$
 4pb\,M_{21} + 2(1-2p)^2 M_{22}
 \tag{4}
$$
crossing edges in expectation relative to the paired cut. Here $M_{21}$
counts matched requests to singleton blocks and $M_{22}$ counts matched
requests to pair blocks. If both directions are present between two pair
blocks, use either direction. The base pairing from the earlier
construction is retained.

Let $i,k$ be the source pair and $w$ its witness. Both $iw$ and $kw$ are
free edges. All movable vertices start on the same side, so joint moves
on an edge cost twice their joint probability in the cut count with
the individual probabilities held fixed. In the singleton case, move
$w$ with probability $b$. Conditional on $w$ staying, choose each of
$i,k$ alone with probability $p/(1-b)$, which is feasible since
$2p\le 1-b$. This keeps their marginal probabilities equal to $p$.
The joint probabilities on the two free edges drop from $pb$ to zero.
The remaining blocks can be sampled independently as before.

For a witness pair $w,z$, choose $w$ alone with probability $p$, $z$
alone with probability $p$, and neither with probability $1-2p$. If
$w$ moves, leave both $i,k$ fixed. If $z$ moves, move one uniformly
chosen vertex of $i,k$ with probability $(4p-1)/p$. If neither target
moves, move one uniformly chosen vertex of $i,k$. The conditional
probabilities are admissible at $p=0.303$, and each source vertex moves
with probability $[(4p-1)+(1-2p)]/2=p$. The expectation gains $4p^2$
on $iw,kw$. Each of the other two possible edges from the source
pair to $z$ has joint probability $(4p-1)/2$ in place of $p^2$.
Their aggregate cost increases by at most $2(4p-1-2p^2)$. The net
gain is at least $2(1-2p)^2$. On both base edges, the endpoints
still never move together.

Since the requests form a matching of blocks, choose these joint laws
independently for its different members. Every cross-block joint
probability outside the chosen requests then has its previous value.
Thus (4) is an improvement on the actual paired cut before applying
any degree estimates. It can replace (3) when (4), averaged over the
pivots, is larger. The two corrections can use the same free edges,
so their individual lower bounds should be combined by a maximum.

For a simple sufficient count, if $T$ distinct target blocks receive a
request, keep one incoming request for each. The retained directed
graph has indegree and outdegree at most one. Its components are paths
and cycles, and each has an undirected matching of at least one third
of its number of directed edges, including a cycle of length two.
This gives a matching of size at least $T/3$. A lower bound on $T$
in the remaining density ranges would turn (4) into a numerical
improvement. The present cutoff uses the paired cut alone.

For $0.300\le p\le0.305$ and $0.210\le b\le0.220$, both gains
in (4) are at least $1/4$. The conditional probabilities above are
admissible on these intervals. The scalar comparison is independently
reproducible with [Certo](certo_witness_coupling.cert.json).

~~~console
certo verify certo_witness_coupling.cert.json --spec certo_witness_coupling.py --expect sign --complete
~~~
