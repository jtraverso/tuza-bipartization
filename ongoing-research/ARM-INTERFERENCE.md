# Interference from the last opening and the two-witness arms

Use the [single-witness construction](SPARSE-MOVE.md), with free graph $F$
just before the threshold-three opening. At this stage any six requested
edges of $F$ can be left unused in a maximum packing retaining the
intact triangles. Write $B$ for the directed arms of the single-witness
pieces, $L$ for their bases, $U$ for the arms from the last opening, $V$
for the two-witness arms, and $A$ for the original sides of the
triple-witness pieces. The auxiliary graph is the disjoint union
$D=F\cup U\cup V\cup A$. This construction and its contact bounds are
from [Hicks, Section 9](https://hexagonmath.org/pdf/2612.03200v1#page=45).
For a pivot $j$, write $C_j,I_j$ for its outgoing and incoming movers in $B$.

## Reserving the target triangle

Suppose $ji,jk$ are distinct arms of $B$ from different pieces. If
$ik$ is an arm from a third piece, reserve $jik$ and try to restore
the three original pieces using their bases and witnesses. Each
restoration requests two edges of $F$. If the requests are disjoint,
the four triangles augment the packing. The same test works if $ik$
belongs to a triple-witness piece, using either of its other two sides
with the common witness.

For disjoint bases a collision requires reciprocal reporters. Each
reporter must be an endpoint of the other base. If the bases meet, two
restorations can collide only through a common reporter at their common
endpoint. The other possibility would use one of the original packed
sides as a free edge.

**Two outgoing movers.** Write the two bases as $ia,kb$. If their
restorations collide, the two centered pieces form a reciprocal pair.
Each centered piece has at most one reciprocal partner, since the bases
of pieces centered at $j$ are disjoint and each piece has only one reporter.
There are three free cross edges between the paired bases. At most one
other physical cross edge can cause interference.

Assume the two restorations are disjoint. If $ik$ is a third arm, orient
it, say from $i$ to $k$, and let the third base be $kc$. Its restoration
cannot collide with that of $ia$. A reciprocal collision would require
the reporter of $ia$ to be $k$ or $c$, and both $ik,ic$ are packed sides.
The third base shares $k$ with $kb$, which excludes at most one reporter.
Thus an arm with at least two witnesses cannot occur here. For a third
single-witness arm, its reporter must equal the reporter of $kb$.
In particular every triangle of $B$ with a common source is accounted
for by a reciprocal pair at its source or a common reporter at its sink.

If $ik$ belongs instead to a triple-witness piece $ikc$ with reporter $w$,
the two options use the spokes $wi,wc$ or $wk,wc$. The edge $wc$ cannot
collide with either original restoration. For example, collision with the
restoration of $ia$ would require $c=a$ or $w=a$ and $c$ equal to the
reporter of $ia$. The former would make two owners share an edge. The
latter would use the packed side $ia$ as a free spoke from $w$ to $i$.
The spoke $wi$ can collide only if the reporter of $ia$ is $w$, and
$wk$ can collide only if the reporter of $kb$ is $w$. So both options
fail only when both original pieces have reporter $w$.

**One outgoing and one incoming mover.** Let the directions be
$j\to i,\ k\to j$. The corresponding bases are $ia,jb$.
The two restorations cannot collide because the reporter of $jb$
cannot be $i$ or $a$, both joined to $j$ by packed arms.
Consider a third arm $i\to k$ with base $kc$. The reporter of $ia$
cannot be $k$ or $c$, as $i$ is the third center. Also no reporter
of $kc$ can be $j$ or $b$, as $k$ is the center of the piece with
base $jb$. Neither original restoration can collide with the third.
This proves in particular that $B$ has no directed triangle.

Now suppose the third arm is $k\to i$, with base $ic$. Its reporter
list loses at most one option to the restoration of $ia$. A collision
with the restoration of $jb$ requires the reporter of $jb$ to be $c$.
It cannot be $i$, since $ji$ is a packed arm. Among potential reporters
for $ic$, only $b$ can cause this reciprocal collision. The other
candidate $j$ is excluded by the packed arm $ji$. Thus three available
reporters suffice. For two reporters the only remaining possibility
requires $c$ to equal the reporter of $jb$. For a fixed incoming
mover $k$ this determines the third piece by its arm $kc$. There is
at most one such edge for each incoming mover.

Finally, if the third side comes from a triple-witness piece $ikc$
with reporter $w$, restore it using $kc$. Neither $k$ nor $c$ belongs
to $ia$, and $w$ cannot be $a$, since $wi$ is free. Thus it cannot
collide with the restoration of $ia$. Similarly $k,c$ are outside
$jb$ and $w$ cannot be $j$ or $b$, since $wk$ is free and both are
joined to $k$ by packed arms. This option works.

## The movement bound

For the moves at $j$, the edges of $F\cup U\cup V$ meeting $C_j$ inside
$C_j\cup I_j$ are of the following kinds.

| Source | Count |
|---|---:|
| Free reporter spokes | At most $|C_j|$ |
| Further cross edges of reciprocal pairs | At most $|C_j|/4$ |
| Two-witness exceptions between $I_j$ and $C_j$ | At most $|I_j|$ |

The first line is the [free-interference lemma](SPARSE-MOVE.md). In the
second line the other three cross edges of each reciprocal pair already
belong to $F$. Each pair uses four outgoing movers. If we also remove
$A$, the only extra edges have both endpoints in $C_j$ and a common
reporter shared by the two centered pieces and the triple-witness
owner. Call their count $Z_j$.

Set $\eta=1/n$ and retain $p,b$ from [the paired move](PAIRING.md).
Remove the interference charges for $F\cup U\cup V$ meeting $C_j$
from the local degree bound. Pay at most $(5/2)p^2|C_j|+2pb|I_j|$
separately. For a mover $i\in C_j$, set $a_i=d_A(i)/n$ and
$z=\min(d_j,w_i)$ as in the earlier proof. In the outgoing gain
one may use
$$
  p(h_i-2z)-p^2\bigl(\min(w_j,h_i-z,w_i+q_i+a_i)-\eta\bigr).
$$
The third entry counts all edges outside $F\cup U\cup V$. The pivot
arm is among those edges and is excluded from the count. The same
contact correction as before replaces the actual contact count by $z$.
Incoming gains retain their earlier bound, and each outgoing base
pair keeps its coupling, on different physical edges.

The advantage over the previous *linear* outgoing bound can retain
the nonnegative bonus
$$
 p^2(d_i-w_i-a_i)_+
$$
per outgoing arm. Indeed that linear bound used the entry $h_i-z$.
The additional entry saves $p^2(d_i-z-a_i)_+$ before linearization,
which is at least the displayed bonus because $z\le w_i$. Pay the
separate interference cost above after summing. Alternatively use
the earlier paired bound throughout. The larger of the two resulting
lower bounds on the maximum cut is valid.

One can also omit $a_i$ from the third entry, paying a further
$2p^2\sum_j Z_j$ before the normalization by $n^3$. In particular only
triple edges with the same reporter as the two moving ends need this
additional payment.

The [local audit](audit_arm_interference.py) checks the witness cases
on the three owners. Each owner shares a different side with the
target triangle, so its third vertex is distinct from the target and
from the third vertices of the other owners. Five extra labels suffice
for all witness equality patterns. The audit only checks the exchanges
in this note. A uniform lower bound on the net bonus in the remaining
density ranges would be needed to use it to lower the universal cutoff.
