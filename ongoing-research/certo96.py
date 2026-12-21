"""All 45 last-step gaps must be at least 4/5, in the units of DESCENSO96."""
from pathlib import Path
from math import comb
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cierre96 import stage, read, audit, margin, second, product
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    data=read('cierre96.json')
    row=stage(data,96,3)
    other=audit(data,96,3)
    gaps=[]
    for r,m,count,*ranges in read('rigidez96.json'):
        if count:
            for v,u in product(*(range(a,b+1) for a,b in ranges[1:3])):
                gap=margin(r,m,v,u,row)
                if gap!=second(r,m,v,u,other):raise ValueError("mismatch")
                gaps.append(gap-Q(4,5))
    if len(gaps)!=45:raise ValueError("domain")
    x=Poly.var(("x",),"x")
    poly=sum(d*comb(44,i)*x**i*(1-x)**(44-i) for i,d in enumerate(gaps))
    return NonnegSpec(poly=poly,box={"x":(0,1)},degree=44,subdivide=0,title="Order 96, all 45 gaps minus 4/5")
