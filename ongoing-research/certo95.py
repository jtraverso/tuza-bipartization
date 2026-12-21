"""No sign changes in the five affine comparisons used by the integer book bound."""
from fractions import Fraction as F
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    x=Poly.var(("mu",),"mu")
    p=3*x-F(6,95)
    q=2*x-F(3,95)
    r=F(8539505,10**7)*x-F(93179278,95*10**8)
    poly=r*(p-3*r)*(q-2*r)*(2*q-p-r)*(p-q-r)-F(1,10**9)
    return NonnegSpec(poly=poly,box={"mu":(F(2,5),F(23,50))},degree=5,subdivide=0,title="Order 95, five comparisons for the cheapest integer book counts")
