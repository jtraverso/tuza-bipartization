"""Finite local proof of the three-witness reservation lemma in TWELVE.md."""
from itertools import combinations,product
def edge(x,y):return min(x,y),max(x,y)
def edges(t):return {edge(x,y) for x,y in combinations(t,2)}
def spokes(b,y):return {edge(x,y) for x in b}
def pattern(path,protected):
    L=len(path)
    def gen(i,h,old,used,opened):
        if i==L:
            if opened: yield tuple(opened),old,used
            return
        e=path[i]
        if e in used:
            yield from gen(i+1,h,old,used,opened)
            return
        yield from gen(i+1,h,old|{e},used,opened)
        for y in range(h+1):
            if y in e:continue
            t=edges((*e,y))
            if t&(old|used):continue
            for x in e:
                b=edge(x,y)
                if b not in path:
                    yield from gen(i+1,max(h,y+1),old,used|t,opened+[b])
    yield from gen(0,max(max(e) for e in path)+1,set(),protected,[])

def test(B,old,used,threshold=3):
    # In addition to endpoints, only path vertices matter as blocked witnesses
    V={x for e in B for x in e}
    P=V|{x for e in old for x in e}
    options=[]
    for b in B:
        possible=[v for v in sorted(P-set(b)) if not (spokes(b,v)&used)]
        blocked=[v for v in possible if spokes(b,v)&old]
        local=[v for v in possible if v in V and not spokes(b,v)&old]
        # Record three actual witnesses. Those outside V and not blocked
        # need no labels, since we can choose them greedily.
        options.append([(s,threshold-l-t,blocked_list)
                        for t in range(min(len(blocked),threshold)+1)
                        for blocked_list in combinations(blocked,t)
                        for l in range(min(threshold-t,len(local))+1)
                        for s in combinations(local,l)])
    for ls in product(*options):
        def choose(I,taken):
            if not I:return True
            for i in I:
                if ls[i][1]>sum(bool(set(B[i])&set(B[j])) for j in taken):
                    if choose(I-{i},taken|{i}):return True
            def inner(indices,occupied):
                if not indices:return True
                i=indices[0]
                return any(inner(indices[1:],occupied|spokes(B[i],y)) for y in ls[i][0] if not occupied&spokes(B[i],y))
            return inner(list(I),set())
        if not choose(set(range(len(B))),set()):yield ls
for path,protect in [([(0,1),(0,2),(1,2)],set()),([(0,1),(1,2),(2,3),(3,4)],edges([0,2,4]))]:
    count=bad=0
    for B,old,used in pattern(path,protect):
        count+=1
        for x in test(B,old,used):
            bad+=1
            assert B==((1,5),(3,6))
            available=used|old
            for b,(loc,ext,blocked) in zip(B,x):
                for v in loc+blocked:available |= spokes(b,v)
            assert len(used)==9
            augmented=[edges(t) for t in ((0,1,2),(1,3,5),(2,3,4),(2,5,6))]
            union=set().union(*augmented)
            assert len(union)==12 and union<=available
    assert (count,bad)==((26,0) if not protect else (373,4))
    print("PASS",count,"placements,",bad,"direct augmentations")
