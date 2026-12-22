"""Integer checks for low density. No graph enumeration."""
from math import isqrt
from math import prod

def require(test):
    if not test:
        raise ArithmeticError("failed pruning inequality")

def larger(m,e):
    # Largest possible side of a bipartite m-vertex graph with >= e edges.
    a=(m+isqrt(m*m-4*e))//2
    require(a*(m-a)>=e and (a+1)*(m-a-1)<e)
    return a

def check_extension(n,r,k,m,lower,d,limits,reports,blocks):
    if blocks:
        from block_pruning import placement_cap, certificate_extra, split_cost, core_triangle_pairs
    B=m*m//4-lower
    a=larger(m,lower)
    pairs=k*(k-1)//2
    require(min(limits)>0)
    den=prod(limits)
    num=sum(4*(den//t) for t in limits)
    for a in range((m+1)//2,a+1) if blocks else (a,):
        B=a*(m-a)-lower
        for M in range(B+1):
            g=B-M
            # 2 sum(s_i) <= G + M sum(4/D_i)
            z=isqrt(M)
            cap=min(k*z,(g+pairs+M*num//den)//2)
            if blocks and cap+2*pairs>r:
                cap=min(cap,placement_cap(limits,M,g+pairs))
            if cap+2*pairs<=r:continue
            # if W>0, choose bad pairs, each gives at most two, E0 pairs cost one at most
            if k==1 and 8*r<n-5:continue
            require(k>=2)
            for E0 in range((k*k//4 if blocks else pairs)+1):
                G=g+E0
                cap=min(k*z,(G+M*num//den)//2)
                if blocks and cap+2*pairs-E0>r:
                    cap=min(cap,placement_cap(limits,M,G))
                if cap+2*pairs-E0<=r:continue
                K=pairs
                for u in range(2,k+1):
                    if sum(sorted(limits)[:u])-G-min(u*z,cap)>a+(reports-1)*u*(u-1)//2:
                        h=u-1
                        K=pairs-sum((k+j)//h*((k+j)//h-1)//2 for j in range(h))
                        break
                extra=min(2*K,K+pairs-E0)
                if blocks and cap+extra>r:
                    extra=min(extra,K+min(K,core_triangle_pairs(limits,a,G+cap,d)))
                if blocks and cap+extra>r:
                    extra=min(extra,certificate_extra(limits,a,G,cap,z,g,E0,K,r))
                if blocks and cap+extra>r:
                    adjusted=[D-min(E0,k-i-1) for i,D in enumerate(limits)]
                    require(split_cost(limits,a,m-a,M,G,E0,r,K,cap,d) or
                            split_cost(adjusted,a,m-a,M,g,E0,r,K,cap,d))
                else:
                    require(cap+extra<=r)

def check(n,r,*,blocks=False):
    limits=[]
    start=n*(n-1)//4+1-2*r
    checks=0
    reports=3 if blocks else 4
    for k in range(n+1):
        m=n-k
        lower=start-sum(limits)
        if 4*lower>m*m:
            return k-1,checks
        require(lower>0 and m>0)
        large=larger(m,lower)
        if blocks:
            # A pair misses at most the total number of absent cross edges.
            d=max([1]+[(a+4)//2 for a in range((m+1)//2,large+1)
                       if m-a-(a*(m-a)-lower)<reports])
        else:
            d=(large+5)//2
        v,L=m,lower
        while 0<4*L<=v*v:
            a=larger(v,L)
            if blocks:
                missing=v*v//4-L
                d=max(d,m-v+min(v//5+1,missing+2),(a+m-v)//2+1)
            else:
                d=max(d,m-v+1+max(v//5,a//2))
            L-=2*v//5
            v-=1
        if blocks:
            require(all(max(2*d-a,m-a-(a*(m-a)-lower))>=reports
                        for a in range((m+1)//2,large+1)))
        else:
            require(2*d-large>=reports)
        if k and blocks:
            minimum=d
            for d in range(minimum,min(minimum+4,m//2)+1):
                try:
                    check_extension(n,r,k,m,lower,d,limits,reports,blocks)
                except ArithmeticError:
                    continue
                break
            else:
                raise ArithmeticError("no tested core degree pays for the extension")
        elif k:
            check_extension(n,r,k,m,lower,d,limits,reports,blocks)
        for v in range(m,0,-1):
            if 4*lower>v*v:
                break
            require(lower>0)
            a=larger(v,lower)
            if blocks:
                require(d-m+v>=min(v//5+1,v*v//4-lower+2) and 2*d-m+v>a)
            else:
                require(5*(d-m+v)>v and 2*(d-m+v)>a)
            checks+=1
            lower-=2*v//5
        else:
            raise ArithmeticError("second pruning could empty the core")
        limits.append(d-1)
    raise ArithmeticError("first pruning could empty the core")


if __name__=="__main__":
    for lo,hi,rate in [(80,96,6200),(96,112,6500)]:
        counts=[check(n,r) for n in range(lo,hi) for r in range(rate*n*n//10**6+1)]
        print('PASS',lo,hi-1,rate,len(counts),'pairs (n,r), k <=',max(k for k,c in counts),
              'states',sum(c for k,c in counts))
