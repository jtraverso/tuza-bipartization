from collections import Counter
from itertools import combinations, product

def edge(x,y):
    return tuple(sorted((x,y)))

def edges(vertices):
    return set(combinations(sorted(vertices),2))

def spokes(base,w):
    return {edge(x,w) for x in base}

def placements(request, protected):
    protected_edges=edges(protected)
    def visit(i,limit,free,occupied,triangles):
        if i==len(request):
            if len(triangles) in (1,2):
                yield free,occupied,triangles
            return
        e=request[i]
        if e in occupied:
            yield from visit(i+1,limit,free,occupied,triangles)
            return
        yield from visit(i+1,limit,free|{e},occupied,triangles)
        if len(triangles)==2:
            return
        for p in range(limit+1):
            if p in e:
                continue
            trip=(*e,p)
            trip_edges=edges(trip)
            if trip_edges&(free|occupied):
                continue
            for apex in e:
                base=edge(next(x for x in e if x!=apex),p)
                if base not in request:
                    yield from visit(i+1,max(limit,p+1),free,occupied|trip_edges,triangles+[(base,apex)])
    return visit(0,1+max(max(e) for e in request),set(),protected_edges,[])

def available(base, count, limit, occupied):
    values=[w for w in range(limit) if w not in base and not (spokes(base,w)&occupied)]
    for fresh in range(count+1):
        for chosen in combinations(values,count-fresh):
            yield chosen+tuple(range(limit,limit+fresh)),limit+fresh

def can_pack(graph, count):
    triangles=[edges(tri) for tri in combinations(sorted(set().union(*graph)),3) if edges(tri)<=graph]
    def visit(candidates,want):
        if not want:
            return True
        for i,t in enumerate(candidates[:-want+1] if want>1 else candidates):
            if visit([s for s in candidates[i+1:] if s.isdisjoint(t)],want-1):
                return True
        return False
    return visit(triangles,count)

def verify(request, protected):
    tally=Counter()
    for free,occupied,triangles in placements(request,protected):
        orig=[set(base)|{apex} for base,apex in triangles]+([set(protected)] if protected else [])
        limit=1+max(max(e) for e in free|occupied)
        def labels(i,cursor,sizes,chosen):
            if i==len(triangles):
                yield chosen
                return
            for w,next_cursor in available(triangles[i][0],sizes[i],cursor,occupied):
                yield from labels(i+1,next_cursor,sizes,chosen+[w])
        for sizes in product((2,3),repeat=len(triangles)):
            for data in labels(0,limit,sizes,[]):
                known=free.union(*(spokes(base,w) for (base,_),ws in zip(triangles,data) for w in ws))
                if any(edges(t)<=known for t in combinations(sorted(set().union(*known)),3)):
                    continue
                if any(s==2 and {apex,*ws} in orig for (_,apex),s,ws in zip(triangles,sizes,data)):
                    continue
                if len(triangles)==2 and sizes==(2,2):
                    a,b=(base for base,apex in triangles)
                    if not set(a)&set(b) and all(edge(x,y) in known for x in a for y in b):
                        continue
                if any(size==2 and sum(spokes(base,w)<=known for w in set().union(*known)-set(base))!=2
                       for (base,_),size in zip(triangles,sizes)):
                    continue
                opts=[[spokes(base,w) for w in ws if not (spokes(base,w)&free)] for (base,_),ws in zip(triangles,data)]
                if any(len(set().union(*select))==2*len(select) for select in product(*opts)):
                    tally['reassigned']+=1
                    continue
                assert can_pack(known|occupied,len(orig)+1),(request,free,triangles,sizes,data,known)
                tally['augmented']+=1
    return tally

for key,path,protect in [('triangle',[(0,1),(0,2),(1,2)],[]),('path',[(0,1),(1,2),(2,3),(3,4)],[0,2,4])]:
    print(key,verify(path,protect))
