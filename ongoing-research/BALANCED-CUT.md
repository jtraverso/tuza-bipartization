# Cut tests using a balanced random count

Fix two ordered distinct roots and assign them deterministic signs.
Every other vertex has a prescribed sign mean $a_i$ and probability
$p_i=(1+a_i)/2$ of a positive sign. The two colors of its edges to the
roots determine both $a_i$ and whether it belongs to a selected class.
Let $s$ be the number of vertices in that class.

## Rounding the selected class

Fix $0<\theta<1$. Set $K$ to $\lfloor s\theta\rfloor$ or
$\lceil s\theta\rceil$ so that $\mathbb E K=s\theta$. Conditional on
$K$, choose a uniform $K$-subset of the selected class and write
$\xi_i$ for its membership indicators. For $i\ne j$ in that class,
with $\rho=\{s\theta\}$, exchangeability gives
$$
 4\operatorname{Cov}(\xi_i,\xi_j)
 =-\frac{4[s\theta(1-\theta)-\rho(1-\rho)]}{s(s-1)}
 =-d_\theta(s).
$$
Indeed the variance of $K$ is $\rho(1-\rho)$, so
$\rho(1-\rho)=s\theta(1-\theta)+s(s-1)\operatorname{Cov}(\xi_i,\xi_j)$.

For each selected vertex put
$$
 w_i=\min\left\{\frac{p_i}{\theta},\frac{1-p_i}{1-\theta}\right\}.
$$
Conditional on the membership indicators, draw the signs independently
with positive probability $p_i+w_i(\xi_i-\theta)$. Both possible
probabilities lie in $[0,1]$, and the unconditional probability is $p_i$.
For an edge within the selected class the expected product is
$a_i a_j-w_i w_j d_\theta(s)$. Give all other vertices independent
signs with their prescribed means. For every other edge the expected
product is $a_i a_j$. There is no edge within the selected class when
$s<2$.

## A five-vertex expression

Use $\theta=j/4$ for $j\in\{1,2,3\}$. For each integer
$2\le s\le n-2$ set $z=js\bmod4$. Then
$$
 d_\theta(s)=\frac{s j(4-j)-z(4-z)}{4s(s-1)}.
$$
Choose a positive integer anchor $A\in[2,n-2]$ and take
$$
 D=10^9,\qquad
 \mu=\left\lfloor\frac{D j(4-j)}{4A^2}\right\rfloor,\qquad
 \lambda=\min_{2\le s\le n-2}\bigl(\lfloor Dd_\theta(s)\rfloor+\mu s\bigr).
$$
This gives an affine lower bound $d_\theta(s)\ge(\lambda-\mu s)/D$.
The upper bound on the expected sign product therefore uses
$-(\lambda-\mu s)w_iw_j/D$ on each selected edge.

A third uniformly sampled distinct root $z$ replaces $s$ by
$(n-2)\mathbf 1_{\{z\text{ selected}\}}$ inside this affine term.
The conditional expectation of the resulting expression is unchanged.
The edge endpoints and the three roots therefore fit in the same
five-vertex enumeration as in the [earlier cut tests](ACTIVE-PAIRING.md).
Terms with an endpoint equal to a root keep their exact multiplicities.

## Checked examples at order 78

The two opening histories below use the same stage-twelve record.
Removing all balanced-count terms leaves each history feasible for
that comparison. Including the terms gives a strictly positive
contradiction margin in both cases.

| $r$ | $m=e-r$ | Opening counts $(t,v,u)$ | Margin, rounded down |
|---:|---:|---:|---:|
| 402 | 1502 | $(0,47,176)$ | 3.579130 |
| 402 | 1502 | $(1,47,176)$ | 4.160647 |

~~~console
python -B check_balanced_pairs.py
~~~

The verifier checks the finite affine bounds and both comparisons using
integer and rational arithmetic. These exclusions concern particular
opening histories at order 78.
