"""Use all ambient edges when charging a clique obstruction to the packing."""
from functools import lru_cache

from gallai_palette import core_edges
from gallai_sharp import core_packing
from subsystem_palette import packing_with_clique

@lru_cache(None)
def classes(n,e,r,ambient):
    if not 0<=e<=ambient<=n*(n-1)//2:
        raise ArithmeticError('invalid ambient edge count')
    def excluded(h,k):
        if core_edges(h,k)>e:
            return True
        if h==k+1:
            return max(packing_with_clique(n,e,h),packing_with_clique(n,ambient,h))>r
        return core_packing(h,k)>r
    for k in range(4,2*((n+1)//2)+1,2):
        if all(excluded(h,k) for h in range(k+1,n+1)):
            return k
