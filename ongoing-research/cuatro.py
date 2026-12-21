"""Comprobaciones escalares para el teorema de la parte libre."""
from ventana20 import T, cap, cost

def gaps(n):
    p=n-5
    M=(n-1)**2//4
    # La rama de dos pentágonos se trata en la demostración.
    yield M-3-(7+2*(n-7)+(n-7)**2//4)
    yield p*p//4-4-(p-1)**2//4-1+int(n==16)
    yield p*p//4-4-3*(p-3)
    yield p*p//4-4*(p-4)
    yield (n-1)//2-3
    yield M-5-(n-2)**2//4-1
    yield M-6-(n-2)**2//4
    yield M-6-(n-3)**2//4-2
    yield T(n)+1-8-(M-3)+1

if __name__=="__main__":
    for n in range(16,21):
        if min(gaps(n))<1:raise ArithmeticError(n)
        M=(n-1)**2//4
        remaining=[]
        for r in range(n*(n-1)//6+1):
            for e in range(max(T(n)+1+r,3*r),cap(n,r)+1):
                if cost(n,e,r)>2*r and not (r>=4 and e-3*r>=M-3):
                    remaining.append((r,e))
        if min(remaining)[0]<5:raise ArithmeticError(n)
        print(n,len(remaining),[x for x in remaining if x[0]<=6])
