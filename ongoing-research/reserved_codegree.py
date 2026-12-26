"""A rational lower price for the common free neighbors of reserved sides."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import gzip
import json
import sys

base = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(base))
import witness_cut as w

with gzip.open(base / "order60.json.gz", "rt") as archive:
    cert = json.load(archive)[2][3]
words = w.types()[0]
four = w.counts()[0][4]
tri = w.triangles(words, lambda z: z == [2, 2, 4])


def lines(n, total, den, slope):
    # For fixed triangle price, retain a supporting point for each edge count.
    y = {}
    for a, b, value in zip(four, tri, total, strict=True):
        e = F(comb(n,2)*int(a),6)
        z = F(int(value),int(den))-slope*F(comb(n,3)*int(b),4)
        if e not in y or y[e] > z:
            y[e] = z
    return y


def optimum(y,u):
    # Highest affine minorant evaluated at u. All pairwise intersections suffice.
    return max((min(z-p*(e-u) for e,z in y.items()),p)
               for a,b in y.items() for c,d in y.items() if a<c
               for p in [(d-b)/(c-a)])


for n in range(56,60):
    vals, den, _ = w.values(cert,n,cert["k"])
    y0 = lines(n,vals,den,0)
    slope = F(38,100000)
    baseline,p = optimum(y0,1)
    intercept = baseline-p
    # Check the entire affine certificate, including the extremal types.
    tight = []
    for a,b,value in zip(four,tri,vals,strict=True):
        e = F(comb(n,2)*int(a),6)
        h = F(comb(n,3)*int(b),4)
        slack = F(int(value),int(den))-intercept-p*e
        if slack < slope*h:
            raise ArithmeticError((n,a,b,slack))
        if slack == 0:
            tight.append(e)
    if min(tight) != 0 or max(tight) < 100:
        raise ArithmeticError("supporting line")
    print("PASS",n,"types",len(vals),"width",cert["k"],"intercept",intercept,
          "edge price",p,"optimal through",max(tight))
print("gain at (0,16,84)",slope*(4*84+3*16))
