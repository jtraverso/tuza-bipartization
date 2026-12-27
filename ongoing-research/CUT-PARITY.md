# A parity bound for optimized cuts

**Theorem.** Suppose $J$ has 18 vertices, 100 edges, minimum degree at least ten, and a perfect matching in its complement. Then it has a cut of size at least 58.

We prove this without listing graphs. The two tools below apply to other orders as well. We use [the balanced-sum and additive-weight arguments](FREE-PAIR.md) throughout. Write $\partial(S)$ for the cut size.

## Two general inequalities

For $2k$ blocks split uniformly into two groups of $k$, let $\epsilon_i$ indicate the side by a sign. For a set of $s$ positions the expected sign product is
$$
 M_s=\begin{cases}0&s\text{ odd},\\
 (-1)^j\binom kj/\binom{2k}{2j}&s=2j.
 \end{cases}
$$
Indeed the coefficient of $z^s$ in $(1-z^2)^k$ sums these products over all sets of that size. If extra vertices choose sides after this split, let $Y$ be the resulting cut size. Write $\chi_P$ for the product on the blocks of odd original degree sum, and $\eta$ for the product of assigned signs of the extra vertices of odd degree. Counting the degrees on the minus side gives $(-1)^Y=\chi_P\eta$. Thus any integer ceiling $C$ on all cuts satisfies
$$
 C\ge \mathbb E Y+\frac{1-(-1)^C\mathbb E(\chi_P\eta)}2. \tag{1}
$$
Equality forces the pointwise deficit to be exactly zero or one according to parity.

A second inequality uses $m$ blocks with integer weights between them. Suppose a set of $j$ blocks has internal weight $W$ and degree sum $F$ in the weighted graph. Write $D_i$ for the degrees outside. Adding one block and using the cut ceiling gives
$$
 (m-j-2)W+F\ge\sum_{i\text{ outside}}\left\lceil (F+D_i-C)/2\right\rceil. \tag{2}
$$
Indeed, the new internal weights sum to $(m-j)W+F-2W$. Lower bounds for larger sets can be substituted term by term on the right. Both (1) and (2) are valid independently of the order and packing number.

For example, if a graph of even order $2m$, $m$ odd, has a perfect matching in its complement, release any one pair of even degrees $a,b$. Put $k=(m-1)/2$ and let $g_k(d)$ be the expected absolute signed sum of $d\bmod(2k)$ ones on the $2k$ balanced positions, as in [the balancing lemma](FREE-PAIR.md). It follows from (1) that
$$
 C\ge \frac{k(e-a-b)}{2k-1}+\frac{a+b+g_k(a)+g_k(b)}2+
 \frac{1-(-1)^C M_{|P|}}2 .
$$
This is a sufficient exclusion whenever the right side exceeds $C=e-2r-1$. In particular for odd $C$ and even $k$ the last term is at least $(k-1)/(2k-1)$, since the negative moments have magnitude at most $1/(2k-1)$ by consecutive binomial ratios.

## Nine pairs

Suppose all cuts have size at most 57. Use the nine matched pairs as blocks. Their degree sums total 200. If all are at least 22, their excesses over 22 sum to two. For three blocks write $F=66+s$. When $s=0$, the sum on the right of (2) is at least 96. When $s=1$, one outside block has excess one and the sum is 97. When $s=2$, the sum is 102. Consequently all triples have internal weight at least eight. Each pair of blocks of total degree at most 45 has weight at least $\lceil(7\cdot8-45)/5\rceil=3$, and at degree 46 at least two. A block of degree 22 would have degree at least $7\cdot3+2=23$.

Free a minimum pair $x,y$. Its degrees are $10,11$ or $10,10$. The other eight blocks have weight $100-d(x)-d(y)$. By (1) of [the earlier proof](FREE-PAIR.md), the mean deficit below 57 after optimizing both placements is at most $2/7$ or $3/7$, respectively.

## One odd free degree

Suppose the degrees are ten and eleven. We first justify using balanced neighbor counts. The counts in the eight blocks are zeros, ones and twos. For degree ten a nonminimal pattern gives absolute mean at least $54/35$ instead of $6/7$, as shown in the earlier proof. Half this increase exceeds $2/7$.

For degree eleven, two zeros leave five twos and one one. Condition on a plus at the one. The count of selected twos among the remaining three has frequencies $5,20,10$ for $1,2,3$ out of 35, giving absolute mean $75/35$. The increase over $9/7$ again suffices. With one zero the mean is $9/5$ by the earlier calculation. The sign of the imbalance is opposite the zero position except with probability $4/35$. Its correlation with $\chi_P$ is therefore at most $1/7+8/35$ by the moments (the full product is one). Yet for a ceiling of 57 the correlation must be at least $3/7$ by (1), since the free vertex takes the opposite sign to the imbalance.

Thus the degree-ten vertex has extra neighbors in a pair $S$ of positions and the degree-eleven vertex in a triple $T$. The latter imbalance has sign
$$
 M=(\sum_{i\in T}\epsilon_i-\chi_T)/2 .
