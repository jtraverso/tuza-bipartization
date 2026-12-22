from functools import lru_cache
from math import comb
import gzip
import json
from pathlib import Path

import hybrid
import three
from gallai_palette import classes
from integer_movement import witness_factory


def at_palette(k):
    d=k-1

    def prod(i,j):
        opposite=min(1000+i,1000-j)+min(1000-i,1000+j)
        return (d-1)*i*j+1000*(1000-opposite)

    def adjust(code):
        return code.replace('146',str(2*d)).replace('73*',str(d)+'*')

    a=dict(hybrid.__dict__,prod=prod)
    source=Path(hybrid.__file__).read_text(encoding='utf-8')
    exec(adjust(source[source.index('def audit('):]),a)
    b=dict(three.__dict__,check=a['check'],prod=prod)
    source=Path(three.__file__).read_text(encoding='utf-8')
    exec(adjust(source[source.index('def three('):]),b)
    return b['three']


def main():
    for n,width in zip(range(75,81),(54,56,56,56,58,58)):
        q=comb(n,2)
        I=q-n*n//4
        m=n*(n+1)//4
        r=(I*m-q)//(2*q-I)
        if classes(n,m+r,r)!=width:
            raise ArithmeticError((n,m,r,width))
        print(n,width,'PASS')
    with gzip.open(Path(__file__).with_name('gallai-cut-example.json.gz'),'rt',encoding='utf-8') as stream:
        n,k,j,h,record=json.load(stream)
    r,m,t,v,u=h
    if classes(n,m+r,r)>k or any(f[0]>=8 for f in record[2]):
        raise ArithmeticError('palette or record')
    W=witness_factory(n)(r,m)(u)
    q=(0,3,6,12)[j]
    row=at_palette(k)(record,n,q)
    margin=three.gap(row,n,r,m,0,t,W+5*(u-v)+11*(v-t))
    if margin<=0:
        raise ArithmeticError(margin)
    print(n,k,h,float(margin),'PASS')


if __name__=='__main__':
    main()
