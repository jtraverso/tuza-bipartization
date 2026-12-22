"""Exact color bounds from the Gallai decomposition of a critical graph."""
from functools import lru_cache
from math import comb

from colors_critical import clique_packing,minimum_triangles

@lru_cache(None)
def core_edges(h,k):
    # The coloring target is k, so a vertex-critical obstruction has k+1 colors.
    d=h-k-1
    return max((h*k+1)//2,comb(h,2)-d*(2*d+1)//2)

@lru_cache(None)
def core_packing(h,k):
    T=comb(h,3)
    return (minimum_triangles(h,core_edges(h,k))*clique_packing(h)+T-1)//T

@lru_cache(None)
def classes(n,e,r):
    for k in range(4,(n+1)//2*2+1,2):
        if all(core_edges(h,k)>e or core_packing(h,k)>r for h in range(k+1,n+1)):
            return k
