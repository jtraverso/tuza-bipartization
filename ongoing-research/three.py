"""Exact cut and square tests with three distinct roots."""
from functools import lru_cache
from itertools import permutations,combinations,product
from hybrid import check,margin,demand,prod,groups,F

@lru_cache(None)
def patterns():
    edges=list(combinations(range(5),2))
    idx=[[edges.index(tuple(sorted((p[i],p[j])))) for i,j in edges]
         for p in permutations(range(5))]
    types=set()
    for a in groups:
        for t in product(range(3),repeat=4):
            if any(t[i]==t[j]==a[k]==2 for k,(i,j) in enumerate(combinations(range(4),2))):continue
            w=(a[0],a[1],a[2],t[0],a[3],a[4],t[1],a[5],t[2],t[3])
            types.add(min(tuple(w[i] for i in p) for p in idx))
    demand(len(types)==567)
    label={w:a for a,H in groups.items() for w in H}
    out=[]
    for w in sorted(types):
        four=[]
        root=[]
        for p in idx:
            a,b,h,i,c,j,k,l,m,f=[w[z] for z in p]
            four.append(label[a,b,h,c,j,l])
            if a<=b<=c:
                mul=1 if a==c else 6 if a<b<c else 3
                root.append((mul,a+3*b+9*c,h+3*j+9*l,i+3*k+9*m,
                             h>0,j>0,l>0,a>0,b>0,c>0,f>0))
        demand(sum(v[0] for v in root)==120)
        out.append((four,root))
    return out

def three(rec,n,q):
    c,v,flags,aux=rec
    active=[]
    balanced=[]
    cuts={}
    squares={}
    cost={}
    base=[]
    for flag in flags:
        if flag[0]==9:
            balanced.append(flag)
            continue
        if flag[0]==8:
            active.append(flag)
            continue
        if flag[0]<6:
            base.append(flag)
            continue
        k,r,*a,w=flag
        demand(all(type(z) is int for z in flag) and len(a)==30 and k in (6,7) and w>=0)
        if k==6:
            demand(max(map(abs,a))<=1000)
            cost[r]=cost.get(r,0)+w
        tab=(cuts if k==6 else squares).setdefault(r,[[0]*30 for _ in a])
        for i,x in enumerate(a):
            for j,y in enumerate(a):
                tab[i][j]+=w*(100*prod(x,y) if k==6 else 146*x*y)
    if active:
        from active_pairs import active_values
        extra,den=active_values(active,n)
    else:
        den=1
        extra=[(0,0)]*len(patterns())
    if balanced:
        from balanced_pairs import balanced_values
        other,other_den=balanced_values(balanced,n)
        extra=[(a*other_den+b*den,c+d) for (a,c),(b,d) in zip(extra,other)]
        den*=other_den

    def lift(values,n):
        from diagonal import kernel
        d=n-3
        scale=146*10**8*n*n*den
        four={a:sum(values[w]*z for w,z in row.items())*scale/(24*n**4)
              for a,row in kernel(n).items()}
        lines={}
        for (labels,roots),(gain,rate) in zip(patterns(),extra):
            total=sum(four[i] for i in labels)-73*100*gain
            slope=rate*146*10**8*den
            for mult,r,x,y,h,j,l,a,b,c,f in roots:
                part=0
                if r in cuts:
                    K=cuts[r]
                    part+=d*(d-1)*f*K[x][y]+2*d*(h*K[x][27]+j*K[x][28]+l*K[x][29])
                    part+=2*(a*K[27][28]+b*K[27][29]+c*K[28][29])
                    slope+=mult*cost[r]*146*10**8*den
                if r in squares:
                    H=squares[r]
                    part+=d*(d-1)*H[x][y]+d*H[x][x]
                total-=mult*part*den
            lines[slope]=min(lines.get(slope,total),total)
        # The active slopes of min(t - B*s) increase as B increases.
        # A line overtaken before it can become active may be dropped.
        hull=[]
        for s,t in sorted(lines.items()):
            while len(hull)>=2:
                a,x=hull[-2]
                b,y=hull[-1]
                if (y-x)*(s-b)<(t-y)*(b-a):break
                hull.pop()
            hull.append((s,t))
        return lambda B:min(t-B*s for s,t in hull)/(120*scale)
    low,*data=check([c,v,base,aux],n,q,n,lift=lift)
    return (lru_cache(None)(low),*data)

def gap(z,n,r,m,y,k,W):
    return margin((z[0](m-3*r+k-2),*z[1:]),n,r,m,y,k,W)
