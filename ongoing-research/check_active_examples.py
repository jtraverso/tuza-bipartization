"""Check the two exact active-cut records and their effect at order 79."""
import gzip
import json
from pathlib import Path

from integer_movement import witness_factory
from three import gap,three


def main():
    source=Path(__file__).with_name('active-pair-examples.json.gz')
    with gzip.open(source,'rt',encoding='utf-8') as stream:
        examples=json.load(stream)
    for n,j,(r,m,t,v,u),rec in examples:
        W=witness_factory(n)(r,m)(u)
        y,k,L=[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),(0,t,W+5*(u-v)+11*(v-t))][j]
        q=(0,3,6,12)[j]
        args=n,r,m,y,k,L
        ordinary=[rec[0],rec[1],[row for row in rec[2] if row[0]!=8],rec[3]]
        below=gap(three(ordinary,n,q),*args)
        above=gap(three(rec,n,q),*args)
        if not below<=0<above:
            raise ArithmeticError((n,j,r,m,below,above))
        print(n,r,m,float(above),'PASS')
    if len(examples)!=2:
        raise ValueError("two records are required")


if __name__=='__main__':
    main()
