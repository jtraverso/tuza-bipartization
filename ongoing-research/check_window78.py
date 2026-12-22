"""Standard-library replay of the bipartization bound from order 78."""
from functools import lru_cache
import gzip
import json
import os
from pathlib import Path
import sys

from check_gallai_palette import at_palette
from envelope import project
from gallai_palette import classes
from integer_movement import witness_factory
from piece_witness_prices import fits,requirements
from three import three

N=78
ROUNDS=(0,3,6,12)
ROOT=Path(__file__).resolve().parent


def demand(ok):
    if not ok:
        raise ArithmeticError("order-78 proof check failed")


def initial_projection():
    source=(ROOT/'window93.py').read_text(encoding='utf-8').split('if n<=87:',1)[0]
    source=source.replace('require(n in (','require(n in (78,',1)
    original=sys.argv[:]
    scope={'__name__':'__main__'}
    try:
        sys.argv=[str(ROOT/'window93.py'),str(N)]
        exec(source,scope)
    finally:
        sys.argv=original
    state=scope['state']
    demand(len(state)==6778)
    print(N,'initial profiles',len(state),flush=True)
    rows=[]
    with gzip.open(ROOT/'dual78-base.jsonl.gz','rt',encoding='utf-8') as stream:
        for line in stream:
            j,rec=json.loads(line)
            demand(type(j) is int and 0<=j<4)
            rows.append((j,three(rec,N,ROUNDS[j])))
            if len(rows)%100==0:
                print('checked',len(rows),'base records',flush=True)
    demand(len(rows)==1208)
    witness=witness_factory(N)
    for i in range(0,len(rows),240):
        block=rows[i:i+240]
        out=project(N,scope['initial'],scope['sig'],scope['bank'],state,block,witness,evaluated=True)
        pairs={tuple(h[:2]) for h in out}
        state=[p for p in state if p[:2] in pairs]
        if not state:
            return []
    return list(project(N,scope['initial'],scope['sig'],scope['bank'],state,rows,witness,evaluated=True))


def shrink(front,bank,witness):
    keep=[]
    for r,m,t,v,U in front:
        W=witness(r,m)
        expensive=tuple(requirements(bank[3],N,r,m,0,t))
        for u in range(U,v-1,-1):
            L=W(u)+5*(u-v)+11*(v-t)
            if any(b>C*L for b,C,*_ in expensive):
                break
            h=(r,m,t,v,u)
            if fits(h,bank,N,witness):
                keep.append(list(h))
                break
    return keep


def report(label,h):
    print(N,label,len({tuple(z[:2]) for z in h}),len(h),flush=True)


def main():
    os.chdir(ROOT)
    front=initial_projection()
    report('inherited projection',front)
    with gzip.open(ROOT/'dual78-gallai.json.gz','rt',encoding='utf-8') as stream:
        seed,extra=json.load(stream)
    demand(len(seed)==153 and len(extra)==48)
    normal=[[] for _ in ROUNDS]
    small=[[] for _ in ROUNDS]
    smaller=at_palette(54)
    for j,rec in seed:
        demand(type(j) is int and 0<=j<4)
        z=three(rec,N,ROUNDS[j])
        normal[j].append(z)
        small[j].append(z if any(flag[0]>=8 for flag in rec[2]) else smaller(rec,N,ROUNDS[j]))
    witness=lru_cache(None)(witness_factory(N))
    front=shrink(front,normal,witness)
    report('witness charges',front)
    demand(all(classes(N,r+m,r)<=54 for r,m,t,v,u in front))
    for j,rec in extra:
        demand(type(j) is int and 0<=j<4 and all(flag[0]<8 for flag in rec[2]))
        small[j].append(smaller(rec,N,ROUNDS[j]))
    front=shrink(front,small,witness)
    report('smaller palette',front)
    demand(not front)
    print('PASS at order 78',flush=True)


if __name__=='__main__':
    main()
