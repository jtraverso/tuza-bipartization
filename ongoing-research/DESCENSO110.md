# Finite corrections at 110 and 111

For the last admissible order,
$$
 \binom n2+1\le 2(e-r)\le\binom{n+1}2.
$$
Set $N=110$. The [low-density lemma](PODA80.md) covers $x\le0.0065$. The other bands use [the 112 argument](DESCENSO112.md) with
$$
 -1/(4N)+1/(2\cdot111^2)\le\epsilon\le 1/(4N).
$$
Since a counterexample has $b\ge2r+1$, after removing $tn^2$ reserved sides the cut excess satisfies
$$
 2(e-2r-1)/n^2-(d-t)\le d-4x+t-2/111^2.
$$
Keeping the unit of slack in the witness estimate gives
$$
 H_0=a\left(\frac{1/4-h-1/(4N)}{4\mu}+\frac\mu4-\frac14+2h+\frac1{4N}\right)+ch .
$$
For the last admissible order $96\le n\le111$, the outer bands with $x\le0.056$ or $x\ge0.080$ also use these comparisons with their own lower order endpoint. The intermediate density bands at 110 and 111 complete this step. [The verifier](verificar110.py) applies the local tests and backward recurrence with these endpoints. Its minimum margin is
$$
 \frac{6368791513926316724814651338899}{10849008025280576250000000000000000000}.
$$

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/DESCENSO110.md)
