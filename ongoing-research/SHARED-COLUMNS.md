# A crossing bound from simultaneous releases and degree rigidity

Choose a maximum packing minimizing the sum of squared unused degrees. Use the notation of the [spread lemma](COLUMN-SPREAD.md). Assume the same four monochromatic triangles, an optimal cut of $J$, and two crossing spokes per opening. Write
$$
 d=3v+2-e_H(A,V),\qquad T=\ell+d+g.
$$
Assume $u\ge3$, $v\ge5$, at most four contacts per column with $A$, and at most one four-contact column.

**Theorem.** If the internal cost in $H$ is at least seven, then
$$
 T\ge \min(4,u)+1,\qquad
 X\le uv+3v+u+9-\min(4,u).
 \tag{1}
$$
Here $X$ counts the crossing edges of $H$. The second formula follows by adding the three crossing counts. This is a restriction on a family of cuts at arbitrary orders.

Suppose instead that $T\le\min(4,u)$. Since $d\ge1$, any two columns share a point of $U$. Thus $V$ is independent in $F$ and two columns cannot witness pairs on the same remaining triangle. Indeed a repeated witness would have to form a partner pair with exactly the two endpoints as common unused neighbors.

Call a three-contact column regular if its contacts in $A$ are precisely $L$. Every other three-contact column witnesses a pair. A three-contact column witnessing exactly one triple among $abx,bcy,caz$ must see a center and its incident leaf. To see this, two centers together with a third position either give the full triple or witness another pair, and a single center together with two leaves sees at least one incident leaf. There can be at most two nonregular three-contact columns. Three would witness one triple each, allowing [three simultaneous replacements](INTERSECTION-SLOTS.md) at distinct columns and the addition of $abc$. Explicitly, replace each original triangle by the triangle on its incident center-leaf edge and its own column. Each replacement uses two unused edges, and all three center pairs are now free. With a four-contact column there is at most one such three-contact column, since the former witnesses at least two triples.

Put $S=\sum_{w\in V}(3-|N_H(w)\cap A|)_+$. There are at most $S$ short columns, those with fewer than three contacts. We have $d=1+S$ with a four-contact column and $d=2+S$ otherwise. In either case at most $2+S+\ell$ columns can fail to see all of $K$, and in the absence of a four-contact column this number is at most four. Hence $K$ is independent in $F$ in that case. There must be **at least three defective columns**. Otherwise $K$ is independent by the complete columns, and the proof of the [spread lemma](COLUMN-SPREAD.md) applies, since $m=u+3>\ell+g+2$ and $D=\ell+d-2+e_H(C,V)\le8-g<2(m-g)$ using the same bound of six center contacts under two defects.

## 1. What a witness forces

For a center $i$ write $p_i,q_i,h_i$ for its contacts in $V,B,U$, respectively, and $I_i$ for its internal degree. Only its opposite leaf can contribute beyond $h_i$. We use the [switch inequalities](HALL-SWITCH.md) repeatedly. If $h_i\ge2$, any two of these neighbors must collectively miss at least three distinct columns. Otherwise they share at least three and the switch inequality requires at least $1+I_i\ge3$ distinct misses. Thus $h_i\le1$ unless $\ell=3$, and even then $h_i\le2$, since among three neighbors two would have at most two misses in total. Also $p_i h_i\le\ell$ by triangle-freeness.

We claim
$$
 q_i+I_i\le 2+g+h_i \tag{2}
$$
when $i$ is missed by a column witnessing the opposite pair on one of its triples, or belongs to a triple fully seen by a column. Indeed, $q_i\le1$ is immediate. If $q_i=2$ and $g=0$, the center sees all of $B$ in $F$ by the partner rule, and all its possible internal neighbors see $B$. For $q_i=2,g\ge1$, use $I_i\le h_i+1$. If $q_i=3$, the other two positions of the witnessed triple must miss $B$, since a point of $B$ seeing either would witness an incompatible pair. All internal neighbors also miss $B$, and are distinct from those two positions. Hence $I_i+2\le g$.

