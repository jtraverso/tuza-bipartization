"""Stress test of the one-sided statement beyond exhaustive range (orders 11..15), dense graphs
guaranteed to be in the region because e - floor(e/3) >= M(n).  Exact max cuts by enumeration, nu1 by ILP."""
import sys, random, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
def M(n): return n*(n-1)//4+1
def maxcuts(n,adj):
    best=None; out=[]
    full=(1<<n)-1
    e=sum(bin(a).count("1") for a in adj)//2
    for side in range(1<<(n-1)):
        unc=0
        for v in range(n):
            same=adj[v]&(side if side>>v&1 else ~side&full)
            unc+=bin(same).count("1")
        unc//=2
        if best is None or unc<best: best=unc; out=[side]
        elif unc==best: out.append(side)
    return best,out
def nu1(n,adj,S,need):
    full=(1<<n)-1
    ins=[v for v in range(n) if S>>v&1]; outs=[v for v in range(n) if not S>>v&1]
    tris=[]; eidx={}
    def E(a,b):
        k=(min(a,b),max(a,b))
        if k not in eidx: eidx[k]=len(eidx)
        return eidx[k]
    for a,b in itertools.combinations(ins,2):
        if adj[a]>>b&1:
            for w in outs:
                if adj[a]>>w&1 and adj[b]>>w&1: tris.append((E(a,b),E(a,w),E(b,w)))
    if len(tris)<need: return len(tris) if False else -1
    A=lil_matrix((len(eidx),len(tris)))
    for j,t in enumerate(tris):
        for i in t: A[i,j]=1
    res=milp(-np.ones(len(tris)),constraints=LinearConstraint(A.tocsr(),-np.inf,1),integrality=np.ones(len(tris)),bounds=Bounds(0,1))
    return int(round(-res.fun))
def test(n,adj,label):
    e=sum(bin(a).count("1") for a in adj)//2
    if e-e//3<M(n): return None
    b,cuts=maxcuts(n,adj)
    full=(1<<n)-1; need=(b+1)//2; bestgap=-99
    for side in cuts:
        for S in (side,~side&full):
            ea=sum(1 for u in range(n) for v in range(u+1,n) if S>>u&1 and S>>v&1 and adj[u]>>v&1)
            if ea<need: continue
            p=nu1(n,adj,S,need)
            bestgap=max(bestgap,p-need)
            if p>=need: return True,b,e,len(cuts),bestgap
    return False,b,e,len(cuts),bestgap
def K(n): return [((1<<n)-1)&~(1<<v) for v in range(n)]
def rem(adj,u,v): adj[u]&=~(1<<v); adj[v]&=~(1<<u)
if __name__=="__main__": random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
fails=0; tot=0
RUN=(__name__=="__main__")
for n in (range(11,15) if RUN else []):
    # structured
    fam=[]
    fam.append(("K_n",K(n)))
    for x in range(1,n//2+1):                      # minus matching of size x
        a=K(n); [rem(a,2*i,2*i+1) for i in range(x)]; fam.append((f"K-matching{x}",a))
    for x in range(1,n-1):                          # minus star
        a=K(n); [rem(a,0,i) for i in range(1,x+1)]; fam.append((f"K-star{x}",a))
    for s in range(3,7):                            # minus clique
        a=K(n); [rem(a,u,v) for u,v in itertools.combinations(range(s),2)]; fam.append((f"K-K{s}",a))
    for trial in range(40):                         # minus random edges
        a=K(n); pairs=list(itertools.combinations(range(n),2)); random.shuffle(pairs)
        x=random.randint(1,n*(n-1)//2-(3*M(n)+1)//2-1) if n*(n-1)//2-(3*M(n)+1)//2-1>=1 else 1
        [rem(a,u,v) for u,v in pairs[:x]]; fam.append((f"K-rand{x}",a))
    for lab,a in fam:
        r=test(n,a,lab)
        if r is None: continue
        tot+=1
        if not r[0]:
            fails+=1; print("FAIL",n,lab,r,flush=True)
        elif r[4]==0 and lab.startswith(("K_n","K-match","K-star","K-K")): print("tight",n,lab,r,flush=True)
    print("order",n,"tested so far",tot,"fails",fails,flush=True)
