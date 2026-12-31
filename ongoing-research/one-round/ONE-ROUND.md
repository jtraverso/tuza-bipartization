# Open at six, classify at three

Keep the notation of [linked stages](../linked-stages/LINKED-STAGES.md), of the
[chain of stages](../linked-stages/STAGE-CHAIN.md) and of the [requests](../DESCENSO128.md#1-requests).
So far the triangles of a maximum packing are opened in rounds at thresholds
12, 6 and 3, and the stages of a certificate are the graphs between the rounds.
Two changes give a second set of necessary conditions for the same packing.

- The first round at threshold 12 is not needed. The six requests of the last round only need one earlier round at threshold 6.
- A stage whose free graph is the initial leave uses no opening at all. It only needs a classification of the packed
  triangles by their witnesses, and any threshold is allowed there. We take three, the least possible one.

## The openings

Let $F_0$ be the leave of a maximum packing of $J$, with $r$ triangles (*pieces*). A witness of a side of a
piece is a common neighbor of its ends in the free graph. A piece with two witnesses on a side in $F_0$ has no witness
on another side, since otherwise it could be replaced by two triangles.

Open first, at once, every piece with a side that has at least six witnesses in $F_0$. Let $F'$ be the
new free graph. Then open every other piece with a side that has at least three witnesses in $F'$. Let $u$ be the number of opened pieces and $F_u$ the last free graph.

By [Hicks, Lemma 4.2](https://hexagonmath.org/pdf/2612.03200v1#page=11) with $s=6$, any six edges of $F'$ can be avoided by a maximum packing that keeps the
pieces not opened in the first round. This is the only property of the round at threshold 6 used in the
previous proofs for $F_v$: it gives the coincidence of witnesses in $F'$, the absence of triangles in $F'$ and $F_u$, and the
[auxiliary graph](../linked-stages/MOVEMENT.md) with its bounds for the number of witnesses. 

**Four edges of a path.** The four edges of a simple path in $F_u$ can also be avoided. This is the last property used by the previous proofs.
It gives the coincidence of witnesses in $F_u$: if two sides of a never opened piece have different witnesses, the four edges that join them to the sides form a simple path, and the piece could be replaced by two triangles.
The proof is the one of [Hicks, Sections 7 and 8](https://hexagonmath.org/pdf/2612.03200v1#page=37) with singleton classes. There $S$ is the free graph before the round at threshold six and $F$ is the one after it. The four edges
give at most eight requests in $F$, and Sections 8.3–8.5 with the list lemma of Section 7 choose witnesses in $S$ for the touched pieces. They only use that $S$ has no triangle and that every list has
at least six witnesses in $S$. The round at threshold twelve comes later, in Sections 6.3 and 8.6, only to avoid the at most sixteen edges of $S$ that are left. Here $S=F_0$, whose edges are all free, so nothing is left to avoid.

## The numbers of a history

Every witness in $F_0$ is a witness in $F'$. Define

- $t$, the number of pieces with a side that has at least twelve witnesses in $F_0$,
- $v$, the number of pieces with a side that has at least three witnesses in $F_0$,
- $d$, the number of pieces among them whose sides all have at most five.

All the $v$ pieces are opened, $v-d$ of them in the first round. Hence $t\le v\le u$ and $0\le d\le v-t$.
Let $J_t$, $J_v$, $J_u$ be $J$ without the sides with many witnesses (*locks*) of the $t$, the $v$ and the $u$ pieces.

Let $\omega$ be the number of witnesses in $F'$ of the $r-u$ pieces never opened. The bounds $\omega\le W(u)$ are the previous ones. Count now witnesses in $F_0$.

- The never opened pieces have at most $\omega$.
- Each of the $u-v$ opened pieces that are not among the $v$ has at most two. All of them are on its lock,
  because in $F'$ it has at least three witnesses there and none elsewhere.
- Each of the $d$ pieces has at most five, and each of the other $v-t-d$ at most eleven.

So the pieces that keep their three sides in $J_v$ have at most $\omega+2(u-v)$ witnesses in $F_0$, and
those that keep them in $J_t$ have at most
$$
 \omega+2(u-v)+11(v-t)-6d .
 \tag{1}
$$

## The stages

| Stage | Free graph | Graph | Openings in the free graph | Threshold | Witnesses of the intact pieces |
|---|---|---|---:|---:|---|
| 0 | $F_u$ | $J_u$ | $u$ | | not counted |
| 1 | $F'$ | $J_u$ | $v-d$ | 3 | $\omega$ |
| 2 | $F_0$ | $J_v$ | 0 | 3 | $\omega+2(u-v)$ |
| 3 | $F_0$ | $J_t$ | 0 | 12 | $\omega+2(u-v)+11(v-t)-6d$ |
| 4 | $F_u$ | $J_t$ | $u$ | | |
| 5 | $F_u\cup(J_t\setminus J_u)$ | | $u$ | | |

At stages 1, 2 and 3 an intact piece has fewer witnesses on each side than the threshold, and the lock of a removed one has at least that many. The prices of the
pieces are valid under these two conditions and the coincidence of witnesses, which holds in $F_0$ and in $F'$. Stage 0 has the prices of the previous scheme, which use the coincidence of witnesses in $F_u$.

The chain is
$$
 (F_0,J_t)\to(F_0,J_v)\to(F',J_u)\to(F_u,J_u),\qquad (F_0,J_t)\to(F_u,J_t)\to(F_u,J_u).
$$
In the first step the free graph is the same. Packed edges only become absent, so its price has to be monotone only for the
recolorings from packed to absent. The other steps allow the same recolorings as before. The initial packing is chosen as in
[SWAPS.md](../linked-stages/SWAPS.md), the [seven-vertex densities](../linked-stages/SEVEN.md) are tied to $J_t$ as before, and
the combined inequality is the one of STAGE-CHAIN.md with these parameters.

For fixed $(t,v,u)$ the number $d$ enters at stage 1, through the $m-2r+2(v-d)$ edges of $F'$, and in (1). A history is excluded when some certificate fails for
each $d$ from 0 to $v-t$. Different values of $d$ may use different certificates.

## Using both schemes

The initial packing and the number $t$ are the same in both schemes. Write $(t,v',u')$ for the history of
the previous scheme, whose rounds are at thresholds 12, 6 and 3. Write $F_t\subseteq F_{v'}\subseteq F_{u'}$ for its free graphs.

**Lemma.** $v-d\le v'$ and $u\le u'$.

**Proof.** Free edges are never removed, so witnesses are never lost. A piece with at least six witnesses in
$F_0$ has at least twelve there, and it is opened in the first round of the previous scheme, or it still has at least six in
$F_t$, and it is opened in the second round at the latest. So the first round of the new scheme only opens pieces that are open in $F_{v'}$, and
$F'\subseteq F_{v'}$. In the same way, a piece with at least three witnesses in $F'$ has them in $F_{v'}$, and the last round of the
previous scheme opens it if it was still closed. $\square$

Hence a case $(t,v,u,d)$ of the new scheme needs a history $(t,v',u')$ of the previous scheme with
$v'\ge v-d$ and $u'\ge u$ that its certificates did not exclude. If $v'=v-d$, both schemes open the same pieces before the last round, so $u'=u$. If the new certificates exclude all the cases that remain, the
profile is excluded. In particular every bound proved for $u'$ also holds for $u$.

This is what makes the new scheme practical. At order 47 the previous scheme leaves 126 profiles with 20,818 histories. By themselves
they would give 124,201,754 cases $(t,v,u,d)$, with values of $u$ up to 126, and some of the cases with $u$ near 70 have slack around zero. After the lemma
7,654,604 cases remain, all with $u\le65$.

## A smaller charge at stage 3 of the previous scheme

The comparison also gives information in the opposite direction. Let $(t,v,u,d)$ and $(t,v',u')$ be the numbers of the same packing in
the two schemes. Let $\omega'$ be the number of witnesses, before the last round of the previous scheme, of the $r-u'$ pieces that it never opens. Count in $F_0$
the witnesses of the other pieces that keep their sides in $J_t$. All of them are among the $u'$ pieces opened by the previous scheme. The $v-t$ pieces
with at least three witnesses in $F_0$ have at most $11(v-t)-6d$, and each of the other $u'-v$ has at most two. Hence stage 3 of the
previous scheme satisfies the sharper bound
$$
 \omega'+2(u'-v)+11(v-t)-6d
 \tag{2}
$$
in place of $\omega'+5(u'-v')+11(v'-t)$. The archived certificates can be evaluated again with (2). For each $(t,v,d)$ they exclude many
of the histories $(t,v',u')$, and a case only remains if some history with $v'\ge v-d$, $u'\ge u$ does. At order 47 the
7,654,604 cases become 289,979 without any new certificate.

New certificates of the previous scheme can also be optimized for the charge (2). Then a single one excludes thousands of histories, each with
its least value of the difference
$$
 \delta=3(u'-v)+6(v'-v+d)
$$
between the old charge and (2). A case is excluded by a certificate of the new scheme, or when the certificates of the previous scheme exclude every compatible history.

## The pieces with three or four witnesses

Let $x$ be the number of pieces whose largest number of witnesses on a side in $F_0$ is three or four. So $d-x$ pieces have exactly five. We
use different rounds for $x\ge X$ and for $x<X$. The packing, $t$, $v$ and $d$ are the same in both, so $X$ may depend on them. For each profile and each $(t,v,d)$ we take the largest $X\le d+1$ for which the
certificates exclude all the cases with $x<X$. So only the cases with $x\ge X$ have to be checked afterwards, and none if $X=d+1$.

**Large $x$.** The $x$ pieces have at most four witnesses, not five. If $x\ge X$, the bounds (1) and (2) can be lowered by $X$. Nothing else changes.

**Small $x$.** If $x<X$ open first the pieces with at least five witnesses on a side in $F_0$, and let $F''$ be the new free
graph. Then open every other piece with at least three witnesses in $F''$. Now $x$ of the $v$ pieces wait for the last round. The stages
are those of the table above with these changes.

- At stage 0 the pieces have no prices, only densities, squares and rooted cuts are used. The coincidence of witnesses in $F_u$ would need eight requests in $F''$.
- At stage 1 the free graph is $F''$, with $v-x$ openings, and the witnesses are bounded by Lemma 3 below.
- At stage 3 the bound is $\omega+2(u-v)+11(v-t)-6d-x$.

The number $u$ of this round is not bounded by $u'$, since a piece with exactly five witnesses may wait until the last round of the previous scheme.
So all the $u\ge v$ allowed by the witness bounds are considered, for each $(t,v,d)$ of a case $(t,v,u,d)$ that the certificates leave open for the round at threshold six without the condition on $x$.

### What can be avoided at threshold five

**Lemma 1.** Every set of at most five edges of $F''$ can be avoided by a maximum packing that keeps the pieces not opened in the first
round. Let $R\subseteq F''$ consist of three edge-disjoint paths with two edges (*wedges*). If $R$ cannot be avoided, one of these holds.

- (a) All the edges of $R$ meet at a vertex $w$. The opened pieces with an arm in $R$ are $wq_ip_i$ with $wp_i\in R$, $1\le i\le h$, $h\ge2$. Their
  locks $wq_i$ have the same set $L$ of exactly five witnesses, and the other $6-h$ edges of $R$ join $w$ to $L$.
- (b) Only one opened piece $abz$, with lock $ab$, has an arm in $R$. It has exactly five witnesses. Each edge of $R$ meets $a$ or
  $b$, and the ends of the edges of $R$ outside $\{a,b\}$ are the five witnesses and $z$.

**Proof.** This is [Hicks, Lemma 4.2](https://hexagonmath.org/pdf/2612.03200v1#page=11) and its proof in Section 4.12, with $s=5$. $\square$

In particular three wedges with different centers can be avoided: in (a) all the centers are $w$ and in (b) they are $a$ or $b$.

**Lemma 2.** $F''$ and $F_u$ have no triangle, and in $F''$ a piece not opened in the first round with two witnesses on one side has no witness on another side.

**Proof.** For $F''$ use three and four requests. Suppose that $F_u$ has a triangle. Request its edges in $F''$ and a wedge for each of its $k$ edges that are arms of the last round. These arms belong to different
pieces, and each lock has at least three witnesses in $F''$, so different witnesses can be chosen, with disjoint wedges that miss the requested edges, by the
[full lists of Hicks, Section 6.2](https://hexagonmath.org/pdf/2612.03200v1#page=35). For $k\le2$ there are at most five requests. For $k=3$ there are three wedges with different centers. $\square$

### The witnesses

The auxiliary graph $D$ of [MOVEMENT.md](../linked-stages/MOVEMENT.md) has $F_u$, the three sides of the pieces counted by $A$ and the two arms of those counted by $B$. Its properties come
from exchanges with at most six requests in the free graph before the last round. At threshold five one of them can fail. Put $K=\lfloor(n-6)/2\rfloor$,
$$
 \varphi=\frac{\binom{\lfloor K/2\rfloor}3+\binom{\lceil K/2\rceil}3}{\binom K3},
$$
and let $W(u)$ and $g(u)$ be the previous bounds for the number of witnesses and for the number of never opened pieces that are not counted by $A$.

**Lemma 3.** There are numbers $R,M\ge0$ with $(1-\varphi)M\le\varphi R$ such that the never opened pieces have at most $W(u)+R+3M$ witnesses in $F''$ and
at most $W(u)$ in $F_0$. At least $g(u)$ of them have no triple witness in $F_0$. The numbers $A',B,S$ of the other pieces with witnesses satisfy, with $R$, the inequality (3) of MOVEMENT.md written for $(A',B+R,S)$.

**Proof.** The proof of [Hicks, (52) and (53)](https://hexagonmath.org/pdf/2612.03200v1#page=45) selects for each exchange a set of edges of $F''$ and disjoint
wedges. With at most five requests Lemma 1 applies. Six requests occur when three sides of a triangle, or two arms and the wedge of the single witness, need a wedge each.
Suppose that they cannot be avoided. Their six ends are different by Lemma 1.

*A triangle $x_1x_2x_3$ of $D$ with sides in three pieces* $N_j=x_ix_kc_j$. Each wedge joins the ends of a side of $N_j$ other than
$x_ix_k$, so the ends of the wedges are $E=\{x_1,x_2,x_3,c_1,c_2,c_3\}$ and $N_j\subseteq E$.

In case (b), $E$ is formed by the five witnesses of $ab$ and $z$. Some $N_j$ does not contain $z$. Its vertices are joined to $a$ and to $b$ by edges of $F_0$, which
contradicts that the packing is maximum.

In case (a), $w$ is joined to all of $E$ by edges of $F''$, so it is a witness of every side of each $N_j$. Let $Y=E\cap L$. If two vertices $y,y'\in Y$ are
in the same $N_j=yy'c$, avoid the four edges $q_1y,q_1y',wy,wc$ and replace $N_j$ by $yy'q_1$ and $ycw$. The packing grows. So every $N_j$ has at most one vertex in $Y$.

If $Y\ne\emptyset$, take $y\in Y$. There are two ways of choosing in every $N_j$ a side other than $x_ix_k$ such that the three
sides are disjoint. In at least one of them $y$ is in a side $yp$ of some $N_j$ which is neither chosen nor equal to $x_ix_k$. Indeed, if
$y=c_j$ both ways have one, and if $y=x_i$ exactly one of its two sides $x_ic_j$ is chosen each time.
Since $p\notin Y$, we may write $p=p_h$. The set $L\setminus Y$ has $5-(6-h)=h-1$ elements
$\ell_1,\dots,\ell_{h-1}$. Remove from the packing the pieces $N_1,N_2,N_3$ and $wq_ip_i$, $1\le i\le h$. Add
$x_1x_2x_3$, the three triangles formed by $w$ and the chosen sides, the triangles $wq_i\ell_i$ for $1\le i\le h-1$, and
$q_hp_hy$. The last one uses an arm of $wq_hp_h$, the side $p_hy$ and the edge $q_hy$ of $F_0$. They are
edge-disjoint and the packing grows by one.

So $Y=\emptyset$, $h=6$ and $E=\{p_1,\dots,p_6\}$. This case can happen, and it is the only one.

*An arm $ac$ of a piece $abc$ whose single witness is $p$, on the side $ab$, and a common neighbor $s\ne p$ of $a,c$ in $D$.* The requests are
$ap,bp$ and wedges on a side of the piece $asu$ and a side of the piece $scv$. The six ends are different, so these sides are $su$ and $cv$. In
case (a), $w=p$ is joined to $c$ in $F''$, and $abc$ has a witness on $ac$. In case (b)
the six ends $a,b,s,u,c,v$ are the five witnesses of a lock and $z$. One of the pieces
$abc$, $asu$, $scv$ does not contain $z$, since no vertex is in the three. Both are contradictions, and the arm $bc$ is symmetric.

*The exceptional case.* Fix $w$ and a set $L$ of five vertices. Let $P$ be the set of all $p$ such that $wqp$ is a piece opened in the first round with lock $wq$
and with $L$ as its set of witnesses, and let $k=|P|$. The $k$ vertices $p$, the $k$ vertices $q$ and the five of $L$ are different neighbors of $w$, so $k\le K$. The three pieces $N_j$ are contained in one of
these sets $P$, and $w$ is their only witness. In particular the pieces contained in $P$ and counted by $A$ belong to only one such set.

Split each $P$ into two parts whose sizes differ by at most one. For a random splitting the expected proportion of triples of $P$ contained in one part is at most $\varphi$, since this proportion does not decrease with $k$. So there
is a splitting for which the number of the pieces counted by $A$ in $P$ that are contained in one part is at most the proportion $\varphi$ of them. Let $M$ be the total number of these pieces, and let $R$ be the number of the
other pieces counted by $A$ contained in the sets $P$. Then $M\le\varphi(R+M)$. Delete from $D$ the three sides of each of the $M$ pieces and, from each of the $R$ pieces, the
side contained in one part. The new graph has no triangle of the exceptional case, because its sides would be three edges between the two parts of $P$. A piece counted by $A$ is in four triangles of $D$: itself and, for each side,
the one with the common witness. For each of the $R$ pieces only two of them are left. So the new graph has at most $4A'+2(B+R)$ triangles and $m-2r+2u+3A'+2(B+R)$ edges, where $A'=A-R-M$, and the second property of the arms also holds in it. These are the facts used for (3)
in MOVEMENT.md, with $B+R$ in place of $B$. Hence $3A'+2(B+R)+S\le W(u)$ and at least $g(u)$ of the pieces are not among the $A'$. The number of witnesses in $F''$ is $3A'+2B+S+3R+3M\le W(u)+R+3M$. The only witness $w$ of the $R+M$ pieces is
joined to them by arms, so it is not a witness in $F_0$, and these pieces have none there. $\square$

The inequality (3) of MOVEMENT.md gives $p_BR\le g(m,r)-g_uu$ for each of its certificates with $p_B>0$. With the largest integer $R$ allowed and $M=\lfloor\varphi R/(1-\varphi)\rfloor$, the charge of stage 1 is
$W(u)+e$ with $e=R+3M$. The stages 2 and 3 keep $\omega\le W(u)$ and $g(u)$. The witness cuts of the certificates bound $3A'+2(B+R)+S$, which is common to the three stages, so they are used as before.

**Lemma 4.** Let $\omega$ be the number of witnesses in $F''$ of the never opened pieces, let $N$ be the number of those without a triple witness there, and $\theta=1+2\varphi$. Then
$$
 \omega+\theta N\le W(u)+\theta(r-u).
 \tag{3}
$$

**Proof.** In the notation of Lemma 3, $\omega=3(A'+R+M)+2B+S$ and $N=r-u-A'-R-M$. Since $3A'+2(B+R)+S\le W(u)$,
$$
 \omega+\theta N-\theta(r-u)-W(u)\le-\theta A'+(1-\theta)R+(3-\theta)M .
$$
Here $M\le\varphi R/(1-\varphi)$, and $(1-\theta)(1-\varphi)+(3-\theta)\varphi=0$. $\square$

[`certo_triples.py`](certo_triples.py) has this computation for certo, with its [certificate](certo_triples.cert.json).

The extra witnesses do not appear in (3): each of them comes with a triple witness. A certificate may give at stage 1 a price $c$ to each witness and a credit $a$ to each piece without a
triple witness, with $a\le\theta c$. It uses (3) with weight $a/\theta$ and $\omega\le W(u)+e$ with weight $c-a/\theta$. The charge is $c(W(u)+e)+a(r-u-e/\theta)$. For $n=47$, $\theta=27/19$. At $(r,m)=(144,541)$,
$(t,v,u)=(4,43,85)$, $x=14$, where $W=45$ and $e=36$, the slack of the semidefinite program goes from $0.0$ to $2.3$ edges.

## What it gives

Slack in edges of the semidefinite programs at order 47, with $(r,m)=(146,541)$. A positive value excludes the history. These are floating point
values and not part of any proof.

| $(t,v,u)$ | $d$ | Threshold 5 at stage 2, opening at 5 | Threshold 3 at stage 2, opening at 6 |
|---|---:|---:|---:|
| $(5,13,51)$ | 0 | -1.2 | 8.4 |
| $(5,13,51)$ | 4 | | 11.4 |
| $(10,10,48)$ | 0 | -1.0 | 10.9 |
| $(2,25,56)$ | 23 | | 14.6 |

The previous scheme gives $-0.05$ at its history $(3,10,48)$ of the same profile. One order costs about 1.2.

## The exact replay of order 47

[`verify_round.py`](verify_round.py) replays an order with both schemes in integer arithmetic. It computes the open histories of the previous scheme and the numbers $X(t,v,d)$ from the certificates.

~~~console
python -B verify_round.py 47 ../linked-stages/order47.json.gz round47.json.gz 0 1 ../short-certificates/order47-short.json.gz
~~~

The two numbers after the archives are a part and the number of parts. The [output](order47-replay.txt) of the replay in four parts adds up to this.

| Profiles | Without histories | With the second scheme | Histories | Cases at threshold six | Cases at threshold five |
|---:|---:|---:|---:|---:|---:|
| 2,800 | 1,488 | 67 | 32,333,222 | 10,356 | 7,603,061 |

No case is left, so $2(e-r)>\binom{47}2$ implies $b\le2r$ at order 47. With the [previous orders](../linked-stages/LINKED-STAGES.md) the bound holds for all $n\ge47$.

### Opening some of the pieces with five witnesses

Open first, besides the pieces with at least six witnesses, $j\le5$ of the pieces with exactly five. The exceptional case of Lemma 3 needs six of them, so it
cannot occur, and stage 1 has $v-d+j$ openings. Let $u_j$ be the number of all the openings. The coincidence of witnesses in the last free graph is not proved for this round.
It can be replaced by the one of the round at threshold six, because the last round of that scheme also opens the $j$ pieces. So its last graph $F_u$ contains the new $F'$, and
$(F_u,J_{u_j})$ can be used as stage 0, with $u_j-u$ reserved sides that have no arms in $F_u$. The slack at order 47, $(r,m)=(143,541)$, $(t,v,d)=(6,40,30)$, $u=50$, is

| $j$ | $u_j$ | Slack |
|---:|---:|---:|
| 0 | 50 | -0.1 |
| 5 | 50 | 7.7 |
| 5 | 60 | -0.9 |
| 5 | 75 | -0.6 |

It only helps when $u_j-u$ is small, and there is no bound for this number yet. This option is not used.

These results have no complete Lean proof and no independent audit.
