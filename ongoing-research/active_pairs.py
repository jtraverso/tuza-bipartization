"""Exact finite-size correction from pairing just the nondeterministic signs."""
from functools import lru_cache
from itertools import combinations, permutations

from hybrid import demand

ORDERS=tuple(permutations(range(3)))
ROOT_EDGES=tuple(combinations(range(3),2))


@lru_cache(None)
def reorient(root):
    colors=(root%3,(root//3)%3,root//9)
    seen=set()
    answer=[]
    for perm in ORDERS:
        word=tuple(colors[ROOT_EDGES.index(tuple(sorted((perm[i],perm[j]))))] for i,j in ROOT_EDGES)
        if word not in seen:
            seen.add(word)
            answer.append((perm,word))
    return answer


@lru_cache(None)
def active_patterns():
    from three import patterns

    result=[]
    for _,orientations in patterns():
        totals={}
        for mult,r,x,y,h,j,l,a,b,c,f in orientations:
            X=(x%3,(x//3)%3,x//9)
            Y=(y%3,(y//3)%3,y//9)
            for perm,(color,b,c) in reorient(r):
                i,j,k=perm
                v=(color,b+3*c,X[i]+3*X[j],Y[i]+3*Y[j],
                   X[i]>0,X[j]>0,X[k]>0,color>0,b>0,c>0,f)
                totals[v]=totals.get(v,0)+1
        demand(sum(totals.values())==120)
        result.append(tuple(totals.items()))
    return result


def active_values(flags,n):
    """Return intercept contributions in units of 73*10^8 and a common denominator."""
    center=n//2
    quad=center**2
    by={}
    for flag in flags:
        kind,color,*vec,mass=flag
        demand(kind==8 and color in (0,1,2) and len(vec)==11 and mass>=0)
        demand(all(type(z) is int for z in flag) and max(map(abs,vec))<=1000)
        demand(abs(vec[9])==abs(vec[10])==1000)
        Q=by.setdefault(color,([[[0]*12 for _ in range(12)] for _ in range(9)],0))
        tab=Q[0]
        by[color]=(tab,Q[1]+mass)
        for sentinel in range(9):
            coef=2*center-(n-2)*(abs(vec[sentinel])<1000)
            for x,a in enumerate(vec):
                tab[sentinel][x][11]+=mass*(quad*a*vec[sentinel]-
                    coef*(10**6+a*vec[sentinel]-1000*abs(a+vec[sentinel])))
                for y,b in enumerate(vec):
                    tab[sentinel][x][y]+=mass*(quad*a*b-coef*(10**6+a*b-1000*abs(a+b)))
    d=n-3
    ans=[]
    for labels in active_patterns():
        value=0
        slope=0
        for (r,s,x,y,h,j,l,a,b,c,f),mult in labels:
            if r not in by:
                continue
            table,weight=by[r]
            K=table[s]
            value+=mult*(d*(d-1)*f*K[x][y]+2*d*(h*K[x][9]+j*K[x][10]+l*K[x][11])+
                         2*(a*K[9][10]+b*K[9][11]+c*K[10][11]))
            slope+=mult*weight
        ans.append((value,slope))
    return ans,quad
