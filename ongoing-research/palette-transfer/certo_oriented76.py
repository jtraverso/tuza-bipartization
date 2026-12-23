"""Nonnegativity of the orientation-sensitive quadratic in the movement bound."""
from fractions import Fraction as Q
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    s=Poly.var(("s",),"s")
    p=Q(30575,100000)
    b=Q(20874,100000)
    alpha=Q(31652,100000)
    I=1+p-2*b-p*p
    J=1+b-2*p+alpha
    E=b+(p-b*b-alpha)*s+(p-p*p-b)*s*s
    return NonnegSpec(poly=E-(J+(I-J)*s)**2/4,box={"s":(Q(0),Q(1))},degree=2,subdivide=0,
                      title="Orientation-sensitive movement square")
