"""Verify ordered certificates on joint histories using integer thresholds."""
from fractions import Fraction as Q
from math import floor,ceil
from hybrid import read,demand
from three import three

def verify(n,hist,records,eps=Q(0)):
    N=n*n
    mu=Q(43,100)
    R=Q(85395,100000)-Q(932,1000)/(mu*n)
    A=2/(3-6/(mu*n)-R)
    C=1-A*R
    left=[]
    for r,m,t,v,u in hist:
        W=floor(A*((m-r-1)/(4*mu)+mu*N/4-m+2*r-2*u)+C*(r-u))
        left.append((r,m,t,v,u,W))
    count=[]
    for j,rec in records:
        demand(0<=j<=3)
        q=(0,3,6,12)[j]
        price,c,w,z,f=three(rec,n,q)
        rhs={}
        keep=[]
        for r,m,t,v,u,W in left:
            y,k,L=((u,u,0),(v,u,W),(t,v,W+5*(u-v)),(0,t,W+5*(u-v)+11*(v-t)))[j]
            p=2*(m+r-k)
            h=2*(m-2*r+2*y)
            B=m-3*r+k-2
            if B not in rhs:rhs[B]=ceil(price(B)*N*N-eps*10**10*N)
            cost=c[0]*N*N+(c[1]*p+c[2]*h)*N+c[3]*p*p+c[4]*p*h+c[5]*h*h+c[6]*n*L
            cost+=B*(w[0]*(N-p-n)+w[1]*(p-h)+w[2]*h+2*z[0]*(r-k)+2*z[1]*(k-y))
            cost+=2*(k-y)*(f[0]*(N-p)+f[1]*(p-h)+f[2]*h)
            # Since cost is integral, a strict gap is equivalent to cost < rhs[B].
            if cost>=rhs[B]:keep.append((r,m,t,v,u,W))
        left=keep
        count.append(len(left))
    print('Remaining after each certificate',count,flush=True)
    return [x[:5] for x in left]

def finish(n,hist,pairs):
    from collections import Counter
    req={88:(3507,[831090,684379,554203,440941,344315,261933,193576,137804,93599,60100,35746,19155,9082,3513,1009,168,5]),
         89:(3089,[576560,455822,353859,267385,195312,137880,92710,58388,34019,18173,8370,3127,797,109,3]),
         90:(2791,[411222,312436,229987,163978,111104,71769,42760,23626,11336,4472,1272,195,10]),
         92:(1680,[80855,48937,26931,13123,5222,1477,212,7]),
         91:(2328,[226896,159436,107142,67727,39860,21328,10095,3795,961,104,6])}
    count,by_edge=req[n]
    lo=n*(n-1)//4+1
    hist=list(hist)
    demand(count==pairs and Counter(h[1] for h in hist)==dict(enumerate(by_edge,lo)))
    print('PASS',n,pairs,len(hist),flush=True)
    bank=read('dual%d.json'%n)
    left=verify(n,hist,bank)
    print('Still possible',len(left),Counter(x[1] for x in left))
    demand(not left)
