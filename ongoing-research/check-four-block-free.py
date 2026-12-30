from functools import lru_cache
from itertools import combinations
from math import comb

N=19
# Each residue class is a concrete edge-disjoint packing.
pack=[0]*(N+1)
for n in range(3,N+1):
    count=[0]*n
    for i,j,k in combinations(range(n),3):
        count[(i+j+k)%n]+=1
    pack[n]=max(count)

# Cyclic triples on 13 points, restricted to the first 12 points.
# The two base triples use every unordered cyclic difference once.
triples=[
    tuple(sorted((v+shift)%13 for v in base))
    for base in [(0,1,4),(0,2,7)] for shift in range(13)
]
pairs=[edge for triangle in triples for edge in combinations(triangle,2)]
assert len(pairs)==comb(13,2) and len(set(pairs))==len(pairs)
pack[12]=len([triangle for triangle in triples if 12 not in triangle])
assert pack[12]==20

def component(w,a,b):
    n=w+a+b
    edges=comb(n,2)-a*b
    cut=max((i+j+k)*(n-i-j-k)-j*(b-k)-k*(a-j)
            for i in range(w+1) for j in range(a+1) for k in range(b+1))
    lower=max(pack[a+t]+pack[b+w-t] for t in range(w+1))
    if n>=3:
        kept=comb(w+a,3)+comb(w+b,3)-comb(w,3)
        lower=max(lower,(pack[n]*kept+comb(n,3)-1)//comb(n,3))
    return edges,edges-cut,lower

forms=[set() for _ in range(N+1)]
for n in range(1,N+1):
    forms[n].add(component(n,0,0))
    for w in range(1,n-1):
        for a in range(1,(n-w)//2+1):
            forms[n].add(component(w,a,n-w-a))

@lru_cache(None)
def spectra(n):
    if not n:
        return {(0,0,0)}
    return {(e+E,b+B,p+P) for k in range(1,n+1) for e,b,p in forms[k]
            for E,B,P in spectra(n-k)}

results=spectra(N)
remaining=sorted((e,b,p) for e,b,p in results if e-p>=86 and b>2*p)
print('Component signatures',sum(map(len,forms)))
print('Order-19 signatures',len(results))
print('Obstructions to the lower bound',len(remaining),remaining[:20])
assert not remaining
