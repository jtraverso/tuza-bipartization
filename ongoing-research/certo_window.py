"""Movement constants for orders 91 through 93."""
from fractions import Fraction as Q
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    # x = 1/(0.43 n), P=3-6x, Q0=2-3x and R as in the proof.
    x=Poly.var(("x",),"x")
    P=3-6*x
    R=Q(85395,100000)-Q(932,1000)*x
    lo=Q(100,43*93)
    hi=Q(100,43*91)
    return NonnegSpec(poly=P-3*R,box={"x":(lo,hi)},degree=1,subdivide=0,
                      title="Movement, P minus three R from order 91 through 93")
