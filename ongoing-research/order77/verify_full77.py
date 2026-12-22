"""Replay the complete order-77 density window with exact cut certificates."""
import gzip
import json
import os
from pathlib import Path
import sys

import check_refinement77 as refinement
from check_refinement77 import at_palette,merge,reduce,report,stratified
from clique_augmentation import classes as augmented_classes
from gallai_sharp import classes as sharp_classes
from integer_movement import witness_factory
from three import three
import envelope

ROOT=Path(__file__).resolve().parent
PUBLIC=Path(sys.argv[1]).resolve()
N=77
ROUNDS=(0,3,6,12)

def setup():
    path=PUBLIC/'window93.py'
    text=path.read_text(encoding='utf-8').split('if n<=87:',1)[0]
    text=text.replace('require(n in (','require(n in (77,',1)
    saved=sys.argv
    data={'__name__':'__main__'}
    try:
        sys.argv=[str(path),str(N)]
        exec(text,data)
    finally:
        sys.argv=saved
    if len(data['state'])!=6771:
        raise ArithmeticError('unexpected initial domain')
    return data

def projection():
    before=Path.cwd()
    try:
        os.chdir(PUBLIC)
        data=setup()
    finally:
        os.chdir(before)
    rows=[]
    with gzip.open(os.environ.get('TUZA77_BASE',ROOT/'dual77-base.jsonl.gz'),'rt',encoding='utf-8') as stream:
        for line in stream:
            j,rec=json.loads(line)
            rows.append((j,three(rec,N,ROUNDS[j])))
            if len(rows)%100==0:
                print('checked baseline records',len(rows),flush=True)
    if len(rows)!=1147:
        raise ArithmeticError('wrong baseline archive')
    options=dict(evaluated=True)
    # Intermediate blocks need only one history per pair.
    project_source=Path(envelope.__file__).read_text(encoding='utf-8')
    project_source=project_source.replace('*,evaluated=False):','*,evaluated=False,one_pair=False):')
    old='if c is not None and D>=c:yield [r,m,t,v,u]'
    if project_source.count(old)!=1:
        raise ArithmeticError('unexpected projection implementation')
    project_source=project_source.replace(
        '        for v in range(V,min(need)-1,-1):',
        '        found=False\n        for v in range(V,min(need)-1,-1):\n            if found:break')
    project_source=project_source.replace(old,
        'if c is not None and D>=c:\n                            yield [r,m,t,v,u]\n'
        '                            if one_pair:\n                                found=True\n                                break')
    namespace={}
    exec(project_source,namespace)
    project=namespace['project']
    state=data['state']
    witness=witness_factory(N)
    args=(N,data['initial'],data['sig'],data['bank'])
    for i in range(0,len(rows),240):
        ids={tuple(h[:2]) for h in project(*args,state,rows[i:i+240],witness,one_pair=True,**options)}
        state=[h for h in state if h[:2] in ids]
        print('baseline pass',i//240+1,len(state),flush=True)
    return list(project(*args,state,rows,witness,**options))

def certify(front):
    from functools import lru_cache
    with gzip.open(ROOT/'adaptive77-recipes.json.gz','rt',encoding='utf-8') as stream:
        _,base,recipes,_=json.load(stream)
    with gzip.open(ROOT/'dual77-transfer.json.gz','rt',encoding='utf-8') as stream:
        inherited=json.load(stream)
    with gzip.open(ROOT/'stage77-records.json.gz','rt',encoding='utf-8') as stream:
        mode,extra,expected=json.load(stream)
    palette={'augmented':augmented_classes,'sharp':sharp_classes}[mode]
    at=lru_cache(None)(at_palette)
    records=[(j,54,rec) for j,pool in enumerate(base) for rec in pool]
    records+=inherited
    records.extend((j,k,merge(base[j],recipe)) for j,k,recipe in recipes)
    records+=extra
    bank=[[] for _ in ROUNDS]
    for i,(j,k,rec) in enumerate(records,1):
        flags={a[0] for a in rec[2]}
        verifier=stratified(k) if 10 in flags else three if k==74 else at(k)
        bank[j].insert(0,(k,verifier(rec,N,ROUNDS[j])))
        if i%100==0:
            print('checked refinement records',i,flush=True)
    result=reduce(front,bank,palette,True)
    report('refinement',result)
    return result

if __name__=='__main__':
    # Persist the independent baseline so later iterations can recheck additional
    # prices without repeating the same 1,147 local audits.
    front=projection()
    report('baseline',front)
    (ROOT/'verified77-baseline.json').write_text(json.dumps(front,separators=(',',':')))
    result=certify(front)
    (ROOT/'verified77-front.json').write_text(json.dumps(result,separators=(',',':')))
    if result:
        print('OPEN at order 77',flush=True)
    else:
        print('PASS at order 77',flush=True)
