"""Two local evaluations with divisor 99 for the remaining orders."""
from fractions import Fraction as Q, Fraction as F
from itertools import permutations,product
from collections import Counter
from verificar200 import require,index,TYPES
from replay200 import demand,keys,key,labels,groups
import itertools as it
import discreto as d

def adjusted(a,b):
    return 98*a*b-1000000+1000*abs(a+b)

def prices(values, extra):
    # The product for cuts uses the additional factor 99.
    scores = [[[[0]*27 for _ in range(27)] for _ in range(2)] for _ in range(2)]
    for path,cut,z,*v in extra:
        require(path in (0,1) and cut in (0,1) and z>=0 and len(v)==27)
        require(not cut or max(map(abs,v))<=1000)
        for e in range(2):
            for i,a in enumerate(v):
                for j,b in enumerate(v):
                    scores[path][e][i][j]+=z*(e*adjusted(a,b) if cut else 198*a*b)
    def test(path,s,i,j,k,price):
        orders=[(i,j,k),(k,j,i)] if path else list(it.permutations([i,j,k]))
        table=scores[path][int(s!=0)]
        target=sum(table[x//3+3*(y//3)+9*(z//3)][x%3+3*(y%3)+9*(z%3)]
                   for x,y,z in orders)
        require(198*10**6*len(orders)*price>=target)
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
            total += 99**2*10**8 * (2*sum(u*z for u,z in zip(coeff,[1,P,M,P*R,P*S,M*S]))
                              + coeff[6]*M*(b==2)*(d>0))
            if a==1:
                total -= 99**2*2*10**8*price[index(f,3*b+c,3*d+e)]
            for v,w,cut in groups[a]:
                i,j=v[3*b+d],v[3*c+e]
                total -= 99*w*(adjusted(i,j)*R*100 if cut else 198*i*j)
            for v,w,cut in groups[0]:
                i,j=v[4*a],v[4*b]
                total += w*(adjusted(i,j)*(d>0)*100 if cut else 198*i*j)
        scores.append(total)
    return Q(min(scores), 99**2*48*10**18)

def paired(i,j):
    # Antithetic part: +1 except when exactly one sign is positive.
    opposite=min(1000+i,1000-j)+min(1000-i,1000+j)
    return 98*i*j+1000*(1000-opposite)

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
                products[address]=sum(w*(paired(vec[i],vec[j])*int(r>0) if cut else 198*vec[i]*vec[j])
                    for arm,cut,w,*vec in proof if arm==path)
            target+=products[address]
        demand(lhs*198_000_000*n>=target)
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
        score*=99**2
        for color,x,y,edge,scale in [(a,3*b+d,3*c+e,f,99),(0,4*a,4*b,d,-1)]:
            for kind,z,k in buckets[color]:
                score-=scale*k*(paired(z[x],z[y])*50*(edge!=0) if kind<3 else 99*z[x]*z[y])
        return score
    return min(F(sum(map(evaluate,words)),99**2*len(words)*10**8) for words in groups.values())


from discreto import read,fees
from math import floor
def price(n,r,m,y,t,L,stage,post):
    # Integer site counts, scaled by n^4 * 99, except the witness count L.
    l,c,w,u,z=stage
    a=n*n
    P=2*(m+r-t)
    M=2*(m-2*r+2*y)
    B=m-3*r+t-2
    val=c[0]*a*a+(c[1]*P+c[2]*M)*a+c[3]*P*P+c[4]*P*M+c[5]*M*M
    val+=B*(w[0]*(a-P)+w[1]*(P-M)+w[2]*M+2*(u[0]*(r-t)+u[1]*(t-y)))
    val+=2*(t-y)*(z[0]*(a-P)+z[1]*(P-M)+z[2]*M)
    val+=10**10*y*a
    return 99*(val+c[6]*L*n)-(0 if post else w[0]*B*a)

def bound(n,r,m,U,H,s,stage,post=False):
    pts=[(0,0),(U,U)] if post else [(0,0),(0,U),(U,U)]
    # The finite -2 in B is fixed, so evaluate midpoints at the original n.
    def evaluate(y,t):
        return price(n,r,m,y,t,H-s*t,stage,post)
    values=[evaluate(y,t) for y,t in pts]
    upper=max(values)
    for i,(y,t) in enumerate(pts):
        for j,(z,w) in enumerate(pts[:i]):
            upper=max(upper,2*evaluate(Q(y+z,2),Q(t+w,2))-(Q(values[i])+values[j])/2)
    return floor((upper-99*stage[0]*n**4)/(99*10**10*n*n))


def checked(stage):
    _,c,p,f,a=stage
    require(len(c)==7 and c[6]>=0)
    g=minimum_type(c,f,prices(p,a))*10**10
    require(g==minima(c,p,f,a))
    return g,c,*fees(f,a),p[-3:]


def verify():
    data = [dict(read("ajuste%d.json"%i)) for i in range(3)]
    templates = [{k:checked(row) for k,row in z.items()} for z in data]
    candidates = {(n,r,m):caps for n in (96,97,98) for r,m,caps in read("open%d.json"%n)}
    require(len(candidates)==831)
    mu=Q(43,100)
    for n,r,m,hist in read("seleccion.json"):
        caps=candidates.pop((n,r,m))
        R=Q(4,5)+(Q(3,50)*mu-Q(29,10000))/(2*mu)-Q(24,25)/(mu*n)
        a=2/(3-6/(mu*n)-R)
        c=1-a*R
        s=2*a+c
        require(0<a and c>=0 and a*(2-3/(mu*n))+c>=2 and s<5)
        H=a*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r)+c*r
        U=caps[0]
        require(1<=len(hist)<=3)
        for i,k in enumerate(hist):
            require(U>=0)
            if k==-1:
                Y=caps[i+1]
            elif k<=-2:
                j=-2-k
                require(0<=j<len(d.rows))
                Y=d.bound(n,r,m,U,H,s,d.regular(j)[i])
            else:
                Y=bound(n,r,m,U,H,s,templates[i][k])
            if i<2:
                t=(5,11)[i]
                H=floor(H+(t-s)*U)
                s=t
            U=min(Y,U)
        require(U<0)
    require(len(candidates)==452)
    for n in (96,97,98):
        left=sorted([r,m] for j,r,m in candidates if j==n)
        print("PASS",n,len(left),sorted(Counter(m for r,m in left).items()),flush=True)
        require(left==read("resto%d.json"%n))

if __name__=="__main__":
    verify()
