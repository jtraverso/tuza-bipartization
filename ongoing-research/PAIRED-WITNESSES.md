# Paired witnesses with an endpoint outside the intersecting triples

Use the [three-to-one cut](MINIMUM-ENERGY-CUT.md) of a maximum packing minimizing the sum of squared unused degrees. Write $H$ for its unused graph and $F$ for the triangle-free enlargement. The two sides are $C\cup L\cup U$ and $B\cup V$. Here $C=\{a,b,c\}$ and $L=\{x,y,z\}$, and the four monochromatic packed triangles are $abx,bcy,caz$ and $B$. Assume the cut is optimal in the original graph and every opening releases two crossing spokes. All adjacencies below are in $H$ unless specified.

Keep $u=|U|$, $v=|V|$, $\ell=uv-e_H(U,V)$, $d=3v+2-e_H(C\cup L,V)$, and $g=u+8-e_H(C\cup L\cup U,B)$. Write $\delta(t)=v-d_H(t,V)$ for a point on the first side. We assume no column in $V$ sees five points of $C\cup L$ and at most one sees four.

**Theorem.** In the surviving order-19 cut at $X=51$ and $u=3,4$, a pair of witnesses on the opposite triangle $B$ cannot contain a vertex of $U$. Together with the [full-witness exclusion](FULL-ROW.md), this restricts both forms of spending the two extra contacts at $B$ wholly on the first side.

## Two inequalities valid at every order

If $t_1,t_2$ are paired witnesses of $B$, they see the same two vertices of $B$. Their partner triangle is opened, making both witnesses adjacent in $F$ to all three vertices of $B$. They have no common neighbor in $V$, because the witness rule gives them exactly two common neighbors in $H$, already accounted for by $B$. Moreover both extra contacts at $B$ are spent on these two witnesses. At most $g$ points of the first side miss $B$ and each column contributes at most one internal edge to $B$. It follows that
$$
 \delta(t_1)+\delta(t_2)\ge v,\qquad
 e_H(B,V)\le\delta(t_1)+\delta(t_2)-v.                  \tag{1}
$$
The second bound follows because an internal neighbor of $B$ has to miss both witnesses. These conclusions also apply when the cut has positive slack in its internal cost.

Suppose no two columns witness pairs on the same one of $abx,bcy,caz$. This holds, for instance, if every pair of columns shares a neighbor in $U$. For each leaf $z_0$ we have
$$
 \delta(z_0)\le d.                                                \tag{2}
$$
To prove this, consider the two intersecting triangles that do not contain $z_0$. Every column that sees at least three positions but misses $z_0$ witnesses a pair on at least one of these two triangles. Indeed its contacts lie in their five-vertex union, and a set meeting each of the two triangles at most once has size at most two. Put $S=\sum_{w\in V}(3-d_H(w,C\cup L))_+$. There are at most $S$ columns with fewer than three contacts. With no four-contact column we may therefore have at most $2+S=d$ columns missing $z_0$. If the four-contact column misses $z_0$, it witnesses pairs on both of the two triangles, leaving only itself and the short columns to count. If it sees $z_0$, it still witnesses a pair on at least one of the two triangles, since it witnesses at least two triangles in all. At most one other column with three contacts can then miss $z_0$. Both bounds are $1+S=d$. Without the no-repetition hypothesis, the same argument gives $\delta(z_0)\le3$ when $d=1$, using two witness slots per triangle and no short columns.

Equations (1) and (2) exclude any partner joining $U$ to $L$ whenever $\ell+d<v$ and no two columns witness pairs on the same intersecting triangle. Two witnesses in $U$ are excluded as soon as $\ell<v$. These tests require no restrictions on $r$ or graph order.

## The order-19 deficit budget

At $X=51$ the internal cost in $H$ is seven and
$$
 \ell+d+g=u+1,\qquad u\in\{3,4\},\quad v=10-u.
$$
A repeated witness in $V$ means a pair of columns witnessing the same triangle. Such columns share no point in $U$, so $\ell=u,d=1,g=0$. All missing pairs in $U\times V$ occur in those two columns. In particular every row misses at most two columns. Equation (1) now excludes a partner joining $U$ to $L$ since $2+3<v$. With no repeated witness we already have $\ell+d<v$. It remains to exclude a pair $t,i_0$ with $t\in U$ and $i_0\in C$. Write $\delta=\delta(t)$ and $I_B=e_H(B,V)$. By (1), $I_B\le\delta$.

First, $V$ is independent in $F$. If two columns have no common neighbor in $U$, we again have $\ell=u,d=1,g=0$. There is one four-contact column and all others see three positions of $C\cup L$. Two columns with disjoint contacts there must partition those six positions. A column seeing all three centers would leave no possible four-contact column, since the latter witnesses a center-leaf pair. Thus each of the two partitioning columns witnesses a pair on a different triangle. The four-contact column witnesses at least two triangles and must repeat one of these witnesses. The corresponding opened partner joins one partitioning column to the third vertex of that triangle, seen by the other column. This gives a common neighbor in $F$.

We also need independence of $K=U\cup L$. Two points of $U$ share a column since $\ell<v$. In the repeated-witness case, any point of $U$ and any leaf miss at most $2+3$ columns together. At most four three-contact columns can witness pairs, since the four-contact column uses at least two slots, leaving at most four of the six slots. Thus there is a regular column seeing all leaves, so the leaves are independent. With no repeated witness, $U$ and $L$ have common neighbors across each pair by (2) and $\ell+d<v$. At most two three-contact columns witness pairs, since three would allow replacing the three intersecting triangles using distinct columns and adding $abc$. With a four-contact column at most one three-contact column witnesses a pair. Thus at most $d+1$ columns fail to see all leaves. If $d+1<v$ there is a common column for all leaves. The exception $d+1\ge v$ requires $u=4,\ell=g=0,d=5$. In this exception $I_B=0$ and an internal edge on the first side either meets a center or lies between leaves.

