"""Contraste por intervalos de S con A y B fijados."""
from auditar_coincidencias95 import audit,extra,limits,read,demand,F,n
from math import lcm,ceil

def solve(hist,bank):
    r,m,t,v,u=hist
    tests=[list(limits(group,r,m,*params)) for group,params in zip(bank,(
        (v,u,0),(t,v,5*(u-v)),(0,t,5*(u-v)+11*(v-t))))]
    L=[max(ceil(F(g,k)) for g,k,_ in rows) for rows in tests]
    p,b=F(303,1000),F(2112,10000)
    coeff=(2-p-b-p*p+F(31391,100000))/2
    loss=1-p*p-b*b/2
    d=lcm(coeff.denominator,loss.denominator)
    f,g=int(coeff*d),int(loss*d)
    k=r-u
    for a in range(k+1):
        for b in range(max(0,max(L)-k-2*a),k-a+1):
            lo=max(0,max(L)-3*a-2*b)
            for s in range(lo,k-a-b+1):
                # Minimize the convex polynomial in mu at its stationary point.
                middle=(m-2*r+2*u+3*a+2*b)*d+f*s
                const=(n*(m-r-1)+24*(a+b//2))*d+4*g*s
                if 4*middle*middle>n*d*const:
                    demand(2*middle*f>n*d*g)
                    break
                w=3*a+2*b+s
                Z=[s+a,4*(s+a)+6*b-4*(w-L[1]),10*(s+a)+18*b+30*(u-v)-10*(w-L[2])]
                if all(c*w>=v0+h*x for x,rows in zip(Z,tests) for v0,c,h in rows):return True
    return False

if __name__=='__main__':
    bank=[]
    for j,q in enumerate((3,6,12),1):
        group=[]
        for cert in read('etapa95_%d.json'%j):
            row=audit(cert,n,q)
            group.append((row,extra(cert,row[0])))
        bank.append(group)
    excluded=[h for h in read('resto95.json') if not solve(h,bank)]
    print(excluded)
    demand(excluded==read('seis95.json'))
    print('PASS',len(excluded))
