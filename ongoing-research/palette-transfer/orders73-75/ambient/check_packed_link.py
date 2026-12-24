"""Exact terminal five-position prices from the matching around a packing vertex."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import three
from check_gallai_palette import at_palette
from check_reserve75 import universe
from check_one_root_extension import extension_totals


@lru_cache(None)
def contributions(n,q=0):
    types, permutations = universe()
    if len(types)!=len(three.patterns()):
        raise ArithmeticError("inconsistent five-position universe")
    intact_edges=((0,1),(0,4),(1,4))
    # A replacement uses two distinct intact sides with distinct witnesses.
    replacements=tuple(
        ((u,z),(w,z),(a,t),(b,t))
        for u,w in intact_edges for a,b in intact_edges if (u,w)!=(a,b)
        for z,t in ((2,3),(3,2))
    )
    result=[]
    for word in types:
        counts=Counter()
        for order in permutations:
            a,b,h,i,c,j,k,l,v,f=(word[z] for z in order)
            if a!=1:
                continue
            root=a+3*b+9*h+27*c+81*j+243*l
            counts[root]+=int(b==c==1)+int(h==j==1)+(n-4)*int(i==k==1)-1
            if b==1 and c!=1:
                counts[root+729]+=int(h==1 and 1 in (j,l))+(n-4)*int(i==1 and 1 in (k,v))-2
            if b==h==1:
                counts[root+1458]+=(n-4)*int(i==1 and 1 in (k,v,f))-3+2*int(1 in (c,j,l))
            if b==h==2 and 2 in (c,j):
                can_exchange = (c==f==2) or (j==v==2)
                counts[root+2187]+=(n-4)*int(i==k==1 and not can_exchange)-1
            if n==74 and 2 in (b,c) and 2 in (h,j):
                free={(u,w) for u,w,color in ((0,2,b),(0,3,h),(1,2,c),
                      (1,3,j),(2,4,v),(3,4,f)) if color==2}
                can_exchange=any(all(tuple(sorted(edge)) in free for edge in request)
                                 for request in replacements)
                counts[root+2916]+=(n-4)*int(i==k==1 and not can_exchange)-1
            if n==74 and q:
                counts[root+3645]+=q-1-int(b==c==2)-int(h==j==2)-(n-4)*int(i==k==2)
        result.append(tuple((i,x) for i,x in counts.items() if x))
    return tuple(result)


@lru_cache(None)
def check_packed_at(width):
    env=at_palette(width).__globals__
    source=Path(three.__file__).read_text(encoding="utf-8").split("def three(",1)[1]
    old='    cuts={}'
    if source.count(old)!=1:
        raise ArithmeticError("unexpected price setup")
    source=source.replace(old,'''    marked = [f for f in flags if f[0]==18]
    if not marked or any(len(f)!=3 or not all(type(x) is int for x in f)
                                 or not 0<=f[1]<((4374 if q else 3645) if n==74 else 2916) or f[2]<0 for f in marked):
        raise ArithmeticError("invalid matching multipliers")
    extension = [f for f in flags if f[0]==17]
    flags = [f for f in flags if f[0] not in (17,18)]
    weights = Counter()
    for _,root,weight in marked:
        weights[root]+=weight
    amounts=[sum(x*weights[i] for i,x in row) for row in contributions(n,q)]
    extension_prices=extension_totals(extension,n) if extension else None
    cuts={}''',1)
    old='''        for (labels,roots),(gain,rate) in zip(patterns(),extra):
            total=sum(four[i] for i in labels)-73*100*gain'''
    new='''        for index,((labels,roots),(gain,rate)) in enumerate(zip(patterns(),extra)):
            total=sum(four[i] for i in labels)-73*100*gain
            total-=Fraction(scale*amounts[index],n)
            if extension_prices is not None:
                total-=Fraction(scale*extension_prices[index],(n-1)**4*10**8)'''
    if source.count(old)!=1:
        raise ArithmeticError("unexpected price lift")
    source=source.replace(old,new,1)
    context=dict(three.__dict__,prod=env["prod"],check=env["check"],
                 Fraction=Fraction,Counter=Counter,contributions=contributions,extension_totals=extension_totals)
    exec("def three("+source.replace("146",str(2*(width-1))).replace("73*",str(width-1)+"*"),context)
    price=context["three"]

    def checked(record,n,q):
        low,c,w,z,fees=price(record,n,q)
        if q:
            mass=sum((i//729+1 if i<2187 else 1)*weight for kind,i,weight in
                     (flag for flag in record[2] if flag[0]==18 and flag[1]<3645))
            charge=-(-2*mass//(n-1))
            fees=[fee+charge for fee in fees]
        return low,c,w,z,fees
    return checked
