# A full witness outside the three intersecting triangles

Keep the packing, cut, and notation of the [crossing inequality](SHARED-COLUMNS.md). In particular $H$ is the unused graph of a maximum packing minimizing the sum of squared unused degrees, and $B$ is the opposite monochromatic triangle. The following obstruction applies in every order.

**Lemma.** If a point $z$ of $C\cup K$ sees all of $B$ in $H$, write $\delta=v-d_H(z,V)$ and $I_B=e_H(B,V)$. Then
$$
 3(v+1-\delta)\le u+8-g+I_B\le u+8-g+\delta,
 \qquad 4\delta\ge3v-u-5+g. \tag{1}
$$
In particular no point of $U$ is a full witness if $4\ell<3v-u-5+g$.

Indeed $z$ witnesses all three sides of $B$, so each point of $B$ has degree at least $d_H(z)-2\ge v+1-\delta$ by the [energy exchange](MINIMUM-ENERGY-CUT.md). Every column meeting $B$ misses $z$ by triangle-freeness, and no column can meet $B$ twice since $z$ has used both extra contacts. Summing the degrees proves (1).

**Boundary theorem.** At order 19 in the surviving $X=51$ branch no point of $U$ sees all of $B$ in $H$.

## The two tight budgets

Suppose such a $z\in U$ exists. We have $u=3,4$, $v=10-u$, $\ell+d+g=u+1$ and $d\ge1$. Thus $\delta\le\ell\le u-g$. At $u=3$ inequality (1) requires $\delta\ge4$. At $u=4$ it requires $4\delta\ge12+g$, so $g=0$ and $\delta=3$ or $4$. Now every point of $C\cup K$ other than $z$ sees exactly one point of $B$. In particular $z$ has no internal neighbor.

There is at most one miss between $U\setminus\{z\}$ and the six columns. Any two columns therefore share at least two neighbors in $U$. As in the [simultaneous release proof](SHARED-COLUMNS.md), no pair of columns can witness the same remaining triple. If $d=1$, there is one four-contact column and at most one other nonregular column. If $d=2$, there are either at most two nonregular three-contact columns or one four-contact column, at most one nonregular three-contact column, and one short column. In all cases at least three columns see all leaves. Thus $K\setminus\{z\}$ is independent by common neighbors, as is $V$. It follows that
$$
 \sum_{i\in C} I_i+I_B=7.
$$

## A center touching the nearly complete rows

Suppose a center $i$ sees $y_0\in U$ internally. Thus $y_0\ne z$. Every marked column $w$ at $i$ seen by $y_0$ must be paired in a packed triangle $iwb'$ with $b'\in B$. Indeed $iw$ has witness $y_0$, so it cannot be unused. Pairing it with another column would give two witnesses on the column pair and a witness on a different side. This violates the [two-side rule](OPENING-TOGETHER.md). In particular
$$
 d_H(b')\ge d_H(y_0)-2\ge d_H(y_0,V)
$$
since $y_0$ also sees $i$ and a point of $B$. Distinct such columns use distinct $b'$. By the [switch bound](HALL-SWITCH.md) at least $4+I_i-3=1+I_i$ columns are marked at $i$.

For $\delta=3$ equality holds throughout (1). Every point of $B$ has degree four. But $y_0$ sees at least five columns and misses at most one of the marked columns. Thus even one internal center contact with $U$ is impossible. Only the three opposite leaves and at most three edges at $B$ remain, fewer than seven.

## Four misses

For $\delta=4$ we have $\ell=4,d=1$. All three rows of $U\setminus\{z\}$ are complete. A center touching one of these rows has at most two marked columns, since its own unused neighbor in $B$ is unavailable for a packed pair. Hence $I_i\le1$ for every center, including those touching only their opposite leaf. We need $I_B=4$ and all three centers active. The four-contact column sees both ends of at least one of the three opposite center-leaf pairs. Thus at least one center $i$ has its internal edge to a complete row $y_0$.

Write $b_3$ for the neighbor of $i$ in $B$. The two marked columns use the other two points $b_1,b_2$ and force degrees at least six there. Neither $b_1$ nor $b_2$ can see another complete row besides $y_0$. Such a row would separately witness the side joining that point of $B$ to its paired column. Thus $b_3$ sees $i,z$ and both remaining complete rows. Since the degree sum on $B$ is $12+4=16$, its degree is exactly four. In particular $y_0$ sees $b_1$ or $b_2$.

Now $b_3$ and the point seeing $y_0$ both see a complete row and have no internal neighbor in $V$. The remaining point of $B$ must see four columns internally. They share three complete rows, so any marked point in $K$ must miss at least three of these four columns by the switch obstruction. Only $z$ can do so, as each leaf misses at most two columns. Together with $C$ this allows at most four marked points, whereas six are required. This contradiction proves the boundary theorem. $\square$

The theorem excludes a full witness in $U$ only. It does not require a full witness to exist. Partner witnesses and unused extra contacts remain possible.
