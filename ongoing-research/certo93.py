"""Compare the exact margin returned by finish93.py with 3/200."""
from fractions import Fraction as F
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    x=Poly.var(("x",),"x")
    delta=F(111995045357,7207500000000)-F(3,200)
    return NonnegSpec(poly=delta*(1+x),box={"x":(0,1)},degree=1,subdivide=0,
                      title="Order 93, verified minimum minus 3/200")
