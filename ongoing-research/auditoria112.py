"""Independent scalar audit of the transition to a last order in [112,127]."""
import json
from fractions import Fraction as F
from pathlib import Path

def require(cond):
    if not cond:
        raise ArithmeticError("audit failed")

bands = [row for c in 'abcd' for row in json.loads(
    Path(__file__).with_name('base112'+c+'.json').read_text())]
require(len(bands)==71 and sum(len(seq) for _,_,seq in bands)==215)
N=112
mu=F(23,50)
R=F(4,5)-F(43,50)/mu/N
P=3-6/mu/N
Q=2-3/mu/N
a=2/(P-R)
c=1-a*R
s=2*a+c
require(a>=0 and c>=0 and R>=F(729,1000))
require(a*R+c==1 and a*Q+c>=2 and a*P+c==3)
steps=0
for lo,hi,seq in bands:
    # Coefficient of each individual opening in the telescoping identity.
    v=[s,5,11,31][:len(seq)]
    require(1<=len(seq)<=4 and all(i<j for i,j in zip(v,v[1:])))
    for j in range(len(seq)):
        for first in range(len(seq)):
            t=[int(i<=first) for i in range(j+1)]
            lhs=-s*t[0]+sum(v[i]*(t[i-1]-t[i]) for i in range(1,j+1))
            rhs=-v[j]*t[j]+sum((v[i+1]-v[i])*t[i] for i in range(j))
            require(lhs==rhs)
            steps+=1
total=low=high=0
for n in range(112,128):
    # m=e-r after augmentation. Both integer extrema are attainable bounds.
    left=n*(n-1)//4+1
    right=n*(n+1)//4
    require(F(left,n*n)>=F(1,4)-F(1,4*N)+F(1,2*127**2))
    require(F(right,n*n)<=F(1,4)+F(1,4*N))
    pairs=n*(n-1)//2
    internal=pairs-(n*n//4)
    for r in range(pairs//3+1):
        if (right+r)*internal < (2*r+1)*pairs:
            continue
        require(12*r<n*n)
        total+=1
        if 200*r<=n*n:
            low+=1
        else:
            require(any(l*n*n<=r*10**6<=h*n*n for l,h,_ in bands))
            high+=1
print("PASS",total,"candidate (n,r) pairs",low,"low",high,"high",steps,"opening coefficients")
