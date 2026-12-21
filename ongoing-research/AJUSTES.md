# Reusing prices across bands

For each fixed $(n,r,m)$ recheck the full local constraints before reusing a certificate from another band. Different stages can use different certificates because they bound the same opening history. Retain any previously established output cap and use the input cap in the witness update.

The [selection file](seleccion.json) lists $[n,r,m,h]$. At position $i$ of $h$, $-1$ retains the old output cap. An integer $k\le-2$ selects stage $i$ of row $-2-k$ of [the discrete list](discreto.py) with divisor 103. Otherwise $k$ selects an entry in the stage bank with divisor 99. There are 12, 20, and 7 new choices. At $n\le98$ the pairing probability is at least $1/99$ and $1-(n/99)1_{u=v}$ is nonnegative. The sign numerator for entries in thousandths becomes $98ij-10^6+1000|i+j|$.

[The verifier](ajustes.py) discards the suggested cap from the optimizer, repeats the price checks, and removes each excluded triple once. The counts at orders 96, 97, and 98 fall from 462, 245, and 124 to [272](resto96.json), [120](resto97.json), and [60](resto98.json), respectively. The [next argument](DESCENSO97.md) treats these 452 profiles.

[Original research note and computation record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/ongoing-research/AJUSTES.md)
