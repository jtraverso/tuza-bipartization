"""Profile recursion tracking the minimum degree, with exact tables as base.
cost(n,e,s,dl): proven upper bound on b(G) for every graph G of order n with e edges,
nu(G)<=s and minimum degree >= dl.  NEG means: no such graph exists.
Base orders <= NB use exhaustive tables (profd<n>.txt: e nu mindeg maxb count)."""
import sys
from functools import lru_cache
from math import comb
import ventana20 as V
import os
NEG=-10000
NB=10
NODELTA=bool(os.environ.get("NODELTA"))
GYORI=int(os.environ.get("GYORI","0"))
exact={}
def load(nb):
    global NB
    NB=nb
    for n in range(4,nb+1):
        q=comb(n,2); R=q//3+2
        t=[[[NEG]*(n+1) for _ in range(R+1)] for _ in range(q+1)]
        if os.path.exists(f"profd{n}.txt"):
            for line in open(f"profd{n}.txt"):
                e,r,d,b,c=map(int,line.split())
                if b>t[e][r][d]: t[e][r][d]=b
        else:   # table without minimum degree: the same (sound) bound for every admissible minimum degree
            for line in open(f"prof{n}.txt"):
                e,r,b,c=map(int,line.split())
                for d in range(0,min(n-1,2*e//n)+1):
                    if b>t[e][r][d]: t[e][r][d]=b
        for e in range(q+1):
            for r in range(R+1):
                for d in range(n-1,-1,-1):           # mindeg >= d
                    t[e][r][d]=max(t[e][r][d],t[e][r][d+1])
            for r in range(1,R+1):                    # nu <= r
                for d in range(n+1):
                    t[e][r][d]=max(t[e][r][d],t[e][r-1][d])
        exact[n]=t
    cap.cache_clear(); cost.cache_clear()
def M(n): return n*(n-1)//4+1
THEOREM_MAX=16      # orders at which  e-nu>=M(n) => b<=2nu  is already proved
@lru_cache(None)
def cap(n,s,dl):
    if s<0:return NEG
    dl=0 if NODELTA else max(dl,0)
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
    if GYORI and n>=GYORI and s<(2*n-10 if n%2 else 3*n//2-5):   # CONDITIONAL: Gyori's exact range assumed from order GYORI on
        best=min(best,n*n//4+s)
    return best
@lru_cache(None)
def cost(n,e,s,dl):
    if e<0 or s<0:return NEG
    dl=0 if NODELTA else max(dl,0)
    if 2*e<n*dl or e>comb(n,2):return NEG
    if n in exact:
        return exact[n][e][min(s,len(exact[n][0])-1)][dl]
    if e>cap(n,s,dl):return NEG
    q=comb(n,2)
    bound=min(e*(q-n*n//4)//q,V.paired(n,e,s))
    if n>=16 and e-3*s>=(n-1)**2//4+1:
        bound=min(bound,s+int(e-3*s==(n-1)**2//4+1))
    if n>=16 and s>=3 and e-3*s>=(n-1)**2//4-1:
        bound=min(bound,2*s)
    if n<=THEOREM_MAX and e-s>=M(n):bound=min(bound,2*s)
    best=NEG
    for d in range(dl,2*e//n+1):
        k=min(d//2,max(0,2*d-n))
        best=max(best,min(cost(n-1,e-d-j,s-j,d-1-(j>0))+j+d//2 for j in range(k+1)))
    return min(bound,best)
def live(n,dense_leave_cut=True):
    q=comb(n,2); out=[]
    for r in range(0,q//3+1):
        for e in range(M(n)+r,q+1):
            if e>cap(n,r,0):break
            if cost(n,e,r,0)>2*r: out.append((r,e))
    return out
if __name__=="__main__":
    load(int(sys.argv[1]) if len(sys.argv)>1 else 10)
    for n in range(17,21):
        L=live(n)
        byr={}
        for r,e in L: byr.setdefault(r,[]).append(e)
        print(n,"live",len(L))
        print("  "," ".join(f"{r}:{min(v)}-{max(v)}" + ("" if len(v)==max(v)-min(v)+1 else f"[{len(v)}]") for r,v in sorted(byr.items())),flush=True)
