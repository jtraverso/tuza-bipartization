# Coupling the two moves of a single-witness triangle

In the [movement inequality](DESCENSO97.md), retain the notation of Section 2. Thus $D$ is the auxiliary graph, $S$ the number of single-witness pieces divided by $n^2$, and $\eta=1/n$. Each such piece has two arms $ji,jk$ directed from its center $j$ and a reserved edge $ik$. The arms, the reserved edge, and $D$ are pairwise edge-disjoint. For a fixed pivot $j$, the opposite edges $ik$ of pieces centered there form a matching among the arm neighbors, since two such edges sharing $i$ would reuse $ji$.

**Lemma.** In the estimate
$$
 2u+Q b_2+P A+R S\le K/(4\mu)+\mu/4-d+3x
$$
one may replace $R=0.85395-0.932/(\mu n)$ by
$$
 R_*=0.85395-0.886/(\mu n).
$$

**Proof.** Start with the same cut at the neighborhood of the pivot in $D$. At a center pivot $j$, neither $i$ nor $k$ starts on the neighborhood side. Move $i$ alone with probability $p$, $k$ alone with probability $p$, and neither with probability $1-2p$, where $p=0.303$. Use independent choices on distinct pairs and keep the independent moves of probability $b=0.2112$ for the other arm neighbors. No vertex receives two instructions.

All one-vertex expectations are unchanged. The only changed joint probabilities on edges are on the matched pairs themselves. Each such edge formerly crossed after the moves with probability $2p(1-p)$ and now crosses with probability $2p$. In particular, the improvement is measured on the actual cut before any lower estimates. It can be added to the old lower bound even if some of its estimates were slack. Averaging the pivot and normalizing the cut by $n^2$ adds $2p^2\eta S$. Dividing by $4\mu$ in the final rearrangement gives the exact coefficient
$$
 0.8539505-\frac{1-(2p^2+b^2)/2}{\mu n}
 =0.8539505-\frac{0.88588828}{\mu n}.
$$
Rounding down gives the claim.

For $\mu=0.43$ and $80\le n\le90$, take $a=2/(P-R_*)$ and $c=1-aR_*$. Positivity of $P-3R_*$ implies $a>0$ and $c\ge0$. Also $aQ+c\ge2$ follows from $2Q-P=1\ge R_*$, and $2a+c<5$ from $P>2$ and $R_*<1$. The [Certo certificate](certo_pairmove.cert.json) covers the scalar positivity test on the full interval. Its role is independent of the combinatorial coupling.

~~~console
certo verify certo_pairmove.cert.json --spec certo_pairmove.py --expect sign --complete
~~~

The matching is a simultaneous choice of pivot moves. It need not extend to a matching of all reserved edges across different pivots.
