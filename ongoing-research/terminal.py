"""Terminal book tests. No paths survive at this stage."""
from verificar200 import require,index,minimum_type
from replay200 import demand,key,keys,labels,groups
from fractions import Fraction as F
from itertools import combinations, permutations, product
import itertools as it
Q=F

def upper_parameter(l,h,N,U,coeff,flags,extra):
    weight=sum(z for k,cut,z,*_ in extra if cut)
    roots=[sum(row[-1] for row in flags if row[0]==r) for r in range(3)]
    pts=[]
    for x,eps,t in it.product([l,h],[-Q(1,4*N)+Q(1,2*111**2),Q(1,4*N)],[0,U]):
        d=Q(1,4)+x+eps
        pts.append((2*(d-t),2*(d-3*x+2*t),d-4*x+t-Q(2,111**2),t,x))
    def polar(u,v):
        p,m,b,t,x=u
        P,M,B,T,X=v
        terms=[2,p+P,m+M,2*p*P,p*M+P*m,2*m*M,0,
               b*(1-P)+B*(1-p),b*(P-M)+B*(p-m),b*M+B*m]
        more=Q(weight*((x-t)*B+(X-T)*b),10**10)
        return more+Q(sum(w*z for w,z in zip(coeff+roots,terms)),2*10**10)+Q(t+T,2)
    return max(polar(u,v) for u,v in it.combinations_with_replacement(pts,2))

def prices(values, extra,N,C,D):
    # In units of 1/(2*10^6) relative to the table of prices.
    scores = [[[[0]*27 for _ in range(27)] for _ in range(2)] for _ in range(2)]
    for path,cut,z,*v in extra:
        require(path==0 and cut in (0,1) and z>=0 and len(v)==27)
        require(not cut or max(map(abs,v))<=1000)
        for e in range(2):
            for i,a in enumerate(v):
                for j,b in enumerate(v):
                    scores[path][e][i][j]+=z*a*b*(e if cut else 2)
    def test(path,s,i,j,k,price):
        orders=[(i,j,k),(k,j,i)] if path else list(it.permutations([i,j,k]))
        table=scores[path][int(s!=0)]
        target=sum(table[x//3+3*(y//3)+9*(z//3)][x%3+3*(y%3)+9*(z%3)]
                   for x,y,z in orders)
        require(2*10**6*len(orders)*price>=target)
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
                u,v=int(all(A)),int(all(B))
                if u*v and r:continue
                adjust=C*(u+v-2*N*u*v)+D*(2-N*(u+v))
                test(0,r,i,j,k,a+b+c-F(adjust,2*N))
    return P

def check_prices(vals,proof,N,g,h):
    products={}
    for path,cut,w,*vector in proof:
        demand(path==0 and cut in [0,1] and w>=0 and len(vector)==27)
        demand(not cut or max(map(abs,vector))<=1000)
    def check_bound(abc,path,r,lhs):
        n=0
        target=0
        for p in permutations(abc) if not path else [abc,abc[::-1]]:
            n+=1
            i,j=[a+3*b+9*c for a,b,c in zip(*p)]
            address=path,bool(r),i,j
            if address not in products:
                products[address]=sum(w*vec[i]*vec[j]*(int(r>0) if cut else 2)
                    for arm,cut,w,*vec in proof if arm==path)
            target+=products[address]
        demand(lhs*2_000_000*n>=target)
    demand(len(vals)==len(keys)+3 and min(vals[-3:])>=0)
    cost=dict(zip(keys,vals))
    for r,L in labels.items():
        for abc in product(L,repeat=3):
            fees=[cost[key(r,abc[i],abc[(i+1)%3])] for i in range(3)]
            reports=[[i for i in range(3) if abc[i][s]==abc[(i+1)%3][s]==2] for s in (0,1)]
            if not reports[0] or not reports[1] or reports[0]==reports[1]:
                u=sum(len(seq)==3 for seq in reports)
                if u==2 and r:continue
                correction=[2*h,g+(2-N)*h,(2-2*N)*(g+h)][u]
                check_bound(abc,0,r,sum(fees)-F(correction,2*N))
    return cost

def minima(alpha,vals,terms,proof,N):
    cost=check_prices(vals,proof,N,*alpha[7:9])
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
        for kind,z,k in buckets[a]:
            score-=k*z[b*3+d]*z[c*3+e]*(50*(f!=0) if kind<3 else 1)
        return score
    return min(F(sum(map(evaluate,words)),len(words)*10**8) for words in groups.values())


def bound(l,h,N,U,cert):
    u,alpha,vals,terms,proof=cert
    require(len(alpha)==11 and alpha[6]==0 and min(alpha[7:])>=0 and alpha[9:]==[0,0])
    p=prices(vals,proof,N,*alpha[7:9])
    return minimum_type(alpha[:7],terms,p)-upper_parameter(l,h,N,U,alpha[:7],terms,proof)

def second(l,h,N,U,cert):
    u,alpha,vals,terms,proof=cert
    demand(len(alpha)==11 and alpha[6]==0 and min(alpha[7:])>=0 and alpha[9:]==[0,0])
    m0=minima(alpha,vals,terms,proof,N)
    def f(x,e,t):
        p=2*(F(1,4)+x+e-t)
        m=p-6*(x-t)
        B=p/2+2*t-4*x-F(2,111**2)
        v=sum(a*z for a,z in zip(alpha,[1,p,m,p*p,p*m,m*m]))
        v+=B*sum(row[-1]*[1-p,p-m,m][row[0]] for row in terms if row[0]<3)
        v+=2*B*(x-t)*sum(row[2] for row in proof if row[1])
        return v+10**10*t
    corners=list(product([l,h],[F(-1,4*N)+F(1,2*111**2),F(1,4*N)],[F(0),U]))
    z=[f(*a) for a in corners]
    z.extend(2*f(*[(s+t)/2 for s,t in zip(a,b)])-(f(*a)+f(*b))/2 for a,b in combinations(corners,2))
    return (m0-max(z))/10**10
