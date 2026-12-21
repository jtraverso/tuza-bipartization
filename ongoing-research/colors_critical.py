from math import comb
from functools import lru_cache

@lru_cache(None)
def clique_packing(h):
    # Use the triples of distinct labels with sum zero modulo h.
    # A pair fails precisely when the third label coincides with an end.
    # The exact number of failed pairs is h-gcd(h,3).
    from math import gcd
    return (comb(h,2)-h+gcd(h,3))//3

def minimum_triangles(h,e):
    missing=comb(h,2)-e
    a,b=divmod(2*missing,h)
    wedges=(h-b)*comb(a,2)+b*comb(a+1,2)
    return max(0,comb(h,3)-(h-2)*missing+(2*wedges+2)//3)

@lru_cache(None)
def critical_lower(h,k):
    e=(h*k+1)//2
    return (minimum_triangles(h,e)*clique_packing(h)+comb(h,3)-1)//comb(h,3)

def colors(n,e,r):
    for k in range(8,n+1):
        if all(critical_lower(h,k)>r for h in range(k+1,min(n,2*e//k)+1)):
            return k

if __name__ == "__main__":
    bounds = []
    for n in range(80, 91):
        pairs = comb(n, 2)
        internal = pairs - n*n//4
        m = n*(n+1)//4
        r = (internal*m-pairs)//(2*pairs-internal)
        bounds.append(colors(n, m+r, r))
    if bounds != [62, 62, 63, 64, 65, 65, 66, 67, 68, 68, 69]:
        raise ValueError("color bounds")
    print("PASS", bounds)
