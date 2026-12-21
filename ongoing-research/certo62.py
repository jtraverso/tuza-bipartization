"""Degree and crossing inequalities in the 73-edge case."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from math import comb
from degrees62 import reserves
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    x=Poly.var(("x",),"x")
    v=list(reserves())
    d=len(v)-1
    f=sum((z+1)*comb(d,i)*x**i*(1-x)**(d-i) for i,z in enumerate(v))
    return NonnegSpec(poly=f,box={"x":(0,1)},degree=d,subdivide=0,
                      title="Order 16, one plus each integer reserve at 73 edges")
