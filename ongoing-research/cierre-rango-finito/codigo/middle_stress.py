"""Random stress test of the one-sided certificate in the MIDDLE regime (region, nu < e/4-(n-1)/8), orders 12..16.
Graphs: complete bipartite minus a few cross pairs plus random/structured edges inside the parts."""
import sys, random, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
def M(n): return n*(n-1)//4+1
def pack(tris):
    if not tris: return 0
    eidx={}
    rows=[]
    for t in tris:
        rows.append([eidx.setdefault(x,len(eidx)) for x in t])
    A=lil_matrix((len(eidx),len(tris)))
    for j,r in enumerate(rows):
        for i in r: A[i,j]=1
    res=milp(-np.ones(len(tris)),constraints=LinearConstraint(A.tocsr(),-np.inf,1),integrality=np.ones(len(tris)),bounds=Bounds(0,1))
    return int(round(-res.fun))
def alltri(n,adj):
    return [((a,b),(a,c),(b,c)) for a,b,c in itertools.combinations(range(n),3) if adj[a]>>b&1 and adj[a]>>c&1 and adj[b]>>c&1]
def nu1(n,adj,S):
    ins=[v for v in range(n) if S>>v&1]; outs=[v for v in range(n) if not S>>v&1]
    tr=[]
    for a,b in itertools.combinations(ins,2):
        if adj[a]>>b&1:
            for w in outs:
                if adj[a]>>w&1 and adj[b]>>w&1: tr.append(((a,b),(min(a,w),max(a,w)),(min(b,w),max(b,w))))
    return pack(tr)
def cuts(n,adj):
    full=(1<<n)-1; res=[]
    for side in range(1<<(n-1)):
        unc=0
        for v in range(n):
            unc+=(adj[v]&(side if side>>v&1 else ~side&full)).bit_count()
        res.append((unc//2,side))
    return res
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
stats={"tested":0,"okmax":0,"okany":0,"fail":0}
tries=0
while stats["tested"]<N:
    tries+=1
    n=random.randint(12,16); a=random.randint(n//2-1,n//2+2); be=n-a
    A=list(range(a)); B=list(range(a,n)); adj=[0]*n
    def add(u,v): adj[u]|=1<<v; adj[v]|=1<<u
    for u in A:
        for w in B: add(u,w)
    cross=[(u,w) for u in A for w in B]
    mode=random.choice("rsck")
    for u,w in random.sample(cross,random.randint(0,n-4)):
        adj[u]&=~(1<<w); adj[w]&=~(1<<u)
    if mode=="s":      # concentrate missing pairs at one or two vertices
        for u in random.sample(range(n),2):
            side=B if u<a else A
            for w in random.sample(side,random.randint(0,len(side)//2)):
                adj[u]&=~(1<<w); adj[w]&=~(1<<u)
    for part in (A,B):
        pairs=list(itertools.combinations(part,2)); k=random.randint(0,min(len(pairs),3*n//2))
        if mode=="c":    # clique-ish
            q=random.sample(part,min(len(part),random.randint(2,5)))
            for u,v in itertools.combinations(q,2): add(u,v)
            k//=3
        if mode=="k":    # stars
            c=random.choice(part)
            for v in random.sample([x for x in part if x!=c],random.randint(1,len(part)-1)): add(c,v)
            k//=3
        for u,v in random.sample(pairs,k): add(u,v)
    e=sum(x.bit_count() for x in adj)//2
    if e-e//3<M(n)-n: continue
    nu=pack(alltri(n,adj))
    if e-nu<M(n) or not nu<e/4-(n-1)/8: continue
    cs=cuts(n,adj); b=min(c[0] for c in cs)
    if b==0: continue
    stats["tested"]+=1
    full=(1<<n)-1; ok=False
    for unc,side in cs:
        if unc!=b: continue
        need=(unc+1)//2
        if nu1(n,adj,side)>=need or nu1(n,adj,~side&full)>=need: ok=True; break
    if ok: stats["okmax"]+=1; continue
    for unc,side in sorted(cs):
        if unc==b or unc>2*nu: continue
        need=(unc+1)//2
        if nu1(n,adj,side)>=need or nu1(n,adj,~side&full)>=need: ok=True; break
    if ok: stats["okany"]+=1; print("needs non-max cut:",n,e,nu,b,adj,flush=True)
    else: stats["fail"]+=1; print("FAIL",n,e,nu,b,adj,flush=True)
print(stats,"candidates generated",tries)
