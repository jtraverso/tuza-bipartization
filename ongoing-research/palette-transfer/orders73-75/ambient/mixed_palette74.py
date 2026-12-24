"""Count collisions outside an embedded subsystem as well as inside it."""
from functools import lru_cache
from math import comb
from subsystem_palette import clique_packing,collision_gain,turan_edges

def up(a,b):
    return -(-a//b)

def min_wedges(edges,vertices):
    a,b=divmod(edges,vertices)
    return (vertices-b)*comb(a,2)+b*comb(a+1,2)

@lru_cache(None)
def outside_gain(c,s,h,omega):
    d=c-s
    ps,pc=clique_packing(s),clique_packing(c)
    leave=comb(c,2)-3*pc
    if c<2*s+1:
        raise ArithmeticError('invalid subsystem order')
    # At most the leftover pairs in S can be used in mixed blocks
    # whose two vertices in S use the same outside witness.
    mixed=max(0,up(d-leave-(comb(s,2)-3*ps),2))
    outside=max(0,pc-ps-(s*d)//2)
    count=h-comb(s,2)
    if count<=0:
        return 0
    def surplus(degree):
        return 3*comb(degree,2)-turan_edges(degree,omega-1)
    def outside_surplus(edges):
        a,b=divmod(2*edges,d)
        return (d-b)*surplus(a)+b*surplus(a+1)
    X,Y=comb(d,2),3*comb(d,3)
    return up(min(
        mixed*min_wedges(x,s)*Y+outside*outside_surplus(count-x)*X
        for x in range(max(0,count-comb(d,2)),min(s*d,count)+1)
    ),X*Y)

@lru_cache(None)
def gain(c,o,x):
    upper=comb(c,2)
    for omega in range(1,c+1):
        size=min(omega,(c-1)//2)
        if size>=3 and 2*clique_packing(size)>=upper:
            break
        h=max(comb(omega,2),up(x-o*omega,2))
        if h>turan_edges(c,omega):
            continue
        best=collision_gain(c,h,omega+1) if omega>1 else 0
        for s in range(size,2,-1):
            if best>=upper:
                break
            best=max(best,2*clique_packing(s)+outside_gain(c,s,h,omega))
        upper=min(upper,best)
    return upper

@lru_cache(None)
def clique(n,e,c):
    o=n-c
    tail=e-comb(c,2)
    mantel=o*o//4
    bottom,top=max(0,tail-c*o),min(comb(o,2),tail)
    best=comb(c,2)
    # Up through Mantel's bound the outside packing term is zero,
    # and the forced core gain only decreases as i increases.
    for i in range(max(bottom,min(top,mantel)),top+1):
        outside=max(0,up(i-mantel,2))
        if outside>=best:
            break
        best=min(best,outside+gain(c,o,tail-i))
    return clique_packing(c)+best


from ambient_palette import classes as old_classes
from gallai_palette import core_edges
from gallai_sharp import core_packing

@lru_cache(None)
def classes(n,e,r,ambient):
    old=old_classes(n,e,r,ambient)
    if n!=74:
        return old
    k=old-2
    if k<4:
        return old
    for h in range(k+1,n+1):
        c=core_edges(h,k)
        if c>e or core_packing(h,k)>r:
            continue
        # Completing this critical induced graph needs at most d pairs.
        d=comb(h,2)-c
        if d<=8 and comb(h,2)<=ambient and clique(n,ambient,h)-d>r:
            continue
        return old
    return k
