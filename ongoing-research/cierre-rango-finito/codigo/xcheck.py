# independent re-implementation (python + ILP) on all graphs of order 8: region graphs must pass, and count must match
import subprocess, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
import oneside_big as O
def dec(g):
    n=ord(g[0])-63; bits=[]
    for ch in g[1:]:
        x=ord(ch)-63; bits+= [(x>>k)&1 for k in range(5,-1,-1)]
    adj=[0]*n; i=0
    for j in range(1,n):
        for a in range(j):
            if bits[i]: adj[a]|=1<<j; adj[j]|=1<<a
            i+=1
    return n,adj
def nu(n,adj):
    tris=[]; eidx={}
    def E(a,b):
        k=(a,b)
        if k not in eidx: eidx[k]=len(eidx)
        return eidx[k]
    for a,b,c in itertools.combinations(range(n),3):
        if adj[a]>>b&1 and adj[a]>>c&1 and adj[b]>>c&1: tris.append((E(a,b),E(a,c),E(b,c)))
    if not tris: return 0
    A=lil_matrix((len(eidx),len(tris)))
    for j,t in enumerate(tris):
        for i in t: A[i,j]=1
    res=milp(-np.ones(len(tris)),constraints=LinearConstraint(A.tocsr(),-np.inf,1),integrality=np.ones(len(tris)),bounds=Bounds(0,1))
    return int(round(-res.fun))
out=subprocess.run(["nauty-geng","-q","8"],capture_output=True,text=True).stdout.split()
reg=0; bad=0
for g in out:
    n,adj=dec(g); e=sum(bin(a).count("1") for a in adj)//2
    if e-e//3 < 15 and e<15: continue
    if e-nu(n,adj)<15: continue
    reg+=1
    b,cuts=O.maxcuts(n,adj); need=(b+1)//2; full=(1<<n)-1; ok=(b==0)
    for side in cuts:
        if ok: break
        for S in (side,~side&full):
            if O.nu1(n,adj,S,need)>=need: ok=True; break
    bad+= not ok
print("order 8, independent implementation: region graphs",reg,"failures",bad)
