"""Prueba exhaustiva del lema GE2 en ordenes chicos: para todo G y v, emparejamiento(N(v)) >= gm(n,e,d,delta,maxcut)."""
import subprocess,sys
from functools import lru_cache
from ge import gm
n=int(sys.argv[1]); step=int(sys.argv[2]) if len(sys.argv)>2 else 1
bad=cnt=tight=0
def mm(adj,S):
    @lru_cache(None)
    def f(S):
        if not S:return 0
        i=(S&-S).bit_length()-1; R=S&~(1<<i); b=f(R); a=adj[i]&R
        while a:
            j=a&-a; a^=j; b=max(b,1+f(R&~j))
        return b
    return f(S)
for idx,l in enumerate(subprocess.run(["nauty-geng","-q",str(n)],capture_output=True,text=True).stdout.split()):
    if idx%step: continue
    bits=[]; 
    for ch in l[1:]:
        c=ord(ch)-63; bits+=[c>>(5-k)&1 for k in range(6)]
    adj=[0]*n;p=0;e=0
    for j in range(1,n):
        for i in range(j):
            if bits[p]: adj[i]|=1<<j;adj[j]|=1<<i;e+=1
            p+=1
    K=0;S=0;x=0
    for g in range(1,1<<(n-1)):
        v=(g&-g).bit_length()-1; dv=bin(adj[v]).count("1")-2*bin(adj[v]&S).count("1")
        x+= -dv if S>>v&1 else dv; S^=1<<v; K=max(K,x)
    deg=[bin(a).count("1") for a in adj]; dl=min(deg)
    for v in range(n):
        m=mm(adj,adj[v]); g=gm(n,e,deg[v],dl,K); cnt+=1
        if m<g: bad+=1; print("FALLA",l,v,m,g)
        tight+= g>max(0,min(deg[v]//2,2*deg[v]-n if deg[v]==dl else dl+deg[v]-n))
print(n,"pares",cnt,"fallas",bad,"con garantia mejor que la de grado",tight)
