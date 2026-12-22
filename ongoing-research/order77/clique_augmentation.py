"""Lower packing bound for a graph containing a specified clique."""
from functools import lru_cache
from math import comb
from gallai_sharp import clique_packing,core_packing
from gallai_palette import core_edges

@lru_cache(None)
def disjoint_blocks(c):
    unused=comb(c,2)-3*clique_packing(c)
    for j in range(c//3+1):
        rem=c-3*j
        if comb(rem,2)-unused<=3*j*(rem//2):
            return j
    return c//3

@lru_cache(None)
def packing_with_clique(n,e,c):
    o=n-c
    base=clique_packing(c)
    if o<=1:
        return base
    blocks=disjoint_blocks(c)
    remaining=e-comb(c,2)
    packed=[]
    for inside in range(max(0,remaining-c*o),min(comb(o,2),remaining)+1):
        cross=remaining-inside
        a=max(0,(cross-c-2*o+3*(o-1)-1)//(3*(o-1)))
        p=max(0,(inside-o*o//4+1)//2)
        packed.append(p+min(blocks,a))
    return base+min(packed)

@lru_cache(None)
def classes(n,e,r):
    for k in range(4,2*((n+1)//2)+1,2):
        if not all(core_edges(h,k)>e or
                   (packing_with_clique(n,e,h) if h==k+1 else core_packing(h,k))>r
                   for h in range(k+1,n+1)):
            continue
        return k

if __name__=='__main__':
    from collections import Counter
    import json
    from pathlib import Path
    from gallai_sharp import classes as old
    for name in ('adaptive77-front.json','fit-refined77.json','sharp77-front.json'):
        p=Path(name)
        if p.exists():
            points={tuple(x[:2]) for x in json.loads(p.read_bytes())}
            print(name,len(points),Counter((old(77,r+m,r),classes(77,r+m,r)) for r,m in points))
