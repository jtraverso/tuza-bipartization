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
[auxiliary graph](../linked-stages/MOVEMENT.md) with its bounds for the number of witnesses. The first round at threshold 12 served the
requests of eight edges for the coincidence of witnesses in $F_u$. That fact is not used here.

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
| 0 | $F_u$ | $J_u$ | $u$ | | not used |
| 1 | $F'$ | $J_u$ | $v-d$ | 3 | $\omega$ |
| 2 | $F_0$ | $J_v$ | 0 | 3 | $\omega+2(u-v)$ |
| 3 | $F_0$ | $J_t$ | 0 | 12 | $\omega+2(u-v)+11(v-t)-6d$ |
| 4 | $F_u$ | $J_t$ | $u$ | | |
| 5 | $F_u\cup(J_t\setminus J_u)$ | | $u$ | | |

At stages 1, 2 and 3 an intact piece has fewer witnesses on each side than the threshold, and the lock of a removed one has at least that many. The prices of the
pieces are valid under these two conditions and the coincidence of witnesses, which holds in $F_0$ and in $F'$. Stage 0 only has densities, squares and rooted cuts, like stage 4.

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
$v'\ge v-d$ and $u'\ge u$ that its certificates did not exclude. If the new certificates exclude all the cases that remain, the
profile is excluded. In particular every bound proved for $u'$ also holds for $u$.

This is what makes the new scheme practical. At order 47 the previous scheme leaves 126 profiles with 20,818 histories. By themselves
they would give 124,201,754 cases $(t,v,u,d)$, with values of $u$ up to 126, and some of the cases with $u$ near 70 have slack around zero. After the lemma
7,654,604 cases remain, all with $u\le65$.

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

[`verify_round.py`](verify_round.py) replays an order with both schemes in integer arithmetic. It computes the open histories of the previous scheme from its certificates. No order has been closed with the new scheme yet.
These results have no complete Lean proof and no independent audit.
