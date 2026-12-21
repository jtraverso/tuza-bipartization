"""Refine the surviving order-95 histories by an integer book count."""
from paso95 import n,N,initial,sig,rows,price,read,require,floor,ceil,Q,Counter
import json
from pathlib import Path

def minimum(h,bank):
    r,m,t,v,u=h
    L=0
    for k,y,z,extra in [(1,v,u,0),(2,t,v,5*(u-v)),(3,0,t,5*(u-v)+11*(v-t))]:
        for row in bank[k]:
            need=99*(row[0]*N*N+10**10*N*y)-price(n,r,m,y,z,extra,row,False)
            coef=99*n*row[1][6]
            require(coef>=0 and (coef or need<=0))
            if coef:L=max(L,ceil(need/coef))
    require(L<=floor(initial(r,m)-sig*u))
    return L

def gap(h,L):
    r,m,t,v,u=h
    count=r-u
    if L<=count:return 0
    a,b=divmod(L-count,2)
    s=count-a-b
    require(s>=0 and 3*a+2*b+s==L)
    z=m-2*r+2*u+3*a+2*b+Q(8539505,10**7)*s
    y=m-r-1+4*(6*a+3*b+Q(93179278,10**8)*s)/n
    mu=2*z/N
    require(Q(2,5)<=mu<=Q(23,50))
    return 4*z*z-N*y

def verify():
    for mu in (Q(2,5),Q(23,50)):
        p=3*mu-Q(6,n)
        q=2*mu-Q(3,n)
        R=Q(8539505,10**7)*mu-Q(93179278,10**8*n)
        require(min(R,p-3*R,q-2*R,2*q-p-R,p-q-R)>0)
    hist=read('pendientes95.json')
    bank=rows([read('etapa95_%d.json'%i) for i in range(4)],True)
    reject,keep=[],[]
    for h in hist:
        L=minimum(h,bank)
        g=gap(h,L)
        if g>0:reject.append([*h,L,g.numerator,g.denominator])
        else:keep.append(h)
    pairs=lambda a:{tuple(t[:2]) for t in a}
    print('Eliminated:',len(reject),sorted(pairs(hist)-pairs(keep)))
    print('Remaining:',len(keep),len(pairs(keep)),Counter(t[1] for t in keep),Counter(m for r,m in pairs(keep)))
    print('Minimum positive gap:',min(Q(t[-2],t[-1]) for t in reject))
    return reject

if __name__=='__main__':
    require(verify()==read('descartes95.json'))
