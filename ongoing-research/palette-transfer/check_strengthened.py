"""Verify eight late records across every admissible final opening count."""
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
from triple_price import deficiency_factory

def main():
    n=76
    front=json.loads((HERE/'history-frontier.json').read_bytes())
    expected=json.loads((HERE/'strengthened-frontier.json').read_bytes())
    with gzip.open(HERE/'strengthened-witness-rows.json.gz','rt',encoding='utf-8') as stream:
        records=json.load(stream)
    bank=[[] for _ in range(4)]
    for j,k,rec in records:
        method=colored_palette if any(flag[0]==11 for flag in rec[2]) else at_palette
        bank[j].append((k,method(k)(rec,n,(0,3,6,12)[j])))
    w=lru_cache(None)(witness_factory(n))
    lack=lru_cache(None)(deficiency_factory(n))

    @lru_cache(None)
    def eligible(j,k):
        return [row for width,row in bank[j] if k<=width]

    kept=[]
    for r,m,t,v,U in front:
        rows3=eligible(3,classes(n,r+m-t,r))
        rows2=eligible(2,classes(n,r+m-v,r))
        checks3=list(requirements(rows3,n,r,m,0,t))
        checks2=list(requirements(rows2,n,r,m,t,v))
        for u in range(U,v-1,-1):
            W=w(r,m)(u)
            E0=lack(r,m)(u)
            L2=W+5*(u-v)
            L3=L2+11*(v-t)
            if any(A>C*L3-E*(E0+u-t) for A,C,H,E in checks3):
                continue
            if any(A>C*L2-E*(E0+u-v) for A,C,H,E in checks2):
                continue
            h=(r,m,t,v,u)
            k=classes(n,r+m-u,r)
            if fits(h,[eligible(0,k),eligible(1,k),rows2,rows3],n,w):
                kept.append(list(h))
                break
    if kept!=expected:
        raise ArithmeticError('the checked frontier differs from the archive')
    print('PASS',len(records),len({tuple(h[:2]) for h in kept}),len(kept))

if __name__=='__main__':
    main()