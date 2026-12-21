"""Interpolation in the neighborhood matching argument."""
from certo import NonnegSpec
from certo.polynomials import Poly
from fractions import Fraction as Q

def spec():
    names=("d","h","k")
    d,h,k=[Poly.var(names,v) for v in names]
    j=h+k
    def pairs(x):
        return Q(1,2)*x*(x-1)
    def f(x):
        return pairs(x)+x*(d-x)+pairs(2*j+1-2*x)
    return NonnegSpec(poly=k*f(0)+h*f(j)-j*f(h),
                      box={v:(Q(0),Q(16)) for v in names},degree=3,subdivide=0,
                      title="Endpoint interpolation for the pivot matching bound")
