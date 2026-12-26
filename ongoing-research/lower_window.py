"""Exact degree propagation for the finite lower window."""
import sys
from math import comb
from functools import cache
from pathlib import Path
import os
from pivot_reserve import cells
from simultaneous_reserve import forced
from complement_blocks import neighborhood

base = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(base), str(base.parent)]
os.chdir(base)
for name in ("EXTRA","NOASSERT"):
    os.environ.pop(name,None)
os.environ["THM"]="17"
os.environ["FACTS"]="facts/p17"
import eng2 as q


@cache
def cell(n,e,B,d,h):
    return list(cells(n,e,B,d,h))


@cache
def allowed(n,e,s,B,d):
    if (n*d>2*e or s<0 or e<0 or e>q.cap(n,s,d) or B>q.base(n,e,s)
            or any(s<=t and b<B for t,b in q.FACTS.get((n,e,d),()))):
        return ()
    if n<=11:
        return tuple(range(d,n)) if q.F(n,e,s,d)>=B else ()
    if B<=0:
        return tuple(range(d,n))
    top=min(n-1,2*e-(n-1)*d)
    types={}
    for h in range(d,top+1):
        if h>d and d not in types:
            return ()
        if h==0:
            if possible(n-1,e,s,B,0):
                types[h]=(0,0,0,0)
            continue
        rows=cell(n,e,B,d,h)
        if not rows:
            continue
        minimum=max(0,d+h-n)
        lb=forced(n,e,B,d,h,0,minimum,rows[0][0])
        for j in range(h//2+1):
            bonus=int(h==2*j and j%2)
            if not possible(n-1,e-h-j,s-j,B-h//2-j+bonus,max(0,d-1-int(j>0))):
                ub=j-1
                break
        else:
            ub=h//2
        if ub<lb:
            continue
        Amax=comb(h,2)
        if ub<h//2:
            Amax=max((z for _,_,z in neighborhood(h,ub+1,minimum,rows[0][0])),default=-1)
        if Amax>=rows[0][0]:
            types[h]=(lb,ub,Amax,rows)
    while d in types:
        remove=[]
        for h,(lb,ub,Amax,rows) in types.items():
            if h==0:
                continue
            outside=n-1-h
            if not any(max(lo,e+A-h*max(types),outside*d-e+h+A)<=min(hi,e+A-h*d,outside*max(types)-e+h+A)
                       for A,lo,hi in rows if A<=Amax):
                remove.append(h)
        if not remove:
            if q.feasible_sum(n,2*e,tuple(types)):
                return tuple(types)
            return ()
        for h in remove:
            del types[h]
    return ()


@cache
def possible(n,e,s,B,low):
    if e<0 or s<0 or e>q.cap(n,s,low):
        return False
    if n<=11:
        return q.F(n,e,s,low)>=B
    return any(allowed(n,e,s,B,d) for d in range(max(low,e-q.cap(n-1,s,0)),2*e//n+1))


def scan(n):
    total=0
    for r in range(10,22):
        rows={}
        for e in range(q.M(n)+r,min(q.cap(n,r,0),3*r+58)+1):
            ds=[d for d in range(max(0,e-q.cap(n-1,r,0)),2*e//n+1)
                if allowed(n,e,r,2*r+1,d)]
            if ds:
                rows[e]=ds
        total+=len(rows)
        print(r,len(rows),total,rows,flush=True)
    print('remaining pairs',total)
    if total!=88: raise ArithmeticError(total)

if __name__=='__main__':
    scan(18)
