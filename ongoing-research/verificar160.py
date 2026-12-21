"""Exact replays for thresholds 3, 6, 12, 32, ... in reverse order."""
import json
from fractions import Fraction as Q, Fraction as F
from itertools import combinations, product
from pathlib import Path
from verificar200 import require, minimum_type, prices, upper_parameter
from replay200 import demand, minima

def verify(file,N,lower,upper):
    cursor = upper
    data = json.loads(Path(file).read_text(encoding='utf-8'))
    def integers(obj):
        return all(integers(t) for t in obj) if isinstance(obj,list) else type(obj) is int
    require(integers(data))
    all_gaps=[]
    for lo,hi,stages in data:
        require(cursor==hi and 0<lo<hi and stages and N>=20)
        cursor=lo
        l,h=Q(lo,10**6),Q(hi,10**6)
        w=Q(89,100)
        U=(w*w/4-(2*w-1)*(Q(1,4)-h-Q(1,4*N))+Q(8,5*N)*h)/(2*w)
        U=min(U,h/2+Q(1,8*N)+Q(1,8*N*N),h)
        mu=Q(21,50)
        cap=((1-4*mu)*(Q(1,4)+h-Q(1,4*N))+(12*mu-2)*h+mu**2)/(4*mu-Q(8,N))
        H=h+Q(2,3)*cap
        margins=[]
        for i,(u,coeff,values,flags,extra) in enumerate(stages):
            q=[Q(10,3),6,12,32,64,128][i]
            Y=Q(u,10**6)
            require(len(coeff)==7 and coeff[6]>=0 and 0<=Y<U)
            gap=minimum_type(coeff,flags,prices(values,extra))-upper_parameter(l,h,N,q,H,U,Y,coeff,flags,values[-3:],extra)
            require(gap>0)
            margins.append(gap)
            H+=[Q(8,3),6,20,32,64,128][i]*U
            U=Y
        require(U==0)
        all_gaps.extend(margins)
    require(cursor==lower)
    return all_gaps

def replay(name,N,low):
    data=json.loads(Path(__file__).with_name(name).read_text())
    def validate(z):
        demand(type(z) in (int,list))
        if type(z)==list:
            for t in z:validate(t)
    validate(data)
    gaps=[]
    top=83334
    for lo,hi,stages in data:
        demand(hi==top and lo<hi)
        top=lo
        X=F(hi,10**6)
        U=(F(121,40000)+F(39,50)*X+(F(39,200)+F(8,5)*X)/N)*F(50,89)
        U=min(X,U,(X+F(1,4*N)+F(1,4*N*N))/2)
        past=[]
        for j,(u,alpha,fees,terms,proof) in enumerate(stages):
            demand(alpha[-1]>=0 and 0<=F(u,10**6)<U)
            cmin=minima(alpha,fees,terms,proof)
            def f(point):
                x,eps,(y,t)=point
                D=F(1,4)+x+eps
                p=2*(D-t)
                m=2*(D-3*x+2*y)
                # (mu-1/2)^2 = 4/625, 8*mu - 1 = 59/25.
                C=(F(4,625)+F(59,25)*X+F(17,100*N))/(F(42,25)-F(8,N))
                bound=(X-t+F(2,3)*(C-2*t)+sum(w*(prev-t)
                       for w,prev in zip([F(8,3),6,20,32,64],past)))/N
                value=sum(k*z for k,z in zip(alpha,[1,p,m,p*p,p*m,m*m,bound]))
                value+=sum(row[-1]*[1-p,p-m,m][row[0]] for row in terms if row[0]<3)*(D+t-4*x)
                value+=2*(D+t-4*x)*sum(w*(t-y if path else x-t)
                    for path,cut,w,*_ in proof if cut)
                return value+2*sum(z*s for z,s in zip(fees[-3:],(1-p,p-m,m)))*(t-y)+10**10*(y-F(u,10**6))
            corners=list(product([F(lo,10**6),X],[F(-1,4*N),F(1,4*N)],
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



def check(name, N):
    first=verify(Path(__file__).with_name(name),N,3300,83334)
    second=replay(name,N,3300)
    require(first==second)
    print("PASS",name,"stages",len(first),"minimum",min(first),float(min(first)))

if __name__ == "__main__":
    check("base160.json",160)
