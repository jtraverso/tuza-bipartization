"""Uniform lower bound on the gain from a matched witness request."""
from fractions import Fraction

from certo import NonnegSpec
from certo.polynomials import Poly


def spec():
    variables = ("p", "b", "theta")
    p, b, theta = (Poly.var(variables, name) for name in variables)
    single = 4 * p * b
    pair = 2 * (1 - 2 * p)**2
    return NonnegSpec(
        poly=theta * single + (1 - theta) * pair - Fraction(1, 4),
        box={"p": (Fraction(3, 10), Fraction(61, 200)),
             "b": (Fraction(21, 100), Fraction(11, 50)),
             "theta": (0, 1)},
        degree=3,
        subdivide=0,
        title="Each matched witness request adds at least one quarter",
    )
