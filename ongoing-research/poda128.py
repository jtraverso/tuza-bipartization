"""Integer checks for low density. No graph enumeration."""
from math import isqrt

def require(test):
    if not test:
        raise ArithmeticError("failed pruning inequality")

def larger(m,e):
    # Largest possible side of a bipartite m-vertex graph with >= e edges.
    a=(m+isqrt(m*m-4*e))//2
    require(a*(m-a)>=e and (a+1)*(m-a-1)<e)
    return a

def check(n):
    d=(34*n+50)//100
    D=d-1
    start=n*(n-1)//4+1-2*(n*n//250)
    checks=0
    for k in range(n+1):
        m=n-k
        lower=start-k*D
        if 4*lower>m*m:
            return k-1,checks
        require(lower>0 and m>0)
        require(2*d-larger(m,lower)>=4)
        if k==1:
            # M <= floor(m^2/4)-lower and r >= n/8-5/8
            require(64*(m*m//4-lower)<=(n-5)**2)
        if k>=2:
            require(4*k<=D)
            require(4*(k*D+2*k*(k-1))<=2*k*n-k*k-n)
        for v in range(m,0,-1):
            if 4*lower>v*v:
                break
            require(lower>0)
            a=larger(v,lower)
            require(5*(d-m+v)>v and 2*(d-m+v)>a)
            checks+=1
            lower-=2*v//5
        else:
            raise ArithmeticError("second pruning could empty the core")
    raise ArithmeticError("first pruning could empty the core")

if __name__=="__main__":
    results=[check(n) for n in range(128,160)]
    print("PASS orders",len(results),"largest k",max(a for a,b in results),
          "pruning states",sum(b for a,b in results))
