"""Check the transported cut records and replay one opening-history projection."""
from collections import defaultdict
from functools import lru_cache
from math import ceil
import gzip
import json
import os
from pathlib import Path
import sys

import numpy as np

SCRIPT_DIRECTORY = Path(__file__).resolve().parent
n = int(sys.argv[1])
ROOT = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else SCRIPT_DIRECTORY.parent.parent
DATA = Path(sys.argv[3]).resolve() if len(sys.argv)>3 else SCRIPT_DIRECTORY
sys.path[:0] = [str(ROOT/'palette-transfer'), str(ROOT/'order77'), str(ROOT)]
from check_seed_windows import QS, at_palette, interpolate, module
from gallai_sharp import classes as envelope_classes
from integer_movement import witness_factory
from opened_witness_prices import requirements
from subsystem_palette import classes
from triple_price import deficiency_factory


def ceiling(a,b):
    return -(-a//b)

def prepare(n,rows):
    bound=8*n**4
    limit=1<<60
    W=[]
    F=[]
    checked=[]
    for low,c,w,z,fees in rows:
        v=tuple(c[:6])+tuple(w)+tuple(z)+tuple(fees)
        slope=n*c[6]
        if slope<0:
            raise ArithmeticError('invalid witness slope')
        scale=max(1,ceiling((sum(map(abs,v))+slope)*bound,limit-15*bound))
        u=[ceiling(a,scale) for a in v]
        a=ceiling(slope,scale)
        if (sum(map(abs,u))+a)*bound>limit:
            raise ArithmeticError('int64 envelope overflow')
        W.append(u)
        F.append(a)
        checked.append((low,scale))
    lhs=np.asarray(W,dtype=np.int64).reshape(-1,14)
    slope=np.asarray(F,dtype=np.int64)
    @lru_cache(maxsize=4096)
    def threshold(B):
        return np.asarray([max(-2*limit,min(2*limit,ceil(low(B)*n**4/scale)))
                           for low,scale in checked],dtype=np.int64)
    return lhs,slope,threshold

def project(n,context,state,banks,one_pair=False):
    size=n*n
    w=witness_factory(n)
    widths=sorted(banks)
    if not widths:
        raise ArithmeticError('missing palette')
    lo,hi=widths[0],widths[-1]
    @lru_cache(None)
    def by(j,k):
        rows=banks[k][j][:]
        for low,*rest in context['bank'][j]:
            rows.append((lambda dummy,low=low:low,*rest))
        return prepare(n,rows)

    def find(j,y,k,cap):
        if cap<0:
            return None
        width=max(lo,classes(n,r+m-k,r))
        if width>hi:
            raise ArithmeticError('palette exceeds bank')
        A,C,rhs=by(j,width)
        p=2*(m+r-k)
        f=2*(m-2*r+2*y)
        B=m-3*r+k-2
        v=(size**2,p*size,f*size,p*p,p*f,f*f,
           B*(size-p-n),B*(p-f),B*f,2*B*(r-k),2*B*(k-y),
           2*(k-y)*(size-p),2*(k-y)*(p-f),2*(k-y)*f)
        if min(v)<0 or max(v)>8*n**4:
            # Nonphysical shapes may be discarded only if their edge counts are invalid.
            if not(0<=f<=p<=size-n and 0<=y<=k<=r):
                return None
            raise ArithmeticError(('negative coefficient',n,r,m,j,y,k,v))
        diff=rhs(B)-A@np.asarray(v,dtype=np.int64)
        if not len(C):
            return 0
        if np.any(diff>C*cap):
            return None
        active=diff>0
        if not np.any(active):
            return 0
        return int(np.max((diff[active]+C[active]-1)//C[active]))

    for r,m,U,V,Z,last in state:
        W=lru_cache(None)(w(r,m))
        top=W(U)+5*U+6*V
        need={}
        for t in range(Z+1):
            base=find(3,0,t,top-11*t)
            if base is not None:
                need[t]=base+11*t
        if not need:
            continue
        minimum=min(need.values())
        terminal={}
        found=False
        for v in range(V,min(need)-1,-1):
            if found or top-6*(V-v)<minimum:
                break
            for u in range(U,v-1,-1):
                if u not in terminal:
                    terminal[u]=find(0,u,u,0)==0
                D=W(u)+5*(u-v)
                if D+11*v<minimum:
                    break
                if not terminal[u] or find(1,v,u,W(u)) is None:
                    continue
                for t,z in need.items():
                    if t<=v and D+11*v>=z and find(2,t,v,D) is not None:
                        yield [r,m,t,v,u]
                        if one_pair:
                            found=True
                            break
                break

def main():
    os.chdir(ROOT)
    context = module(n)
    with gzip.open(DATA/f'window-{n}.json.gz','rt',encoding='utf-8') as f:
        source,expected = json.load(f)
    lo=max(4,min(classes(n,r+m,r) for r,m,*_ in source)-4)
    hi=max(envelope_classes(n,r+m,r) for r,m,*_ in source)
    banks=defaultdict(lambda:[[] for _ in QS])
    bonus=defaultdict(lambda:[[] for _ in QS])
    small,large=at_palette(lo),at_palette(hi)
    with gzip.open(DATA/f'cut-records-{n}.jsonl.gz','rt',encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            j,rec=json.loads(line)
            a,b=small(rec,n,QS[j]),large(rec,n,QS[j])
            for k in range(lo,hi+1,2):
                row=a if k==lo else b if k==hi else interpolate(a,b,k,lo,hi)
                banks[k][j].append(row)
                if j in (2,3) and rec[0][8]>0:
                    bonus[k][j].append(row)
            if i%60==0:
                print('checked',n,i,flush=True)
    W=lru_cache(None)(witness_factory(n))
    lack=lru_cache(None)(deficiency_factory(n))
    final=[]
    active=set()
    for r,m,t,v,U in project(n,context,source,banks):
        if (r,m) in active:
            continue
        rows2=bonus[max(lo,classes(n,m+r-v,r))][2]
        rows3=bonus[max(lo,classes(n,m+r-t,r))][3]
        tests2=tuple(requirements(rows2,n,r,m,t,v))
        tests3=tuple(requirements(rows3,n,r,m,0,t))
        for u in range(U,v-1,-1):
            G=lack(r,m)(u)
            L2=W(r,m)(u)+5*(u-v)
            L3=L2+11*(v-t)
            if any(need>C*L3-E*(G+u-t) for need,C,H,E in tests3):
                continue
            if any(need>C*L2-E*(G+u-v) for need,C,H,E in tests2):
                continue
            final.append([r,m,t,v,u])
            active.add((r,m))
            break
    if '--scope-only' in sys.argv[4:]:
        def profiles(rows):
            return {tuple(h[:2]) for h in rows}
        if not profiles(final) <= profiles(expected):
            raise ArithmeticError(('uncovered profiles',sorted(profiles(final)-profiles(expected))))
    elif final!=expected:
        raise ArithmeticError(('frontier differs',len(final),len(expected)))
    print('PASS',n,len(source),len(final),max(h[1] for h in final),flush=True)

if __name__=='__main__':
    main()
