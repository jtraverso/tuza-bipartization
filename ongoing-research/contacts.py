"""Exact quadrature of two independent sites relative to a fixed piece."""
from itertools import product
from functools import lru_cache
from collections import Counter
from replay200 import demand

def address(path,r,x,y):
    t=tuple(3*a+b for a,b in zip(x,y))
    return (path,r,min(t,t[::-1]) if path else tuple(sorted(t)))

def templates():
    for arm in (0,1):
        for r in range(3):
            for t in product(range(8 if r==2 else 9),repeat=3):
                x,y=zip(*(divmod(a,3) for a in t))
                if address(arm,r,x,y)[2]!=t:continue
                a,b=({i for i in range(3) if z[i]==2} for z in (x,y))
                if arm:
                    if any(1 in z and len(z)>1 for z in (a,b)):continue
                elif min(len(a),len(b))>=2 and (a!=b or (r and len(a)==3)):continue
                yield arm,r,t

@lru_cache(None)
def table(n):
    keys=list(templates())
    index={k:i for i,k in enumerate(keys)}
    out=[]
    d=n-3
    for j,(arm,r,t) in enumerate(keys):
        x,y=zip(*(divmod(a,3) for a in t))
        H=[(0,1,1-arm),(1,0,1),(1-arm,1,0)]
        cnt=Counter({j:2*d*(d-1)})
        for z in (x,y):
            cnt[index[address(arm,0,z,z)]]+=d
            for i in range(3):
                cnt[index[address(arm,z[i],z,H[i])]]+=2*d
        for i,h in enumerate(H):
            for k,g in enumerate(H):
                cnt[index[address(arm,h[k],h,g)]]+=2
        demand(sum(cnt.values())==2*n*n)
        out.append(cnt)
    return out
