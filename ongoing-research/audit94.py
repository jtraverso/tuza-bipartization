"""Independent replay via set partitions and directed site roles."""
from colores import phi, TYPES, Q, read, require
from ajustes import price
from fractions import Fraction
from hybrid import check, margin
from math import floor

import itertools as it
from colores import D
from verificar200 import index

def pieces(cert,n,q):
    c,vals,flags,aux=cert
    require(len(c)==11 and min(c[6:])>=0 and (q or c[6]==c[9]==c[10]==0))
    C,E,G,H=c[7:]
    scores=[[[[0]*27 for _ in range(27)] for _ in range(2)] for _ in range(2)]
    for path,cut,z,*v in aux:
        require(path in (0,1) and (q or not path) and cut in (0,1) and z>=0 and len(v)==27)
        require(not cut or max(map(abs,v))<=1000)
        for e in (0,1):
            for i,a in enumerate(v):
                for j,b in enumerate(v):
                    scores[path][e][i][j]+=z*(e*phi(a,b) if cut else 2*D*a*b)
    keys=sorted({index(r,i,j) for r in range(3) for i in range(9) for j in range(9)
                 if r!=2 or max(i,j)<8})
    require(len(vals)==len(keys)+3 and min(vals[-3:])>=0)
    prices=dict(zip(keys,vals[:-3]))
    slack={}
    for r in range(3):
        for i,j,k in it.product(range(8 if r==2 else 9),repeat=3):
            x,y,z=prices[index(r,i,j)],prices[index(r,j,k)],prices[index(r,k,i)]
            A=tuple(u//3==2 for u in (i,j,k))
            B=tuple(u%3==2 for u in (i,j,k))
            for path in range(1+bool(q)):
                if path:
                    if any(t[1] and (t[0] or t[2]) for t in (A,B)):continue
                    u,v=int(A[0] and A[2]),int(B[0] and B[2])
                    adjustment=G*(n*(u+v)-2*q)
                    value=x+y+vals[r-3]
                else:
                    u,v=int(sum(A)>=2),int(sum(B)>=2)
                    if u and v and A!=B:continue
                    a,b=int(all(A)),int(all(B))
                    if a*b and r:continue
                    adjustment=C*(a+b-2*n*a*b)+E*(2-n*(a+b))+H*((q-1)*(u+v)-2*n*u*v)
                    value=x+y+z
                table=scores[path][int(r>0)]
                orders=[(i,j,k),(k,j,i)] if path else list(it.permutations((i,j,k)))
                target=sum(table[l//3+3*(t//3)+9*(w//3)][l%3+3*(t%3)+9*(w%3)]
                          for l,t,w in orders)
                slack[path,r,(i,j,k)]=(2*n*value-adjustment)*D*10**6*len(orders)-n*target

    for (arm,r,t),value in slack.items():
        # Enumerate all directed site roles. The two outside vertices stand
        # for a uniformly ordered pair of distinct vertices off the piece.
        p=1-arm
        rows=[(0,1,p),(1,0,1),(p,1,0),tuple(x//3 for x in t),tuple(x%3 for x in t)]
        total=0
        for i,j in it.product(range(5),repeat=2):
            if i<3:
                s=rows[j][i]
            elif j<3:
                s=rows[i][j]
            else:
                s=0 if i==j else r
            weight=2 if max(i,j)<3 else (n-3)*(n-4) if {i,j}=={3,4} else n-3
            total+=weight*slack[arm,s,tuple(3*x+y for x,y in zip(rows[i],rows[j]))]
        require(total>=0)
    return [sum(z for p,k,z,*_ in aux if k and p==i) for i in range(2)],vals[-3:]

def partitions(t=(0,)):
    if len(t)==4:
        yield t
    else:
        for i in range(max(t)+2):
            yield from partitions(t+(i,))

def distinct_minimum(local,n):
    from math import perm
    pairs=list(it.combinations(range(4),2))
    result=[]
    from functools import lru_cache
    score=lru_cache(None)(local)
    for words in TYPES:
        total=0
        for w in words:
            matrix=[[0]*4 for _ in range(4)]
            for k,(i,j) in enumerate(pairs):
                matrix[i][j]=matrix[j][i]=int(w[k])
            for t in partitions():
                total+=perm(n,1+max(t))*score(tuple(matrix[t[i]][t[j]] for i,j in pairs))
        result.append(Q(total,24*n**4*73*10**8*n*n))
    return min(result)

def rebuild(rec,n,q):
    c,vals,flags,aux=rec
    base=pieces([c,vals,[],aux],n,q)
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
    low=distinct_minimum(local,n)
    return low,c,w,*base


def gaps():
    n=94
    histories=read('left94.json')
    require(len(histories)==len(set(map(tuple,histories)))==8388)
    from refine94 import a,c,mu
    prepared=[]
    for r,m,t,v,u in histories:
        W=floor(a*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r-2*u)+c*(r-u))
        prepared.append((r,m,[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),(0,t,W+5*(u-v)+11*(v-t))]))
    best=[None]*len(histories)
    for j,rec in read('dual94.json'):
        require(0<=j<=3)
        q=(0,3,6,12)[j]
        z=rebuild(rec,n,q)
        require(z==check(rec,n,q,n))
        for i,(r,m,stages) in enumerate(prepared):
            y,k,L=stages[j]
            p=price(n,r,m,y,k,L,z,True)/Fraction(99)-10**10*y*n*n
            p-=n*z[2][0]*(m-3*r+k-2)
            g=(z[0]*n**4-p)/(10**10*n*n)
            require(g==margin(z,n,r,m,y,k,L))
            if best[i] is None or best[i]<g:best[i]=g
    require(min(best)>0)
    return best
if __name__=='__main__':
    g=gaps()
    print("PASS",len(g),min(g),float(min(g)))
