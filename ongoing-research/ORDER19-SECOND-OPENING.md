# Opening a side with three witnesses after the first opening

Let $P$ be a maximum packing and let $H$ be its triangle-free leave. Suppose the first compatible opening replaces the packed triangle $zab$ by its withheld base $ab$ and puts the spokes $za,zb$ in the leave. Write $F_1=H+\{za,zb\}$. Assume the one-opening configuration used at 100 edges. In particular, every untouched side has at most one witness in $H$, except possibly the partner of $ab$ in the weak rectangle. The untouched triangles obey the two-side witness rule in $F_1$.

**Lemma.** If an untouched side has three witnesses in $F_1$, it can be opened as a second triangle. The resulting leave is triangle-free and the remaining untouched triangles obey the two-side witness rule.

## Location of the three-witness side

In the weak rectangle, the surviving original double is the pair of witnesses of $ab$. Its endpoints are outside $\{z,a,b\}$, so the first opening gives it no new witness. Any side with three witnesses in $F_1$ must therefore start with one witness and gain two. The only way to gain two witnesses from $za,zb$ is on a side $zy$ with both $ya,yb$ in $H$. Call the packed triangle $zyx$ and its original witness $w$. The two packed triangles share only $z$, and the original witness differs from $a,b$.

The vertex $y$ witnesses $ab$. Choose any second witness $u$ of $ab$. The edges $xa,xb$ are absent from $H$, since otherwise the side $xy$ would have a witness distinct from $w$ on $zy$, contrary to maximality. In particular $u\ne x$. Also $u\ne w$, since equality would give the triangle $ayw$ in $H$. Thus $z,a,b,y,x,w,u$ are seven distinct vertices. The edge $xw$ is absent from $H$ as well. If it were present, the triangles $zya,zxw,abu$ would replace $zab,zyx$.

Neither $zx$ nor $xy$ has an $H$-witness. Any such witness would have to be $w$ by the two-side rule in the original packing, and $xw$ is absent. In $F_1$, the side $zx$ still has no witness because $xa,xb$ are absent, and neither endpoint of $xy$ is incident to a first-opening spoke. Adding $zx,xy$ to $F_1$ creates no triangle using exactly one of the two new edges. A triangle using both would need the withheld base $zy$. Consequently $F_2=H+\{za,zb,zx,xy\}$ is triangle-free.

## The remaining witness rule

Suppose a protected untouched triangle has two distinct witnesses on different sides in $F_2$. Its vertices and witnesses form a five-vertex request path, with the first, third, and fifth vertices making up the protected triangle. The four path edges include at least one of $zx,xy$, since the two-side witness rule holds in $F_1$.

The [local verifier](check-second-opening.py) pins a released spoke on this path and tries all possible coincidences of the remaining positions with the seven named vertices. Labels outside this set are introduced in their order of first occurrence. The path positions are distinct. Of the path edges, those not already released are in $H$. Along with the six known spokes
$$
ay,by,au,bu,zw,yw,
$$
these are all the unused edges needed in the check. The filters reject a conflict with a packed edge, a triangle in the known part of $H$, an additional old witness on $zy$, or a violation that would already occur in $F_1$. Every possible request for an actual counterexample survives these filters in its known part. There are 264 surviving descriptions. In each one the verifier finds four pairwise edge-disjoint triangles using only the known unused edges and the edges of the three packed triangles. This contradicts maximality and proves the lemma.

    python3 check-second-opening.py

## Application at 100 edges

If $|V(J)|=19$, $e(J)=100$, and $|P|=14$, a single opening produces a 60-edge leave. When its cut cost is at least eight and some untouched side has three witnesses, the lemma produces a 62-edge leave $F_2$ whose cut cost is still at least eight. The twelve untouched triangles remain pairwise edge-disjoint and independent in $F_2$. They obey the two-side witness rule. Every side has at most two witnesses in $H$, so it has at most six in $F_2$.

These are the conditions of the [62-edge verification](ORDER19-ODD-CYCLE.md#a-four--or-five-vertex-remainder-at-62-edges). In particular, a cut with cost $c$ in $F_2$ gives a cut in $J$ of cost at most $14+c+2m$ when $m$ untouched triangles are monochromatic. The two withheld bases contribute at most two, and each untouched triangle contributes one or three. Thus the high-cost check applies to the second opening. The previously proved high-cost argument covers the case in which every untouched side of the 60-edge leave has at most two witnesses. This completes the compatible single-opening branch at 100 edges.
