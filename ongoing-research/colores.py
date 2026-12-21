"""Verificación entera del acoplamiento por clases independientes."""
import itertools as it
from fractions import Fraction as Q
from math import floor
from verificar200 import require, index, TYPES
from discreto import read, fees
from ajustes import price

D = 73
def phi(a,b):
    return (D-1)*a*b+1000*abs(a+b)-10**6

def stage(cert,n,q):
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
                require((2*n*value-adjustment)*D*10**6*len(orders)>=n*target)
    groups=[[],[],[]]
    for kind,*v,w in flags:
        require(0<=kind<6 and len(v)==9 and w>=0 and (kind>=3 or max(map(abs,v))<=1000))
        groups[kind%3].append((v,w,kind<3))
    def local(a,b,d,e,f,h):
        P,M,R,S=int(a>0),int(a==2),int(h>0),int(h==2)
        total=99*D*10**8*(2*sum(u*z for u,z in zip(c,(1,P,M,P*R,P*S,M*S)))
                      +c[6]*M*(b==2)*(e>0))
        if a==1:total-=99*D*2*10**8*prices[index(h,3*b+d,3*e+f)]
        for col,x,y,edge,factor in ((a,3*b+e,3*d+f,R,-99),(0,4*a,4*b,int(e>0),1)):
            for v,w,cut in groups[col]:
                i,j=v[x],v[y]
                total+=factor*w*(phi(i,j)*edge*100 if cut else 2*D*i*j)
        return total
    low=min(sum(local(*t) for t in orbit) for orbit in TYPES)
    return Q(low,99*D*48*10**8),c[:7],*fees(flags,aux),vals[-3:]

def bound(n,r,m,U,H,s,stage,post,slack):
    pts=[(0,0),(U,U)] if post else [(0,0),(0,U),(U,U)]
    def evaluate(y,t):
        val=price(n,r,m,y,t,H-s*t,stage,False)
        if slack==1:return val
        _,_,w,u,_=stage
        N=n*n
        P,M=2*(m+r-t),2*(m-2*r+2*y)
        scale=99*(w[0]*(N-P)+w[1]*(P-M)+w[2]*M+2*(u[0]*(r-t)+u[1]*(t-y)))-N*w[0]
        return val-2*(slack-1)*scale
    values=[evaluate(y,t) for y,t in pts]
    upper=max(values)
    for i,(y,t) in enumerate(pts):
        for j,(z,w) in enumerate(pts[:i]):
            upper=max(upper,2*evaluate(Q(y+z,2),Q(t+w,2))-(Q(values[i])+values[j])/2)
    return floor((upper-99*stage[0]*n**4)/(99*10**10*n*n))

def solve(n,r,m,bank,slack=1):
    require(m+r<=3073 and r<=695 and n in (96,97,98))
    mu=Q(43,100)
    R=Q(85395,100000)-Q(932,1000)/(mu*n)
    A=2/(3-6/(mu*n)-R)
    C=1-A*R
    sig=2*A+C
    require(A>0 and C>=0 and A*(2-3/(mu*n))+C>=2 and sig<=5)
    H=A*((m-r-slack)/(4*mu)+mu*n*n/4-m+2*r)+C*r
    U0=(n*n+1-4*slack-4*(m-r))//8
    U=min([U0]+[bound(n,r,m,U0,0,0,t,True,slack) for t in bank[0]])
    caps=[U]
    for q,t in zip((3,6,12),(5,11,31)):
        if U<0:break
        new=min([U]+[bound(n,r,m,U,H,sig,z,False,slack) for z in bank[q]])
        H=floor(H+(t-sig)*U)
        sig=t
        U=new
        caps.append(U)
    return caps

def verify(n,certs):
    bank={q:[] for q in (0,3,6,12)}
    for data in certs:
        for q,row in zip(bank,data):
            bank[q].append(stage(row,n,q))
    left=[]
    for r,m in read('resto%d.json'%n):
        caps=solve(n,r,m,bank)
        if caps[-1]>=0:
            require(n==96 and solve(n,r,m,bank,2)[-1]<0)
            left.append([r,m,caps])
    print(n,len(certs),len(left),left[:2],left[-1:],flush=True)
    return left

def arithmetic():
    p,b,h,t=Q(303,1000),Q(2112,10000),Q(31391,100000),Q(21119,100000)
    i=1+p-2*b-p*p
    j=1+b-2*p+h
    require(0<=h<=2*p-p*p and 0<b<=p<=Q(1,2))
    require(t<=p-p*p and t<=b)
    require(i*i/4<=p-b*b+t-h and j*j/4<=b)
    require((i+j)/2>=Q(85395,100000) and 1-(p*p+b*b)/2<=Q(932,1000))
    require(2*3073//74==83 and 2*75-83==67 and 67*64>6*695)
    require(len(TYPES)==56 and all(len(o)==24 for o in TYPES))

if __name__=='__main__':
    arithmetic()
    for n in (98,97,96):
        left=verify(n,read('colores%d.json'%n))
        require(left==(read('frontera96.json') if n==96 else []))
