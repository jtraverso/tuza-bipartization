"""Cloning every vertex k times keeps the density hypothesis.

A counterexample J of order n in the window has 4m >= n^2-n+2. Replace each vertex by a
clique of k clones. If the packing number were at most k^2 r + (k^2-1)/2, the claim is
the density hypothesis of the theorem at order kn. The last two hypotheses are products
of the first three; farkas --nonlinear only forms products of degree two by itself.
"""
from certo import Spec
from z3 import Reals


def spec():
    n, k, m = Reals("n k m")
    s = Spec()
    s.assume("order", n >= 18)
    s.assume("clones", k >= 2)
    s.assume("window", 4 * m >= n * n - n + 2)
    s.assume("window_k2", (4 * m - n * n + n - 2) * k * k >= 0)
    s.assume("order_clones_k", (n - 18) * (k - 2) * k >= 0)
    s.claim(4 * k * k * m + 2 * n * k * (k - 1) - 2 * (k * k - 1) > k * n * (k * n - 1))
    return s
