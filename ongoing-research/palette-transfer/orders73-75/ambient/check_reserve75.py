"""Replay the conditional reserve comparison for two order-75 histories."""
import gzip
import itertools
import json
from fractions import Fraction
from pathlib import Path
import sys


def reserve_root_counts(three, n):
    """Use the specified colored triangle root and count extra triangles."""
    pairs = tuple(itertools.combinations(range(5), 2))
    locations = {pair: i for i, pair in enumerate(pairs)}
    orders = [
        tuple(locations[tuple(sorted((p[u], p[v])))] for u, v in pairs)
        for p in itertools.permutations(range(5))
    ]
    types = set()
    for word in itertools.product(range(3), repeat=10):
        if any(all(word[locations[edge]] == 2 for edge in itertools.combinations(triple, 2))
               for triple in itertools.combinations(range(5), 3)):
            continue
        if all(tuple(word[i] for i in order) >= word for order in orders):
            types.add(word)
    if len(types) != len(three.patterns()) or len(types) != 567:
        raise ArithmeticError("incorrect type universe")
    values = []
    for word in sorted(types):
        value = 0
        for order in orders:
            a,b,h,i,c,j,k,l,m,_ = (word[idx] for idx in order)
            if (a,b,h,c,j,l) == (2,2,1,1,0,2):
                common_z = sum(min(x,y)>0 for x,y in ((h,j),(h,l),(j,l)))
                common_x = sum(min(x,y)>0 for x,y in ((i,k),(i,m),(k,m)))
                value += common_z+(n-4)*common_x-2
        values.append(value)
    return tuple(values)


def main():
    here = Path(__file__).resolve().parent
    root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent.parent.parent
    sys.path[:0] = [str(root/"palette-transfer"), str(root/"order77"), str(root)]
    import three
    from check_gallai_palette import at_palette
    from ambient_palette import classes
    from integer_movement import witness_factory
    from opened_witness_prices import fits

    n, width, m, r = 75, 44, 1394, 320
    with gzip.open(here/"reserve75-boundary-probe.json.gz","rt",encoding="utf-8") as stream:
        record = json.load(stream)
    c, fees, flags, auxiliary = record
    marked = [flag for flag in flags if flag[0]==15]
    if len(marked)!=1 or len(marked[0])!=3 or marked[0][1]!=1259:
        raise ArithmeticError("expected the specified boundary reserve")
    weight = marked[0][2]
    if type(weight) is not int or weight<=0:
        raise ArithmeticError("invalid reserve multiplier")
    base = c,fees,[flag for flag in flags if flag[0]!=15],auxiliary

    paired = at_palette(width).__globals__
    source = Path(three.__file__).read_text(encoding="utf-8").split("def three(",1)[1]
    old = """        for (labels,roots),(gain,rate) in zip(patterns(),extra):
            total=sum(four[i] for i in labels)-73*100*gain"""
    new = """        for index,((labels,roots),(gain,rate)) in enumerate(zip(patterns(),extra)):
            total=sum(four[i] for i in labels)-73*100*gain
            total-=Fraction(weight*scale*root_counts[index],n)"""
    if source.count(old)!=1:
        raise ArithmeticError("unexpected exact lift")
    source = source.replace(old,new,1)
    scope = dict(three.__dict__,prod=paired["prod"],check=paired["check"],
                 Fraction=Fraction,weight=weight,root_counts=reserve_root_counts(three,n))
    exec("def three("+source.replace("146",str(2*(width-1))).replace("73*",str(width-1)+"*"),scope)
    low,*coefficients = scope["three"](base,n,12)
    ordinary = at_palette(width)(base,n,12)
    for stage,count in ((1,24),(1,23)):
        history = r,m,stage,count,146
        if classes(n,m+r-stage,r,m+r)>width:
            raise ArithmeticError("incorrect palette allowance")
        penalty = Fraction(12*weight*stage,n*n*(n-1))
        reserve = (lambda B:low(B)-penalty,*coefficients)
        if not fits(history,[[],[],[],[ordinary]],n,witness_factory(n)):
            raise ArithmeticError("ordinary comparison also excludes the history")
        if fits(history,[[],[],[],[reserve]],n,witness_factory(n)):
            raise ArithmeticError("reserve comparison retains the history")
        print("PASS boundary reserve only",*history)


if __name__=="__main__":
    main()
