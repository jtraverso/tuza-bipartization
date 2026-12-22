"""Keep a single extremal last-round count per intermediate count."""
from math import ceil,floor
from three import three
from hybrid import demand

def project(n,initial,sig,bank,state,records,witness_factory=None,*,evaluated=False):
    N=n*n
    demand(0<sig<5)
    groups=[[] for _ in bank]
    def fixed(val):
        threshold=ceil(val*N*N)
        return lambda B:threshold
    def variable(price):
        cache={}
        def threshold(B):
            if B not in cache:cache[B]=ceil(price(B)*N*N)
            return cache[B]
        return threshold
    for j,rec in records:
        demand(0<=j<=3)
        price,c,w,z,f=rec if evaluated else three(rec,n,(0,3,6,12)[j])
        groups[j].append((variable(price),c,w,z,f))
    for j,rows in enumerate(bank):
        for low,c,w,z,f in rows:groups[j].append((fixed(low),c,w,z,f))
    demand(all(c[6]>=0 for g in groups for _,c,*_ in g))
    def required(j,y,k,cap):
        low=0
        p=2*(m+r-k)
        h=2*(m-2*r+2*y)
        B=m-3*r+k-2
        for rhs,c,w,z,f in groups[j]:
            D=c[0]*N*N+(c[1]*p+c[2]*h)*N+c[3]*p*p+c[4]*p*h+c[5]*h*h
            D+=B*(w[0]*(N-p-n)+w[1]*(p-h)+w[2]*h+2*z[0]*(r-k)+2*z[1]*(k-y))
            D+=2*(k-y)*(f[0]*(N-p)+f[1]*(p-h)+f[2]*h)
            short=rhs(B)-D
            if short>0:
                if not c[6]:return None
                low=max(low,-(-short//(c[6]*n)))
                if low>cap:return None
        return low
    for r,m,U,V,Z,last in state:
        H=initial(r,m)
        W_at = (lambda u: floor(H-sig*u)) if witness_factory is None else witness_factory(r,m)
        top=W_at(U)+5*U+6*V
        need={}
        for t in range(Z+1):
            c=required(3,0,t,top-11*t)
            if c is not None and c+11*t<=top:need[t]=c+11*t
        if not need:continue
        minimum=min(need.values())
        terminal={}
        for v in range(V,min(need)-1,-1):
            if top-6*(V-v)<minimum:break
            for u in range(U,v-1,-1):
                if u not in terminal:
                    terminal[u]=W_at(u),required(0,u,u,0)==0
                W,ok=terminal[u]
                D=W+5*(u-v)
                if D+11*v<minimum:break
                if not ok:continue
                c=required(1,v,u,W)
                if c is None or W<c:continue
                for t,x in need.items():
                    if t<=v and D+11*v>=x:
                        c=required(2,t,v,D)
                        if c is not None and D>=c:yield [r,m,t,v,u]
                break
