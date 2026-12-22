"""Sharper critical palettes using maximum clique packings."""
from functools import lru_cache
from math import comb
from gallai_palette import core_edges
from colors_critical import minimum_triangles

@lru_cache(None)
def clique_packing(h):
    leave=(h//2,0,h//2,0,h//2+1,4)[h%6]
    return (comb(h,2)-leave)//3

@lru_cache(None)
def core_packing(h,k):
    d=h-k-1
    if d==1:
        return h*h
    f=comb(h,2)-core_edges(h,k)
    s=min(h,5*d//2)
    total=comb(h,3)
    triangles=minimum_triangles(h,core_edges(h,k))
    # Further restrict the wedge calculation to the support of the complement.
    if s:
        f=min(f,s*d//2)
        if 4*d<=3*(h-2):
            a,b=divmod(2*f,s)
            wedges=(s-b)*comb(a,2)+b*comb(a+1,2)
            triangles=max(triangles,total-f*(h-2)+(2*wedges+2)//3)
    return (triangles*clique_packing(h)+total-1)//total

@lru_cache(None)
def classes(n,e,r):
    for k in range(4,2*((n+1)//2)+1,2):
        if all(core_edges(h,k)>e or core_packing(h,k)>r for h in range(k+1,n+1)):
            return k

if __name__=='__main__':
    from collections import Counter
    import json
    from pathlib import Path
    from gallai_palette import classes as old
    for name in ('adaptive77-front.json','fit-refined77.json','composed77-front.json'):
        p=Path(name)
        if p.exists():
            points={tuple(x[:2]) for x in json.loads(p.read_bytes())}
            print(name,len(points),Counter((old(77,r+m,r),classes(77,r+m,r)) for r,m in points))
