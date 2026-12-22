"""Exact arithmetic replay of the partitioned prices at order 77."""
from collections import defaultdict
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
if len(sys.argv)!=2:
    raise SystemExit('Usage: check_refinement77.py PATH_TO_PUBLIC_ONGOING_RESEARCH')
sys.path.insert(1,str(Path(sys.argv[1]).resolve()))

from check_gallai_palette import at_palette
from clique_augmentation import classes as augment
from gallai_palette import classes as initial_palette
from gallai_sharp import classes as sharp
from integer_movement import witness_factory
from piece_witness_prices import fits,requirements
from stratified_prices import price_at as stratified

N=77
ROUNDS=(0,3,6,12)

def merge(basis,recipe):
    c=[0]*len(basis[0][0])
    v=[0]*len(basis[0][1])
    flags=defaultdict(int)
    aux=defaultdict(int)
    for i,mul in recipe:
        if type(i) is not int or not 0<=i<len(basis) or type(mul) is not int or mul<=0:
            raise ArithmeticError('invalid nonnegative combination')
        a,b,ff,aa=basis[i]
        c=[x+mul*y for x,y in zip(c,a)]
        v=[x+mul*y for x,y in zip(v,b)]
        for flag in ff:
            flags[tuple(flag[:-1])]+=mul*flag[-1]
        for path,cut,g,*z in aa:
            aux[path,cut,*z]+=mul*g
    return [c,v,[[*k,x] for k,x in flags.items()],[[*k[:2],x,*k[2:]] for k,x in aux.items()]]

def reduce(front,bank,rule,stage_specific):
    witness=lru_cache(None)(witness_factory(N))
    @lru_cache(None)
    def available(stage,width):
        return [row for k,row in bank[stage] if width<=k]

    kept=[]
    for r,m,t,v,U in front:
        W=witness(r,m)
        e=r+m
        k12=rule(N,e-t if stage_specific else e,r)
        k6=rule(N,e-v if stage_specific else e,r)
        rows12=available(3,k12)
        rows6=available(2,k6)
        tests=tuple(requirements(rows12,N,r,m,0,t))
        for u in range(U,v-1,-1):
            L=W(u)+5*(u-v)+11*(v-t)
            if any(a>b*L for a,b,*_ in tests):
                break
            k3=rule(N,e-u if stage_specific else e,r)
            rows=[available(0,k3),available(1,k3),rows6,rows12]
            if fits((r,m,t,v,u),rows,N,witness):
                kept.append([r,m,t,v,u])
                break
    return kept

def report(label,front):
    print(label,len({tuple(h[:2]) for h in front}),len(front),flush=True)

def main():
    with gzip.open(ROOT/'adaptive77-recipes.json.gz','rt',encoding='utf-8') as stream:
        front,base,recipes,expected=json.load(stream)
    with gzip.open(ROOT/'gallai77-selected-transfer.json.gz','rt',encoding='utf-8') as stream:
        provenance=json.load(stream)[-1]
    if front!=provenance:
        raise ArithmeticError('input differs from the prior verified frontier')
    report('inherited',front)
    bank=[[] for _ in ROUNDS]
    at=lru_cache(None)(at_palette)
    for j,rows in enumerate(base):
        for rec in rows[:52]:
            bank[j].append((54,at(54)(rec,N,ROUNDS[j])))
        print('checked seed',j,len(bank[j]),flush=True)
    for j,k,recipe in recipes:
        rec=merge(base[j],recipe)
        bank[j].insert(0,(k,at(k)(rec,N,ROUNDS[j])))
    actual=reduce(front,bank,initial_palette,False)
    if actual!=expected:
        raise ArithmeticError(('adaptive frontier mismatch',actual))
    report('adaptive',actual)
    with gzip.open(ROOT/'stage77-records.json.gz','rt',encoding='utf-8') as stream:
        mode,extra,expected=json.load(stream)
    policy={'augmented':augment,'sharp':sharp}[mode]
    for j,k,rec in extra:
        evaluator=stratified(k) if any(a[0]==10 for a in rec[2]) else at(k)
        bank[j].insert(0,(k,evaluator(rec,N,ROUNDS[j])))
    result=reduce(actual,bank,policy,True)
    if result!=expected:
        raise ArithmeticError(('stage frontier mismatch',result))
    report(mode,result)
    print('PASS',flush=True)

if __name__=='__main__':
    main()