$$
We need $\mathbb E M\chi_P\ge3/7$. Replace $P$ by its complement if necessary so that its odd size is one or three. Unless it is a singleton in $T$, every singleton term has expectation at most $3/35$ after multiplication by $\chi_P$, and the negative product contributes at most $1/7$ before division by two. For $P=\{p\}$ in $T$ the correlation is exactly $3/7$. Equality holds throughout.

Write $T=\{p,i,j\}$. Denote the separation indicator of two positions by $c_{ij}$, and similarly write $c_S$ for a pair. The deficit is one exactly when $p$ lies opposite both $i,j$, so it equals $(c_{pi}+c_{pj}-c_{ij})/2$. The free contributions are $6-c_S$ and $7-(c_{pi}+c_{pj}+c_{ij})/2$. Adding back the deficit shows that subtracting one unit each from the pairs $S$ and $\{i,j\}$ gives constant balanced cuts.

The adjusted weights total $79-2=77$, hence are $h_i+h_j$ with $\sum h_i=11$. For a position $l$, let $a_l$ count the subtracted pairs containing it. Its original degree sum is
$$
 6h_l+13+2a_l+\mathbf1_{\{l=p\}}\ge21 .
$$
Integral $h_l$ are at least one and require at least five ones, each with $a_l\ge1$, though $\sum a_l=4$. Nonintegral half-integers must all be at least $3/2$, since $a_p\le1$. This too contradicts the sum.

## Two even free degrees

Now both degrees are ten. The parity penalty in (1) is at least $3/7$. Thus both neighbor patterns are balanced, $P$ has size two or six, and every deficit equals the indicator that the two positions of the smaller set $T$ among $P,P^c$ lie together. Let $S_1,S_2$ be the two extra-neighbor pairs. The optimized contributions are $6-c_{S_i}$. Adding the deficit $1-c_T$ shows that subtracting a unit from each of $S_1,S_2,T$ again gives constant cuts with total weight $80-3=77$. Now
$$
 D_i=6h_i+13+2a_i+\mathbf1_{\{i\in T\}}\ge20,\qquad
 a_i=\#\{j:i\in S_j\},\qquad\sum h_i=11.
$$

Place three blocks on one side and the remaining five on the other. Put both free vertices with the three. If the selected $h$ values sum to $H$, the cut has size
$$
 33+2H+14-2\#\{j:S_j\text{ contained in the three}\}+c_T .
$$
Indeed each free vertex sees at least five edges across, and the restored pair accounts for the possible separation. No pair of positions with $h_i+h_j\ge4$ can be one of the three subtracted pairs, since the original weight is at most four.

In the integral case all $h_i\ge1$ and the only possibility is three twos and five ones, by the sum and pair bounds. Selecting the three twos gives at least 59. In the nonintegral case an entry below $3/2$ must be $1/2$ and requires $a_i=2$. There are one or two such positions. With two, the three largest sum to $11/2$ and neither extra-neighbor pair is contained in them, giving at least 58.

Let $p$ be the unique position of value $1/2$. The seven other blocks have value $3/2$. At least five of these seven belong to neither $S_j$ and will be called ordinary. Fix an ordinary block $Q$. Put $Q$ with any three of the other six large blocks, and put both free vertices with $Q$. These placements are optimal because $p$ is opposite. The internal degree sum at $Q$ is 11, plus one if $Q\in T$ and its partner in $T$ is on the same side.

If $Q\notin T$, this sum is 11 and $D_Q=22$. There is a choice separating $T$, yielding a maximum cut of size 57. Both vertices of $Q$ are then individually balanced, so their degrees are even. For every other choice they must also be balanced, since any improvement would be at least two and the deficit is at most one. Varying the three companions as in the earlier proof gives a vertex seeing exactly one neighbor in each other large block. Its degree is ten by the minimum degree and the bound $6+2+2=10$.

If $Q\in T$, choose three companions avoiding its partner. Now the cut has size 57, the internal sum is 11 and $D_Q=23$. The two internal counts must equal the floors of the corresponding half-degrees. Varying the three companions among the allowed blocks shows that one vertex sees exactly one neighbor in each allowed large block. Its internal count is at most five, so it has degree ten or eleven and sees both free vertices. If its partner block is large, it sees both vertices there. Including that partner among the companions increases the internal count to six. Degree ten would allow a gain of two at deficit one, so the degree is eleven in this case.

Take these vertices from five ordinary blocks. They are independent except possibly for the pair $T$, since between any other two of their blocks the unique nonedge joins the selected vertices. If there is one edge, both its ends have degree eleven. In either case the cut at the five vertices has size $L\ge50$. Let $a\le1$ count their internal edges. Add a uniform triple of the remaining thirteen to their side. The expected cut is
$$
 \tfrac{10}{13}L+\tfrac{30}{78}(100-a-L)
 \ge \tfrac{500}{13}+\tfrac{30}{78}\cdot49>57 .
$$
This final contradiction proves the theorem.
