"""Second arithmetic replay. Labeled words and midpoint interpolation."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import json

def demand(ok):
    if not ok:
        raise ValueError("certificate rejected")

def colors(w):
    edges = dict(zip(combinations(range(4),2),w))
    def c(i,j):
        return edges[min(i,j),max(i,j)]
    if any(c(i,j)==c(i,k)==c(j,k)==2 for i,j,k in combinations(range(4),3)):
        return None
    return min(tuple(c(v[i],v[j]) for i,j in combinations(range(4),2))
               for v in permutations(range(4)))

groups={}
for w in product(range(3),repeat=6):
    r=colors(w)
    if r is not None:
        groups.setdefault(r, []).append(w)

def key(r,u,v):
    choices=[]
    for i,j in [(u,v),(v,u)]:
        for s in [1,-1]:
            choices.append((r,3*i[::s][0]+i[::s][1],3*j[::s][0]+j[::s][1]))
    return min(choices)

labels={r:[s for s in product(range(3),repeat=2)
           if (r,*s)!=(2,2,2)] for r in range(3)}
keys=sorted({key(r,u,v) for r,L in labels.items() for u,v in product(L,repeat=2)})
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
        for kind,z,k in buckets[a]:
            score-=k*z[b*3+d]*z[c*3+e]*(50*(f!=0) if kind<3 else 1)
        return score
    return min(F(sum(map(evaluate,words)),len(words)*10**8) for words in groups.values())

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
                bound=(3*(X-t)+sum(4*2**i*(prev-t) for i,prev in enumerate(past)))/N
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
    print('PASS',name,'bands',len(data),'stages',len(gaps),'minimum',min(gaps),float(min(gaps)))

if __name__=='__main__':
    print(len(groups),'orbits from',sum(map(len,groups.values())),'words')
    replay("base200.json",200,3000)
