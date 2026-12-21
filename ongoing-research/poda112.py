"""Integer checks for low density. No graph enumeration."""
from math import isqrt
from fractions import Fraction

def require(test):
    if not test:
        raise ArithmeticError("failed pruning inequality")

def larger(m,e):
    # Largest possible side of a bipartite m-vertex graph with >= e edges.
    a=(m+isqrt(m*m-4*e))//2
    require(a*(m-a)>=e and (a+1)*(m-a-1)<e)
    return a

def check(n,extended=False):
    limits=[]
    cap=13*n*n//2500 if extended else n*n//200
    start=n*(n-1)//4+1-2*cap
    checks=0
    for k in range(n+1):
        m=n-k
        lower=start-sum(limits)
        if 4*lower>m*m:
            return k-1,checks
        require(lower>0 and m>0)
        d=(larger(m,lower)+5)//2
        v,L=m,lower
        while 0<4*L<=v*v:
            d=max(d,m-v+1+max(v//5,larger(v,L)//2))
            L-=2*v//5
            v-=1
        require(2*d-larger(m,lower)>=4)
        if k==1:
            # M <= floor(m^2/4)-lower and r >= n/8-5/8
            require(64*(m*m//4-lower)<=(n-5)**2)
        if k>=2:
            if extended:
                require(min(limits)>0 and sum(Fraction(4,t) for t in limits)<=1)
            else:
                require(4*k<=min(limits))
            require(4*(sum(limits)+2*k*(k-1))<=2*k*n-k*k-n)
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
        limits.append(d-1)
    raise ArithmeticError("first pruning could empty the core")

if __name__=="__main__":
    results=[check(n) for n in range(112,128)]
    print("PASS orders",len(results),"largest k",max(a for a,b in results),
          "pruning states",sum(b for a,b in results))
    results=[check(n,True) for n in range(96,128)]
    print("PASS extended low density only",len(results),"largest k",max(a for a,b in results),
          "pruning states",sum(b for a,b in results))
