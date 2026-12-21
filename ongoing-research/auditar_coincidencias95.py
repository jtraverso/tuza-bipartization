"""Recuento independiente por etiquetas repetidas y optimización en B."""
from auditar_colores import audit, read, prod, key, keys, F, demand
from itertools import permutations, combinations
from math import ceil, lcm

n=95
N=n*n

def extra(cert,low):
    c,v,flags,_=cert
    fees=dict(zip(keys,v))
    def color(i,j):
        return 0 if i==j else 2 if 2 in (i,j) else 1
    total=0
    for repeat in range(3):
        for labels in set(permutations((0,1,2,repeat))):
            a,b,h,d,e,f=[color(i,j) for i,j in combinations(labels,2)]
            value=c[0]+c[1]*(a!=0)+c[2]*(a==2)
            value+=(c[3]*(a!=0)+c[4]*(a==2))*(f!=0)+c[5]*(a==f==2)
            if a==1:value-=fees[key(f,(b,h),(d,e))]
            total+=99*73*(10**8*value+50000000*c[6]*(a==2 and b==2 and d!=0))
            for col,i,j,edge,scale in [(a,3*b+d,3*h+e,f,99),(0,4*a,4*b,d,-1)]:
                for kind,*z,k in flags:
                    if kind%3==col:
                        total-=scale*k*(prod(z[i],z[j])*50*(edge!=0) if kind<3 else 73*z[i]*z[j])
    return F(total,99*73*10**8)-36*low

def limits(group,r,m,y,t,x):
    p,h=2*(m+r-t),2*(m-2*r+2*y)
    B=m-3*r+t-2
    for (g,A,w,z,fees),bonus in group:
        v=sum(a*b for a,b in zip(A,[N*N,p*N,h*N,p*p,p*h,h*h,n*x]))
        v+=sum((B*wc+2*(t-y)*f)*b for wc,f,b in zip(w,fees,[N-p,p-h,h]))
        v+=B*(2*(z[0]*(r-t)+z[1]*(t-y))-w[0]*F(N,99))
        d=bonus.denominator
        demand(0<=bonus<n*A[6])
        yield ceil((g*N*N-v+x*bonus)*d),int((n*A[6]-bonus)*d),2*A[10]*d

def feasible(hist,bank):
    r,m,t,v,u=hist
    tests=[list(limits(group,r,m,*params)) for group,params in zip(bank,(
        (v,u,0),(t,v,5*(u-v)),(0,t,5*(u-v)+11*(v-t))))]
    L=[max(ceil(F(g,k)) for g,k,_ in rows) for rows in tests]
    p,b=F(303,1000),F(2112,10000)
    i=1+p-2*b-p*p
    j=1+b-2*p+F(31391,100000)
    constraints=[]
    for mu in (F(x,200) for x in range(84,89)):
        C=n*(m-r-1)+n**3*mu**2-4*mu*n*(m-2*r+2*u)
        P,Q=12*mu*n-24,8*mu*n-12
        R=2*n*mu*(i+j)-4+2*(2*p*p+b*b)
        d=lcm(C.denominator,P.denominator,Q.denominator,R.denominator)
        demand(P>3*R>0 and 2*Q>=P+R)
        constraints.append([int(x*d) for x in [C,P,Q,R]])
    for w in range(max(0,*L),3*(r-u)+1):
        if any(2*C<(P-R)*w-(P-3*R)*(r-u) for C,P,Q,R in constraints):break
        for a in range(1+min([w//3]+[(C-R*w)//(P-3*R) for C,P,Q,R in constraints])):
            b=min([(w-3*a)//2]+[(C-R*w-(P-3*R)*a)//(Q-2*R) for C,P,Q,R in constraints])
            if b<max(0,w-(r-u)-2*a):continue
            s=w-3*a-2*b
            Z=[s+a,4*(s+a)+6*b-4*(w-L[1]),10*(s+a)+18*b+30*(u-v)-10*(w-L[2])]
            if all(k*w>=g+h*x for x,rows in zip(Z,tests) for g,k,h in rows):return True
    return False

if __name__=='__main__':
    bank=[]
    for j,q in enumerate((3,6,12),1):
        group=[]
        for cert in read('etapa95_%d.json'%j):
            row=audit(cert,n,q)
            group.append((row,extra(cert,row[0])))
        bank.append(group)
    skip={tuple(x[:5]) for x in read('descartes95.json')}
    a=[h for h in read('pendientes95.json') if tuple(h) not in skip and feasible(h,bank)]
    demand(a==read('resto95.json'))
    print('PASS',len(a),len(set(tuple(h[:2]) for h in a)),max(h[1] for h in a))
