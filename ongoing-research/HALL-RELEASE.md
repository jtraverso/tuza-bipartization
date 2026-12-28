# Hall's theorem after simultaneous releases

Let $P$ be an edge-disjoint triangle packing in a finite simple graph $J$, with unused graph $H$. The following extension of the [intersection reservation](INTERSECTION-SLOTS.md) permits a slot to be occupied at the outset. It does not require enumeration, a lower bound on the order, or a fractional packing theorem.

## Two assignment problems

Fix four disjoint sets $C,L,W,U$. Select triangles $ijx$ in $P$ with $i,j\in C$, using a different leaf $x\in L$ in each. For each $i\in C$ we may also select suppliers $ist$ in $P$ with $s,t\in W$. Their bases $st$ are distinct. Give $st$ the list
$$
 K_{st}=N_H(s)\cap N_H(t)\cap U .
$$
A slot $iw$ is available if it belongs to $H$ or to a selected supplier with center $i$. Join $ijx$ to every available slot $hw$ with $h\in\{i,j\}$ and $xw\in H$.

**Lemma.** Let $M$ be a matching from the selected triangles to slots. Let $D$ have as edges the center pairs of the matched triangles. Take just the suppliers used by $M$, counting a supplier once even if both its slots are used. If their bases have a proper edge coloring from the lists $K_{st}$, then
$$
 \nu_3(J)\ \ge\ |P|+\nu_3(D).
$$

Indeed, first replace each used $ist$ by $stu$ for its color $u$. Properness is exactly what prevents two replacements from using the same edge between $W$ and $U$. This leaves all the requested slots free. Replace each matched $ijx$ by $hxw$ using its assigned slot. The edges from $L$ to $W$ are distinct by the distinct leaves, the slots are distinct by the matching, and neither class meets the first replacements. Pack the freed center pairs last.

For a prescribed set of $q$ center pairs, Hall's inequalities on every subset of its triangles suffice if each selected supplier has at least $q$ choices. At most $q$ suppliers are used, so even distinct colors can be chosen greedily. More locally, it suffices to have more colors on each used base than other used bases meeting it. Disjoint bases can share one color. In particular, if $P$ is maximum and we seek to free just a triangle, lists of size three suffice irrespective of the number of available suppliers. One may discard suppliers with shorter lists before applying Hall.

## Concentration on a common set of witnesses

Suppose $P$ is maximum and contains
$$
 abx,\qquad bcy,\qquad caz
$$
on six distinct points. Take $C=\{a,b,c\}$, $L=\{x,y,z\}$ and use all suppliers with at least three choices as above. Let $R\subseteq W$ consist of points seeing all three leaves in $H$. For a center $i$ let $R_i$ consist of $w\in R$ for which $iw$ is available, including initially occupied slots.

**Theorem.** Either at most one $R_i$ is nonempty, or exactly two are nonempty and are the same singleton. In particular
$$
 \sum_{i\in C}|R_i|\le\max\{|R|,2\}.
$$

If $s\in R_a$ and $t\in R_b$ are distinct, release the two slots using at most two suppliers. Now replace $abx$ by $axs,bxt$, a gain of one. This also proves the pairwise obstruction with lists of size two. Hence any two nonempty sets are the same singleton. If all three are nonempty, the three different slots at that point match the three triangles cyclically. The lemma frees $abc$, a contradiction. The third color matters here, since three incident bases need different colors.

## A switch test at any order

In a cut with the six points on one side let $W$ be the opposite side and take $U$ on the first side outside the six points. Write $c_H$ for the internal cost of $H$ and $m_i$ for the number of monochromatic triangles of $P$ avoiding $i$. Let $I_i$ be the internal degree of $i$ in $H$. Count by $q_i$ the endpoints in $R$ of pairs $st$ with $ist\in P$, $s,t\in W$ and $|K_{st}|<3$.

Moving $i$ across the cut costs, in total, at most
$$
 |P|+c_H+2m_i-I_i+|W\setminus R|+q_i+|R_i|.
$$
In fact the positive terms at $i$ are its crossing degree in $H$ and two for each newly monochromatic packed triangle. These use distinct points of $W$. Each such point in $R$ is counted by $q_i$ or $|R_i|$. All opened triangles must be included in these counts.

Consequently at least two centers satisfy this estimate with $|R_i|$ replaced by one, and at least one with zero. For example, if every point in $W$ has at least three neighbors in $U$ and every point in $R$ sees all of $U$, then all $q_i$ vanish. When $|P|=r$, $c_H+2m_i\le r-4$ at all three centers and all $q_i$ vanish, at most four exceptional points in $W\setminus R$ suffice for $b(J)\le 2r$. This is a sufficient condition. Density alone has not been shown to guarantee it.

The separate [cut deficit argument](INTERSECTION-DEFICIT.md) works even when some bases have no colors.
