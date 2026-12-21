"""Final scalar checks for 16–20 and the two capacity-four boundary cases."""
from pathlib import Path
from math import comb
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cuatro import gaps
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    # Keep the smallest integer reserve for each scalar condition over the five orders.
    values=[min(column) for column in zip(*(gaps(n) for n in range(16,21)))]
    values.extend(e-12-53+1 for e in (65,66))
    x=Poly.var(("x",),"x")
    d=len(values)-1
    poly=sum((z-Q(1,2))*comb(d,i)*x**i*(1-x)**(d-i) for i,z in enumerate(values))
    return NonnegSpec(poly=poly,box={"x":(0,1)},degree=d,subdivide=0,title="Dense leave, integer reserves for orders 16 to 20")
