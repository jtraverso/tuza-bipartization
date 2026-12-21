"""Segundo cálculo. Solo comparte las listas de entrada y la convención de precios."""
from replay200 import groups, key, keys, labels, demand
from itertools import product, permutations, combinations_with_replacement
from fractions import Fraction as F
from math import floor
import json
from pathlib import Path

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def prod(i,j):
    opposite=min(1000+i,1000-j)+min(1000-i,1000+j)
    return 72*i*j+1000*(1000-opposite)

def audit(cert,n,q):
    c,v,flags,aux=cert
    demand(len(c)==11 and min(c[6:])>=0 and len(v)==len(keys)+3 and min(v[-3:])>=0)
    demand(q or c[6]==c[9]==c[10]==0)
    P=dict(zip(keys,v))
    for path,cut,w,*a in aux:
        demand(path in (0,1) and (q or not path) and cut in (0,1) and w>=0 and len(a)==27)
        demand(not cut or max(map(abs,a))<=1000)
    cache={}
    for r,L in labels.items():
        for abc in product(L,repeat=3):
            fees=[P[key(r,abc[i],abc[(i+1)%3])] for i in range(3)]
            reports=[[i for i in range(3) if abc[i][s]==abc[(i+1)%3][s]==2] for s in range(2)]
            for path in range(1+bool(q)):
                if path:
                    if any(0 in z or 1 in z for z in reports):continue
                    credit=c[9]*(n*sum(map(len,reports))-2*q)
                    lhs=fees[0]+fees[1]+v[-3+r]
                else:
                    x,y=reports
                    if x and y and x!=y:continue
                    a,b=int(len(x)==3),int(len(y)==3)
                    if a*b and r:continue
                    credit=c[7]*(a+b-2*n*a*b)+c[8]*(2-n*(a+b))
                    credit+=c[10]*((q-1)*(bool(x)+bool(y))-2*n*bool(x)*bool(y))
                    lhs=sum(fees)
                z=0
                for w in ([abc,abc[::-1]] if path else permutations(abc)):
                    i,j=[x+3*y+9*t for x,y,t in zip(*w)]
                    address=path,r,i,j
                    if address not in cache:
                        cache[address]=sum(k*(prod(vec[i],vec[j])*(r>0) if cut else 146*vec[i]*vec[j])
                          for arm,cut,k,*vec in aux if arm==path)
                    z+=cache[address]
                demand((lhs*2*n-credit)*73*10**6*(2 if path else 6)>=z*n)
    by=[[],[],[]]
    for kind,*z,k in flags:
        demand(0<=kind<6 and len(z)==9 and k>=0 and (kind>=3 or max(map(abs,z))<=1000))
        by[kind%3].append((kind,z,k))
    def local(word):
        a,b,c1,d,e,f=word
        value=c[0]+c[1]*(a!=0)+c[2]*(a==2)
        value+=(c[3]*(a!=0)+c[4]*(a==2))*(f!=0)+c[5]*(a==f==2)
        if a==1:value-=P[key(f,(b,c1),(d,e))]
        out=99*73*(10**8*value+50000000*c[6]*(a==2 and b==2 and d!=0))
        for color,i,j,edge,scale in [(a,3*b+d,3*c1+e,f,99),(0,4*a,4*b,d,-1)]:
            for kind,z,k in by[color]:
                out-=scale*k*(prod(z[i],z[j])*50*(edge!=0) if kind<3 else 73*z[i]*z[j])
        return out
    low=min(F(sum(map(local,words)),99*73*len(words)*10**8) for words in groups.values())
    two=[sum(t[-1] for t in flags if t[0]==i) for i in range(3)]
    three=[sum(t[2] for t in aux if t[0]==i and t[1]) for i in range(2)]
    return low,c,two,three,v[-3:]

def limits(n,r,m,bank,excess=1):
    N=n*n
    demand(m+r<=3073 and r<=695 and 4*m>n*(n-1))
    mu=F(43,100)
    R=F(17079,20000)-F(233,250)/(mu*n)
    P=3-6/(mu*n)
    a=2/(P-R)
    c=3-a*P
    sig=2*a+c
    demand(c>=0 and a>0 and a*(2-3/(mu*n))+c>=2 and sig<5)
    H=a*((m-r-excess)/(4*mu)+mu*N/4-m+2*r)+c*r
    U=(N+1-4*excess-4*(m-r))//8
    caps=[]
    for j,change in enumerate((None,5,11,31)):
        V=[(0,0),(U,U)]
        if j:V.append((0,U))
        def upper(cert):
            low,A,w,z,t=cert
            def vector(x):
                y,b=x
                p=2*(m+r-b)
                h=2*(m-2*r+2*y)
                return p,h,m-3*r+b-2*excess,[N-p,p-h,h]
            def polar(x,y):
                p,h,b,f=vector(x)
                q,l,d,g=vector(y)
                o=A[0]*N*N+A[1]*p*N+A[2]*h*N+A[3]*p*q+A[4]*p*l+A[5]*h*l
                o+=A[6]*n*(H-sig*x[1])+10**10*N*x[0]
                o+=b*(sum(u*v for u,v in zip(w,g))-w[0]*F(N,99))
                o+=2*b*(z[0]*(r-y[1])+z[1]*(y[1]-y[0]))
                o+=2*(x[1]-x[0])*sum(u*v for u,v in zip(t,g))
                return o
            peak=max((polar(x,y)+polar(y,x))/2 for x,y in combinations_with_replacement(V,2))
            return floor((peak-low*N*N)/(10**10*N))
        new=min([U]+list(map(upper,bank[j])))
        if change:
            H=floor(H+(change-sig)*U)
            sig=change
        U=new
        caps.append(U)
        if U<0:break
    return caps

if __name__=='__main__':
    demand(len(groups)==56 and sum(map(len,groups.values()))==636)
    for n,count in [(98,60),(97,120),(96,272)]:
        rows=read('colores%d.json'%n)
        bank=[[audit(row[j],n,q) for row in rows if j<len(row)] for j,q in enumerate((0,3,6,12))]
        original=read('resto%d.json'%n)
        demand(len(set(map(tuple,original)))==len(original)==count)
        result=[[r,m,limits(n,r,m,bank)] for r,m in original]
        left=[x for x in result if x[-1][-1]>=0]
        demand(all(limits(n,r,m,bank,2)[-1]<0 for r,m,_ in left))
        print(n,count,len(left),max(x[-1][-1] for x in result),flush=True)
        demand(left==(read('frontera96.json') if n==96 else []))
