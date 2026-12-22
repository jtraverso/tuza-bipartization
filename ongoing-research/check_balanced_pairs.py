from fractions import Fraction
import gzip
import json
from pathlib import Path

from balanced_pairs import D,tangent
from integer_movement import witness_factory
from three import gap,three


def main():
    checked=0
    for n in (77,78,79):
        for j in (1,2,3):
            for anchor in range(2,n-1):
                a,b=tangent(n,j,anchor)
                for s in range(2,n-1):
                    z=s*j%4
                    upper=Fraction(s*j*(4-j)-z*(4-z),4*s*(s-1))
                    if Fraction(a-b*s,D)>upper or upper<0:
                        raise ArithmeticError((n,j,anchor,s))
                    checked+=1
    print(checked,'finite affine comparisons PASS')

    path=Path(__file__).with_name('balanced-cut-example.json.gz')
    with gzip.open(path,'rt',encoding='utf-8') as stream:
        n,stage,histories,record=json.load(stream)
    q=(0,3,6,12)[stage]
    original=[record[0],record[1],[z for z in record[2] if z[0]!=9],record[3]]
    old,new=three(original,n,q),three(record,n,q)
    witness=witness_factory(n)
    for r,m,t,v,u in histories:
        W=witness(r,m)(u)
        args=(n,r,m,0,t,W+5*(u-v)+11*(v-t))
        before=gap(old,*args)
        after=gap(new,*args)
        if not before<=0<after:
            raise ArithmeticError((r,m,t,v,u,before,after))
        print(n,r,m,t,v,u,float(after),'PASS')


if __name__=='__main__':
    main()
