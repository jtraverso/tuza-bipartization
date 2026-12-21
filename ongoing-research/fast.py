"""Joint history enumeration with integral thresholds."""
from math import ceil, floor

def joint(n,initial,sig,bank,state):
    N=n*n
    # The upper value is integral, so round the required price up once.
    groups=[[(ceil(low*N*N),c,w,z,f) for low,c,w,z,f in rows] for rows in bank]
    def excess(row,y,t,L):
        low,c,w,z,f=row
        p=2*(m+r-t)
        h=2*(m-2*r+2*y)
        B=m-3*r+t-2
        return low-(c[0]*N*N+(c[1]*p+c[2]*h)*N+c[3]*p*p+c[4]*p*h+c[5]*h*h+c[6]*n*L
             +B*(w[0]*(N-p-n)+w[1]*(p-h)+w[2]*h+2*z[0]*(r-t)+2*z[1]*(t-y))
             +2*(t-y)*(f[0]*(N-p)+f[1]*(p-h)+f[2]*h))
    for r,m,U,V,Z,last in state:
        H=initial(r,m)
        top=floor(H+(5-sig)*U)+6*V
        B0={}
        B1={}
        for t in range(Z+1):
            low=0
            for z in groups[3]:
                g=excess(z,0,t,0)
                k=z[1][6]*n
                if g>k*(top-11*t):break
                if k:low=max(low,-(-g//k))
            else:
                slack=top-11*t-low
                if slack<0:continue
                for v in range(V,max(t,V-slack//6)-1,-1):
                    for u in range(U,max(v,U-ceil((slack+1)/(5-sig)))-1,-1):
                        if u not in B0:
                            B0[u]=floor(H-sig*u) if all(excess(z,u,u,0)<=0 for z in groups[0]) else None
                        W=B0[u]
                        if W is None:continue
                        D=W+5*(u-v)
                        # D is nonincreasing as u decreases, since sigma < 5.
                        if D+11*(v-t)<low:break
                        if (u,v) not in B1:
                            B1[u,v]=all(excess(z,v,u,W)<=0 for z in groups[1])
                        if not B1[u,v]:continue
                        if any(excess(z,t,v,D)>0 for z in groups[2]):break
                        yield [r,m,t,v,u]