For a center $i$ let $I_i$ be its internal degree in $H$. Its internal neighbors can only be points of $U$ and its unique opposite leaf, since all center pairs and the other center-leaf pairs are packed. We have
$$
 I_i\le2.                                                        \tag{3}
$$
Indeed a center needs at least $1+I_i$ marked columns by the [switch bound](HALL-SWITCH.md), and for two internal neighbors with at least three common neighbors all these marked columns must miss at least one of the pair. If a center has three neighbors in $U$, two of them miss at most two columns together since $\ell\le4$. This contradicts the switch bound. If it has two neighbors in $U$ and its opposite leaf, the two neighbors in $U$ would have to miss four distinct columns in total. Otherwise they share at least three columns and exclude the required four marks. This forces $\ell=4,d=1,g=0$ with no repetition, since a repeated pair would concentrate all the misses in two columns. One of the two neighbors in $U$ then misses at most two columns, and the leaf misses at most one by (2). Together they contradict the requirement of four marks. This proves (3).

When both witnesses of $B$ are on the first side, they can have internal neighbors only among points missing $B$. In particular $I_{i_0}\le g$, and a center with internal neighbor $t$ must miss $B$. In the exceptional case $d+1\ge v$, we have $I_{i_0}=0$ and the other centers contribute at most four by (3). The leaves contribute at most two because $H$ is triangle-free. This contradicts cost seven. Hence below the internal cost is exactly $I_B+\sum_{i\in C} I_i$.

## Excluding the partner involving a center

If $g=0$ and $\delta\le2$, equations (1) and (3) bound the internal cost by $2+2+2=6$. If $g=0$ and $\delta\ge3$, there is no repeated witness, as a repeated pair would force each row to miss at most two columns. We have
$$
 (\ell-\delta)+d\le2.
$$
The row $t$ has no internal neighbor. For any other row and any leaf, the sum of their misses is at most $(\ell-\delta)+d$. Two other rows likewise miss at most two columns together. The switch bound now gives $I_i\le1$ at every center, and $I_{i_0}=0$. Adding $I_B\le4$ still gives cost at most six.

If $g=1$ and $\delta\le1$, the internal cost is at most $1+1+2+2=6$. If $g=1$ and $\delta\ge2$, or $g\ge2$ and $\delta\ge1$, repetition is impossible and we again have $(\ell-\delta)+d\le2$. The same switch argument shows that any center with $I_i=2$ must touch $t$. The center $i_0$ cannot touch $t$ because their pair is packed.

For $g=1,\delta\ge2$, if a center touches $t$, it is the unique point missing $B$, so $i_0$ is inactive because center pairs are packed. The two other centers together contribute at most three. If no center touches $t$, each contributes at most one. In either case $I_B\le\ell\le3$ gives cost at most six.

For $g=2,\delta\ge1$, if both other centers touch $t$, they exhaust the two points that can miss $B$, and $i_0$ is inactive. If at most one touches $t$, at most one center contributes two. The center total is at most four in both cases, and $I_B\le\ell\le2$. For $g\ge3,\delta\ge1$, the budget forces $\ell=\delta=d=1$ and $g=3$. The bound of two total misses for a row and a leaf then holds even when the row is $t$. Every center contributes at most one. Finally, if $g\ge2,\delta=0$, (3) and $I_B=0$ suffice. This exhausts the partner involving $U$. $\square$

## The possible pairs inside the six positions

The base on the two witnesses belongs to the packed partner with apex in $B$. Consequently it cannot be a center pair or an incident center-leaf pair, since those edges are already used by the three intersecting packed triangles.

Suppose the witnesses are two leaves. They have no common neighbor in $V$, so the regular-column count excludes this except at $u=4,\ell=g=0,d=5$. Then $v=6$, and there must be a four-contact column $w$, one nonregular three-contact column, and four columns with two contacts. Indeed, without four contacts there would be at most $d$ nonregular or short columns. With four contacts the bound $d+1=6$ can be attained only with the displayed distribution.

The column $w$ cannot see just one center, since then it sees all three leaves. It cannot witness all three intersecting triangles, since the other nonregular column requires one of them. If it sees three centers it witnesses all three. With two centers, say $a,b$, the only way to witness just two triangles is to see $x$ and one of $y,z$. This gives a full witness on $abx$. The energy exchange forces $d_H(a),d_H(b)\ge d_H(w)-2\ge6$. Each sees at most one point of $B$. Indeed a center seeing two points of $B$ would force both other positions of $abx$ to use the third point of $B$ because $g=0$, making a second witness on $abx$. And neither center has an internal neighbor in $U$, since it sees $w$ and $\ell=0$. Thus each needs at least four column contacts. But the other nonregular three-contact column cannot see both centers. The four short columns likewise cannot see both because $abx$ already has a full witness. The two centers have at most $2+1+4=7$ column contacts between them. This contradiction excludes two leaves.

Thus paired witnesses of $B$ in this branch must form an opposite center-leaf pair. The argument also permits $B$ to have fewer than two extra contacts from the first side. The other cut distributions at both edge counts remain outside the theorem.
