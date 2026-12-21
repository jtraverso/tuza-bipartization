"""Poda por perfiles, sin generación de grafos. Python 3.10+."""
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import json

L=[0]*21
for key,blocks in json.loads(Path(__file__).with_name("testigos20.json").read_text()).items():
    n=int(key)
    used=set()
    for t in blocks:
        if len(t)!=3 or len(set(t))!=3 or not set(t)<=set(range(n)):
            raise ValueError(t)
        used.update(combinations(sorted(t),2))
    if len(used)!=3*len(blocks):
        raise ValueError(n)
    L[n]=len(blocks)

def T(n):
    return n*(n-1)//4

def squares(n,s):
    a,b=divmod(s,n)
    return n*a*a+b*(2*a+1)

def average(n,e):
    if n<3:return 0
    q=comb(n,2)
    w=q-e
    triples=comb(n,3)
    t=max(0,(squares(n,2*e)-n*e+2)//3,
          triples-w*(n-2)+(squares(n,2*w)-2*w+2)//3)
    return (t*L[n]+triples-1)//triples

@lru_cache(None)
def cap(n,r):
    if r<0:return -10000
    if n<=2:return comb(n,2)
    top=comb(n,2)
    while average(n,top)>r:top-=1
    best=0
    for d in range(n):
        k=min(d//2,max(0,2*d-n))
        e=min(top,min(cap(n-1,r-j)+d+j for j in range(k+1)))
        if 2*e>=n*d:best=max(best,e)
    return best

@lru_cache(None)
def paired(n,e,r):
    # k parejas no adyacentes, resto clique. Basta un subconjunto por tamaño.
    best=e
    for k in range(min(n//2,comb(n,2)-e)+1):
        l=n-2*k
        if L[l]>r or comb(l,2)>e:continue
        gain=l//2
        for j in range(2,k+1):
            inside=max(0,e-comb(n,2)+comb(2*j,2)+k-j)
            div=j-1+j%2
            gain=max(gain,l//2+(inside+div-1)//div)
        best=min(best,gain)
    return (e-best)//2

@lru_cache(None)
def cost(n,e,r):
    if e<0 or r<0 or e>cap(n,r):return -10000
    if n<=2:return 0
    q=comb(n,2)
    bound=min(e*(q-n*n//4)//q,paired(n,e,r))
    if n>=16 and e-3*r>=(n-1)**2//4+1:
        bound=min(bound,r+int(e-3*r==(n-1)**2//4+1))
    if n>=16 and r>=3 and e-3*r>=(n-1)**2//4-1:
        bound=min(bound,2*r)
    if n<=15 and e-r>T(n):bound=min(bound,2*r)
    best=-10000
    for d in range(max(0,e-cap(n-1,r)),2*e//n+1):
        k=min(d//2,max(0,2*d-n))
        best=max(best,min(cost(n-1,e-d-j,r-j)+j+d//2 for j in range(k+1)))
    return min(bound,best)

if __name__=="__main__":
    for n in range(16,21):
        q=comb(n,2)
        pool=[(r,e) for r in range(q//3+1) for e in range(max(3*r,T(n)+1+r),q+1)
              if e*(q-n*n//4)>=(2*r+1)*q]
        small=[(r,e) for r,e in pool if e<=cap(n,r)]
        live=[(r,e) for r,e in small if cost(n,e,r)>2*r]
        print(n,len(pool),len(small),len(live),min(live),max(live))
        for r in sorted(set(r for r,e in live)):
            values=[e for s,e in live if s==r]
            if values!=list(range(min(values),max(values)+1)):raise ValueError(n,r)
            print(f"{r}:{min(values)}-{max(values)}",end=" ")
        print()
