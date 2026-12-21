"""Exact replays for thresholds 3, 6, 12, 32, ... in reverse order."""
import json
from fractions import Fraction as Q, Fraction as F
from itertools import combinations, product
from pathlib import Path
from verificar200 import require, minimum_type, prices
import itertools as it
from replay200 import demand, minima
import terminal

bank=json.loads(Path(__file__).with_name("terminal104.json").read_text())

def upper_parameter(l,h,N,q,H,U,Y,coeff,flags,lam,extra,delta,top):
    A,C=[sum(z for k,cut,z,*_ in extra if cut and k==i) for i in [0,1]]
    roots = [sum(row[-1] for row in flags if row[0]==r) for r in range(3)]
    pts = []
    for x,eps,(y,t) in it.product([l,h],[-delta,Q(1,4*N)],[(0,0),(0,U),(U,U)]):
        d = Q(1,4)+x+eps
        pts.append((2*(d-t),2*(d-3*x+2*y),d-4*x+t-Q(2,top**2),(H-(q-1)*t)/N,y,t,x))
    def polar(u,v):
        p,m,b,T,y,t1,x1 = u
        P,M,B,L,z,t2,x2 = v
        terms = [2,p+P,m+M,2*p*P,p*M+P*m,2*m*M,T+L,
                 b*(1-P)+B*(1-p),b*(P-M)+B*(p-m),b*M+B*m]
        more=Q(A*((x1-t1)*B+(x2-t2)*b)+C*((t1-y)*B+(t2-z)*b),10**10)
        return more+Q(sum(w*t for w,t in zip(coeff+roots,terms)),2*10**10)+Q(y+z,2)-Y+Q(sum(k*((t1-y)*g+(t2-z)*f) for k,f,g in zip(lam,[1-p,p-m,m],[1-P,P-M,M])),10**10)
    return max(polar(u,v) for u,v in it.combinations_with_replacement(pts,2))

def verify(file,N,lower,upper,delta,top):
    cursor = upper
    data = []
    for f in file:
        data.extend(json.loads(f.read_text(encoding="utf-8")))
    def integers(obj):
        return all(integers(t) for t in obj) if isinstance(obj,list) else type(obj) is int
    require(integers(data) and integers(bank))
    all_gaps=[]
    for lo,hi,index,cap,stages in data:
        require(cursor==hi and 0<lo<hi and stages and N>=20)
        cursor=lo
        l,h=Q(lo,10**6),Q(hi,10**6)
        w=Q(89,100)
        U=(w*w/4-(2*w-1)*(Q(1,4)-h-Q(1,4*N))+Q(8,5*N)*h)/(2*w)
        U=min(U,h/2+Q(1,8*N)+Q(1,8*N*N),h)
        require(80<=N<=111 and len(stages)<=4)
        mu=Q(23,50)
        R=Q(4,5)-Q(43,50)/(mu*N)
        P=3-6/(mu*N)
        A=2/(P-R)
        D=1-A*R
        slope=2*A+D
        require(A>=0 and D>=0 and slope<5 and A*(2-3/(mu*N))+D>=2)
        H=A*((Q(1,4)-h-delta)/(4*mu)+mu/4-Q(1,4)+2*h+delta)+D*h
        require(0<=index<len(bank) and cap>0)
        gap=Q(cap,10**6)+terminal.bound(l,h,N,U,bank[index])
        require(gap>0)
        margins=[gap]
        U=min(U,Q(cap,10**6))
        for i,(u,coeff,values,flags,extra) in enumerate(stages):
            q=[1+slope,6,12,32][i]
            Y=Q(u,10**6)
            require(len(coeff)==7 and coeff[6]>=0 and 0<=Y<U)
            gap=minimum_type(coeff,flags,prices(values,extra))-upper_parameter(l,h,N,q,H,U,Y,coeff,flags,values[-3:],extra,delta,top)
            require(gap>0)
            margins.append(gap)
            H+=[5-slope,6,20,32][i]*U
            U=Y
        require(U==0)
        all_gaps.extend(margins)
    require(cursor==lower)
    return all_gaps

def replay(name,N,low,high,epsMin,nmax):
    data=[row for part in name for row in json.loads(Path(__file__).with_name(part).read_text())]
    def validate(z):
        demand(type(z) in (int,list))
        if type(z)==list:
            for t in z:validate(t)
    validate(data)
    validate(bank)
    gaps=[]
    top=high
    for lo,hi,index,cap,stages in data:
        demand(hi==top and lo<hi)
        top=lo
        X=F(hi,10**6)
        U=(F(121,40000)+F(39,50)*X+(F(39,200)+F(8,5)*X)/N)*F(50,89)
        U=min(X,U,(X+F(1,4*N)+F(1,4*N*N))/2)
        demand(0<=index<len(bank) and cap>0)
        gaps.append(F(cap,10**6)+terminal.second(F(lo,10**6),X,N,U,bank[index]))
        demand(gaps[-1]>0)
        U=min(U,F(cap,10**6))
        past=[]
        for j,(u,alpha,fees,terms,proof) in enumerate(stages):
            demand(alpha[-1]>=0 and 0<=F(u,10**6)<U)
            cmin=minima(alpha,fees,terms,proof)
            def f(point):
                x,eps,(y,t)=point
                D=F(1,4)+x+eps
                p=2*(D-t)
                m=2*(D-3*x+2*y)
                # Direct substitution into (54), with u = cumulative
                # terminal opening and later level differences explicit.
                P=3-F(300,23*N)
                R=F(4,5)-F(43,23*N)
                budget=(F(1,4)-X+epsMin)*F(25,46)+F(23,200)-F(1,4)+2*X-epsMin
                last=past[0] if past else t
                bound=X-last+2*(budget-2*last-R*(X-last))/(P-R)
                for k,prev in enumerate(past):
                    bound+=[5,11,31][k]*(prev-(past[k+1] if k+1<len(past) else t))
                bound/=N
                value=sum(k*z for k,z in zip(alpha,[1,p,m,p*p,p*m,m*m,bound]))
                value+=sum(row[-1]*[1-p,p-m,m][row[0]] for row in terms if row[0]<3)*(D+t-4*x-F(2,nmax**2))
                value+=2*(D+t-4*x-F(2,nmax**2))*sum(w*(t-y if path else x-t)
                    for path,cut,w,*_ in proof if cut)
                return value+2*sum(z*s for z,s in zip(fees[-3:],(1-p,p-m,m)))*(t-y)+10**10*(y-F(u,10**6))
            corners=list(product([F(lo,10**6),X],[epsMin,F(1,4*N)],
                                 [(F(0),F(0)),(F(0),U),(U,U)]))
            values=[f(c) for c in corners]
            for a,b in combinations(corners,2):
                mid=((a[0]+b[0])/2,(a[1]+b[1])/2,tuple((s+t)/2 for s,t in zip(a[2],b[2])))
                values.append(2*f(mid)-(f(a)+f(b))/2)
            gaps.append((cmin-max(values))/10**10)
            demand(gaps[-1]>0)
            past.append(U)
            U=F(u,10**6)
        demand(U==0)
    demand(top==low)
    return gaps



def check(name,N,low,high,side=False):
    require((N==104 and not side) or (N==96 and side))
    delta=Q(0) if side else Q(1,4*N)-Q(1,2*111**2)
    top=103 if side else 111
    first=verify([Path(__file__).with_name(part) for part in name],N,low,high,delta,top)
    second=replay(name,N,low,high,-delta,top)
    require(first==second and first)
    print('PASS', 'epsilon >= 0' if side else 'full',N,low,high,len(first),min(first),float(min(first)),flush=True)
