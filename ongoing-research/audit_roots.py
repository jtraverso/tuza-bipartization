"""Rebuild local minima by expansion in the two exceptional sites."""
from colores import stage, phi, TYPES, Q, read, require
from ajustes import price
from fractions import Fraction
from root_prices import check, margin
from math import floor

def rebuild(rec,n,q):
    c,vals,flags,aux=rec
    base=stage([c,vals,[],aux],95,q)[3:]
    from verificar200 import index
    keys=sorted({index(r,i,j) for r in range(3) for i in range(9) for j in range(9)
                 if r!=2 or max(i,j)<8})
    prices=dict(zip(keys,vals[:-3]))
    w=[0,0,0]
    table=[[[0]*11 for i in range(11)] for j in range(6)]
    for k,*x,b in flags:
        if k<3:w[k]+=b
        for i,v in enumerate(x):
            for j,t in enumerate(x):
                table[k][i][j]+=b*(50*phi(v,t) if k<3 else 73*v*t)
    def local(word):
        a,b,h,d,e,f=word
        val=sum(x*y for x,y in zip(c,(1,a>0,a==2,(a>0 and f>0),(a==2 and f>0),a==f==2)))
        if a==1:val-=prices[index(f,3*b+h,3*d+e)]
        val=10**8*val+50000000*c[6]*(a==b==2 and d>0)
        def pair(r,x,y,t):
            return table[r+3][x][y]+(t!=0)*table[r][x][y]
        total=n*n*(73*val-pair(a,3*b+d,3*h+e,f))+n*pair(0,4*a,4*b,d)
        # Independently expand the two coordinates. The second and third
        # terms below are the two different possible site orders.
        for i,j,adj in [(9,a,b),(10,3*a,d)]:
            K=table[a]
            if adj:
                total-=n*(K[i][3*b+d]-K[j][3*b+d])
                total-=n*(K[3*b+d][i]-K[3*b+d][j])
            if b:
                total+=2*(table[0][i][4*b]-table[0][0][4*b])
            if a:
                total-=K[i][19-i]-K[j][19-i]-K[i][4*a-j]+K[j][4*a-j]
        return total
    low=min(Q(sum(map(local,t)),24*73*10**8*n*n) for t in TYPES)
    return low,c,w,*base

def gaps():
    n=95
    certs=read('root-cuts.json')
    histories=read('pendientes95.json')
    require(len(histories)==len(set(map(tuple,histories)))==1681)
    require(len(certs)==5)
    best=[]
    for j,rec in certs:
        q=(0,3,6,12)[j]
        a=check(rec,n,q)
        b=rebuild(rec,n,q)
        require(a==b)
        out=[]
        for r,m,t,v,u in histories:
            mu=Q(43,100)
            R=Q(85395,100000)-Q(932,1000)/(mu*n)
            A=2/(3-6/(mu*n)-R)
            W=floor(A*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r-2*u)+(1-A*R)*(r-u))
            y,k,L=[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),(0,t,W+5*(u-v)+11*(v-t))][j]
            p=price(n,r,m,y,k,L,b,True)/Fraction(99)-10**10*y*n*n
            p-=n*b[2][0]*(m-3*r+k-2)
            x=(b[0]*n**4-p)/(10**10*n*n)
            require(x==margin(a,n,r,m,y,k,L))
            out.append(x)
        best.append(out)
    g=list(map(max,zip(*best)))
    require(min(g)>0)
    return g
if __name__=='__main__':
    g=gaps()
    print('PASS',len(g),min(g),float(min(g)))
