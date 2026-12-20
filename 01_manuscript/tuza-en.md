# Triangle packing and an explicit bipartization bound

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · December 20, 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](tuza-en.pdf) · [LaTeX](tuza-en.tex) · [Repository](../README.md)

## Abstract

Let $r=\nu_3(J)$ denote the maximum number of edge-disjoint triangles in a simple graph $J$ on $n$ vertices. If $2e(J)\ge\binom n2+2r+1$ and $n\ge1\,153$, then deleting at most $2r$ edges makes $J$ bipartite. We first give the asymptotic proof, using triangle exchanges, the Norin–Sun cut bound, and the Haxell–Rödl packing theorem. The explicit bound uses a restriction on a counterexample of maximum order and rational certificates on nine sampled positions. The same cut argument gives Tuza's inequality for split graphs with a specified clique part of size at least $1\,153$. The asymptotic result has been checked in Lean. The explicit bound is supported by the written proof and exact certificates.

**2020 MSC.** 05C70, 05C35, 05C15.  
**Keywords.** triangle packing, bipartization, split graphs, Tuza’s conjecture.

## 1. Triangle covers and bipartization

For a finite simple graph $G$, write $\nu_3(G)$ for the maximum number of edge-disjoint triangles and $\tau_3(G)$ for the minimum number of edges meeting every triangle. Tuza [5] conjectured that $\tau_3(G)\le2\nu_3(G)$. A split partition $K\sqcup I$ consists of a clique $K$ and an independent set $I$.

Write $b(J)$ for the minimum number of edges whose deletion makes $J$ bipartite. Equivalently, $b(J)$ is the minimum number of internal edges of a bipartition of $V(J)$. Throughout, $e(J)=|E(J)|$.

**Theorem 1 (large clique parts).** There is an integer $N_0$ such that every split graph with a specified clique part of size at least $N_0$ satisfies $\tau_3(G)\le2\nu_3(G)$.

**Theorem 1a (asymptotic bipartization).** For all sufficiently large $n$, every simple graph $J$ on $n$ vertices with $r=\nu_3(J)$ and $2e(J)\ge\binom n2+2r+1$ satisfies $b(J)\le2r$.

**Theorem 2 (explicit bipartization bound).** Let $J$ be a simple graph on $n\ge1\,153$ vertices and put $r=\nu_3(J)$. If $2e(J)\ge\binom n2+2r+1$, then $b(J)\le2r$.

