"""Motor de perfiles reforzado.
F(n,e,s,dl): cota superior probada de b(G) para todo G de orden n, e aristas, nu<=s, grado minimo>=dl. NEG = no existe.
Entradas: tablas exactas <=11, asertos computados 13..15 del repo (reserve16, capacidades 5-10), teorema <=THM.
Diferencia con engine.py: el emparejamiento garantizado usa el corte prohibido (autoconsistente en B) y los asertos."""
import sys,os
from functools import lru_cache
from math import comb
import ventana20 as V
import reserve16 as R16
from ge import gm
sys.setrecursionlimit(100000)
NEG=-10000
THM=int(os.environ.get("THM","16"))
exact={}
def load(nb=11):
    for n in range(4,nb+1):
        q=comb(n,2); R=q//3+2
        t=[[[NEG]*(n+1) for _ in range(R+1)] for _ in range(q+1)]
        try:
            for line in open(f"profd{n}.txt"):
                e,r,d,b,c=map(int,line.split()); t[e][r][d]=max(t[e][r][d],b)
        except FileNotFoundError:
            for line in open(f"prof{n}.txt"):
                e,r,b,c=map(int,line.split())
                for d in range(0,min(n-1,2*e//n)+1): t[e][r][d]=max(t[e][r][d],b)
        for e in range(q+1):
            for r in range(R+1):
                for d in range(n-1,-1,-1): t[e][r][d]=max(t[e][r][d],t[e][r][d+1])
            for r in range(1,R+1):
                for d in range(n+1): t[e][r][d]=max(t[e][r][d],t[e][r-1][d])
        exact[n]=t
load()
# asertos computados del repo: (n,E,s)->B
assert_={}
def add(n,E,s,B):
    k=(n,E); assert_.setdefault(k,[]); assert_[k].append((s,B))
def repo_asserts():
    init={(e,r,2*r) for r in range(13,41) for e in range(max(61+r,3*r),V.cap(16,r)+1) if e-3*r<53 and V.cost(16,e,r)>2*r}
    rows=init
    for n in (16,15,14):
        rows=R16.children(n,rows)
        for E,S,B in rows: add(n-1,E,S,B)
    for s in (5,6,7):
        for E in range(53+s,106): add(15,E,s,2*s-4)
    for E in range(61,106): add(15,E,8,12)
    for E in range(62,106): add(15,E,10,16)
if not os.environ.get("NOASSERT"): repo_asserts()
extra=os.environ.get("EXTRA")
if extra:
    for l in open(extra):
        n,E,s,B=map(int,l.split()); add(n,E,s,B)
def M(n): return n*(n-1)//4+1
def T(n): return n*n//4
@lru_cache(None)
def guar(n,d,cutcap):
    k=min(d//2,max(0,2*d-n))
    while k<d//2:
        U=max(comb(2*k+1,2),comb(k,2)+k*(d-k))
        if d*d-2*U<=cutcap: break
        k+=1
    return k
def G(n,d,K):
    a=guar(n,d,K)
    return a if os.environ.get('NOGE') else max(a,gm(n,d,d,K))
@lru_cache(None)
def cap(n,s,dl=0):
    if s<0:return NEG
    dl=max(dl,0)
    if dl>n-1:return NEG
    if n in exact:
        t=exact[n]; ss=min(s,len(t[0])-1)
        for e in range(comb(n,2),-1,-1):
            if t[e][ss][dl]>NEG:return e
        return NEG
    top=comb(n,2)
    while V.average(n,top)>s:top-=1
    best=NEG
    for d in range(dl,n):
        k=min(d//2,max(0,2*d-n))
        e=min(top,min(cap(n-1,s-j,d-1-(j>0))+d+j for j in range(k+1)))
        if 2*e>=n*d:best=max(best,e)
    return best
@lru_cache(None)
def F(n,e,s,dl=0):
    if e<0 or s<0:return NEG
    dl=max(dl,0)
    if 2*e<n*dl or e>comb(n,2):return NEG
    if n in exact: return exact[n][e][min(s,len(exact[n][0])-1)][dl]
    if e>cap(n,s,dl):return NEG
    q=comb(n,2)
    B=min(e*(q-n*n//4)//q,V.paired(n,e,s))
    if n>=16 and e-3*s>=(n-1)**2//4+1: B=min(B,s+int(e-3*s==(n-1)**2//4+1))
    if n>=16 and s>=3 and e-3*s>=(n-1)**2//4-1: B=min(B,2*s)
    if n>=17 and s>=5 and e-3*s>=(n-1)**2//4-5: B=min(B,2*s)
    if n<=THM and e-s>=M(n):B=min(B,2*s)
    for S,b in assert_.get((n,e),()):
        if S>=s:B=min(B,b)
    # bajar B: b<=B conocido. Probar b<=B-1 suponiendo b>=B (corte max <= e-B)
    kids={}
    def kid(d,j):
        if (d,j) not in kids: kids[d,j]=F(n-1,e-d-j,s-j,d-1-(j>0))+j+d//2
        return kids[d,j]
    ds=list(range(dl,2*e//n+1))
    while B>=0:
        ok=True
        for d in ds:
            g=G(n,d,e-B)
            if min(kid(d,j) for j in range(g+1))>B-1: ok=False;break
        if not ok:break
        B-=1
    return B if B>=0 else NEG
def openlist(n):
    out=[]
    for r in range(0,comb(n,2)//3+1):
        for e in range(M(n)+r,comb(n,2)+1):
            if e>cap(n,r):break
            if F(n,e,r)>2*r: out.append((r,e))
    return out
def show(n,L):
    z1=[p for p in L if p[1]-p[0]<=T(n)]
    by={}
    for r,e in L: by.setdefault(r,[]).append(e)
    print(f"n={n} abiertos {len(L)} zona1 {len(z1)} zona2 {len(L)-len(z1)}")
    print("  "," ".join(f"{r}:{min(v)}-{max(v)}"+("" if len(v)==max(v)-min(v)+1 else f"[{len(v)}]") for r,v in sorted(by.items())),flush=True)
if __name__=="__main__":
    for n in map(int,sys.argv[1:] or [16,17,18,19,20]): show(n,openlist(n))
