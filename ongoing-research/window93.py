"""Polarize at fixed order using prices from orders 94 and 95."""
from hybrid import check as orig,read,margin,demand as require
from poda80 import check as prune
from fractions import Fraction as Q
from math import ceil, floor
from collections import Counter
import sys
n=int(sys.argv[1]) if __name__=='__main__' and len(sys.argv)==2 else 93
require(n in (79,80,81,82,83,84,85,86,87,88,89,90,91,92,93))
N=n*n
mu=Q(43,100)
R=Q(85395,100000)-Q(932,1000)/(mu*n)
A=2/(3-6/(mu*n)-R)
C=1-A*R
sig=2*A+C
def initial(r,m):
    return A*((m-r-1)/(4*mu)+mu*N/4-m+2*r)+C*r
def bound(r,m,U,H,s,z,post):
    # Work at twice the original arguments, for exact polarization.
    d=sig.denominator
    def P(y,t):
        _,c,w,u,v=z
        a=2*N
        p=4*(m+r)-2*t
        h=4*(m-2*r)+4*y
        b=2*(m-3*r-2)+t
        value=c[0]*a*a+(c[1]*p+c[2]*h)*a+c[3]*p*p+c[4]*p*h+c[5]*h*h
        value+=b*(w[0]*(a-p)+w[1]*(p-h)+w[2]*h+2*(u[0]*(2*r-t)+u[1]*(t-y)))
        value+=2*(t-y)*(v[0]*(a-p)+v[1]*(p-h)+v[2]*h)+10**10*y*a
        return (n*value-w[0]*b*a)*d+(2*n)*c[6]*n*(2*H-s*t)
    v=[(0,0),(U,U)] if post else [(0,0),(U,U),(0,U)]
    vals=[P(2*x,2*y) for x,y in v]
    peak=max(vals)*2
    for i,(x,y) in enumerate(v):
        for j,(a,b) in enumerate(v[:i]):
            peak=max(peak,4*P(a+x,b+y)-vals[i]-vals[j])
    return (peak*z[0].denominator-8*n*z[0].numerator*N*N*d)//(8*n*10**10*N*d*z[0].denominator)
def solve(r,m,bank):
    U=min(r,(N-3-4*(m-r))//8)
    d=sig.denominator
    H=initial(r,m)*d
    require(H.denominator==1)
    H=H.numerator
    s=sig.numerator
    caps=[]
    for j,l in enumerate([None,5,11,31]):
        if U<0:break
        new=min([U]+[bound(r,m,U,H if j else 0,s if j else 0,row,j==0) for row in bank[j]])
        if j:
            H=(H+(l*d-s)*U)//d*d
            s=l*d
        U=new
        caps.append(U)
    return caps

def check(rec,n,q,ref=95):
    for flag in rec[2]:
        k=flag[0]
        if k<3 and len(flag)==11:flag[-1:-1]=[flag[1+k],flag[1+3*k]]
    lo,c,w,z,f=orig(rec,n,q,ref)
    C,E,G,H=c[7:]
    adj=2*755*(ref-n)*(C+n*E+(q-1)**2*H)
    c=c.copy()
    c[0]+=ceil(Q(adj,ref*n**4))
    return lo,c,w,z,f
lo,hi=n*(n-1)//4+1,n*(n+1)//4
T=n*(n-1)//2
I=T-N//4
start=62*N//10000+1
for r in range(start):prune(n,r)
rmax=(I*hi-T)//(2*T-I)
h=2*(hi+rmax)//74
require(rmax<=755 and (150-h)*(147-h)>6*rmax)
require(A>0 and C>=0 and A*(2-3/(mu*n))+C>=2 and 0<sig<5)
bank=[[] for j in range(4)]
for j,q in enumerate((0,3,6,12)):
    for rec in read('etapa95_%d.json'%j):
        bank[j].append(check(rec,n,q))
for j,rec in read('root-cuts.json'):
    bank[j].append(check(rec,n,[0,3,6,12][j]))
for j,rec in read('prices94.json'):
    bank[j].append(check(rec,n,[0,3,6,12][j],94))
def possible(r,m,cap):
    U,V,Z,last=cap
    H=initial(r,m)
    top=floor(H+(5-sig)*U)+6*V
    for t in range(Z+1):
        low=0
        for z in bank[3]:
            g=margin(z,n,r,m,0,t,0)*10**10*N
            k=z[1][6]*n
            if k:low=max(low,ceil(g/k))
            elif g>0:low=100000;break
        slack=top-11*t-low
        if slack<0:continue
        for v in range(max(t,V-slack//6),V+1):
            for u in range(max(v,U-ceil((slack+1)/(5-sig))),U+1):
                W=floor(H-sig*u)
                if W+5*(u-v)+11*(v-t)<low:continue
                if any(margin(z,n,r,m,y,k,L)>0 for j,y,k,L in [(1,v,u,W),(2,t,v,W+5*(u-v)),(0,u,u,0)] for z in bank[j]):continue
                yield r,m,t,v,u
histories=[]
state=[]
total=0
left=Counter()
for m in range(lo,hi+1):
    for r in range(start,(I*m-T)//(2*T-I)+1):
        total+=1
        caps=solve(r,m,bank)
        if caps[-1]>=0:
            left[m]+=1
            if n<93:
                state.append((r,m,*caps))
            elif m>=2143:
                histories.extend(possible(r,m,caps))
if n<=87:
    from envelope import project
    # Keep the earlier caps. Strengthen the movement inequality only now.
    R=Q(85395,100000)-Q(886,1000)/(mu*n)
    A=2/(3-6/(mu*n)-R)
    C=1-A*R
    sig=2*A+C
    require(A>0 and C>=0 and A*(2-3/(mu*n))+C>=2 and 0<sig<5)
    if n<=83:
        import gzip,json
        with gzip.open('dual%d.json.gz'%n,'rt',encoding='utf-8') as stream:
            records=json.load(stream)
    else:
        records=read('dual%d.json'%n)
    require(len(state)=={87:4028,86:4398,85:4594,84:4929,83:5429,82:5732,81:5886,80:6157,79:6568}[n])
    from integer_movement import witness_factory
    integer_bound=witness_factory(n) if n<=85 else None
    left=list(project(n,initial,sig,bank,state,records,integer_bound))
    print(n,len(state),len(records),'remaining',len(left),flush=True)
    require(not left)
    sys.exit(0)
if n<93:
    from fast import joint
    from check_window import finish
    finish(n,joint(n,initial,sig,bank,state),len(state))
    sys.exit(0)
require(total==30194)
require(left==dict(zip(range(2140,2149),[239,205,181,153,134,125,108,55,3])))
print('PASS',total,sum(left.values()),sorted(left.items()))

require(Counter(h[1] for h in histories)=={2143:1107,2144:138,2145:1})
for j,rec in read('prices93.json'):
    require(0<=j<=3)
    z=orig(rec,n,[0,3,6,12][j],n)
    def possible_local(h):
        r,m,t,v,u=h
        W=floor(initial(r,m)-sig*u)
        return margin(z,n,r,m,*[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),
                     (0,t,W+5*(u-v)+11*(v-t))][j])<=0
    histories=[h for h in histories if possible_local(h)]
require(not histories)
print('PASS at order 93 for m >= 2143')