For a **full triple** and $g\le1$ we have the sharper
$$
 q_i+I_i\le2+h_i. \tag{3}
$$
Indeed if $q_i=2$, the other two positions can see only the third point of $B$, and cannot both see it. This uses up at least one miss. Thus $g=1$, both extra contacts are spent on the first side and the center is a partner witness. Its internal neighbors would all have to miss $B$, impossible since the only miss is on the full triple.

Consider now a column $w$ with $j=3$ or $4$ contacts, witnessing a pair opposite a missed center $i$. Let $l$ count its misses in $U$ and $R=\ell-l$. In the following use $j=3$ only when there is no four-contact column. Since $d=5-j+S$ and $T\le u$, minimum energy gives
$$
 d_H(i)\ge u+j-l-2\ge3+S+g+R. \tag{4}
$$
At most one other three-contact column can see $i$, since it must witness a pair on the other triple through $i$. Thus $p_i\le1+S$. If $p_i>0$ then $h_i\le R$. If $p_i=0$, (2) and (4) require $h_i\ge1+S+R$. For $h_i=2$ we need misses in three distinct columns, so $R\ge2$, impossible. For $h_i=1$ we would have $S=R=0$, leaving at most two defective columns. Combining (2) and (4) now forces equality throughout. In particular
$$
 p_i=1+S,\quad h_i=R,\quad I_i=1+h_i.
 \tag{5}
$$
Indeed the bound for $q_i=3$ is strict in (2), and $q_i=2,g=0$ gives $I_i=0$. The other possibilities require the opposite leaf. In particular $i$ sees one other nonregular three-contact column and $S$ distinct short columns. If $S=0$, every miss outside $w$ is used by the $R$ internal neighbors at that one other column. This contradicts spread. Therefore $S\ge1$ whenever (5) applies.

## 2. Four contacts

Suppose $w$ sees four positions. Here $\ell+S+g\le3$. If it misses a center, it witnesses an opposite pair through that center, since the two triples through it contain all but one position of $A$.

If $w$ sees just one center, both missed centers would see the same other three-contact column and every short column by (5), repeating their pair. If $w$ sees two centers and witnesses all three triples, no other three-contact column can serve (5). In the remaining two-center case we can name its contacts $a,b,x,z$. The missed center $c$ must see every short column and the only other nonregular three-contact column. None can see $a$ as $acz$ is already witnessed. Thus $p_a=1$. The full triple $abx$ forces (4) at $a$ as well. Since $S\ge1$ we have $h_a\le1$, and (2) forces $S=1,R=0,h_a=1,I_a=2$. But the other nonregular three-contact column must see $y$, as its only available triple is $bcy$ and it must use a center-leaf pair. The opposite leaf $y$ and the internal neighbor in $U$ therefore share all but at most two columns, contrary to the switch inequalities.

Finally suppose $w$ sees $a,b,c,x$. All other three-contact columns are regular. Thus $S+R\ge2$ by spread. Choose $i$ among $a,b$ with $p_i\le1+\lfloor S/2\rfloor$, since no short column sees both. Here $h_i\le1$, as two neighbors in $U$ would both miss $w$ and need three distinct missed columns with only three misses available. Now (4) for the full triple and (2) imply
$$
 S+R\le1+\lfloor S/2\rfloor.
$$
With $S+R\ge2$ and $S\le3$, this leaves only $S=2,R=0$. Equality requires $p_i=2,h_i=1$, impossible since $\ell\le1$.

## 3. Three contacts

Now $\ell+S+g\le2$. There is at least one nonregular three-contact column by spread, so $\ell+S\ge1$, $g\le1$ and $h_i\le1$.

Suppose a three-contact column $w$ sees $a,x$ but misses $b$. Apply (5) at $b$. The second nonregular three-contact column $w'$ sees $b$ and must witness $bcy$. It cannot see $x$ or $a$ since $abx$ is taken. If it sees $b,y$ but misses $c$, then (5) forces $c$ to see every short column with $b$, repeating a witness on $bcy$. If it sees $b,c,z$, apply (5) at $a$ on $acz$, again impossible since no short column can see $a,b$. Thus $w'$ sees the full triple $bcy$.

