"""Four distinct sample vertices, followed by an exact collision mixture."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from fractions import Fraction
from replay200 import groups, demand

@lru_cache(None)
def kernel(n):
    pairs=list(combinations(range(4),2))
    label={w:a for a,H in groups.items() for w in H}
    rows={}
    for a in groups:
        def colour(i,j):
            return 0 if i==j else a[pairs.index(tuple(sorted((i,j))))]
        out=Counter()
        for f in product(range(4),repeat=4):
            k=len(set(f))
            w=tuple(colour(f[i],f[j]) for i,j in pairs)
            weight=1
            for i in range(k):
                weight*=n-i
            out[label[w]]+=weight*(1,6,2,1,1)[k]
        demand(sum(out.values())==24*n**4)
        rows[a]=out
    return rows

def injective(values,n):
    return min(sum(values[a]*k for a,k in row.items())/(24*n**4)
               for row in kernel(n).values())
