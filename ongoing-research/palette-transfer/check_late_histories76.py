"""Recompute the exclusions regenerated from a pinned order-76 frontier."""
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=Path(sys.argv[1]).resolve()
sys.path[:0]=[str(ROOT/'palette-transfer'),str(ROOT/'order77'),str(ROOT)]
from check_gallai_palette import at_palette
from colored_balance import at as colored_palette
from integer_movement import witness_factory
from opened_witness_prices import fits,requirements
from subsystem_palette import classes

def check(front,raw):
    n=76
    q=(0,3,6,12)
    bank=[[] for _ in q]
    checked=lru_cache(None)(at_palette)
    for j,k,rec in raw:
        method=colored_palette if any(a[0]==11 for a in rec[2]) else checked
        bank[j].append((k,method(k)(rec,n,q[j])))
    @lru_cache(None)
    def active(j,k):
        return [z for width,z in bank[j] if k<=width]
    witness=lru_cache(None)(witness_factory(n))
    final=[]
    for r,m,t,v,U in front:
        b=active(3,classes(n,r+m-t,r))
        c=active(2,classes(n,r+m-v,r))
        tests=tuple(requirements(b,n,r,m,0,t))
        W=witness(r,m)
        for u in range(U,v-1,-1):
            budget=W(u)+5*(u-v)+11*(v-t)
            if any(z>C*budget for z,C,*_ in tests):
                break
            k=classes(n,r+m-u,r)
            row=(r,m,t,v,u)
            if fits(row,[active(0,k),active(1,k),c,b],n,witness):
                final.append(list(row))
                break
    return final

def main():
    file=Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'late-histories76.json.gz'
    with gzip.open(file,'rt',encoding='utf-8') as f:
        front,raw,expected=json.load(f)
    result=check(front,raw)
    if result!=expected:
        raise ArithmeticError(('frontier differs',len(result),len(expected)))
    print('PASS',len({tuple(h[:2]) for h in front}),len(front),
          len(raw),len({tuple(h[:2]) for h in result}),len(result),flush=True)

if __name__=='__main__':
    main()
