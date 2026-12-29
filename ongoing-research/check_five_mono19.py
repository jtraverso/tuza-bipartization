from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path

@lru_cache(maxsize=None)
def types(count):
    labels=range(count)
    perms=list(permutations(labels))
    pairs=list(combinations(labels,2))
    blocks=[(m,tuple(i for i in labels if m>>i&1)) for m in range(1,1<<count) if m.bit_count()>1]
    masks=[(m,vs,sum(1<<j for j,(x,y) in enumerate(pairs) if x in vs and y in vs)) for m,vs in blocks]
    found=set()
    def visit(at, used, slots, chosen):
        if at==len(masks):
            complete=chosen+tuple(1<<i for i in labels for _ in range(slots[i]))
            found.add(min(tuple(sorted(sum(1<<p[i] for i in labels if b>>i&1) for b in complete)) for p in perms))
            return
        mask,vertices,pairbits=masks[at]
        visit(at+1,used,slots,chosen)
        if not (used&pairbits) and all(slots[i]>0 for i in vertices):
            visit(at+1,used|pairbits,tuple(s-int(i in vertices) for i,s in enumerate(slots)),chosen+(mask,))
    visit(0,0,(3,)*count,())
    return found

def normalize(masks,k):
    return min(tuple(sorted(sum(1<<p[i] for i in range(k) if mask>>i&1) for mask in masks)) for p in permutations(range(k)))

p=Path(__file__).with_name('five-mono.txt')
actual=[]
for line in p.read_text().splitlines():
    k,a,*tail=map(int,line.split())
    lhs=tail[:a]
    l,b,*rhs=tail[a:]
    assert len(rhs)==b
    actual.append((k,l,normalize(lhs,k),normalize(rhs,l)))
expected={(k,5-k,x,y) for k in range(3,6) for x in types(k) for y in types(5-k)}
print({k:len(types(k)) for k in range(6)},len(expected),len(actual),len(set(actual)))
print('missing, extra',len(expected-set(actual)),len(set(actual)-expected))
assert Counter(actual)==Counter(expected)
print('PASS')
