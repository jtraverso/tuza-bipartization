"""Second propagation by direct bilinear polarization, including finite rounding."""
from discreto import rows, v, terminal, require, read
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from math import floor
import sys

@lru_cache(None)
def local(n,idx,post):
    if post:
        _,a,c,t,x=v.bank[idx]
        z=terminal.minima(a,c,t,x,n)
    else:
        j,i=idx
        _,a,c,t,x=rows[j][-1][i]
        z=v.minima(a,c,t,x)
    w=[sum(p[-1] for p in t if p[0]==j) for j in range(3)]
    b=[sum(p[2] for p in x if p[1] and p[0]==k) for k in range(2)]
    return z,a,c[-3:],w,b

def step(n,r,m,U,H,s,idx,post=False):
    z,a,c,w,b=local(n if post else 0,idx,post)
    N=n*n
    def corner(y,t):
        gain=m-3*r+t-2
        p=2*(m+r-t)
        l=2*(m-2*r+2*y)
        mass=(N-p,p-l,l)
        cut=sum(f*g for f,g in zip(mass,w))
        if not post:
            cut-=F(N*w[0],103)
        cut+=2*b[0]*(r-t)+2*b[1]*(t-y)
        fee=2*sum(f*g for f,g in zip(mass,c))
        return ((N,p,l,gain,t-y),
                (N*a[0]+p*a[1]+l*a[2]+10**10*y, p*a[3]+l*a[4],l*a[5],cut,fee),
                n*a[6]*(H-s*t))
    pts=[corner(0,0),corner(U,U)]
    if not post:pts.append(corner(0,U))
    def polar(i,j):
        return sum(x*y for x,y in zip(i[0],j[1]))+i[2]
    high=max(polar(i,j)+polar(j,i) for i,j in combinations_with_replacement(pts,2))
    return min(U,(high-2*z*N*N)//(2*10**10*N))

def scan(n):
    mu=F(43,100)
    R=F(4,5)+(2*(6*mu/100-F(29,10000))-F(96,25*n))/(4*mu)
    a=2/(3-6/(mu*n)-R)
    c=3-a*(3-6/(mu*n))
    require(a*R+c==1 and a*(2-3/(mu*n))+c>=2 and min(a,c)>=0)
    count=0
    remaining=[]
    for r in range(n*n//12+1):
        if not 56*n*n<1000*r<80*n*n: continue
        j=next(i for i,z in enumerate(rows) if z[0]*n*n<=10**6*r<=z[1]*n*n)
        for e in range(n*(n-1)//4+1+r,(n*n-1)//4+1+r):
            if e*(n*(n-1)//2-n*n//4)<(2*r+1)*(n*(n-1)//2):continue
            count+=1
            m=e-r
            u=step(n,r,m,(n*n-1-4*e+8*r)//8,0,0,rows[j][2],True)
            trace=[u]
            for i in range(3):
                if u<0:break
                s=[2*a+c,5,11][i]
                h=a*((e-2*r-1+mu**2*n*n)/(4*mu)-e+3*r)+c*r
                if i:
                    h=floor(h+(5-2*a-c)*trace[0])
                    if i==2:h+=6*trace[1]
                u=step(n,r,m,u,h,s,(j,i))
                trace.append(u)
            if u>=0:remaining.append([r,m,trace])
    require(remaining==read("open%d.json"%n))
    print("PASS",n,count,len(remaining),flush=True)

for n in map(int,sys.argv[1:]):scan(n)
