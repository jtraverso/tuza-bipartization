"""Independent integer verification of a one-root conditional square."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path

import three
from check_gallai_palette import at_palette


@lru_cache(None)
def extension_counts(n):
    pairs=list(combinations(range(5),2))
    coordinates={pair:i for i,pair in enumerate(pairs)}
    permutations_of_edges=[
        [coordinates[tuple(sorted((p[i],p[j])))] for i,j in pairs]
        for p in permutations(range(5))
    ]
    types=set()
    for base in three.groups:
        for a,b,c,d in product(range(3),repeat=4):
            graph=(base[0],base[1],base[2],a,base[3],base[4],b,base[5],c,d)
            if any(all(graph[coordinates[e]]==2 for e in combinations(t,2))
                   for t in ((0,1,4),(0,2,4),(0,3,4),(1,2,4),(1,3,4),(2,3,4))):
                continue
            types.add(min(tuple(graph[i] for i in p) for p in permutations_of_edges))
    if len(types)!=567:
        raise ArithmeticError('incorrect five-position type count')

    def partitions(s):
        if len(s)==4:
            yield s
        else:
            for j in range(1,max(s)+2):
                yield from partitions((*s,j))

    def moment_indices(a,b):
        return (coordinates[0,a],coordinates[0,b],coordinates[tuple(sorted((a,b)))] if a!=b else -1)

    index=[(moment_indices(a,b),moment_indices(c,d),prod(range(n-max(a,b,c,d),n)))
           for a,b,c,d in partitions((1,))]
    rows=[]
    for graph in sorted(types):
        row=Counter()
        for p in permutations_of_edges:
            word=tuple(graph[i] for i in p)+(0,)
            for (i,j,k),(x,y,z),weight in index:
                first=word[i]+3*word[j]+9*word[k]
                second=word[x]+3*word[y]+9*word[z]
                row[first,second]+=weight
        if sum(row.values())!=120*(n-1)**4:
            raise ArithmeticError('incorrect extension mass')
        rows.append(tuple(row.items()))
    return rows


def extension_totals(flags,n):
    table=Counter()
    for kind,*values,weight in flags:
        if kind!=17 or len(values)!=27 or weight<0:
            raise ArithmeticError('invalid conditional square')
        if any(type(a) is not int or abs(a)>10000 for a in values) or type(weight) is not int:
            raise ArithmeticError('invalid conditional square coefficients')
        for i,a in enumerate(values):
            for j,b in enumerate(values):
                table[i,j]+=weight*a*b
    return [sum(value*table[ij] for ij,value in row) for row in extension_counts(n)]


@lru_cache(None)
def check_at(width):
    paired=at_palette(width).__globals__
    source=Path(three.__file__).read_text(encoding='utf-8').split('def three(',1)[1]
    start='    cuts={}'
    if source.count(start)!=1:
        raise ArithmeticError('unexpected cut setup')
    source=source.replace(start,'''    one_root=extension_totals([v for v in flags if v[0]==17],n)
    flags=[v for v in flags if v[0]!=17]
    cuts={}''',1)
    old='''        for (labels,roots),(gain,rate) in zip(patterns(),extra):
            total=sum(four[i] for i in labels)-73*100*gain'''
    if old in source:
        source=source.replace(old,'''        for idx,((labels,roots),(gain,rate)) in enumerate(zip(patterns(),extra)):
            total=sum(four[i] for i in labels)-73*100*gain
            total-=Fraction(one_root[idx]*scale,(n-1)**4*10**8)''',1)
    else:
        old='''        for labels,roots in patterns():
            total=sum(four[i] for i in labels)'''
        if source.count(old)!=1:
            raise ArithmeticError('unexpected cut pattern loop')
        source=source.replace(old,'''        for idx,(labels,roots) in enumerate(patterns()):
            total=sum(four[i] for i in labels)
            total-=Fraction(one_root[idx]*scale,(n-1)**4*10**8)''',1)
    scope=dict(three.__dict__,prod=paired['prod'],check=paired['check'],Fraction=Fraction,
               extension_totals=extension_totals)
    exec('def three('+source.replace('146',str(2*(width-1))).replace('73*',str(width-1)+'*'),scope)
    return scope['three']
