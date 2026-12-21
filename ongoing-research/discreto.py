"""Discrete certificate propagation for the last possible order, with exact arithmetic."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement
from math import floor,ceil
from pathlib import Path
import json, terminal, verdiag as v
from verificar200 import require
def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())
rows=[z for j in "f e d2 d1 c i h g b a".split() for z in read("sector100"+j+".json")]
def fees(flags,aux):
    return ([sum(z[-1] for z in flags if z[0]==j) for j in range(3)],
        [sum(z[2] for z in aux if z[1] and z[0]==j) for j in range(2)])

@lru_cache(None)
def base(n,index):
    _,c,p,f,a=v.bank[index]
    require(len(c)==11 and c[6]==0 and min(c[7:])>=0 and c[9:]==[0,0])
    l=terminal.minimum_type(c[:7],f,terminal.prices(p,a,n,*c[7:9]))
    if audit:require(l==terminal.minima(c,p,f,a,n)/10**10)
    return l*10**10,c[:7],*fees(f,a),[0]*3

@lru_cache(None)
def regular(j):
    out=[]
    for y,c,p,f,a in rows[j][-1]:
        require(len(c)==7 and c[6]>=0)
        l=v.minimum_type(c,f,v.prices(p,a))
        if audit:require(l==v.minima(c,p,f,a)/10**10)
        out.append((l*10**10,c,*fees(f,a),p[-3:]))
    return out

def price(n,r,m,y,t,L,stage,post):
    # Integer site counts, scaled by n^4 * 103, except the witness count L.
    l,c,w,u,z=stage
    a=n*n
    P=2*(m+r-t)
    M=2*(m-2*r+2*y)
    B=m-3*r+t-2
    val=c[0]*a*a+(c[1]*P+c[2]*M)*a+c[3]*P*P+c[4]*P*M+c[5]*M*M
    val+=B*(w[0]*(a-P)+w[1]*(P-M)+w[2]*M+2*(u[0]*(r-t)+u[1]*(t-y)))
    val+=2*(t-y)*(z[0]*(a-P)+z[1]*(P-M)+z[2]*M)
    val+=10**10*y*a
    return 103*(val+c[6]*L*n)-(0 if post else w[0]*B*a)

def bound(n,r,m,U,H,s,stage,post=False):
    # Twice the polar form, evaluated at integer vertices of twice the simplex.
    pts=[(0,0),(U,U)] if post else [(0,0),(0,U),(U,U)]
    # The finite -2 in B is fixed, so evaluate midpoints at the original n.
    def evaluate(y,t):
        return price(n,r,m,y,t,H-s*t,stage,post)
    values=[evaluate(y,t) for y,t in pts]
    upper=max(values)
    for i,(y,t) in enumerate(pts):
        for j,(z,w) in enumerate(pts[:i]):
            upper=max(upper,2*evaluate(Q(y+z,2),Q(t+w,2))-(Q(values[i])+values[j])/2)
    return floor((upper-103*stage[0]*n**4)/(103*10**10*n*n))

def limit(n,r,m,j,mu=Q(43,100)):
    a=n*n
    # (60) with w=1, using the exact cut bound
    U=min(r,(a-1-4*(m-r))//8)
    U=min(U,bound(n,r,m,U,0,0,base(n,rows[j][2]),True))
    R=Q(4,5)+(Q(3,50)*mu-Q(29,10000))/(2*mu)-Q(24,25)/(mu*n)
    P=3-6/(mu*n)
    A=2/(P-R)
    C=1-A*R
    s=2*A+C
    require(A>0 and C>=0 and A*(2-3/(mu*n))+C>=2 and s<5)
    H=A*((m-r-1)/(4*mu)+mu*a/4-m+2*r)+C*r
    caps=[U]
    for stage,next_s in zip(regular(j),(5,11,31,63)):
        if U<0:break
        Y=bound(n,r,m,U,H,s,stage)
        H=H+(next_s-s)*U
        H=floor(H)
        s=next_s
        U=min(Y,U)
        caps.append(U)
    return caps

audit=False
if __name__=='__main__':
    import sys
    n=int(sys.argv[1])
    audit='audit' in sys.argv
    q=n*(n-1)//2
    counts=[0]*30
    left=[]
    for r in range(56*n*n//1000+1,(80*n*n+999)//1000):
        j=next(j for j,z in enumerate(rows) if z[0]*n*n<=10**6*r<=z[1]*n*n)
        for m in range(q//2+1,(n*n+3)//4):
            if (q-n*n//4)*(m+r)<(2*r+1)*q:continue
            caps=limit(n,r,m,j)
            if caps[-1]>=0:
                left.append([r,m,caps])
                counts[m-q//2-1]+=1
    print(n,len(left),counts,left[:3],flush=True)
    Path("open%d.json"%n).write_text(json.dumps(left,separators=(',',':')))
