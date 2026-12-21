"""Verifier using integer four-site counts and rational polar forms. No optimizer."""
import itertools as it
import json
from fractions import Fraction as Q
from pathlib import Path

def catalogue():
    seen = set()
    for word in it.product(range(3), repeat=6):
        if word in seen:
            continue
        M = [[0]*4 for _ in range(4)]
        for (i,j), value in zip(it.combinations(range(4), 2), word):
            M[i][j] = M[j][i] = value
        if any(M[i][j] == M[j][k] == M[k][i] == 2 for i,j,k in it.combinations(range(4),3)):
            continue
        orbit = [tuple(M[i][j] for i,j in it.combinations(order,2))
                 for order in it.permutations(range(4))]
        seen.update(orbit)
        yield orbit

def require(test):
    if not test:
        raise ArithmeticError("failed certificate")

def index(r,i,j):
    def flip(x):
        return (x%3)*3 + x//3
    return (r,*min(sorted((i,j)),sorted((flip(i),flip(j)))))

def prices(values):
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
                require(a+b+c>=0)
            if not (A[1] and (A[0] or A[2]) or B[1] and (B[0] or B[2])):
                require(a+b+values[-3+r]>=0)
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
            total += 10**8 * (2*sum(u*z for u,z in zip(coeff,[1,P,M,P*R,P*S,M*S]))
                              + coeff[6]*M*(b==2)*(d>0))
            if a==1:
                total -= 2*10**8*price[index(f,3*b+c,3*d+e)]
            for v,w,cut in groups[a]:
                total -= w*v[3*b+d]*v[3*c+e]*(R*100 if cut else 2)
        scores.append(total)
    return Q(min(scores), 48*10**18)

def upper_parameter(l,h,N,q,H,U,Y,coeff,flags,lam):
    roots = [sum(row[-1] for row in flags if row[0]==r) for r in range(3)]
    pts = []
    for x,eps,(y,t) in it.product([l,h],[-Q(1,4*N),Q(1,4*N)],[(0,0),(0,U),(U,U)]):
        d = Q(1,4)+x+eps
        pts.append((2*(d-t),2*(d-3*x+2*y),d-4*x+t,(H-(q-1)*t)/N,y,t))
    def polar(u,v):
        p,m,b,T,y,t1 = u
        P,M,B,L,z,t2 = v
        terms = [2,p+P,m+M,2*p*P,p*M+P*m,2*m*M,T+L,
                 b*(1-P)+B*(1-p),b*(P-M)+B*(p-m),b*M+B*m]
        return Q(sum(w*t for w,t in zip(coeff+roots,terms)),2*10**10)+Q(y+z,2)-Y+Q(sum(k*((t1-y)*g+(t2-z)*f) for k,f,g in zip(lam,[1-p,p-m,m],[1-P,P-M,M])),10**10)
    return max(polar(u,v) for u,v in it.combinations_with_replacement(pts,2))

TYPES = list(catalogue())
require(len(TYPES)==56)
def verify(file,N,lower,upper):
    cursor = upper
    data = json.loads(Path(file).read_text(encoding='utf-8'))
    def integers(obj):
        return all(integers(t) for t in obj) if isinstance(obj,list) else type(obj) is int
    require(integers(data))
    for lo,hi,stages in data:
        require(cursor==hi and 0<lo<hi and stages and N>=20)
        cursor=lo
        l,h=Q(lo,10**6),Q(hi,10**6)
        w=Q(89,100)
        U=(w*w/4-(2*w-1)*(Q(1,4)-h-Q(1,4*N))+Q(8,5*N)*h)/(2*w)
        U=min(U,h/2+Q(1,8*N)+Q(1,8*N*N),h)
        H=3*h
        margins=[]
        for i,(u,coeff,values,flags) in enumerate(stages):
            q=4<<i
            Y=Q(u,10**6)
            require(len(coeff)==7 and coeff[6]>=0 and 0<=Y<U)
            gap=minimum_type(coeff,flags,prices(values))-upper_parameter(l,h,N,q,H,U,Y,coeff,flags,values[-3:])
            require(gap>0)
            margins.append(gap)
            H+=q*U
            U=Y
        require(U==0)
        print(f"PASS {lo}..{hi} stages={len(stages)} min gap={float(min(margins)):.9g}")
    require(cursor==lower)

if __name__=='__main__':
    verify(Path(__file__).with_name("base256.json"),256,2000,83334)
