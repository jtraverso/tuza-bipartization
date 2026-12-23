"""Replay the simultaneous palette transfer at orders 73, 74, and 75."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import gzip
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(ROOT/'order77'),str(ROOT)]

from check_gallai_palette import at_palette
from clique_augmentation import classes
from integer_movement import witness_factory
from price_repair import repair_at

QS=(0,3,6,12)
EXPECTED={73:(6645,1939,1330),74:(6863,1779,1365),75:(6923,1517,1400)}

def inherited():
    with gzip.open(ROOT/'order77'/'stage77-records.json.gz','rt',encoding='utf-8') as stream:
        _,late,_=json.load(stream)
    yield from ((j,rec) for j,_,rec in late)
    with gzip.open(ROOT/'order77'/'dual77-transfer.json.gz','rt',encoding='utf-8') as stream:
        remaining=json.load(stream)
    yield from ((j,rec) for j,_,rec in remaining)
    with gzip.open(ROOT/'dual78-gallai.json.gz','rt',encoding='utf-8') as stream:
        _,selected=json.load(stream)
    yield from selected
    with gzip.open(ROOT/'order77'/'dual77-base.jsonl.gz','rt',encoding='utf-8') as stream:
        for i,line in enumerate(stream):
            if not i%8:
                yield json.loads(line)

def interpolate(row1,row2,k,lo,hi):
    if row1[1:]!=row2[1:]:
        raise ArithmeticError('palette-dependent scalar coefficients')
    a,b,c=[Fraction(1,z-1) for z in (lo,hi,k)]
    weight=(c-b)/(a-b)
    if not 0<=weight<=1:
        raise ArithmeticError('palette outside the verified chord')
    return [lambda B:weight*row1[0](B)+(1-weight)*row2[0](B),*row1[1:]]

def module(n):
    source=(ROOT/'window93.py').read_text(encoding='utf-8').split('if n<=87:',1)[0]
    source=source.replace('require(n in (',f'require(n in ({n},',1)
    source=source.replace('for r in range(start):prune(n,r)','assert start-1<=106*N//10000')
    original=sys.argv
    sys.argv=[__file__,str(n)]
    scope={'__name__':'__main__'}
    try:
        exec(source,scope)
    finally:
        sys.argv=original
    return scope

def projection():
    # Only existence of a history is needed for a paired profile in this replay.
    source=(ROOT/'envelope.py').read_text(encoding='utf-8')
    source=source.replace('*,evaluated=False):','*,evaluated=False,one_pair=False):')
    old='if c is not None and D>=c:yield [r,m,t,v,u]'
    if source.count(old)!=1:
        raise ArithmeticError('unexpected projection source')
    source=source.replace('        for v in range(V,min(need)-1,-1):',
        '        found=False\n        for v in range(V,min(need)-1,-1):\n            if found:break')
    source=source.replace(old,
        'if c is not None and D>=c:\n                            yield [r,m,t,v,u]\n'
        '                            if one_pair:\n                                found=True\n                                break')
    scope={}
    exec(source,scope)
    return scope['project']

def check(n):
    scope=module(n)
    groups=defaultdict(list)
    for r,m,*rest in scope['state']:
        if r>106*n*n//10000:
            groups[classes(n,m+r,r)].append((r,m,*rest))
    lo,hi=min(groups),max(groups)
    seen=set()
    checked=[]
    endpoint=lru_cache(None)(at_palette)
    for j,record in inherited():
        if any(z[0]>=8 for z in record[2]):
            continue
        before=json.dumps(record,separators=(',',':')).encode()
        key=j,hashlib.sha256(before).digest()
        if key in seen:
            continue
        seen.add(key)
        repair_at(record,n,QS[j])
        a=endpoint(lo)(record,n,QS[j])
        b=endpoint(hi)(record,n,QS[j])
        checked.append((j,a,b))
    run=projection()
    witness=witness_factory(n)
    pool=[]
    for k,points in sorted(groups.items()):
        rows=[(j,a if k==lo else b if k==hi else interpolate(a,b,k,lo,hi)) for j,a,b in checked]
        args=(n,scope['initial'],scope['sig'],scope['bank'])
        for i in range(0,len(rows),200):
            survivors={tuple(h[:2]) for h in run(*args,points,rows[i:i+200],witness,
                                                evaluated=True,one_pair=True)}
            points=[p for p in points if p[:2] in survivors]
            if not points:
                break
        last=list(run(*args,points,rows,witness,evaluated=True,one_pair=True)) if points else []
        print(n,k,len(last),flush=True)
        pool.extend(last)
    actual=sum(map(len,groups.values())),len(pool),max(h[1] for h in pool)
    if actual!=EXPECTED[n]:
        raise ArithmeticError((n,actual,EXPECTED[n]))
    print('PASS',n,len(checked),*actual,flush=True)
    retained={tuple(p[:2]) for p in pool}
    return {tuple(row) for row in scope['state'] if tuple(row[:2]) in retained}

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--compare75':
        with gzip.open(Path(sys.argv[2]).resolve(),'rt',encoding='utf-8') as stream:
            seed,subsystem=json.load(stream)
        expected=set(map(tuple,seed))
        if not set(map(tuple,subsystem)) <= expected:
            raise ArithmeticError('subsystem profiles use different opening bounds')
        os.chdir(ROOT)
        if check(75)!=expected:
            raise ArithmeticError('the seed profiles or opening bounds differ')
        print('PASS canonical seed profiles and opening bounds',len(expected),flush=True)
    else:
        args=[int(x) for x in sys.argv[1:]]
        os.chdir(ROOT)
        for order in args or sorted(EXPECTED):
            check(order)
