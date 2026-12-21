"""Movement constants for orders 80 through 90."""
from fractions import Fraction as Q
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    # x = 1/(0.43 n), P=3-6x, Q0=2-3x and R as in the proof.
    x=Poly.var(("x",),"x")
    P=3-6*x
    R=Q(85395,100000)-Q(886,1000)*x
    lo=Q(100,43*90)
    hi=Q(100,43*80)
    return NonnegSpec(poly=P-3*R,box={"x":(lo,hi)},degree=1,subdivide=0,
                      title="Paired movement, P minus three R from order 80 through 90")
