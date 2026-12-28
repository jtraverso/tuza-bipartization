# Fractional concentration of the unopened triangles

Use the [single-witness construction](SINGLE-RESERVES.md#3-how-many-can-remain-unopened) in a graph of order $n\ge19$ with unused graph $H$, $h=e(H)>2n-7$, and a maximum packing maximizing the squared unused degrees. Write $\mathcal T$ for the unopened triples. The following test includes the residual singles and the exceptions involving four or five vertices.

Give the triples weights $\lambda_T\ge0$ subject to
$$
 w_v=\sum_{T\ni v}\lambda_T\le1,\qquad x=\sum_T\lambda_T,\qquad z_v=1-w_v .
$$
These are capacities on **vertices**. No rounding into a triangle packing is required. Let $L$ denote the total weight on triples with degree sum $n-3$ having just one witnessed pair with exactly one witness. Then
$$
 \boxed{2h\le \frac{n^2}{2}-(n+3)x+\frac32x^2+L-\sum_v w_vz_v.} \tag{1}
$$

## A contact correction for the exceptional triangles

For each $T$ let $s_T$ be the sum of its unused degrees and
$$
 E_T=\sum_{v\notin T}(|N_H(v)\cap T|-1)_+.
$$
By the opening lemma $s_T\le n-3$. We claim $s_T+E_T\le n-3$ except for the triples counted in $L$, where the sum is $n-2$.

This is immediate for zero or one extra contact. If several pairs have witnesses, all witnesses coincide by the two-side rule. The common witness has degree $d$ and $E_T=2$. By the squared-degree exchange and the [four-vertex estimate](OPENING-TOGETHER.md#2-how-many-openings-are-guaranteed),
$$
 s_T\le\min(3d-6,n+2-d)\le n-5 .
$$
Indeed use the first bound for $d\le6$ and the second for $d\ge7$.

The only other possibility is a partner left unopened, with $E_T=2$. The common apex has degree $a$, and the four base endpoints have degrees at least $a+2$ by the [five-clique exchange](SINGLE-RESERVES.md#1-equality-supplies-an-opening). Thus $5a+8\le n+3$. The smaller of the two sums is at most $(n+3+a)/2\le n-5$ for $n\ge19$. This proves the claim.

## Proof of (1)

Write $A$ for the adjacency matrix of $H$ and $\mathbf 1$ for the vector of ones. The degree sum splits as
$$
 2h=w^\top A\mathbf 1+z^\top Aw+z^\top Az.
$$
The first term is $\sum_T\lambda_T s_T$. In the second term each triple contributes at most one contact per outside point before the extras. It contributes nothing at its own vertices. Consequently
$$
 z^\top Aw\le x(n-3x)-\sum_v w_vz_v+\sum_T\lambda_T E_T .
$$
Here each extra contact costs at most one because $z_v\le1$. Finally $z^\top Az\le(n-3x)^2/2$ by Mantel after replacing each vertex by independent copies proportional to its weight $z_v$. Use rational approximation for real weights. Adding the three estimates gives (1).

## What this forces

At order 19 the fractional matching number of $\mathcal T$ is strictly less than $14/3$ for $h=58$ and strictly less than $13/3$ for $h=59$. Indeed scale down to the indicated value of $x$ if necessary, use $L\le x$ and omit the nonpositive last term. The right sides in (1) are respectively $691/6<116$ and $353/3<118$. By finite linear programming duality there are nonnegative vertex weights of total below those same thresholds summing to at least one on every unopened triangle.

In either profile at most **four** unopened triangles are vertex-disjoint. Taking a maximal such family gives a set of at most twelve points meeting every unopened triangle. If $h=59$ and there are four disjoint triples, at least two of them must be in the class counted by $L$. Indeed for their indicator weights $\sum z_v=7$, so the last Mantel contribution can be sharpened from $49/2$ to $24$, giving $118\le116+L$. For $h=58$ four disjoint triples all without witnesses are already handled by [the equality cut](FOUR-DISJOINT.md).

For any order in the stated range, if $t=|\mathcal T|>0$ and $p$ is the largest multiplicity at a point, equal weights $1/p$ allow $x=t/p$ in (1). At order 19 this forces $p>3t/14$ or $p>3t/13$, respectively. It also bounds the number of triples away from a proposed set of centers by applying the same test to that subfamily. A fractional cover by itself does not bound the cost of restoring its support. The [joint restoration proof](JOINT-RESTORATION.md) needs a bound on that cost as well.
