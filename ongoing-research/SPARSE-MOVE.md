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
