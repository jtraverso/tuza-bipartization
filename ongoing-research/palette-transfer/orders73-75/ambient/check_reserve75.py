"""Independently replay the boundary and interior five-position reserve comparisons."""
import gzip
import itertools
import json
from fractions import Fraction
from pathlib import Path
import sys


def universe():
    pairs = tuple(itertools.combinations(range(5), 2))
    locations = {pair: i for i, pair in enumerate(pairs)}
    orders = [
        tuple(locations[tuple(sorted((p[u], p[v])))] for u, v in pairs)
        for p in itertools.permutations(range(5))
    ]
    triples = [tuple(locations[e] for e in itertools.combinations(t, 2))
               for t in itertools.combinations(range(5), 3)]
    types = []
    for word in itertools.product(range(3), repeat=10):
        if any(all(word[i] == 2 for i in triangle) for triangle in triples):
            continue
        if all(tuple(word[i] for i in order) >= word for order in orders):
            types.append(word)
    if len(types) != 567:
        raise ArithmeticError("incorrect five-position type universe")
    return types,orders


def contributions(types, orders, flags, n, m, minimum):
    weights = dict(flags)
    if len(weights) != len(flags) or any(type(i) is not int or type(w) is not int or w < 0 for i,w in flags):
        raise ArithmeticError("invalid reserve multipliers")
    for i in weights:
        if not (0 <= i < 3*729) or (i < 729 and m<=minimum) or (i>=1458 and m<minimum+2):
            raise ArithmeticError("reserve used outside its density interval")
    beta = int(m==minimum)
    scores = []
    for word in types:
        total = 0
        for order in orders:
            a,b,h,i,c,j,k,l,v,_ = (word[idx] for idx in order)
            root = a+3*b+9*h+27*c+81*j+243*l
            if a and b and c:
                common_z = sum(min(x,y)>0 for x,y in ((h,j),(h,l),(j,l)))
                common_x = sum(min(x,y)>0 for x,y in ((i,k),(i,v),(k,v)))
                total += weights.get(root+729,0)*(common_z+(n-4)*common_x-(3-beta))
                total += weights.get(root,0)*((min(h,j)>0)+(n-4)*(min(i,k)>0)-1)
            if a and b and h and not c and j and l:
                total += weights.get(root+1458,0)*((n-4)*bool(i and (k or v))-2)
        scores.append(total)
    return tuple(scores)


def main():
    here = Path(__file__).resolve().parent
    root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent.parent.parent
    sys.path[:0] = [str(root/"palette-transfer"), str(root/"order77"), str(root)]
    import three
    from check_gallai_palette import at_palette
    from ambient_palette import classes
    from integer_movement import witness_factory
    from opened_witness_prices import fits

    n, width = 75, 44
    types,orders = universe()
    if len(types) != len(three.patterns()):
        raise ArithmeticError("inconsistent type universe")
    paired = at_palette(width).__globals__
    source = Path(three.__file__).read_text(encoding="utf-8").split("def three(",1)[1]
    old = """        for (labels,roots),(gain,rate) in zip(patterns(),extra):
            total=sum(four[i] for i in labels)-73*100*gain"""
    new = """        for index,((labels,roots),(gain,rate)) in enumerate(zip(patterns(),extra)):
            total=sum(four[i] for i in labels)-73*100*gain
            total-=Fraction(scale*root_counts[index],n)"""
    if source.count(old)!=1:
        raise ArithmeticError("unexpected exact lift")
    source = source.replace(old,new,1)
    source = 'def three('+source.replace('146',str(2*(width-1))).replace('73*',str(width-1)+'*')

    cases = (
        ("reserve75-boundary-probe.json.gz",1394,False,[(320,1394,1,24,146),(320,1394,1,23,146)]),
        ("reserve75-interior318-probe.json.gz",1391,True,[(318,1393,0,49,145)]),
        ("reserve75-interior319-probe.json.gz",1391,True,[(319,1393,0,49,145)]),
    )
    witness = witness_factory(n)
    for file, minimum, diamond, histories in cases:
        with gzip.open(here/file,"rt",encoding="utf-8") as stream:
            c,fees,flags,auxiliary = json.load(stream)
        special = [flag for flag in flags if flag[0]==15]
        if not special or any(len(flag)!=3 for flag in special):
            raise ArithmeticError("missing reserve or invalid flag")
        marked = [tuple(flag[1:]) for flag in special]
        base = c,fees,[flag for flag in flags if flag[0]!=15],auxiliary
        smaller = [(i,z) for i,z in marked if i<1458] if diamond else []
        extremal_density = histories[0][1]

        def rows(kept):
            coefficients = contributions(types,orders,kept,n,extremal_density,minimum)
            context = dict(three.__dict__,prod=paired["prod"],check=paired["check"],
                           Fraction=Fraction,root_counts=coefficients)
            exec(source,context)
            low,*rest = context["three"](base,n,12)
            factor = sum(w*(4 if i<729 else 12 if i<1458 else 6*n-20) for i,w in kept)
            return low,rest,factor

        full = rows(marked)
        comparison = rows(smaller)
        for history in histories:
            r,m,t,v,u = history
            if classes(n,m+r-t,r,m+r)>width:
                raise ArithmeticError("incorrect palette allowance")

            def allows(evaluated):
                low,rest,factor = evaluated
                penalty = Fraction(factor*t,n*n*(n-1))
                row = (lambda B:low(B)-penalty,*rest)
                return fits(history,[[],[],[],[row]],n,witness)

            if allows(full) or not allows(comparison):
                raise ArithmeticError(("comparison did not separate the history",history))
            print("PASS interior diamond joint price" if diamond else "PASS boundary reserve only",*history)


if __name__=="__main__":
    main()