**Corollary 3 (Tuza's inequality for split graphs).** Let $G$ be a split graph with a specified partition $K\sqcup I$. If $|K|\ge1\,153$, then $\tau_3(G)\le2\nu_3(G)$.

Taking the edges of a maximum packing gives a triangle cover of size $3\nu_3(G)$. The conjectured factor two is attained by $K_4$. For split graphs, Chahua and Gutiérrez [3] proved the inequality under a minimum-degree condition. In Theorem 1 and Corollary 3, the independent set can have any size and its vertices can have arbitrary neighborhoods.

Under the density hypothesis of Theorem 1a, Liu and Zeng [4] obtain $\tau_3(J)\le2r$ for sufficiently large $n$. A set of edges whose deletion makes $J$ bipartite meets every odd cycle. The distinction already matters on a five-cycle, where $\tau_3=0$ and $b=1$. The bipartite graph left after the deletion is what makes the reduction in Lemma 4 work.

Sections 2–5 prove Theorems 1 and 1a by exchanges at common neighbors and a cut estimate based on fractional prices. Sections 6–8 prove Theorem 2 by descending induction and inequalities on nine sampled positions, using the certificates in [9]. Using the same split reduction, Hicks [6] proved Tuza's inequality for every finite split graph.

## 2. Lifting a cut from the clique

Let $n=|K|$. A triangle meeting $I$ has a unique vertex $x$ in $I$, its *host*. Its *base* is the edge in $K$, and its *spokes* are the two edges at $x$. In a packing, the bases at one host form a matching. Different hosts may share clique vertices, but their bases must be distinct.

Choose a packing consisting only of host triangles, of maximum possible size $h$. Write $M_x$ for its matching at $x$, $F$ for the set of all its bases, and $J=K_n-F$. Let $Q$ be a maximum triangle packing in $J$, and put $r=|Q|$, $q=\binom n2$, and $e=|E(J)|=q-h$.

**Lemma 4 (split reduction).** For the same choice of a maximum host packing and its residual graph $J$, we have

$$
\nu_3(G)\ge h+r,\qquad \tau_3(G)\le 2h+b(J).
$$

Thus $\tau_3(G)\le2\nu_3(G)$ if $q\le2(h+r)$ or $b(J)\le2r$. To prove the split bound for a clique of order $n$, it suffices to establish the following implication for every graph $J$ of that order:

$$
2e\ge \binom n2+2r+1 \quad\Longrightarrow\quad b(J)\le 2r .
                 \tag{1}
$$

*Proof.* The $h$ host triangles and the $r$ triangles of $Q$ form one packing. This proves the packing inequality.

Fix a bipartition of $K$. Select the edges in $F$ and the internal edges of $J$. This meets every clique triangle. The triangles at $x$ that remain have bases in the bipartite graph formed by the crossing edges of $J[N(x)]$. A matching of size greater than $|M_x|$ in this graph would replace all the triangles at $x$ and increase $h$: the new bases avoid every edge in $F$, and all the spokes at $x$ are available after the replacement. By König's theorem the crossing graph has a vertex cover of size at most $|M_x|$. Select the spoke from $x$ to each vertex of this cover. Summing over the hosts costs at most $h$ spokes. A cut of minimum cost therefore gives $\tau_3(G)\le h+b(J)+h$.

The $q$ clique edges also cover all triangles. Thus either $q\le2(h+r)$ or $b(J)\le2r$ suffices. When $q>2(h+r)$, integrality gives $q\ge2h+2r+1$. Substituting $h=q-e$ yields the hypothesis of (1). ∎

The two inequalities must hold for the same residual graph. They appear in [7, Lemma 4] and [8, Section 2]. Hicks [6, p. 2] credits [8, Section 2] for this step. In his proof, a forest on pairs of clique vertices describes how to vary the maximum host packing and choose which bases remain available [6, Section 2].

1. **Choose the host packing** Save $h$ triangles.
2. **Cut the residual $J$** Include $b(J)$ internal edges.
3. **Cover the crossing bases** Add at most $h$ spokes.

**Figure 1.** In the cut alternative, the cover consists of the $h$ selected bases, the internal edges of the cut, and the spokes given by König's theorem.

## 3. A cut from common neighbors

Let $Q$ be a maximum packing of $r$ triangles in $J$. Write $H=J-E(Q)$ for the graph obtained by deleting their edges. The maximality of $Q$ makes $H$ triangle-free. Write $D=n^2/4-e(H)$ and $b=b(H)$. The density hypothesis gives 

$$
D\le 2r+n/4-1/2 .
                     \tag{2}
$$

 We also have $0\le b\le D$. Indeed, if a vertex of maximum degree $d$ is separated with all its neighbors on one side, that side is independent. The sum of the degrees on the other side is $e(H)$ plus the cost of this cut, and is at most $d(n-d)\le n^2/4$.

**Lemma 5 (a core with three common neighbors).** There are disjoint sets $B,C$ and an exceptional set $A=V(J)\setminus(B\cup C)$ with the following properties. Both $B$ and $C$ are independent in $H$. Any two distinct vertices in either have at least three common $H$-neighbors in the other. If $a=|A|$ and $u=|B||C|-e_H(B,C)$, then 

$$
u+a(n/4-1)-a^2/8\le D+b,\qquad
 b(J)\le r+a\lfloor\sqrt u\rfloor+a^2,\qquad
 b\le a\lfloor\sqrt u\rfloor+a^2 .                         \tag{3}
$$

*Proof.* Start with a cut $L,R$ of $H$ having $b$ internal edges. If two vertices in one side have at most two common neighbors in the other, delete whichever misses more of that opposite side. When the opposite side has size $t$, the deleted vertex misses at least $(t-2)/2$ vertices. If $u'$ denotes the current number of missing crossing edges, then 

$$
2u'-|L||R|+2(|L|+|R|)
$$

 never increases: deleting a vertex with $d'$ missing neighbors changes it by $t-2d'-2\le0$. At the start $u'=|L||R|-e(H)+b$. At the end $|B||C|\le(n-a)^2/4$. Substitution gives the first inequality in (3). The stopping rule gives the three common neighbors. An edge of $H$ within either side would now lie in a triangle of $H$.

No member of $Q$ lies entirely in $B$ or entirely in $C$. Otherwise two of its edges could be closed with different common neighbors across the cut. The four arms of these new triangles lie in $H$, so removing one member of $Q$ and adding the two new triangles would increase the packing.

The following exchange extends the common-neighbor argument of Liu and Zeng [4] to a core with missing crossing edges. Fix $x\in A$. In $B$ mark every $H$-neighbor of $x$. Also mark both endpoints of each pair $v,v'$ in $B$ for which $xvv'\in Q$. Form the same two kinds of marks in $C$. No $H$-edge joins opposite marks. To see this, suppose $v\in B,w\in C$ are marked and $vw\in E(H)$. The triangle $xvw$ is available after removing the members of $Q$ that supply $xv$ or $xw$. A removed triangle $xvv'$ can be replaced by $vv'z$ with $z\in C$ a common $H$-neighbor. Avoid $w$ and, if present, the second $C$-vertex of the other removed triangle. Three choices suffice. Replace a removed triangle on the $C$ side in the same way, avoiding the $B$-vertices of the first. These choices use distinct arms, avoid $vw$, and leave $xvw$ as one extra triangle. With no removed triangle, $xvw$ itself is an augmentation. Both possibilities contradict the choice of $Q$.

The two marked sets therefore span a rectangle of missing edges, and their smaller size is at most $\lfloor\sqrt u\rfloor$. Place $x$ on the side with fewer marks, doing this independently for each exceptional vertex. Count one internal edge for each member of $Q$ as a baseline. A monochromatic member needs two more. One with a single exceptional vertex charges its two marks on that side. These marks are disjoint at a fixed $x$, and they are disjoint from its same-side $H$-neighbors, since $Q$ uses neither a repeated spoke nor an edge of $H$. The cost accounted for at all such vertices is at most $a\lfloor\sqrt u\rfloor$. Every remaining monochromatic triangle uses a different pair in $A$. The edges of $H[A]$ are disjoint from those pairs. Together these two costs are at most $2\binom a2$. This proves the second bound in (3). Applying the same counting argument to $H$ with the empty packing and the same $B,C$ proves the last one. ∎

![Two packed triangles and the three triangles after the exchange](figures/exchange.png)

**Figure 2.** An exchange at an exceptional vertex. The two old triangles supply the arms at $x$. If the dashed edge $vw$ were present in $H$, their two opposite bases could be closed again, leaving $xvw$ as a third triangle.

**Proposition 6 (the lower range).** If $n\ge 30\,000\,000$, $340r\le n^2$, and $J$ satisfies the hypothesis of (1), then $b(J)\le2r$.

*Proof.* First suppose $r\le n/16$. Then $D\le3n/8$. If $H$ has a shortest odd cycle of length $l$, it is induced, $l\ge5$, and each outside vertex has at most $(l-1)/2$ neighbors on it. Mantel's bound on the remaining graph gives 

$$
e(H)\le l+(l-1)(n-l)/2+(n-l)^2/4\le n^2/4-n/2+5/4 .
$$

 This contradicts the bound on $D$. In a bipartition of $H$ the smaller side has at least $n/2-\sqrt D$ vertices, and at most $D$ crossing pairs are missing. Any pair on the same side has at least $n/2-\sqrt D-D\ge3$ common neighbors across the cut. The exchange in Lemma 5 excludes monochromatic members of $Q$, so this cut costs $r$.

Next suppose $r>n/16$ and $10^6r\le n^2$. By (2), $D\le6r$. The first inequality of (3), together with $b\le D$ and $a\le n$, gives $u\le12r$ and $a(n/8-1)\le12r$. In particular $a\le100r/n$. Hence 

$$
(a\sqrt u+a^2)/r
        \le100\sqrt{12r/n^2}+10^4r/n^2<1 .
$$

 The second inequality of (3) finishes this range.

It remains to take $10^6r>n^2\ge340r$. Now $r\ge25n$ and $D/r\le2.01$. Put $X=u/r$, $Y=an/r$, $A_0=a/n$, $W=\lfloor\sqrt u\rfloor/n$, and $B_0=b/r$. We have $340A_0\le Y$, $340W^2\le X$, and $B_0\le\min\{2.01,Y(W+A_0)\}$. Inequality (3) gives 

$$
X+(1/4-1/n-A_0/8)Y\le 2.01+B_0.
$$

 Initially $A_0\le1$, so $Y\le33$ and $A_0\le1/10$. Substitution yields $X+0.23Y\le2.01+B_0$. The tangent bound $(W-1/25)^2\ge0$ gives $W\le5X/136+1/50$. Thus 

$$
W+A_0\le (2.01+B_0)5/136+1/50-3Y/544 .
$$

 Start with $B_0\le2.01$. The constant term is at most $0.169$, giving $B_0\le\max_{Y\ge0}(0.169Y-3Y^2/544)<1.3$. Use $B_0\le1.3$ in the same inequality. The new constant term is at most $0.143$, and the corresponding maximum is less than one. It follows that $a\lfloor\sqrt u\rfloor+a^2\le r$. This is the amount needed in (3). ∎

## 4. A cut from fractional triangle prices

A *fractional cover* assigns a price $z_e\ge0$ to each edge, with total price at least one on each triangle. Prices may be capped at one. Write $\lambda$ for the least total price. The dual program assigns weights to triangles, with total weight at most one on each edge. Its maximum is also $\lambda$. Write $\mathcal T(J)$ for the set of triangles of $J$. Throughout this section $Q$ is a packing of size $r$ and $J$ has $e$ edges on $n$ vertices. Put $x=n^2$.

**Lemma 7 (rounding the prices).** For any fractional cover of total price $\lambda'$, let $S=\sum_{e'}(3z_{e'}-1)_+$. Then 

$$
b(J)\le x/4-e+3\lambda'-S/2.                \tag{4}
$$

*Proof.* Choose $t$ uniformly in $[0,1/3]$. Mark edges of price below $t$ and delete edges of price above $1-2t$. Two marked edges cannot belong to a surviving triangle, since its third edge would have price greater than $1-2t$. Norin and Sun's cut theorem [2] gives a cut in the surviving graph with internal cost at most $x/4$ minus the number of marks. Restoring the deleted edges adds at most their number to this cost.

For an edge of price $z\le1/3$, the expected number of marks minus deletions is $1-3z$. For $z>1/3$ it is $-\min\{1,(3z-1)/2\}\ge-(3z-1)/2$. The expected sum is at least $e-3\lambda'+S/2$. Some threshold attains at least the mean. ∎

To improve this estimate we need edges with a stronger property. Call an edge *bare* if it belongs to no triangle of the graph under consideration. An endpoint pair of a bare edge has disjoint neighborhoods. This lets a single pair save one unit every time a four-clique is restored to a cut.

**Lemma 8 (restoring four-cliques).** Let $J'$ have $n$ vertices and a set $L$ of bare edges. Suppose $J'$ contains $p$ vertex-disjoint four-cliques and, outside their vertices, a matching of $s$ edges of $L$. Then 

$$
b(J')+|L|\le n^2/4-p(s+2).                \tag{5}
$$

*Proof.* Remove the four-cliques. The remaining marked edges are triangle-independent, so the assertion with $p=0$ follows from Norin and Sun. Restore a four-clique $U$ and split it uniformly into two sets of two, keeping the exterior cut fixed. Inside $U$ exactly two edges are internal and none is marked. For an exterior vertex $v$ its expected contribution to the internal cost plus the restored marks is $d_U(v)/2+\ell_U(v)$, where $\ell_U(v)$ counts marks from $v$ into $U$. This contribution is at most two. Indeed, if $v$ has a mark into $U$, its marked neighbor is its only neighbor there.

For each of the $s$ pairs, the two neighborhoods in $U$ are disjoint. When both endpoints send a mark into $U$, their combined contribution is three. With one such mark it is at most $3/2+3/2=3$. With none it is at most two. Thus the matching saves at least $s$ against the bound of two per exterior vertex. With $m$ vertices now present, the increase is at most $2+2(m-4)-s$, whereas $m^2/4-(m-4)^2/4=4+2(m-4)$. Some placement attains the average bound at each step. Adding these inequalities proves (5). ∎

**Proposition 9 (the upper range).** Suppose $n\ge1.5\cdot10^{12}$, $340r\ge x$, and $2e\ge\binom n2+2r$. If $J$ admits a fractional triangle cover of cost at most $r+x/E$, with $E=5\,900\,000\,000$, then $b(J)\le2r$.

*Proof.* Suppose $b(J)>2r$. A uniform random cut has expected internal cost $e/2$, so $4r\le e$. Put $y=r/x$. The density hypothesis supplies the second of the bounds 

$$
e/x\ge4y,\qquad e/x\ge 1/4+y-1/(4n).                 \tag{6}
$$

**The edges to keep.** Use an optimal fractional cover in (4). It gives $S\le n/2+6x/E$. Set $\delta=36582/(3\cdot113\cdot10^7)$. Delete edges of price greater than $1/3+\delta$; write $d$ for their number. Mark those of price below $1/3-2\delta$; write $\ell$ for their number. A marked edge is bare in the surviving graph $J'$, since the other two edges of a surviving triangle would together have price at most $2/3+2\delta$. Each deletion contributes at least $3\delta$ to $S$. Summing $1-3z_e$ over all edges also gives $\ell\ge e-3\lambda-6\delta e$. Since $e\le x/2$, it follows that 

$$
d\le D_1x,\qquad \ell\ge e-3r-D_2x,\qquad
 D_1=31425/10^9,\quad D_2=32375/10^9 .                       \tag{7}
$$

 For the first bound use $(1/(2n)+6/E)/(3\delta)\le D_1$; for the second use $3/E+3\delta\le D_2$. At least $r'=|Q\cap\mathcal T(J')|\ge r-d$ of the original triangles survive.

**Finding the four-cliques.** Give each edge of $J'$ weight two, with one extra on every mark. Its total weight is $w=2(e-d)+\ell$. Remove a maximal family of $P$ vertex-disjoint four-cliques. From the remaining $N=n-4P$ vertices remove a maximal family of $T$ vertex-disjoint triangles. These families have two useful bounds: 

$$
2r'\le n(4P+3T),\qquad
 4w+2NT\le3n^2+8nP+3T^2 .                                    \tag{8}
$$

 For the first, every surviving packing triangle touches a removed vertex, and a vertex belongs to at most $n/2$ such triangles. For the second, track the weight against $3m^2/4$ on $m$ vertices. When four vertices of a four-clique are restored to $m$ others, each outside vertex contributes at most eight: a marked edge to the block is its only edge there. Each of the six internal edges belongs to a triangle of the four-clique, so none is bare. These edges contribute exactly $6\cdot 2=12$. The weight increases by at most $8m+12$, while the comparison term increases by $3((m+4)^2-m^2)/4=6m+12$. The excess is at most $2m\le 2n$.

In the four-clique-free remainder, restoring a triangle to $m$ vertices costs at most $4m+6$. An outside vertex with two neighbors on the triangle has no marks to it and contributes four. One with a single neighbor contributes at most three. The increase in $3m^2/4$ exceeds this cost by $m/2+3/4$. The final triangle-free graph has weight at most three times its edge count, hence at most three quarters of the square of its order by Mantel. Adding the differences over the $T$ triangles gives $NT/2-3T^2/4$; adding the four-clique costs proves (8).

We use the following values of $b_0,t_0,s_0$, according to the packing density $y$.

| Packing density $y$ | $b_0$ | $t_0$ | $s_0$ |
| --- | ---: | ---: | ---: |
| $1/340\le y<1/113$ | $3/10000$ | $15/10000$ | $22/100$ |
| $y\ge1/113$ | $119474/(113\cdot10^6)$ | $504991/(113\cdot10^6)$ | $1209/20000$ |

For these rates, (6) and (7) imply 

$$
\begin{aligned}
 x(4b_0+3t_0)&\le 2r',\\
 (3+8b_0)x&<4w+t_0(2(1-4b_0)-3t_0)x,\\
 s_0x+4(b_0x+n)&\le\ell,\\
 x/4+d-\ell-2r&<b_0s_0x .
\end{aligned}\tag{9}
$$

 To verify the first line of (9), use $r'/x\ge y-D_1$ at the lower endpoint of each row. In the second use $w/x\ge 3/4-3/(4n)-2D_1-D_2$. In the third line use $\ell/x\ge1/4-2/113-1/(4n)-D_2$ in the first row. In the second, use the maximum of $y$ and $1/4-2y-1/(4n)$, which is at least $1/12-1/(12n)$, before subtracting $D_2$. In the last line the left side divided by $x$ is at most $1/(4n)+D_1+D_2$. Substituting $n=1.5\cdot10^{12}$ in these lower and upper bounds gives the stated inequalities; each bound improves as $n$ grows.

If $P<b_0 n$, the first lines of (8) and (9) give $T\ge t_0 n$. Since $T\le N/3$, the function $z(2N-3z)$ increases on $[0,T]$. Thus $T(2N-3T)\ge t_0 n(2N-3t_0 n)$, and $N>(1-4b_0)n$. The second inequality of (8) now contradicts the second line of (9). We can therefore reserve $p=\lceil b_0n\rceil$ disjoint four-cliques.

**Choosing the marked pairs.** A maximal matching of marked edges has at least $\ell/n$ members. In fact, the neighbors of the two ends of each matched edge are disjoint, so at most $n$ marked edges meet that pair; maximality accounts for every mark. At most $4p$ members touch the reserved four-cliques. The third line of (9) leaves a matching of size $s\ge s_0n$ outside them. Apply Lemma 8 to this matching and those four-cliques, then restore the $d$ deleted edges to the resulting cut. Its cost is at most $x/4-\ell-p(s+2)+d\le2r$ by the last line of (9), a contradiction. ∎

## 5. Proof of the large-clique theorem

Fix $E=5\,900\,000\,000$. By the integer–fractional packing theorem of Haxell and Rödl [1], for every $\varepsilon>0$ and every sufficiently large $n$, every graph on $n$ vertices has fractional triangle packing number at most $\nu_3+\varepsilon n^2$. The order bound is uniform over graphs. Take $\varepsilon=1/E$. Linear programming duality gives the cover required in Proposition 9 for every graph of that order.

Choose $N_0$ large enough for this application and for the two order bounds in Propositions 6 and 9. Consider any graph $J$ of order at least $N_0$ satisfying the hypothesis of (1), with $r=\nu_3(J)$. When $340r\le n^2$, Proposition 6 gives $b(J)\le2r$. When $340r\ge n^2$, the density assumption in (1) exceeds that of Proposition 9 by one, so that proposition gives the same conclusion. These two ranges exhaust the possibilities, which proves Theorem 1a. For a split graph choose the host packing of Lemma 4. Either all clique edges already give a cover of the required size, or its residual satisfies (1). In the second case Lemma 4 lifts the cut from Theorem 1a to a cover of $G$. This proves Theorem 1. ∎

## 6. From the asymptotic proof to an explicit cutoff

The Haxell–Rödl approximation provides a sufficient order without specifying its value here. The formalized proof uses a reference threshold bounded by $T_{58}$. The earlier draft [7] gives the bound $N_{19}$, where

$$
T_0=1,\quad T_{j+1}=2^{T_j},\qquad
a_0=2^{58},\quad a_{i+1}=2^{\,2^{443}a_i^2},\qquad
N_{19}=\left\lceil\frac{2^{394}a_{14}^{3}}{3\,648\,000}\right\rceil.
$$

The bound satisfies $T_{18}<N_{19}\le T_{19}$. The calculation changes both the way the proof handles small packings and the accuracy it needs for large ones. A random placement treats $104r\le n^2$, and fifteen entropy refinements yield the error $n^2/4750$ in the other range. Appendix C of [7] contains the proof and points to the exact verification.

**Table 1.** Stages in the quantitative reduction. Each entry is a sufficient bound obtained by the indicated method.

| Recorded bound | Change in the proof |
| --- | --- |
| $T_{58}$, $T_{19}$ | Formalized reference bound and written entropy refinement. |
| $2^{46}$ | Explicit sampling, concentration, and rounding losses. |
| $6.8\cdot10^9$, $5\cdot10^6$ | Control of marks in the residual graph and bounds for capped packings. |
| $50\,000$ | Exact inequalities on small samples and density bands. |
| $3\,072$, $2\,000$ | Integral transfer through blocks and refinement of the certificates. |
| $1\,664$, $1\,656$ | Descending induction and induced-path restrictions. |
| $1\,167$, $1\,153$ | Certification of finite windows and the polygons for the last orders. |

A direct estimate for conflicts between marked edges lowered the bound from $2^{46}$ to $6.8\cdot10^9$. Refinements of the cut and packing estimates brought it down to $5\cdot10^6$. A further factor-of-100 improvement lowered the bound to $50\,000$, below $T_4=65\,536$.

The last of these improvements came from assigning a capacity to each edge of a small sample according to the graph on the remaining positions. Averaging over those positions gives the same expected capacity at every edge of $J$. Pair designs then allowed us to combine integral packings on blocks without reusing any edge. Section 8 explains how the two estimates enter the same inequality.

Once the conclusion holds above a given order, we can take a counterexample of maximum order. Adding a vertex with an independent neighborhood preserves the packing number and cannot lower the minimum cut cost. The enlarged graph must therefore fail the density hypothesis. This bounds the edge count of the original graph.

The proof of Theorem 2 occupies Sections 7 and 8. We combine the inherited certificate for every order $n\ge1\,167$ with a check at the fourteen orders $1\,153\le n\le1\,166$. Table 2 addresses exactly this final window. The archives [7–9] describe the previous steps and supply the certificate data.

## 7. The last counterexample and its density domain

Suppose Theorem 2 fails. Take a counterexample $J$ of maximum order $n\in[1\,153,1\,166]$. Let $U$ be an independent set of maximum size $\alpha(J)$, and add a vertex adjacent exactly to $U$. The resulting graph $J^+$ has $e+\alpha(J)$ edges. The new vertex belongs to no triangle, so $\nu_3(J^+)=r$. A cut of $J^+$ restricts to a cut of $J$, so $b(J^+)\ge b(J)>2r$.

Since $n+1$ exceeds the order of the last failure, $J^+$ must fail the density hypothesis of (1). Integrality gives $2(e+\alpha(J)-r)\le\binom{n+1}{2}$, hence

$$
e-r\le\left\lfloor\frac{n(n+1)}4\right\rfloor-\alpha(J).\tag{10}
$$

The bound depends on the exact order and independence number. It applies to a counterexample of maximum order.

### 7.1 Induced paths and the density ceiling

Choose a maximal family of $t$ vertex-disjoint induced paths on three vertices. The remaining $u=n-3t$ vertices induce $c$ disjoint cliques of orders $s_1,\ldots,s_c$. Indeed, a connected component that is not complete has an induced three-vertex path along a shortest path between two nonadjacent vertices. Put $m=\sum_i\lfloor s_i/2\rfloor$.

Properly two-color each path. In each clique, pair as many vertices as possible and put the two endpoints of each pair on opposite sides. Flip the colors independently on each path, pair, and unpaired vertex. Exactly $2t+m$ edges are guaranteed to cross by this construction. Each other edge has endpoints in different independently flipped blocks and is internal with probability $1/2$. The expected internal cost is $(e-2t-m)/2$. Since $2r+1\le b(J)$, we obtain $4r+2+2t+m\le e$, and substituting (10) gives

$$
3r\le\left\lfloor\frac{n(n+1)}4\right\rfloor-2-2t-\alpha(J)-m.
$$

One vertex from each clique gives $\alpha(J)\ge c$, whence $\alpha(J)+m\ge\lceil(u+c)/2\rceil$. The sum is also at least one because $n\ge1$, including the case $u=c=m=0$.

In a clique of order $s_i$, label the vertices modulo $s_i$ and pack all triples of distinct labels summing to zero. Each pair has a unique candidate for its third label. An unused pair has the form $\{a,-2a\}$, so at most $s_i$ pairs are unused. The cliques therefore have at most $3r+u$ edges in total. Equivalently $\sum_i s_i^2\le6r+3u$, giving $c\ge\lceil u^2/(6r+3u)\rceil$ when $u>0$. There are $\binom n2-\binom u2$ pairs touching the paths. The endpoints of each of the $t$ paths give a distinct missing pair. With $q=\binom n2$ this proves

$$
\lfloor q/2\rfloor+1-2r\ \le\ e-3r\ \le\ u+q-\binom u2-t.
$$

These inequalities provide the first restriction on the upper edge of the density domain. The final archive adds constraints that retain selected edges of the induced paths and use the distribution of clique sizes in the cut estimate. The companion points to the structural lemmas and to the two arithmetic implementations of the resulting bound.

Set $y=r/n^2$ and $p=2e/n^2$. When $y\le33/1000$, the proof uses the inherited low-density estimate, valid from order $896$ in the certificate archive. Above that range, the verifiers apply (10) together with the induced-path, cut, and packing constraints at each order. For each $n$, the structural check starts from a previous upper bound on $r$ and excludes successive integers from above until it reaches one compatible with those constraints. If $r_n$ is the resulting upper bound, then $y\le r_n/n^2$. The largest ratio occurs at $n=1\,165$, with $r_n=112\,987$. Thus

$$
y\le \max_{1\,153\le n\le1\,166}\frac{r_n}{n^2}
 =\frac{112\,987}{1\,165^2}=\frac{112\,987}{1\,357\,225}.\tag{11}
$$

Passing the structural checks means that an integer remains in the arithmetic domain. The checks supply necessary conditions for a graph with those parameters. The archive records the fourteen upper bounds and the $5\,493$ structural checks that exclude $156$ values of $r$. The certificate domains contain all admissible pairs, including their boundaries.

## 8. Inequalities on nine sampled positions

Choose nine vertex labels independently and uniformly with replacement. The graph $D$ on the nine positions has an edge when the corresponding labels are adjacent in $J$. The two independent exact verifiers enumerate the $274\,668$ isomorphism types on nine vertices. The inequalities that enter the combination have nonpositive expectation in a counterexample. The multipliers are nonnegative rational numbers. The combinations are normalized by $W=\sum_j w_j>0$. If $L_j$ is an inequality evaluated on nine positions and $w_j$ is its multiplier, the verifier evaluates

$$
\Phi(D;y,p)=\frac1W\sum_j w_j L_j(D;y,p)=A_D+B_Dy+C_Dp.\tag{12}
$$

The $L_j$ include the integral transfer, the fractional packing inequalities, and the cut and square terms below. The coefficients use the block-design, capacity, and cap bounds certified for that band.

### 8.1 Transferring an integral packing

Let $\mu_s$ be the expected packing number on $s$ distinct uniformly sampled vertices. For $3\le s\le9$, sample nine vertices, fix a maximum packing, and restrict to a uniform $s$-subset. A packed triangle survives with probability $(s)_3/(9)_3$, where $(s)_3=s(s-1)(s-2)$. Hence $\mu_s\ge(s)_3\mu_9/(9)_3$.

Let $\mathcal B$ be a family of blocks of size at most nine on $V(J)$ such that each pair belongs to at most one block. Randomly permute the vertices and take a maximum triangle packing within each resulting block. Their union is an edge-disjoint packing in $J$ because distinct blocks use disjoint pairs. Thus

$$
r\ge \sum_{B\in\mathcal B}\mu_{|B|}
\ge \frac{\mu_9}{504}\sum_{B\in\mathcal B}(|B|)_3.\tag{13}
$$

Blocks of size at most two contribute zero. We can also average over block families. At a fixed order $n$ the design mixture is prescribed before $J$ is evaluated or $D$ is sampled. The transfer coefficient is therefore common to all sampled types at that order. Every coefficient in (12) uses the same recipe at that order.

Inequality (13) uses distinct labels. To translate it to sampling with replacement, the collision identity expands the distinct-label indicator over partitions of the nine positions. A partition with $k$ blocks contributes the indicator that labels agree within each block with coefficient $(-1)^{9-k}\prod_B(|B|-1)!$. These coefficients count signed permutations with the indicated cycle supports. Conditional on those equalities, $k$ independent labels remain, and the sampled type is reconstructed with the prescribed multiplicities. Partitions with at most two blocks give zero packing. The two verifiers evaluate the same identity using different counting methods. The block-size-nine design inputs for the last window use existence cases documented by Abel, Bluskov, and Greig [10, §9, Table 2].

### 8.2 Cut, fractional packing, and square inequalities

Since there are $36$ pairs of positions, $\mathbb E[e(D)/36-p]=0$. The cut inequalities construct bipartitions of $J$ from sampled labels and compare their expected cost with $b(J)\ge2r+1$. For the conditional-square inequalities, let $S$ denote the labels at the fixed positions. Let $X,X'$ denote the same statistic evaluated on two independent extensions of those positions. The extensions are independent given $S$, so

$$
\mathbb E[XX']=\mathbb E\!\left[\mathbb E[X\mid S]^2\right]\ge0.\tag{14}
$$

The combination includes the negative of the product. Its sign follows from conditional independence over the shared positions.

A typical fractional packing inequality starts with eight positions. The capacity $g_6$ of an edge $ij$ depends on the six free positions after $i,j$ are fixed. The cap $k_5$ of a triangle depends on the five free positions after that triangle is fixed. A symmetric assignment of local weights $z_T$ satisfies these capacities and caps. With $H=\mathbb E g_6>0$, give a physical triangle $xyv$ weight $\omega(xyv)=6\,\mathbb E[z_{123}\mid x,y,v]/(nH)$. Fix an edge $xy$ at positions 1 and 2. Put $z_{12k}=0$ whenever the three labels fail to form a triangle. A uniform third label contributes a factor $1/n$, and the six free positions are exchangeable. Thus

$$
\sum_{v:\,xyv\in\mathcal T(J)} \omega(xyv)
 =\frac{1}{H}\,\mathbb E\!\left[\sum_{k=3}^{8}z_{12k}\,\middle|\,x,y\right]
 \le\frac{\mathbb E[g_6\mid x,y]}{H}=1.
$$

The last equality holds because $g_6$ depends only on the six free positions, whose distribution is independent of $x,y$. An individual triangle has weight at most $6\,\mathbb E k_5/(nH)$.

If $6\,\mathbb E k_5\le aH$, the physical cap is $a/n$. Write $\rho$ for the rounding factor certified for that cap and $m_8$ for the sum of the local weights. The physical mass, divided by $n^2$, is $\mathbb E m_8/(56H)$, so $\rho\,\mathbb E m_8\le56Hy$. Averaging over the nine single-position deletions preserves the expectation. This transfer specifies what the tables of weights, capacities, and caps must verify before the inequality is used in (12).

### 8.3 Checking the vertices

An affine function on a polygon attains its minimum at a vertex. For each type $D$, the combination (12) is strictly positive at the certified vertices of its polygon. It follows that it is strictly positive for every admissible point in that polygon. The sample of a counterexample would then have $\mathbb E\Phi>0$, contrary to the expectation bounds used to construct $\Phi$.

**Table 2.** The fourteen certificates for orders $1\,153$ to $1\,166$. The last column gives the approximate minimum over the vertices in that row. The sign tests use exact fractions.

| Interval of $y$ | Restriction on $p$ | Vertices | Minimum |
| --- | ---: | ---: | ---: |
| $[0.033,0.050]$ | $[0.56,0.60]$ | 9 | $5.9991\cdot10^{-7}$ |
| $[0.033,0.050]$ | $[0.60,0.63]$ | 5 | $5.9999\cdot10^{-7}$ |
| $[0.050,0.056]$ | $[0.56,0.60]$ | 4 | $2.3415\cdot10^{-5}$ |
| $[0.050,0.056]$ | $[0.60,0.63]$ | 9 | $8.8368\cdot10^{-6}$ |
| $[0.056,0.059]$ | $[0.60,0.63]$ | 10 | $3.5626\cdot10^{-6}$ |
| $[0.059,0.062]$ | $[0.60,0.63]$ | 13 | $5.9951\cdot10^{-7}$ |
| $[0.062,0.068]$ | Full polygon | 11 | $5.9844\cdot10^{-7}$ |
| $[0.068,0.07575]$ | Full polygon | 14 | $4.3036\cdot10^{-7}$ |
| $[0.07575,0.078]$ | Full polygon | 13 | $5.8220\cdot10^{-7}$ |
| $[0.078,0.0795]$ | Full polygon | 7 | $5.4620\cdot10^{-7}$ |
| $[0.0795,0.081]$ | Full polygon | 6 | $4.9421\cdot10^{-7}$ |
| $[0.081,0.08175]$ | Full polygon | 10 | $5.9215\cdot10^{-7}$ |
| $[0.08175,0.0825]$ | Full polygon | 10 | $4.9182\cdot10^{-7}$ |
| $\bigl[0.0825,\;112987/1357225\bigr]$ | Full polygon | 19 | $5.0271\cdot10^{-8}$ |

The bands in the table cover all $945\,796$ admissible residual parameter pairs in the last window, including the boundaries and the join with the low-density range. The exact verifiers agree at all $140$ vertices after $140\cdot274\,668=38\,453\,520$ type comparisons per verifier. The inherited certificate covers all orders $n\ge1\,167$. This rules out a last counterexample and proves Theorem 2. ∎

*Proof of Corollary 3.* Use the notation of Lemma 4. If the clique has at most $2(h+r)$ edges, these cover all triangles. Otherwise $2e\ge\binom{|K|}{2}+2r+1$. Theorem 2 gives $b(J)\le2r$, and Lemma 4 applies. ∎

## 9. Proof materials and formal verification

The public proof archive [9] contains the fourteen rational certificates, the coverage tables, the output of both exact verifiers, and the Certo certificates. The files `resultado1153/TEOREMA-1153.md` and `resultado1153/fuentes-minimas/dominio_exacto.py` identify the domain at each order. The structural ceiling is checked in `descenso1153/verificar_techo.py`. The archived-record checker compares the vertex records and their digests. The Certo audit starts with the archived rational margins and confirms their positivity. The full physical replay rebuilds the tables and runs both exact verifiers.

The input manifest identifies `Tuza_split_1420_reproduccion.zip`, the historical archive of sources and inputs for the earlier cutoff $1\,420$. The physical replay uses it to prepare catalogs and columns inherited by the proof at $1\,153$. Preprint 1.0 does not include that file. The public bundle supports checking the archived records and margins, and the manifest gives the expected SHA-256 digest of the historical input.

The Palomar entry [7] records the asymptotic form of the cut theorem, the resulting asymptotic Tuza bound for split graphs, and the tower-height-$58$ reference bound at the revision identified in the formalization companion. The proof at $1\,153$ rests on the written mathematics and the rational certificates. Full Lean verification of this numerical cutoff remains open.

## Acknowledgments

The author is deeply grateful to his wife María Paz and his children Lucas, Juan Cristóbal, Francisca, Raimundo, and Benjamín for their love, patience, and support.

## Use of artificial intelligence and computational tools

Claude, by Anthropic, and ChatGPT/Codex, by OpenAI, were used to explore and check arguments and to prepare the manuscript. The computational verification uses Lean for the recorded formal results and rational arithmetic and Certo for the certificate checks described in the companion. The author remains responsible for the arguments, citations, code, and presentation. No AI system is listed as an author.

## References

[1] P. E. Haxell and V. Rödl. Integer and fractional packings in dense graphs. *Combinatorica* **21** (2001), 13–38. <https://doi.org/10.1007/s004930170003>.

[2] S. Norin and Y. R. Sun. Triangle-independent sets vs. cuts (2016). [arXiv:1602.04370](https://arxiv.org/abs/1602.04370).

[3] L. Chahua and J. Gutiérrez. On Tuza's conjecture in dense graphs. *Discrete Applied Mathematics* **377** (2025), 225–233. <https://doi.org/10.1016/j.dam.2025.06.049>.

[4] Z. Liu and Q. Zeng. Tuza's conjecture under an edge-count condition (2026). [arXiv:2610.15539](https://arxiv.org/abs/2610.15539).

[5] Z. Tuza. A conjecture on triangles of graphs. *Graphs and Combinatorics* **6** (1990), 373–380. <https://doi.org/10.1007/BF01787705>.

[6] T. Hicks. Tuza's conjecture for split graphs. Hexagon preprint (2026). [2612.03200v1](https://hexagonmath.org/2612.03200v1).

[7] J. P. Traverso Gianini. Tuza's conjecture for split graphs with a sufficiently large clique part. [Research draft v0.4](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/5750fc5303e03bace6719508802949acb113e406/manuscript/tuza-split-draft.md) (2026). [Palomar record PALOMAR-2026-12-04-000062](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062).

[8] J. P. Traverso Gianini. An explicit bound for Tuza's conjecture on split graphs. [Research draft v0.2](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/manuscript/explicit-bound/README.md) (2026).

[9] J. P. Traverso Gianini. [Tuza 1153 proof archive](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) (2026).

[10] R. J. R. Abel, I. Bluskov, and M. Greig. Balanced incomplete block designs with block size 9: Part III. *Australasian Journal of Combinatorics* **30** (2004), 57–73. [Journal PDF](https://ajc.maths.uq.edu.au/pdf/30/ajc_v30_p057.pdf).
