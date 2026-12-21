from paso95 import read,rows,price,require,ceil,n,N,Q,Counter
from math import lcm
from colores import D,phi,index
from itertools import permutations,combinations

def setup():
    data=[read('etapa95_%d.json'%j) for j in range(4)]
    return [[(row,x[0][10]) for row,x in zip(B,D)] for B,D in zip(rows(data,True),data)]



def gaprow(cert,row,word):
    c,vals,flags,aux=cert
    keys=sorted({index(r,i,j) for r in range(3) for i in range(9) for j in range(9)
                 if r!=2 or max(i,j)<8})
    prices=dict(zip(keys,vals[:-3]))
    M=[[0]*4 for _ in range(4)]
    for x,(i,j) in zip(word,combinations(range(4),2)):
        M[i][j]=M[j][i]=x
    total=0
    for order in permutations(range(4)):
        a,b,d,e,f,h=[M[i][j] for i,j in combinations(order,2)]
        P,R=int(a>0),int(h>0)
        total+=99*D*10**8*(2*sum(u*z for u,z in zip(c,(1,P,int(a==2),P*R,P*int(h==2),int(a==2 and h==2))))
                      +c[6]*int(a==2 and b==2 and e>0))
        if a==1:total-=99*D*2*10**8*prices[index(h,3*b+d,3*e+f)]
        for col,x,y,edge,factor in ((a,3*b+e,3*d+f,R,-99),(0,4*a,4*b,int(e>0),1)):
            for kind,*v,w in flags:
                if kind%3!=col:continue
                i,j=v[x],v[y]
                total+=factor*w*(phi(i,j)*edge*100 if kind<3 else 2*D*i*j)
    return Q(total,99*D*48*10**8)-row[0]

def prepare():
    bank=setup()
    out=[]
    for k in [1,2,3]:
        group=[]
        for (row,H),cert in zip(bank[k],read('etapa95_%d.json'%k)):
            G=12*gaprow(cert,row,(0,2,2,2,2,1))+24*gaprow(cert,row,(0,1,2,1,2,2))
            require(G>=0)
            group.append((row,H,G))
        out.append(group)
    return out

def bounds(h,bank):
    r,m,t,v,u=h
    tests=[]
    for items,(y,z,ex) in zip(bank,[(v,u,0),(t,v,5*(u-v)),(0,t,5*(u-v)+11*(v-t))]):
        G=[]
        for row,H,bonus in items:
            debt=99*(row[0]*N*N+10**10*N*y)-price(n,r,m,y,z,ex,row,False)+99*ex*bonus
            c=99*(n*row[1][6]-bonus)
            require(c>0)
            G.append((ceil(debt*c.denominator),c.numerator,198*H*c.denominator))
        tests.append(G)
    return tests

def movement(h,k):
    r,m,t,v,u=h
    mu=Q(k,1000)
    P=3*mu-Q(6,n)
    R=Q(8539505,10**7)*mu-Q(88588828,10**8*n)
    B=2*mu-Q(3,n)
    cost=Q(m-r-1,4)+N*mu**2/4-mu*(m-2*r+2*u)
    d=lcm(*(v.denominator for v in [P,R,B,cost]))
    return [int(v*d) for v in (P-3*R,B-2*R,R,cost)]

def options(h,bank):
    r,m,t,v,u=h
    tests=bounds(h,bank)
    L=[max((g+c-1)//c for g,c,k in ts) for ts in tests]
    M=[movement(h,i) for i in (420,425,430,435,440)]
    require(all(P>0 and R>0 and 2*B>=P for P,B,R,C in M))
    w0=max(0,*L)
    w1=min((2*C+P*(r-u))//(P+2*R) for P,B,R,C in M)
    for w in range(w0,w1+1):
        cuts=[min([(c*w-g)//H for g,c,H in ts if H]+[121*r]) for ts in tests]
        for b in range(1+min(w//2,*[(C-R*w)//B for P,B,R,C in M])):
            a=min((w-2*b)//3,*[(C-R*w-B*b)//P for P,B,R,C in M])
            if a<0 or 2*a+b<w-(r-u):continue
            s=w-3*a-2*b
            if a+s>cuts[0] or 4*(a+s)+6*b-4*(w-L[1])>cuts[1] or 10*(a+s)+18*b+30*(u-v)-10*(w-L[2])>cuts[2]:continue
            yield (w,a,b,s)

def survivors():
    bank=prepare()
    elim={tuple(t[:5]) for t in read('descartes95.json')}
    return [h for h in read('pendientes95.json')
            if tuple(h) not in elim and next(options(h,bank),None)]

if __name__=='__main__':
    a=survivors()
    require(a==read('resto95.json'))
    print(len(a),Counter(h[1] for h in a),Counter(m for r,m in set(tuple(h[:2]) for h in a)))
