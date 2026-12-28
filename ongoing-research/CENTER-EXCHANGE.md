# Restoring a common center by exchanging pairs

Let $J$ be a simple graph of order $n\ge19$, let $r\ge14$ be the size of a maximum edge-disjoint triangle packing $P$, and suppose that
$$
 e(J)-r>T=\lfloor n(n-1)/4\rfloor .
$$
Let $H$ consist of the unused edges, so $h=e(H)\ge T+1-2r$. Open every double except one per [partner pair](OPENING-TOGETHER.md#1-the-exact-obstruction-for-simultaneous-triangle-freeness), adding the two sides other than the witnessed base. One may also use the [additional openings](WITNESS-DEGREES.md). Write $F$ for the enlarged graph. A remaining triangle is one that was not opened.

**Theorem.** Suppose some cut of $F$ has internal cost $c\le7$ and all remaining triangles monochromatic in that cut contain a common vertex. Then $b(J)\le2r$.

The cut need not be optimal. Only the monochromatic remaining triangles must have a common vertex. No restriction is imposed on the number or arrangement of the other remaining triangles. In particular, if at most six triangles remain, we can use the [cut of cost at most seven](SIX-REMAINING.md#3-a-cut-of-cost-at-most-seven).

## 1. What the switch must cost

Call the center $v$, let $B$ be the opposite side, and put $b=|B|$. Let $k$ count the monochromatic remaining triangles. Write $c_H$ for the internal cost on $H$, $X=h-c_H$ and $d=|N_H(v)\cap B|$. A packed triangle costs one internal edge plus two if monochromatic. An opened monochromatic triangle already contributes two internal edges to $F$. Hence the cut costs at most $r+c+2k$ on $J$.

Now move $v$ to $B$. All $k$ triangles cease to be monochromatic. Let $p$ count **all** packed triangles containing $v$ and two points of $B$. These are the only new monochromatic triangles. The internal cost on $H$ increases by at most $d$. Therefore
$$
 b(J)\le r+c+\min(2k,d+2p),\qquad d+2p\le b. \tag{1}
$$
The last inequality uses distinct edges from $v$ to $B$. Failure would require
$$
 2k,\ d+2p,\ b\ \ge r+1-c\ge8,\qquad X\ge T+1-2r-c . \tag{2}
$$

## 2. Counting from the leaves

Write the $k$ triangles as $vx_i y_i$. The $k$ leaf pairs are disjoint. Put $U=V(J)\setminus(B\cup\{v,x_1,y_1,\ldots,x_k,y_k\})$ and $u=n-b-2k-1$.

Each remaining triple sends at most $b+2$ unused edges to $B$. Indeed either it has at most one witness on one side, a single common witness on all sides, or it belongs to a partner pair with exactly two witnesses on one side. The center is counted $k$ times, so
$$
 X\le (n-k-1-b)b+2k-(k-1)d. \tag{3}
$$
For $k\ge5$, since $b\ge8$, the right side is at most $(n-6-b)b+10$. But $r\le b+6$ by (2), whence
$$
 T\le (n-4-b)b+28\le\lfloor(n-4)^2/4\rfloor+28 .
$$
This fails already at $n=19$ by $85>56+28$. The difference of the two floors on the outer sides is nondecreasing, as is seen by taking consecutive differences. Thus $k=4$, $r=14$, $c=7$ and $X\ge T-34$.

If $u=0$, then $X\le4(n-9)+8<T-34$ for $n\ge19$. Assume $u\ge1$. For $d\ge1$ we have $X\le(n-5-b)b+5$. For $d=0$ this improves to
$$
 X\le(n-5-b)b+4 . \tag{4}
$$
Indeed, two extra contacts from $B$ to one triple now require two witnesses in $B$ on the leaf pair. The triangle must have a partner through $v$ whose two other vertices are those witnesses. Each point of $U$ misses at least one of them since a third witness is impossible. The partner pairs in $B$ are disjoint, so the losses in $U\times B$ pay for every second extra contact.

For $b\ge9$ the bound $(n-5-b)b+5$ is at most 50 at $n=19$ and 59 at $n=20$, both too small. For $n\ge21$ even $\lfloor(n-5)^2/4\rfloor+5<T-34$, starting at $69<71$ and continuing by consecutive differences. Thus $b=8$. Now $d+2p=8$ by (1) and (2). In particular $d$ is even. For $d\ge2$, (3) gives
$$
 X\le 8(n-13)+2<T-34 ,
$$
starting at $50<51$. We are left with $d=0$ and four packed triangles $vst$ pairing all eight points of $B$.

## 3. Exchanging two pairs

The following observation works for any number of leaf pairs. For a packed pair $st$ opposite $v$, if there is a perfect matching of unused edges between $\{s,t\}$ and $\{x_i,y_i\}$, then $s,t$ have no common unused neighbor outside $\{x_i,y_i\}$. Otherwise, after relabeling, replace
$$
 vst,\ vx_i y_i\qquad\text{by}\qquad vsx_i,\ vty_i,\ stz ,
$$
where $z$ is that common neighbor. The four spokes at $v$ and the base $st$ come from the two removed triangles. The four other edges are unused and distinct. This contradicts maximality in size.

In particular, if a leaf pair sends more than two unused edges to $\{s,t\}$, it supplies a perfect matching. Every other leaf pair then sends at most two, and each point of $U$ sends at most one. Thus the total from the leaf pairs and $U$ to $\{s,t\}$ is at most
$$
 \max(2k+2u,\,2k+2+u)=2k+2u
$$
since $u=n-17\ge2$. Summing over all four pairs and using $d=0$ gives
$$
 X\le8(k+u)=8(n-13)<T-34 .
$$
This is the final contradiction. $\square$

## 4. A multiplicity bound without a common center

Keep $r=14$ and $c\le7$, but now allow additional monochromatic remaining triangles away from $v$. Let $k$ count just those through $v$. We still have $X\ge T-34$. The contact counts (3) and (4) still apply, since neither uses the switch in (1). For $d=0$ and arbitrary $k$ the argument of (4) gives $X\le(n-k-1-b)b+k$ whenever $u\ge1$.

**Claim.** Every vertex occurs in at most four monochromatic remaining triangles at order 19 and at most three from order 20 on.

Indeed $b\le1$ would give $X\le n-1<T-34$, so (3) with the last term omitted is nonincreasing in $k$. If $k\ge4$ and $n\ge22$ we have
$
 X\le\lfloor(n-5)^2/4\rfloor+8<T-34
$
starting at $80<81$. At $n=20,21$ the same comparison with $k\ge5$ gives upper bounds 59 and 66, below 61 and 71 respectively. At $n=19$, $k\ge6$ gives at most 48. For $k=5$ at 19 the bound is $52-4d$, so $d=0$. For $u=0$ it is then at most $5\cdot8+10=50$, and for $u\ge1$ the strengthened bound gives at most $42+5=47$.

For $k=4$ at 20 or 21, again $u=0$ is impossible. When $d=0$, (4) gives at most 60 or 68. When $d\ge1$, (3) gives at most 61 or 69. The only boundary is $n=20$, $d=1$, $X=61$, with $b=7$ or $8$. Equality requires all pairs of $U\times B$ to be unused and two extra contacts from $B$ on each triple. Two different witnesses on a leaf pair would contradict the full rectangle by the partner argument. No pair involving $v$ can have two witnesses in $B$ since $d=1$. Thus every triple has a witness seeing all three of its points, necessarily the same unique neighbor of $v$ in $B$. This neighbor sees the whole side of $v$, including $U$, so that side is independent in $H$. The other side is independent too since $U$ is nonempty and complete to it. Then $h=X=61$, contrary to $h\ge68$. This proves the claim.

## What remains at order 19

For $r=14$ and $e(J)=100$ or $101$, any minimum cut of $F$ of cost at most seven in a counterexample has at least four monochromatic remaining triangles. Their vertex covering number is at least two by this theorem and at most six by the [disjointness bound](MONOCHROMATIC-CONTACTS.md). The argument does not assert that their vertex covering number is one. For more than six remaining triangles the existence of a cut of cost at most seven also needs justification.
