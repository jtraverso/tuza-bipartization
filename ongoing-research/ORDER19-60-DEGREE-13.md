# The last degree sequence at 60 edges

Let $J$ have order 19, 100 edges, and triangle packing number 14. Among its maximum packings, minimize the sum of squared degrees of the unused graph $H$. Among the minimizers choose a packing $P$ with the largest number of strong triangles, where a triangle is strong if one of its sides has at least three witnesses in $H$.

Use the [compatible single opening](ORDER19-JOINT-OPENINGS.md#consequences-for-the-high-cost-checks) on base $xy$ at apex $c$, and let $F=H+\{cx,cy\}$. In this configuration every untouched side has at most one witness in $H$, with one possible exception. In that exception the only two original doubles are weak, their bases are the two opposite sides of a full unused rectangle, and the other base is the pair $W=N_H(x)\cap N_H(y)$. The untouched triples satisfy the two-side rule in $F$.

**Claim.** If $b(F)\ge8$, some edge of $F$ has endpoint degree sum at least 14.

By the [previous degree argument](ORDER19-OPENING-BRIDGE.md#the-degree-sum-13-branch-of-a-60-edge-enlargement), it remains to exclude the degree sequence with seven sevens, eleven sixes, and one five. Let $S$ be the seven degree-seven vertices and $t$ the unique degree-five vertex, with degrees measured in $F$. The set $S$ is independent. The cut separating it crosses 49 edges. Moving any degree-six vertex with fewer than two neighbors in $S$ increases the crossing count above 52, contrary to $b(F)\ge8$. In particular any degree-six apex has at least two high neighbors. The apex cannot be $t$, by the minimum-square witness bound from the previous argument.

An untouched triangle has degree sum at most 19. A full witness would bound that sum by $21-d_F(w)\le16$, whereas every triple here has sum at least 17. Thus every untouched triangle has witnesses on at most one side. When its degree sum is 18 and there are at most two witnesses, it dominates every outside vertex and has two witnesses on one side.

## Exchanging the opening at no cost

Suppose the original exception occurs, both members of $W$ have degree six in $F$, $d_F(c)=6$, and an untouched triangle at $c$ has degree sum 19. Its three-witness side has the form $cv$, with $v\in W$. The two extra witnesses are $x,y$. Let $u$ be the other member of $W$. Replace $cxy$ by $uxy$. The leave loses $ux,uy$ and gains $cx,cy$, so the unused degrees of $c,u$ are interchanged from $4,6$ to $6,4$. This preserves the minimum square sum. The side $cv$ now has the witnesses $x,y$ and its original witness in the new leave. All three spokes pairs survive since the removed edges are incident to $u$, and the original witness was neither $x$ nor $y$. The original rectangle configuration had zero strong triangles. The replacement creates a strong triangle, contrary to the tie-break in the choice of $P$.

## Bounds on untouched triangles

There is at most one untouched triangle disjoint from $c,x,y,t$, since its degree sum is at least 18 and it can only contain the exceptional original double. More generally an untouched triangle avoiding $c,x,y$ either uses that exceptional base or consists of $t$ and two degree-six vertices. In the latter case its degree sum is 17, it has exactly one witness, and it dominates all outside vertices. No spoke of the opening touches its three vertices.

When $t$ is distinct from $c,x,y$, at most one of these last triangles can occur. Suppose two occurred, and let $L_1,L_2$ be their two pairs of degree-six partners. Both pairs dominate one another and there is an unused matching between them. Each point outside the pairs and the closed neighborhood of $t$ meets both pairs. If there is a third unused edge between the pairs, triangle-freeness forces all nine such points to see the same two endpoints, contradicting maximum degree seven. Thus the edges between the pairs form exactly a matching. No pair has a common neighbor in the other pair. A common unused neighbor anywhere else would allow two new triangles through $t$ on the matching, plus a third on the witnessed old base. So each pair has exactly one contact from $N_F(t)$, by tightness of its triple, and the nine exterior vertices have exactly two contacts each to the partners.

Set $N=N_F(t)$ and let $U$ be those nine exterior vertices. Counting the edges meeting $t$ or the partners leaves exactly $60-(5+2+2+18)=33$ edges in $F[U]$ and between $N$ and $U$. Write $h=|N\cap S|$. High vertices of $N$ need at least $6h-2$ edges into $U$. The $7-h$ high vertices of $U$ each have exactly two contacts with the partners and need five further edges in the counted graph. These two demands are edge-disjoint because $S$ is independent. Hence $33\ge 33+h$, forcing $h=0$. Moving $t$ into $S$ would then give a cut crossing 54 edges.

Let $w=|W|\ge2$. Any untouched triangle through $x$ or $y$ avoids the other two opening vertices. Among the triangles through each endpoint, call those avoiding $t$ the regular triangles. All their vertices have degree six, their degree sum is 18, and they dominate every outside vertex. They have two witnesses on a side containing their base endpoint, one witness being $c$. Their side opposite that endpoint cannot gain a witness, and no original exceptional side can be used through an endpoint because both members of $W$ see it in $H$. Thus each regular triangle uses a distinct degree-six partner in $N_H(c)$. Each also uses a distinct partner adjacent in $F$ to the other base endpoint and nonadjacent to its own endpoint, by domination. This bounds their number at $x$ by $d_F(y)-1-w$, and symmetrically at $y$. The subtraction accounts for the common neighbor $c$ and the $w$ neighbors of $W$.

Write $k_x,k_y$ for the numbers of regular triangles at $x,y$. If $U_x,U_y$ are their partner sets, no triangle at one endpoint can use two partners of the other. The other endpoint would have no neighbor on it. In particular
$$
  2(k_x+k_y)-\min(k_x,k_y)\le |U_x\cup U_y|.
$$
Write $C$ for the number of untouched triangles at $c$. When $d_F(c)=6$, put $s=|N_F(c)\cap S|\ge2$. There are twelve nonneighbors of $c$ besides $c$ itself, so $C\le6$. Each triangle at $c$ uses at most one high partner. Any such triangle avoiding $t$ must use a degree-six partner in $W$, by its degree sum of 19. There are at most $w$ such triangles.

## When the degree-five vertex is outside the opening

Suppose $t\notin\{x,y\}$. At most two further triangles through $x,y$ use $t$, and at most two triangles avoid $c,x,y$ altogether. The latter bound drops to one when there is no original exception.

If $c$ has degree seven, both endpoints have degree six, and among the nine other degree-six vertices there are at most five nonneighbors of $c$. If $c$ sees $t$, it can use only degree-six partners in untouched triangles, giving $C\le2$. If $c$ misses $t$, it has only four available degree-six partners, so $C\le3$. The overlap bound gives $k_x+k_y\le6$. To reach thirteen triangles requires $C=3$, both triangles with $t$ at the endpoints, and the original exceptional triangle avoiding $c,x,y$. The triangle through $c$ and $t$ must use a high partner $v$, since the other two use up all four available degree-six partners. Its degree sum is 19. The three-witness side must be $ct$ or $cv$. The first would put $t$ in $W$, although $xt,yt$ are packed. The second puts $v$ on the exceptional base. Its triangle then needs $t$ to keep its degree sum at most 18, repeating the edge $tv$.

Now let $d_F(c)=6$ and let $a$ count the high vertices among $x,y$. Write $\eta$ for the indicator of $ct\in E(F)$. There are $4-s+a-\eta$ degree-six vertices in $N_H(c)$ and $4+s+\eta$ degree-six nonneighbors of $c$ outside the opening. At most $1-\eta$ triangles at $c$ can use $t$, and at most $w$ can use a high partner without $t$. Thus
$$
 2C\le 6+s+w-\eta .
$$
If $a=2$ there are no regular endpoint triangles, so thirteen is impossible. If $a=1$, there are at most $5-s-\eta$ regular triangles in total. To reach thirteen needs at least three, since $C\le6$. This forces $s=2,\eta=0$, $C=6$, and two triangles avoiding all three opening vertices. The exception must occur, so $w=2$, contradicting $2C\le10$.

If $a=0$, there are at most $2(4-s-\eta)$ regular endpoint triangles. Reaching thirteen forces $s=2,\eta=0$. If $w\ge3$, there is no exception and hence $C=6$ is necessary. The bound on $2C$ then gives $w\ge4$, leaving at most two regular endpoint triangles by the bound $d_F(y)-1-w=d_F(x)-1-w=5-w$. This is too few. We must have $w=2$, $C=5$, and a triangle with $t$ at each of $x,y$. The latter implies $t\notin W$, so both members of $W$ have degree six. The five triangles at $c$ use at least three high partners since there are only six available degree-six partners and one degree-five vertex. At least one high partner occurs without $t$. Its triangle has sum 19, and the minimum-square exchange above applies.

## When the degree-five vertex is a base endpoint

Finally let $t=x$. The triangles through $x$ number at most six because $xy$ is withheld. The triangles through $y$ are all regular, number at most $4-w\le2$, and are absent if $y$ is high. At most one triangle avoids $c,x,y$, and it requires the exception. If $c$ has degree seven it uses only degree-six partners, at most five of which are available outside the opening after excluding the five neighbors in $N_H(c)$. Thus $C\le2$ in that case.

Let $d_F(c)=6$. There are $5+s$ available degree-six partners for $c$, and $2C\le5+s+w$, because every high partner requires a distinct degree-six vertex of $W$. If $y$ is high, reaching thirteen needs $C=6$ and the exception. Some partner at $c$ must be high, since at most ten degree-six partners are available. If $y$ has degree six, it has at most $\min(4-w,4-s)$ regular triangles. If $w\ge3$, reaching thirteen needs $C=6$, $w=3$, and one triangle at $y$. But $12\le5+s+3$ gives $s\ge4$, leaving no triangle at $y$. Thus $w=2$ and the exception is required. Here $s=2,3,4$ requires at least $4,5,6$ triangles at $c$, respectively, in each case more than $(5+s)/2$. Again some partner at $c$ is high. Both members of $W$ have degree six by the minimum-square bound, since the unique degree-five vertex is $x$. The exchange now applies in both cases. This proves the claim.

This closes the degree-sum-13 branch for the stated choice of maximum packing. The degree-sum-at-least-14 branch at 60 edges still needs its own check.
