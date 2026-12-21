"""One scalar reserve for the order-94 certificate."""
import sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit94 import gaps
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    x=Poly.var(("x",),"x")
    delta=min(gaps())-F(79,1000)
    return NonnegSpec(poly=delta*(1+x),box={"x":(0,1)},degree=1,subdivide=0,
                      title="Smallest selected order-94 gap minus 0.079")
