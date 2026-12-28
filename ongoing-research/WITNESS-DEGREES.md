# Opening singles from their witness degrees

Let $P$ be a maximum edge-disjoint triangle packing in a simple graph $J$. The unused graph $H$ is triangle-free. Degrees, neighborhoods and witnesses in this note always refer to this original $H$. A witness of a pair is a common neighbor. Distinct sides of a packed triangle cannot have distinct witnesses, since two triangles could replace one.

A double has at least two witnesses on one side. A single $abc$ has exactly one witness $w$ on $ab$ and none on $ac,bc$. Let $m$ count outsiders with no neighbor in this triple, so $m=n-2-d(a)-d(b)-d(c)$. Opening a triangle with a witnessed base means adding the other two sides to $H$ and keeping the base out.

**Theorem.** Open the doubles except one per [partner pair](OPENING-TOGETHER.md#1-the-exact-obstruction-for-simultaneous-triangle-freeness). At the same time open every single with
$$
 m\ge1,\qquad d(w)\ge 2m+3 . \tag{1}
$$
The enlarged graph is triangle-free. If $n\ge19$, $e(H)>2n-7$ and $P$ maximizes the sum of squared unused degrees among maximum packings, one may also open all singles with $m=0$. With the smaller degree sum left unopened in each partner pair, every remaining triple then has degree sum at most $n-3$.

This is a choice of simultaneous openings. We do not additionally open an arbitrary matching from the earlier single-witness construction. Unlike the [minimum-degree argument](WITNESSED-OPENINGS.md), (1) requires no global lower bound on unused degrees.

## 1. The apex and the witness

For a single satisfying (1), at least $d(w)-2-m\ge m+1\ge2$ neighbors of $w$ see $c$. Indeed, apart from $a,b$, neighbors of $w$ cannot see $a$ or $b$ by triangle-freeness. Also $cw$ is not unused. Therefore if $cw$ is packed, it is a double base. In particular it is never released and cannot occur in another single.

Postpone the singles with $m=0$. If a new triangle $D$ appears, each supplier contributes exactly one side, since the third side of the supplier is absent. The suppliers' outside vertices are distinct because their contributed edges meet. At least one supplier is a single by the [double-base theorem](OPENING-TOGETHER.md).

Suppose $abc$ supplies $ac$. Replace $abc$ by $abw$. Its spokes $aw,bw$ avoid $D$ because $cw$ is absent from the enlarged graph and $b$ is outside $D$. The witness $w$ cannot belong to another single supplier. Such a supplier meets $abc$ at $a$ or $c$, and would then need the unused edge $aw$ or the double base $cw$.

## 2. Two singles cannot block each other

A shared spoke now requires a common witness $w$ and a common base endpoint $a$. Write the suppliers as $abc,ade$ with bases $ab,ad$. Hence $D=ace$. The pair $ce$ has no witness, since it is unused or released. Let $m_1,m_2$ be the two miss counts. Every member of
$$
 W=N_H(w)\setminus\{a,b,d\}
$$
misses at least one supplier. It sees none of $a,b,d$ and cannot see both $c,e$. Thus
$$
 m_1+m_2\ge |W|=d(w)-3\ge2\max(m_1,m_2)\ge m_1+m_2 .
$$
Every member misses exactly one supplier and there are no other misses. In particular $d$ sees $c$ and $b$ sees $e$, since $a,b,d$ are independent in $H$. So $ce$ is not unused, as $e$ would see both $c,b$.

Let $cef$ supply $ce$. The point $f$ is not $w$, since both $cw$ and $ew$ would be double bases in one triangle. It is outside $W$, since otherwise it would miss both suppliers. It must therefore see $a$ or both $b,d$. In the second case $cf,ef$ have distinct witnesses $d,b$. In the first case $f$ cannot see $b$ or $d$, by uniqueness of the witnesses of the first two bases. Suppose by symmetry $cf$ is the third base and choose any witness $g$ of it. The four triangles
$$
 abw,\quad acd,\quad aef,\quad cfg
$$
replace three. Indeed $g$ cannot be $a,b,e$ since $ca,cb,ce$ are packed, nor $d,w$ since $df,cw$ are not unused. This rules out a shared spoke.

## 3. Completing the replacements

If no single witness is the outside point of a double supplier, the [spoke selection argument](SINGLE-RESERVES.md#2-reserving-single-witnesses-away-from-equality) applies. Its disjointness hypotheses hold by Sections 1 and 2. In detail, with one double and two singles only the single meeting the double base at its endpoint in $D$ can block a choice. With one double, one single and one unused edge, the single can block a choice only when the double base uses $a$, in which case the unused edge is $cx$ for $D=acx$ and cannot block that base. With two doubles only a base using $a$ loses a choice to $abw$. If the bases meet at $x$, choose distinct witnesses from their unrestricted lists. Otherwise the bases are disjoint and one choice can block at most one choice of the other by reciprocal use of the outside vertices. Choose the possibly restricted base first.

Now suppose $w$ is the outside point of a double supplier in $D=acx$. It must supply $cx$, since $aw$ is unused. Its base is $cw$ by Section 1. All its witness choices avoid $abw$ since $ca,cb$ are packed. An unused $ax$ cannot block any choice. If a single supplies $ax$, its base avoids $c,w$. Its witness cannot be $c$ since $ca,cx$ are packed. Nor can it be $w$, since $wx$ is packed and using $w$ at $a$ would share a spoke with $abw$. Thus it does not interfere with the base $cw$. Finally, if a double supplies $ax$, its base intersects $\{a,b,w\}$ in at most $a$. Choose for it while avoiding $abw$, losing at most one option. Its base is disjoint from $cw$, so at most one choice for $cw$ is blocked and at least one remains. In all cases the replacements together with $D$ enlarge the packing, a contradiction.

Under the additional hypotheses for $m=0$, the [equality lemma](SINGLE-RESERVES.md#1-equality-supplies-an-opening) says that every other packed triangle through such an apex must be a single whose apex-to-witness edge is packed in the tight triangle. It cannot satisfy (1), since Section 1 would make that edge a double base. Nor is it tight. The postponed openings therefore work as in the equality lemma, since each such apex acquires the original independent neighborhood of its witness, and no released side can join two members of that neighborhood. The degree-sum conclusion follows from the same lemma. $\square$
