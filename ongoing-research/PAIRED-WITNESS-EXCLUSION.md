# Closing the paired-witness case at 51

Use the order-19 cut at $X=51$ in the [paired-witness argument](PAIRED-WITNESSES.md). We show that $B$ has no paired witnesses at all. That argument leaves only a center $a$ and its opposite leaf $y$. The partner triangle uses $ay$ as its base, so $ay$ is packed. Write $p=d_H(a,V)$, $I_i=d_H(i,C\cup K)$ for $i\in C$, and $I_B=e_H(B,V)$. The partner gives
$$
 I_B\le\delta(y)-p.                                                \tag{1}
$$
Both witnesses see all of $B$ in $F$, so $I_a\le g$. The center $a$ can have internal neighbors only in $U$, since all its center-leaf pairs are packed. Every center has internal degree at most two. Apart from the exception $(u,\ell,g,d)=(4,0,0,5)$, $K$ and $V$ are independent in $F$, so the internal cost is $I_B+\sum_{i\in C}I_i=7$. In that exception the leaves can contribute additional edges, but none can touch $y$.

We will use three further observations.

1. If $\ell\le1$, a center $i$ touching a complete row of $U$ has
   $$
   1+I_i\le 3-d_H(i,B).
   \tag{2}
   $$
   Indeed, each marked column must be paired in a packed triangle with a point of $B$, since the column and any other column share at least two neighbors in $U$. The edge from $i$ to the marked column has the complete row as its witness, so a pair of columns would violate the two-side rule. Distinct marked columns use distinct points of $B$ outside $N_H(i)$. The [switch bound](HALL-SWITCH.md) gives at least $1+I_i$ marked columns. In particular $a$ cannot touch a complete row, since it has two neighbors in $B$.
2. When $p=0$, any column $w$ with at least three contacts missing $y$ must witness a pair opposite $a$. Its contacts all lie in the union of $abx$ and $caz$, and each of those two triples would contribute at most one contact if there were no such witness. The exchange gives $d_H(a)\ge u+1-l_w$, where $l_w$ counts the missing neighbors of $w$ in $U$. For four contacts it gives $d_H(a)\ge u+2-l_w$.
3. If a row $t$ sees all three centers, it witnesses the center sides of all three intersecting triangles. Every column with at least three contacts then sees exactly the three leaves. In fact any nonregular three-contact column containing a center and a leaf incident to it would witness a different side. A column containing two centers must avoid a third center by the exact common-neighbor rule for partners, and every leaf is incident to at least one of those two centers. These restrictions exclude four contacts as well.

The proof below specializes the observations to the budget $\ell+d+g=u+1$, $u=3,4$, and $v=10-u$ along with those observations.

## No unused contact budget at $B$

Suppose $g=0$. Then $I_a=0$ and $d_H(a)=2+p$. Every other first-side point sees $B$. If $\ell\ge2$, we have $d\le3$ and $I_B\ge3$. With no repeated witness, (1) and $\delta(y)\le d$ imply $d=3$ and $p=0$. But observation 2 excludes every column with at least three contacts missing $y$ since $u+1-\ell=d=3>2$. There are at most $d-1$ short columns, a contradiction.

In the repeated-witness case $\ell=u,d=1$ and $\delta(y)\le3$. We again need $\delta(y)\ge3$ and $p=0$. At least two of the columns missing $y$ must have three contacts, since there is only one with four. By observation 2 each would miss at least $u-1$ points in $U$. This would use more than the $u$ available misses.

If $\ell=1$, both other centers can have internal degree two only if both touch the unique incomplete row $t$, by (2). Then $t$ sees these two centers and a point of $B$, and its degree is at least $v+2$. It witnesses the side opposite $y$ in $bcy$, so $d_H(y)\ge v$ and $\delta(y)\le2$. This contradicts $I_B\ge3$. Thus the center total is at most three, requiring $I_B\ge4$. The bound $\delta(y)\le d\le4$ forces $d=4$ and $p=0$, so observation 2 again requires every column missing $y$ to be short. There are at most three.

For $\ell=0$, (2) bounds the other two centers by one each. Even in the exception the leaves can contribute at most one edge, between $x,z$, since $y$ sees all of $B$ in $F$. If $d\le4$, the leaves are independent and $I_B\ge5$ is impossible. If $d=5$, we need $I_B\ge4$ and hence $p\le1$. Thus $d_H(a)\le3$. Any column missing both $a$ and $y$ must be short by the energy argument of observation 2, which applies to each such column separately. We need at least four short columns. Then there is a four-contact column, since otherwise the total shortage is $d-2=3$. The four-contact column must see $a$, as otherwise it witnesses an opposite pair and forces degree at least $u+2$. Thus $p=1$ and $\delta(y)\ge5$. The four-contact column must miss $y$, since no other column with at least three contacts can miss $y$. Its four positions include $a$, miss $y$, and contain a full triple through $a$ by inspection of the remaining two centers and two leaves. This again forces degree at least $u+2$. We have exhausted $g=0$.

## Positive unused contact budget

Here $K,V$ are independent. If $g\ge3$, then $\ell+d\le2$. Every pair of possible internal neighbors of a center misses at most two columns together by the leaf bound and the row budget. The switch bound gives $I_i\le1$, and $I_B\le d\le2$. This is too few.

If $g=2$, then $\ell\le2$. The center $a$ cannot have two internal neighbors in $U$, since they would miss at most two columns together. Thus $I_a\le1$. If $d=1$, we get cost at most $1+2+2+1=6$. If $\ell=1$ and $d=2$, we need $I_B=2$ and $p=0$. Then $d_H(a)\le3$ and $u=4$. Observation 2 forces all columns missing $y$ to be short, with at most $d-1=1$. Finally if $\ell=0$ then $I_a=0$ by (2), so we need $I_B\ge3$. This forces $d=3,p=0$ and gives the same contradiction.

It remains to take $g=1$. If $d=1$, the bound $I_a\le1$ gives cost at most six. If $\ell=2$ and $d=2$, we must have $u=4$ and need $I_B=2,p=0$. The degree of $a$ is at most three. A four-contact column would force degree at least $u+2-\ell=4$ at $a$, so there is none. The two columns missing $y$ each have three contacts and each must miss at least two points of $U$ by observation 2. This exceeds the two misses available.

If $\ell=1$, then $d\le3$. The possibility $I_B\ge3$ would require $d=3,p=0$ and $u=4$, with at most two short columns available to miss $y$ by observation 2. Thus we need $I_B=2$ and the center total five. In particular $I_a=1$ and the other centers both have degree two internally. By (2), $a$ touches the unique incomplete row $t$. This row must be the unique point missing $B$, since $a$ is a partner witness. Both other centers therefore see $B$, and each must touch the same row $t$ by (2). Observation 3 makes every large column regular. Then at most $d-2\le1$ columns miss $y$.

If $\ell=0$, equation (2) gives $I_a=0$. At most one of the other centers can miss $B$, so their combined internal degree is at most three by (2) and the bound of two per center. This forces $I_B\ge4$, so $d=4,p=0$ and observation 2 again requires every column missing $y$ to be short. There are at most three. This covers every possible positive $g$. $\square$

The exclusion covers all paired witnesses of the opposite triangle in this cut. A full witness among $C\cup L$, or fewer than two extra contacts arriving at $B$ from the first side, can still occur under the restrictions proved here.
