# A forced cut for every two-edge matching

**Proposition.** Let $J$ have order 19, 112 edges, minimum degree
eight and triangle packing number 19. Suppose every bipartition
has at least 39 internal edges. At every degree-eight vertex $v$,
write $X=N(v)$ and $Y=V(J)-X-\{v\}$. Then every matching of size
two in $J[X]$ forces a cut of $J-v$ with at least 68 crossing
edges in which its four endpoints lie together and the other
four vertices of $X$ lie opposite them. At least four edges
of the link cross between the two groups. Moreover **the edges
of $J[X]$ cannot all lie on five vertices**.

The [earlier neighborhood theorem](ORDER19-TWO-TRIANGLES.md) gives
matching number two and at least seven edges on $X$. We also use
the [exclusion at minimum degree four](ORDER19-CLOSURE.md#minimum-degree-four-at-packing-number-17)
at $(r,e)=(17,106)$, from the earlier order-18 test.

## The four exposed vertices

Fix any matching $M$ of size two in $X$. Call its four endpoints
$A$ and the other four vertices $R$. Let $H=J-v-M$. Restore $v$
with just the four spokes into $R$, obtaining $F$. Since $R$ is
independent, $F$ has packing number at most 17. Indeed every packing
in $F$ avoids $v$ and extends in $J$ by both reserved triangles.
Also $F$ has 106 edges and minimum degree four, as all old vertices
have degree at least six. It has a cut of cost at most 34. At
packing number 17 this is the cited exclusion. At smaller packing
number the [order-18 theorem](ORDER18.md) on $H$ gives cost at most
32 before restoring the four spokes.

Restrict that cut to $H$. Let $j$ count crossing edges of $M$,
let $i$ count vertices of $X$ on the first side, and let $m$
be the smaller side count on $R$. Restoring all of $J$ from $H$
and placing $v$ on its cheaper side gives
$$
39\le 34-m+2-j+4-|i-4|.
$$
The sum $m+j+|i-4|$ is even. Indeed $j$ has the parity of the
first side count on $A$ and $m$ has that of the count on $R$.
Hence all three terms vanish. The cut separates $A$ from $R$,
and the 102 edges of $H$ include at least 68 crossing edges.
Restoring the matching does not change that count.

More generally, with four exposed vertices and any number $p$ of
matched pairs, if $p$ is even, the same three terms with
$|i-(p+2)|$ in place of $|i-4|$ have even sum. Thus a budget of
one again forces a balanced split with all exposed vertices on
one side and each pair together. Only at $p=2$ does this put
all matched vertices opposite the exposed ones by size alone.

## A narrow range of possible cuts

Write $t=e(A,R)$. Let $U$ be the vertices of $Y$ opposite $A$,
and $V=Y-U$. Put $u=|U|$. Let $f$ count missing edges between
$A,U$, between $R,V$, and between $U,V$ combined. The forced cut has
$$
C=t+40+25-(u-5)^2-f\ge68,\qquad
(u-5)^2+f\le t-3. \tag{1}
$$
In particular $t\ge3$. Every cut of $J-v$ with $i$ vertices of
$X$ on its first side crosses at most $69-|i-4|$ edges. Indeed
placing $v$ can add $4+|i-4|$ crossings and the ceiling in $J$
is 73. Consequently switching any one member of $A$ in the
forced cut must lose at least $C-68$ crossings.

## Three crossing edges cannot suffice

Suppose $t=3$. Then $u=5$, $f=0$, and $C=68$. There is an
isolate $q$ of the link in $R$ since $R$ is independent. The
four vertices in $A$ span between four and six edges. At least
two have degree at least two there, since otherwise the degree
sum would be at most six. Choose one such vertex $x$ with at
most one neighbor in $R$. Set $j'=d_A(x)$, $b'=d_R(x)$,
$l=d_V(x)$, and $p=j'+b'$. Switching $x$ gives
$l\le5-j'+b'$. Its degree in $J$ is $6+p+l$.

Suppose first that $U$ spans an edge. In the link at $x$, match
$v$ to the neighbor in $R$ if present, and otherwise to one of
the neighbors in $A$. There are $p-1+l$ other neighbors outside
$U$, all complete to $U$. If their number is at most three, use
the edge of $U$ and match all of them to unused vertices of $U$.
If the number is four or five, match them directly into $U$.
If it is six, match five of them. Larger numbers cannot occur
since $p-1+l\le4+2b'$. The only value for which the number of
pairs may fall short of a full matching is $p-1+l=1$, when the
degree is eight and the three pairs already contradict the
[three-pair bound](ORDER19-THREE-PAIRS.md). For clarity, as
$p-1+l$ runs from one to six the degree runs from eight to
thirteen and the matching sizes are $3,4,5,5,6,6$.

Thus $U$ is independent. Since $e(X)\le9$, the cut around $X$
requires $e(V)\ge39-9-25=5$. The isolate $q$ sees $v$, all five
vertices in $V$, and $h$ in $U$ for $2\le h\le5$. For $h=2,3$,
use one edge of $V$ and $h$ pairs from $U$ into the remaining three
vertices of $V$. This gives three pairs at degree eight or four
at degree nine. For $h=5$ the five cross pairs are full. For
$h=4$ the nine neighbors in $Y$ span at least $20+5=25$ edges.
Deleting a vertex of $V$ leaves a complete bipartite spanning
subgraph with four vertices on each side. Deleting a vertex of
$U$ permits one edge of $V$ and three crossing pairs. The
[nine-vertex lemma](ORDER19-TWO-TRIANGLES.md#finding-the-configuration-on-nine-vertices)
therefore gives the forbidden six-triangle reservation at degree
ten. This proves $t\ge4$ for every matching.

## Excluding support on five vertices

Suppose a five-set $S\subset X$ supports all edges in $X$.
It misses at most three pairs. Take a vertex $b$ of least degree
in $S$. The other four vertices have a perfect matching, since
they span at least $z-\lfloor 2z/5\rfloor\ge5$ edges for
$7\le z=e(S)\le10$. With this matching, $t=d_S(b)\ge4$ by
the preceding argument. Thus $S$ is complete.

Expose any $b$. Now $t=4$, and (1) allows
$u=4,5,6$ with at most one missing edge in the three rectangles,
and none if $u\ne5$. Choose $x\in A$ seeing all of $U$.
The other three members of $A$ form a triangle.

Let $l=d_V(x)$. Switching $x$ gains two crossings in $X$, since
it sees three vertices of $A$ and one of $R$. Thus
$$
u-l\ge2+C-68. \tag{2}
$$
The degree of $x$ is $5+u+l$. In its link, pair $v$ with $b$.
The three remaining members of $A$ and the $l$ neighbors of $x$
in $V$ can be matched into $U$ up to the size of the smaller
part, since there is at most one missing contact and both parts
have size at least three. This gives
$$
1+\min(3+l,u)
$$
pairs. A full matching at any degree here is impossible by the
[order-18 reservation](ORDER19-NINE-NEIGHBORS.md), since the
degree is at most fifteen.

* If $u=4$, (2) gives $l\le2$, since $C=68$. For $l=0,1,2$
  the construction gives respectively four, five, five pairs,
  full in all three cases.
* If $u=5$, we have $l\le3$. For $l=1,2,3$ the construction
  gives five, six, six pairs, again full. At $l=0$ the degree
  is ten. Name the three other members of $A$ by $a,c,d$ with
  $ac,ad$ present. Use $vb$ and match $a,c,d$ into three distinct
  common neighbors in $U$, available since at most one contact
  is missing. With $c'$ the mate of $c$, use triangles $avc$
  and $adc'$. These meet at $a$, each meets three distinct
  pairs and together they meet all four. This contradicts the
  [six-triangle reservation](ORDER19-TWO-TRIANGLES.md#a-cut-extension-with-six-reserved-triangles).
* If $u=6$, then $S$ is complete and $f=0$. Here $l\le4$.
  For $l=2,3,4$ there are six, seven, seven pairs, respectively,
  all full. Thus $l\le1$ for every $x\in A$.

The last case would have to occur for **every** choice of the
exposed $b$ of the complete five-set. Each $x\in S$ therefore
misses at least three members of $Y$, by choosing $b\ne x$.
On exposing $b$, all its misses lie in $U$, whereas all misses of
the other four lie in $V$, since $f=0$. The five miss sets are
pairwise disjoint, requiring at least fifteen vertices in $Y$.
There are only ten. This proves the proposition.

At 112 edges the [three link descriptions](ORDER19-THREE-CLIQUE-LINK.md#the-denser-links-at-degree-eight)
are therefore reduced to two. Either deleting one vertex leaves
all edges on a triple, or two vertices cover all edges. These
descriptions can overlap. Neither the 111-edge case nor the
whole minimum-degree-eight profile is claimed here.
