"""Controles independientes de las cuentas y contraste con grafos etiquetados pequeños."""
from functools import lru_cache
from itertools import combinations
from math import comb
from ventana20 import cap, cost, T, average

def check(ok):
    if not ok:
        raise ValueError("fallo de auditoría")

def tiny(n):
    edges=list(combinations(range(n),2))
    cuts=[sum(1<<i for i,(x,y) in enumerate(edges) if (z>>x^z>>y)&1)
          for z in range(1<<(n-1))]
    triangles=[sum(1<<edges.index(e) for e in combinations(t,2))
               for t in combinations(range(n),3)]

    @lru_cache(None)
    def pack(g):
        return max((1+pack(g^t) for t in triangles if g&t==t),default=0)

    for g in range(1<<len(edges)):
        e=g.bit_count()
        b=e-max((g&mask).bit_count() for mask in cuts)
        r=pack(g)
        check(average(n,e)<=r and e<=cap(n,r))
        for limit in range(r,len(edges)//3+1):
            check(b<=cost(n,e,limit))
    return 1<<len(edges)

def audit(n):
    M=(n-1)**2//4
    check(T(n)+1-6>=M-1 and T(n)+1-4>=M+1 and T(n)+1>M+1)
    for k in range(7,n+1,2):
        check(k+2*(n-k)+(n-k)**2//4<M-1)
    check((n-5)**2//4-2>(n-6)**2//4+1)
    for x in range(n-4):
        if x*(n-5-x)>=(n-5)**2//4-2:check(min(x,n-5-x)>=4)
    check(M-6>(n-2)**2//4)
    for a in range(n):
        if a*(n-1-a)>=M-6:check(min(a,n-1-a)>=5)
    q=comb(n,2)
    live=[]
    for e in range(T(n)+1,q+1):
        for r in range(min(e-T(n)-1,e//3)+1):
            if cost(n,e,r)>2*r:
                check(e<=cap(n,r) and e*(q-n*n//4)>=(2*r+1)*q and r>=4)
                live.append((r,e))
    check(len(live)==[204,274,363,450,556][n-16])
    return len(live)

if __name__=="__main__":
    print("Grafos de 1 a 6:",sum(map(tiny,range(1,7))))
    print("Perfiles pendientes:",sum(map(audit,range(16,21))))
