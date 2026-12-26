"""eng2: F(n,e,s,dl) con lema GE2 y restriccion de sucesiones de grados (cualquier vertice, no solo el minimo)."""
import sys,os
from functools import lru_cache
from math import comb
import eng as E0
from ge import gm
from eng import V,NEG,THM,exact,assert_,cap,M,T
sys.setrecursionlimit(100000)
@lru_cache(None)
def G2(n,e,d,dl,K):
    a=0
    if d==dl: a=E0.guar(n,d,K)
    a=max(a,min(d//2,max(0,dl+d-n)))
    return max(a,gm(n,e,d,dl,K))
@lru_cache(None)
def feasible_sum(n,total,allowed):
    """existe multiconjunto de n grados en allowed con suma total (con al menos un minimo)"""
    d0=allowed[0]; tot=total-d0
    reach=1
    for _ in range(n-1):
        new=0
        for d in allowed: new|=reach<<d
        reach=new
    return bool(reach>>tot&1)
def closes(n,e,s,B,d,dl):
    """un vertice de grado d (grado minimo exacto dl) permite probar b<=B, suponiendo b>=B+1"""
    K=e-B-1
    g=G2(n,e,d,dl,K)
    for j in range(g+1):
        if F(n-1,e-d-j,s-j,max(0,(d if d==dl else dl)-1-(j>0)))+j+d//2<=B: return True
    return False
def proves(n,e,s,B,d0):
    """prueba b<=B para grado minimo exactamente d0"""
    if closes(n,e,s,B,d0,d0): return True
    if e-B-1<0: return True
    allowed=[d0]
    for d in range(d0+1,n):
        if not closes(n,e,s,B,d,d0): allowed.append(d)
    return not feasible_sum(n,2*e,tuple(allowed))
@lru_cache(None)
def F(n,e,s,dl=0):
    if e<0 or s<0:return NEG
    dl=max(dl,0)
    if 2*e<n*dl or e>comb(n,2):return NEG
    if n in exact: return exact[n][e][min(s,len(exact[n][0])-1)][dl]
    if e>cap(n,s,dl):return NEG
    return max([F1(n,e,s,d) for d in range(dl,2*e//n+1)],default=NEG)
@lru_cache(None)
def base(n,e,s):
    q=comb(n,2)
    B=min(e*(q-n*n//4)//q,V.paired(n,e,s))
    if n>=16 and e-3*s>=(n-1)**2//4+1: B=min(B,s+int(e-3*s==(n-1)**2//4+1))
    if n>=16 and s>=3 and e-3*s>=(n-1)**2//4-1: B=min(B,2*s)
    if n>=16 and s>=4 and e-3*s>=(n-1)**2//4-3: B=min(B,2*s)
    if n>=17 and s>=5 and e-3*s>=(n-1)**2//4-5: B=min(B,2*s)
    if n<=THM and e-s>=M(n):B=min(B,2*s)
    for S,b in assert_.get((n,e),()):
        if S>=s:B=min(B,b)
    return B
FACTS={}
for _p in filter(None,os.environ.get("FACTS","").split(",")):
    for _t in (13,14,15,16,17):
        if os.path.exists(f"{_p}.{_t}"):
            for _l in open(f"{_p}.{_t}"):
                _E,_s,_B,_d=map(int,_l.split()); FACTS.setdefault((_t,_E,_d),[]).append((_s,_B))
@lru_cache(None)
def F1(n,e,s,d0):
    """cota para grado minimo exactamente d0"""
    if e>cap(n,s,d0): return NEG
    if n in exact: return exact[n][e][min(s,len(exact[n][0])-1)][d0]
    B=min([base(n,e,s)]+[b for S,b in FACTS.get((n,e,d0),()) if S>=s])
    while B>=0 and proves(n,e,s,B-1,d0): B-=1
    return B if B>=0 else NEG
def openlist(n):
    return [(r,e) for r in range(0,comb(n,2)//3+1) for e in range(M(n)+r,min(comb(n,2),cap(n,r))+1) if F(n,e,r)>2*r]
if __name__=="__main__":
    for n in map(int,sys.argv[1:]):
        L=openlist(n); E0.show(n,L)
        print("  ternas (r,e,delta):",sum(F1(n,e,r,d)>2*r for r,e in L for d in range(2*e//n+1)))
