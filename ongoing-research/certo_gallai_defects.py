"""Check the superadditivity step for chromatic defects."""
from certo import NonnegSpec
from certo.polynomials import Poly


def spec():
    a=Poly.var(("a","b"),"a")
    b=Poly.var(("a","b"),"b")
    return NonnegSpec(
        poly=(a+b)*(2*(a+b)+1)-a*(2*a+1)-b*(2*b+1),
        box={"a":(0,80),"b":(0,80)},
        degree=2,
        subdivide=0,
        title="Superadditivity of the complement-edge allowance",
    )
