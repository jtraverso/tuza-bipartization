"""Cross-check the five-site domain and root weights by labeled enumeration."""
from itertools import combinations,permutations,product
from collections import Counter
from three import patterns,groups,demand

pairs=list(combinations(range(5),2))
four=list(combinations(range(4),2))
labels={w:a for a,H in groups.items() for w in H}
unseen=set()
for word in product(range(3),repeat=10):
    free={e for e,c in zip(pairs,word) if c==2}
    if all(not set(combinations(S,2))<=free for S in combinations(range(5),3)):
        unseen.add(word)
print('Labeled colorings',len(unseen))
orbits=0
for site_list,roots in patterns():
    w=min(unseen)
    def color(i,j):
        return w[pairs.index((min(i,j),max(i,j)))]
    orbit={tuple(color(p[i],p[j]) for i,j in pairs) for p in permutations(range(5))}
    demand(orbit<=unseen)
    unseen-=orbit
    orbits+=1
    sub=Counter(labels[tuple(color(S[i],S[j]) for i,j in four)]
                for S in combinations(range(5),4))
    demand(Counter(site_list)==Counter({k:24*v for k,v in sub.items()}))
    checks=Counter()
    for S in combinations(range(5),3):
        # Each unordered triple has six labelings. Retain the labelings
        # attaining the smallest lexicographic root word with equal mass.
        orders={p:tuple(color(i,j) for i,j in combinations(p,2)) for p in permutations(S)}
        best=min(orders.values())
        count=sum(t==best for t in orders.values())
        for p,t in orders.items():
            if t!=best:continue
            def address(x):return sum(3**j*color(i,x) for j,i in enumerate(p))
            for x,y in permutations(set(range(5))-set(S)):
                key=(sum(a*3**i for i,a in enumerate(t)),address(x),address(y),
                     *(bool(color(i,x)) for i in p),*map(bool,t),bool(color(x,y)))
                checks[key]+=6//count
    received=Counter()
    for m,*k in roots:received[tuple(k)]+=m
    demand(received==checks)
demand(not unseen and orbits==567)
print('PASS',orbits,'orbits, deletions and three-root multiplicities')
