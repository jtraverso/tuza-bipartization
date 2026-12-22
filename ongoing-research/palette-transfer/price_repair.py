"""Exact price repair on the canonical contact templates."""
from functools import lru_cache
from itertools import permutations

from contacts import table,templates
from hybrid import key,keys,prod


@lru_cache(None)
def template_terms():
    fee_positions={key:i for i,key in enumerate(keys)}
    out=[]
    for path,r,word in templates():
        abc=tuple(divmod(a,3) for a in word)
        fees=[fee_positions[key(r,abc[i],abc[(i+1)%3])] for i in range(3)]
        reports=[[i for i in range(3) if abc[i][s]==abc[(i+1)%3][s]==2] for s in range(2)]
        ors=[]
        for w in ((abc,abc[::-1]) if path else permutations(abc)):
            a,b=(x+3*y+9*z for x,y,z in zip(*w))
            ors.append((min(a,b),max(a,b)))
        if path:
            fees=(*fees[:2],len(keys)+r)
        out.append((path,r,tuple(fees),tuple(map(len,reports)),ors))
    return tuple(out)


def repair_at(rec,n,q):
    c,v,_,aux=rec
    by=[[[],[]] for _ in range(2)]
    for path,cut,weight,*vec in aux:
        by[path][cut].append((weight,vec))

    @lru_cache(None)
    def term(path,has_edge,i,j):
        ans=sum(k*146*a[i]*a[j] for k,a in by[path][0])
        if has_edge:
            ans+=sum(k*prod(a[i],a[j]) for k,a in by[path][1])
        return ans

    M=73*10**6
    gap=[]
    terms=template_terms()
    for path,r,fees,(x,y),ors in terms:
        if path and not q:
            gap.append(0)
            continue
        if path:
            credit=c[9]*(n*(x+y)-2*q)
        else:
            a,b=int(x==3),int(y==3)
            credit=c[7]*(a+b-2*n*a*b)+c[8]*(2-n*(a+b))
            credit+=c[10]*((q-1)*(bool(x)+bool(y))-2*n*bool(x)*bool(y))
        lhs=sum(v[k] for k in fees)
        z=sum(term(path,r>0,i,j) for i,j in ors)
        gap.append((lhs*2*n-credit)*M*(2 if path else 6)-z*n)
    needed=0
    for (path,*_),row in zip(terms,table(n)):
        if q or not path:
            base=4 if path else 18
            deficit=sum(w*gap[j] for j,w in row.items())
            needed=max(needed,-(deficit//(2*n*M*base*2*n*n)))
    for i in range(len(v)-3):
        v[i]+=needed
    return needed
