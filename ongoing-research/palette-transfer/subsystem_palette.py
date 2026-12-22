"""Clique packings with a reserved subsystem and randomized collision counting."""
from functools import lru_cache
from math import comb

from clique_augmentation import packing_with_clique as previous
from gallai_palette import core_edges
from gallai_sharp import clique_packing,core_packing

def ceiling(a,b):
    return -(-a//b)

def turan_edges(order,parts):
    a,b=divmod(order,parts)
    return comb(order,2)-(parts-b)*comb(a,2)-b*comb(a+1,2)

@lru_cache(None)
def collision_gain(c,h,forbidden_clique):
    a,b=divmod(2*h,c)
    p=clique_packing(c)
    pairs=comb(c,2)
    triples=comb(c,3)
    leave=pairs-3*p
    def scale(d):
        return 3*comb(d,2)-turan_edges(d,forbidden_clique-2)
    wedges=(c-b)*scale(a)+b*scale(a+1)
    return ceiling(3*triples*h*leave+p*wedges*pairs,3*pairs*triples)

@lru_cache(None)
def reserve_gain(c,o,cross):
    bound=0
    for s in range(3,(c-1)//2+1):
        threshold=ceiling(max(0,cross-o*(s-1)),2)
        bound=max(bound,min(2*clique_packing(s),collision_gain(c,threshold,s)))
    return bound

@lru_cache(None)
def packing_with_clique(n,e,c):
    o=n-c
    base=clique_packing(c)
    remaining=e-comb(c,2)
    exact=base+min(
        max(0,(inside-o*o//4+1)//2)+reserve_gain(c,o,remaining-inside)
        for inside in range(max(0,remaining-c*o),min(comb(o,2),remaining)+1))
    return max(exact,previous(n,e,c))

@lru_cache(None)
def classes(n,e,r):
    for k in range(4,2*((n+1)//2)+1,2):
        if all(core_edges(h,k)>e or
               (packing_with_clique(n,e,h) if h==k+1 else core_packing(h,k))>r
               for h in range(k+1,n+1)):
            return k
