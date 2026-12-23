"""Independently reproduce the exclusions from the ambient color bound."""
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=Path(sys.argv[1]).resolve()
sys.path[:0]=[str(ROOT/'palette-transfer'),str(ROOT/'order77'),str(ROOT)]
from check_gallai_palette import at_palette
from ambient_palette import classes
from integer_movement import witness_factory
from opened_witness_prices import fits,requirements

def check(path):
    n=76
    q=(0,3,6,12)
    with gzip.open(path,'rt',encoding='utf-8') as f:
        front,raw,expected=json.load(f)
    bank=[[] for _ in q]
    evaluate=lru_cache(None)(at_palette)
    for j,width,record in raw:
        if any(flag[0]==17 for flag in record[2]):
            from check_one_root_extension import check_at as evaluate_extension
            row=evaluate_extension(width)(record,n,q[j])
        else:
            row=evaluate(width)(record,n,q[j])
        bank[j].append((width,row))
    @lru_cache(None)
    def rows(j,r,m,k):
        width=classes(n,r+m-k,r,r+m)
        return [record for p,record in bank[j] if width<=p]
    witness=lru_cache(None)(witness_factory(n))
    left=[]
    for r,m,t,v,U in front:
        c=rows(2,r,m,v)
        b=rows(3,r,m,t)
        p6=tuple(requirements(c,n,r,m,t,v))
        p12=tuple(requirements(b,n,r,m,0,t))
        W=witness(r,m)
        for u in range(U,v-1,-1):
            L6=W(u)+5*(u-v)
            L12=L6+11*(v-t)
            if any(A>C*L6 for A,C,H,E in p6) or any(A>C*L12 for A,C,H,E in p12):
                break
            if fits((r,m,t,v,u),[rows(0,r,m,u),rows(1,r,m,u),c,b],n,witness):
                left.append([r,m,t,v,u])
                break
    if left!=expected:
        raise ArithmeticError(('unexpected surviving histories',left))
    print('PASS',len({tuple(h[:2]) for h in front}),len(front),len(raw),len(left),flush=True)

if __name__=='__main__':
    check(Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'ambient76-1427.json.gz')
