"""Cut terms from a stochastically rounded count in one class."""
from functools import lru_cache

from active_pairs import active_patterns
from hybrid import demand

D=10**9
DEN=9*D

@lru_cache(None)
def tangent(n,j,anchor):
    demand(2<=anchor<=n-2 and j in (1,2,3))
    slope=D*j*(4-j)//(4*anchor**2)
    intercept=min(
        D*(s*j*(4-j)-(s*j%4)*(4-s*j%4))//(4*s*(s-1)) + slope*s
        for s in range(2,n-1)
    )
    return intercept,slope


def weight(a,j):
    return min(6*(a+1000)//j,6*(1000-a)//(4-j))


def balanced_values(flags,n):
    """Return intercept and slope contributions for each five-vertex type."""
    by={}
    for flag in flags:
        kind,r,j,anchor,mask,*a,w=flag
        demand(all(type(z) is int for z in flag) and kind==9 and r in (0,1,2))
        demand(w>=0 and 0<=mask<512 and len(a)==11 and max(map(abs,a))<=1000)
        demand(abs(a[9])==abs(a[10])==1000)
        intercept,slope=tangent(n,j,anchor)
        sel=[(mask>>s)&1 for s in range(9)]
        g=[weight(v,j)*m for v,m in zip(a,sel+[0,0])]
        if r not in by:
            by[r]=([[[0]*12 for _ in range(12)] for _ in range(9)],0)
        tables,old=by[r]
        by[r]=(tables,old+w)
        for s,K in enumerate(tables):
            charge=intercept-slope*(n-2)*sel[s]
            for x,h in enumerate(a):
                for y,k in enumerate(a):
                    K[x][y]+=w*(DEN*h*k-charge*g[x]*g[y])
                K[x][11]+=w*(DEN*h*a[s]-charge*g[x]*g[s])
    d=n-3
    out=[]
    for labels in active_patterns():
        value=rate=0
        for (r,s,x,y,h,j,l,a,b,c,f),mult in labels:
            if r in by:
                table,w=by[r]
                K=table[s]
                value+=mult*(d*(d-1)*f*K[x][y]+2*d*(h*K[x][9]+j*K[x][10]+l*K[x][11])+
                             2*(a*K[9][10]+b*K[9][11]+c*K[10][11]))
                rate+=mult*w
        out.append((value,rate))
    return out,DEN
