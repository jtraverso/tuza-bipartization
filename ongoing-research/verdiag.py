"""Exact replays for thresholds 3, 6, 12, 32, ... in reverse order."""
import json
from fractions import Fraction as Q, Fraction as F
from itertools import combinations, product
from pathlib import Path
from verificar200 import require
import itertools as it
from replay200 import demand
import terminal

bank=json.loads(Path(__file__).with_name("testigos96.json").read_text())

from verificar200 import index, TYPES
from replay200 import keys,key,labels,groups
from itertools import permutations
def adjusted(a,b):
    return 102*a*b-1000000+1000*abs(a+b)

def prices(values, extra):
    # In units of 1/(2*10^6) relative to the table of prices.
    scores = [[[[0]*27 for _ in range(27)] for _ in range(2)] for _ in range(2)]
    for path,cut,z,*v in extra:
        require(path in (0,1) and cut in (0,1) and z>=0 and len(v)==27)
        require(not cut or max(map(abs,v))<=1000)
        for e in range(2):
            for i,a in enumerate(v):
                for j,b in enumerate(v):
                    scores[path][e][i][j]+=z*(e*adjusted(a,b) if cut else 206*a*b)
    def test(path,s,i,j,k,price):
        orders=[(i,j,k),(k,j,i)] if path else list(it.permutations([i,j,k]))
        table=scores[path][int(s!=0)]
        target=sum(table[x//3+3*(y//3)+9*(z//3)][x%3+3*(y%3)+9*(z%3)]
                   for x,y,z in orders)
        require(206*10**6*len(orders)*price>=target)
    keys=sorted({index(r,i,j) for r in range(3) for i in range(9) for j in range(9)
                 if r!=2 or max(i,j)<8})
    require(len(values)==len(keys)+3 and min(values[-3:])>=0)
    P=dict(zip(keys,values[:-3]))
    for r in range(3):
        for i,j,k in it.product(range(8 if r==2 else 9),repeat=3):
            a,b,c = P[index(r,i,j)],P[index(r,j,k)],P[index(r,k,i)]
            # Two columns of S-incidence on the three packed vertices.
            A=tuple(s//3==2 for s in (i,j,k))
            B=tuple(s%3==2 for s in (i,j,k))
            if sum(A)<2 or sum(B)<2 or A==B:
                test(0,r,i,j,k,a+b+c)
            if not (A[1] and (A[0] or A[2]) or B[1] and (B[0] or B[2])):
                test(1,r,i,j,k,a+b+values[-3+r])
    return P

def minimum_type(coeff, flags, price):
    groups = [[],[],[]]
    for kind,*v,w in flags:
        require(0 <= kind < 6 and len(v) == 9 and w >= 0)
        if kind < 3:
            require(max(map(abs,v)) <= 1000)
        groups[kind%3].append((v,w,kind < 3))
    scores = []
    for orbit in TYPES:
        total = 0
        for a,b,c,d,e,f in orbit:
            P,M,R,S = int(a>0),int(a==2),int(f>0),int(f==2)
            total += 103**2*10**8 * (2*sum(u*z for u,z in zip(coeff,[1,P,M,P*R,P*S,M*S]))
                              + coeff[6]*M*(b==2)*(d>0))
            if a==1:
                total -= 103**2*2*10**8*price[index(f,3*b+c,3*d+e)]
            for v,w,cut in groups[a]:
                i,j=v[3*b+d],v[3*c+e]
                total -= 103*w*(adjusted(i,j)*R*100 if cut else 206*i*j)
            for v,w,cut in groups[0]:
                i,j=v[4*a],v[4*b]
                total += w*(adjusted(i,j)*(d>0)*100 if cut else 206*i*j)
        scores.append(total)
    return Q(min(scores), 103**2*48*10**18)

def paired(i,j):
    # Antithetic part: +1 except when exactly one sign is positive.
    opposite=min(1000+i,1000-j)+min(1000-i,1000+j)
    return 102*i*j+1000*(1000-opposite)

def check_prices(vals,proof):
    products={}
    for path,cut,w,*vector in proof:
        demand(path in [0,1] and cut in [0,1] and w>=0 and len(vector)==27)
        demand(not cut or max(map(abs,vector))<=1000)
    def check_bound(abc,path,r,lhs):
        n=0
        target=0
        for p in permutations(abc) if not path else [abc,abc[::-1]]:
            n+=1
            i,j=[a+3*b+9*c for a,b,c in zip(*p)]
            address=path,bool(r),i,j
            if address not in products:
                products[address]=sum(w*(paired(vec[i],vec[j])*int(r>0) if cut else 206*vec[i]*vec[j])
                    for arm,cut,w,*vec in proof if arm==path)
            target+=products[address]
        demand(lhs*206_000_000*n>=target)
    demand(len(vals)==len(keys)+3 and min(vals[-3:])>=0)
    cost=dict(zip(keys,vals))
    for r,L in labels.items():
        for abc in product(L,repeat=3):
            fees=[cost[key(r,abc[i],abc[(i+1)%3])] for i in range(3)]
            reports=[[i for i in range(3) if abc[i][s]==abc[(i+1)%3][s]==2] for s in (0,1)]
            if not reports[0] or not reports[1] or reports[0]==reports[1]:
                check_bound(abc,0,r,sum(fees))
            if all(0 not in seq and 1 not in seq for seq in reports):
                check_bound(abc,1,r,fees[0]+fees[1]+vals[r-3])
    return cost

def minima(alpha,vals,terms,proof):
    cost=check_prices(vals,proof)
    buckets=[[] for _ in range(3)]
    for kind,*z,k in terms:
        demand(0<=kind<6 and k>=0 and len(z)==9)
        demand(kind>=3 or all(-1000<=z0<=1000 for z0 in z))
        buckets[kind%3].append((kind,z,k))
    def evaluate(word):
        a,b,c,d,e,f=word
        value=alpha[0]+alpha[1]*(a!=0)+alpha[2]*(a==2)
        value+=(alpha[3]*(a!=0)+alpha[4]*(a==2))*(f!=0)+alpha[5]*(a==f==2)
        if a==1:
            value-=cost[key(f,(b,c),(d,e))]
        score=10**8*value+50000000*alpha[6]*(a==2 and b==2 and d!=0)
        score*=103**2
        for color,x,y,edge,scale in [(a,3*b+d,3*c+e,f,103),(0,4*a,4*b,d,-1)]:
            for kind,z,k in buckets[color]:
                score-=scale*k*(paired(z[x],z[y])*50*(edge!=0) if kind<3 else 103*z[x]*z[y])
        return score
    return min(F(sum(map(evaluate,words)),103**2*len(words)*10**8) for words in groups.values())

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
                 b*(1-P-Q(1,103))+B*(1-p-Q(1,103)),b*(P-M)+B*(p-m),b*M+B*m]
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
                value+=sum(row[-1]*[1-p-F(1,103),p-m,m][row[0]] for row in terms if row[0]<3)*(D+t-4*x-F(2,nmax**2))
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



def check(name,N,low,high):
    require(96<=N<=103)
    delta=Q(1,4*N)-Q(1,2*103**2)
    first=verify([Path(__file__).with_name(part) for part in name],N,low,high,delta,103)
    second=replay(name,N,low,high,-delta,103)
    require(first==second and first)
    print('PASS',N,low,high,len(first),min(first),float(min(first)),flush=True)
