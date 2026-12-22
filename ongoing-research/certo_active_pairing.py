"""Check the numerator of the reciprocal tangent after completing the square."""
from certo import NonnegSpec
from certo.polynomials import Poly


def spec():
    distance = Poly.var(("distance",),"distance")
    return NonnegSpec(
        poly=distance**2,
        box={"distance": (0,84)},
        degree=2,
        subdivide=0,
        title="Squared distance in the active sign pairing estimate",
    )
