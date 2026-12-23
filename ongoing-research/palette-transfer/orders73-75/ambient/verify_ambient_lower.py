"""Check compact ambient-palette exclusions independently at a smaller order."""
from collections import defaultdict
from functools import lru_cache
from math import ceil
import numpy as np
import gzip
import json
from pathlib import Path
import sys

DATA=Path(__file__).resolve().parent
n=int(sys.argv[1])
ARCHIVE=Path(sys.argv[3]).resolve() if len(sys.argv)>3 else DATA/f'ambient-lower{n}.json.gz'
ROOT=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else DATA.parent.parent.parent
BASE=ROOT/'palette-transfer/orders73-75'
sys.path[:0]=[str(BASE),str(ROOT/'palette-transfer'),str(ROOT/'order77'),str(ROOT)]
from check_seed_windows import QS, at_palette, interpolate, module
from integer_movement import witness_factory
from opened_witness_prices import requirements
from triple_price import deficiency_factory
from ambient_palette import classes

import os
os.chdir(ROOT)
context=module(n)
scope={'defaultdict':defaultdict,'lru_cache':lru_cache,'classes':classes,'ceil':ceil,'np':np,'witness_factory':witness_factory}
source=(BASE/'verify_transfer.py').read_text(encoding='utf-8')
body=source[source.index('def ceiling('):source.index('def main(')]
body=body.replace('classes(n,r+m-k,r)','classes(n,r+m-k,r,r+m)')
exec(compile(body,str(BASE/'verify_transfer.py'),'exec'),scope)
project=scope['project']

def main():
    with gzip.open(ARCHIVE,'rt',encoding='utf-8') as f:
        state,raw,lo,hi=json.load(f)
    banks=defaultdict(lambda:[[] for _ in QS])
    bonus=defaultdict(lambda:[[] for _ in QS])
    small,large=at_palette(lo),at_palette(hi)
    for j,record in raw:
        a,b=small(record,n,QS[j]),large(record,n,QS[j])
        for k in range(lo,hi+1,2):
            row=a if k==lo else b if k==hi else interpolate(a,b,k,lo,hi)
            banks[k][j].append(row)
            if j in (2,3) and record[0][8]>0:
                bonus[k][j].append(row)
    W=lru_cache(None)(witness_factory(n))
    G=lru_cache(None)(deficiency_factory(n))
    for r,m,t,v,U in project(n,context,state,banks):
        p6=tuple(requirements(bonus[max(lo,classes(n,r+m-v,r,r+m))][2],n,r,m,t,v))
        p12=tuple(requirements(bonus[max(lo,classes(n,r+m-t,r,r+m))][3],n,r,m,0,t))
        for u in range(U,v-1,-1):
            g=G(r,m)(u)
            L6=W(r,m)(u)+5*(u-v)
            L12=L6+11*(v-t)
            if any(A>C*L6-E*(g+u-v) for A,C,H,E in p6):
                continue
            if any(A>C*L12-E*(g+u-t) for A,C,H,E in p12):
                continue
            raise ArithmeticError(('retained history',r,m,t,v,u))
    print('PASS',n,len(state),len(raw),flush=True)

if __name__=='__main__':
    main()
