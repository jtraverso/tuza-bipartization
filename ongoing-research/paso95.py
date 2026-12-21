from colores import stage, price, read, require, Q, arithmetic
from auditar_colores import audit
from poda80 import check
from collections import Counter
from math import ceil,floor
n=95
N=n*n
mu=Q(43,100)
R=Q(85395,100000)-Q(932,1000)/(mu*n)
A=2/(3-6/(mu*n)-R)
C=1-A*R
sig=2*A+C
def initial(r,m):
    return A*((m-r-1)/(4*mu)+mu*N/4-m+2*r)+C*r
def rows(bank,double=False):
    result=[]
    for q,records in zip([0,3,6,12],bank):
        group=[]
        for c in records:
            z=stage(c,n,q)
            if double:
                other=audit(c,n,q)
                require(z==(other[0],other[1][:7],*other[2:]))
            group.append(z)
        result.append(group)
    return result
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
        return (99*value-w[0]*b*a)*d+198*c[6]*n*(2*H-s*t)
    v=[(0,0),(U,U)] if post else [(0,0),(U,U),(0,U)]
    vals=[P(2*x,2*y) for x,y in v]
    peak=max(vals)*2
    for i,(x,y) in enumerate(v):
        for j,(a,b) in enumerate(v[:i]):
            peak=max(peak,4*P(a+x,b+y)-vals[i]-vals[j])
    return (peak*z[0].denominator-8*99*z[0].numerator*N*N*d)//(8*99*10**10*N*d*z[0].denominator)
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

def possibilities(r,m,caps,bank):
    U,V,Z,last=caps
    H=initial(r,m)
    top=floor(H+(5-sig)*U)+6*V
    out=[]
    for t in range(Z+1):
        low=0
        for row in bank[3]:
            gain=99*row[0]*N*N-price(n,r,m,0,t,0,row,False)
            k=99*n*row[1][6]
            if k<=0:
                if gain>0:low=100000
            else:low=max(low,ceil(gain/k))
        slack=top-11*t-low
        if slack<0:continue
        for v in range(max(t,V-slack//6),V+1):
            for u in range(max(v,U-ceil((slack+1)/(5-sig))),U+1):
                W=floor(H-sig*u)
                total=W+5*(u-v)+11*(v-t)
                if total<low:continue
                if any(price(n,r,m,y,z,L,row,False)<99*(row[0]*N*N+10**10*N*y)
                    for q,y,z,L in [(1,v,u,W),(2,t,v,W+5*(u-v)),(0,u,u,0)] for row in bank[q]):continue
                out.append((r,m,t,v,u))
    return out

def scan():
    arithmetic()
    require(2*(2280+752)//74==81 and 69*66>6*752)
    require(A>0 and C>=0 and A*(2-3/(mu*n))+C>=2 and 0<sig<5)
    for r in range(59):check(n,r)
    bank=rows([read('etapa95_%d.json'%i) for i in range(4)],True)
    out=[]
    tested=0
    for r in range(59,753):
        for m in range(2233,2281):
            if (m+r)*2209<(2*r+1)*4465:continue
            tested+=1
            caps=solve(r,m,bank)
            if caps[-1]>=0:out.extend(possibilities(r,m,caps,bank))
        if r%100==0:print('r',r,len(out),flush=True)
    print('Profiles',tested,'left',len(set(t[:2] for t in out)),len(out),Counter(t[1] for t in out))
    return sorted(out)
if __name__=='__main__':
    result=scan()
    require([list(x) for x in result]==read('pendientes95.json'))
    require(len(result)==1681 and max(z[1] for z in result)==2235)
    print('PASS: order 95 outside the listed profiles')