The center $c$ sees no short column and hence $p_c\le2$. Its full witness at $w'$ requires degree at least $3+S+g+(\ell-l')$ with $l'$ misses at $w'$. If $p_c=1$, (3) requires $S=1,g=0,h_c=1,I_c=2$. The neighbor in $U$ misses $w'$ and $\ell\le1$. The opposite leaf $x$ sees $w$ and all regular columns, so these two internal neighbors miss at most two columns together, impossible. If $p_c=2$, then $h_c=0$ as $\ell\le1$. To reach degree four, (3) needs the opposite leaf or $q_c=2$ with $I_c=0$. The former is impossible since $w$ sees $c,x$ and the latter requires $g\ge1$, raising the required degree to five. This excludes every nonfull center-leaf witness.

Consequently each nonregular three-contact column sees either a full triple or all three centers. Suppose first that $w$ sees a full triple $abx$. At each $i=a,b$,
$$
 p_i+h_i\ge1+S+g+R
$$
by (3) and (4). In fact $h_i=0$. If $p_i\ge2$ and $h_i=1$, all available misses are used in two columns, $S=0$, and both columns are full witnesses, contradicting spread. If $p_i=1$ and $h_i=1$, then $S+g+R\le1$. Spread requires $S+R\ge1$. Hence equality holds and $I_i=2$ by (3) and its proof. Any other full witness avoids $i$ and therefore sees its opposite leaf. The internal neighbor in $U$ and the opposite leaf together miss at most $1+S+R\le2$ columns, again impossible.

Now $p_a+p_b\le3+S$, as there is at most one further full witness and no short column sees both. Thus $S+2g+2R\le1$, forcing $g=R=0$. Spread requires $S=1$ and another full witness. Applying the same reasoning to that witness gives $\ell=0$, as all misses would need to occur at both distinct columns. Each full witness needs both of its centers to have $p_i\ge2$. The common center cannot see the short column as both other centers need it and a short column sees at most two positions. All three centers therefore have $p_i=2$ and need degree at least four. Since $g=0$, a center cannot have $q_i=2$ on a full triple. All three opposite leaves are internal neighbors. Neither centers nor leaves can then use an extra contact at $B$, as a point using one sees all of $B$ in $F$. Hence both extras come from $U$. Every column sees all of $U$, so no internal edge at $B$ is possible. The internal cost is only three.

The only remaining nonregular column sees $a,b,c$. By spread $S+\ell=2$ and $g=0$. Every center has $I_i\le1$. Indeed an internal neighbor in $U$ must miss the all-center column, and this neighbor and the opposite leaf together miss at most $1+S+\ell-1=2$ columns. Thus at least four internal edges meet $B$. Both extras at $B$ are used on the first side. They cannot come solely from centers. A center seeing all of $B$ would share a point of $B$ with an incident leaf, witnessing a different pair on a triple whose center pair is already witnessed. Two partner centers would repeat a center pair twice besides the all-center witness. Thus some point of $K$ sees all of $B$ in $F$. It misses at most $\max(\ell,1+S)\le3$ columns. Every internal neighbor of $B$ must be one of those columns. No column can see two points of $B$, since the extras have already been spent. This gives at most three internal edges at $B$, a contradiction. $\square$

## Scope at order 19 and beyond

For the [order-19 branch](MINIMUM-ENERGY-CUT.md), $T=56-X-(u-4)^2$ with $u=3,4,5$ by [the size argument](TWO-HOLES.md). At $X=52$ the assumptions of (1) all hold. This eliminates the whole three-to-one distribution under the cost hypothesis at $e=101$. At $X=51$, $u=5$ gives $T=4$ and $v=5$. Hence (1) also excludes this size. This leaves only $u=3,4$ at $X=51$, with at least three defective columns.

For instance the same assumptions at any $u\ge4,v\ge5$ give $X\le uv+3v+u+5$, irrespective of the packing number. This excludes a family of cuts simultaneously. It does not imply that all counterexamples admit such a cut. In particular the other distributions and cuts of higher cost are outside this proof.
