"""Integer verification of cut vectors with separate signs at the roots."""
from itertools import product,permutations
from replay200 import labels
from auditar_colores import read,prod,key,keys,F,demand,groups


def audit(cert,n,q):
    c,v,flags,aux=cert
    demand(len(c)==11 and min(c[6:])>=0 and len(v)==len(keys)+3 and min(v[-3:])>=0)
    demand(q or c[6]==c[9]==c[10]==0)
    P=dict(zip(keys,v))
    for path,cut,w,*a in aux:
        demand(path in (0,1) and (q or not path) and cut in (0,1) and w>=0 and len(a)==27)
        demand(not cut or max(map(abs,a))<=1000)
    from contacts import table,templates
    cache={}
    gap={}
    for r,L in labels.items():
        for abc in product(L,repeat=3):
            fees=[P[key(r,abc[i],abc[(i+1)%3])] for i in range(3)]
            reports=[[i for i in range(3) if abc[i][s]==abc[(i+1)%3][s]==2] for s in range(2)]
            for path in range(1+bool(q)):
                if path:
                    if any(0 in z or 1 in z for z in reports):continue
                    credit=c[9]*(n*sum(map(len,reports))-2*q)
                    lhs=fees[0]+fees[1]+v[-3+r]
                else:
                    x,y=reports
                    if x and y and x!=y:continue
                    a,b=int(len(x)==3),int(len(y)==3)
                    if a*b and r:continue
                    credit=c[7]*(a+b-2*n*a*b)+c[8]*(2-n*(a+b))
                    credit+=c[10]*((q-1)*(bool(x)+bool(y))-2*n*bool(x)*bool(y))
                    lhs=sum(fees)
                z=0
                for w in ([abc,abc[::-1]] if path else permutations(abc)):
                    i,j=[x+3*y+9*t for x,y,t in zip(*w)]
                    address=path,r,i,j
                    if address not in cache:
                        cache[address]=sum(k*(prod(vec[i],vec[j])*(r>0) if cut else 146*vec[i]*vec[j])
                          for arm,cut,k,*vec in aux if arm==path)
                    z+=cache[address]
                word=tuple(3*i+j for i,j in abc)
                if (path and word<=word[::-1]) or (not path and word==tuple(sorted(word))):
                    gap[path,r,word]=(lhs*2*n-credit)*73*10**6*(2 if path else 6)-z*n
    items=list(templates())
    for idx,row in enumerate(table(n)):
        if q or not items[idx][0]:
            demand(sum(val*gap[items[i]] for i,val in row.items())>=0)
    return None,None,None,[sum(t[2] for t in aux if t[0]==i and t[1]) for i in range(2)],v[-3:]

def check(cert,n,q,reference=95,*,lift=None):
    # Keep the piece tests at their reference order. For a
    # different order the caller must pay the transfer error.
    demand(5<=n<=reference<=95)
    c,v,flags,aux=cert
    demand(all(type(z) is int for a in [c,v,*flags,*aux] for z in a))
    _,_,_,z,fees=audit([c,v,[],aux],reference,q)
    prices=dict(zip(keys,v))
    by=[[] for _ in range(6)]
    for kind,*vec,w in flags:
        demand(0<=kind<6 and w>=0 and len(vec)==(11 if kind<3 else 9))
        demand(kind>=3 or max(map(abs,vec))<=1000)
        by[kind].append((vec,w))
    def cut(r,i,j):
        return sum(w*prod(a[i],a[j]) for a,w in by[r])
    def square(r,i,j):
        return sum(w*a[i]*a[j] for a,w in by[3+r])
    M=2*73*10**8*n*n
    def local(word):
        a,b,h,d,e,f=word
        value=c[0]+c[1]*(a!=0)+c[2]*(a==2)
        value+=(c[3]*(a!=0)+c[4]*(a==2))*(f!=0)+c[5]*(a==f==2)
        if a==1:value-=prices[key(f,(b,h),(d,e))]
        out=M*value+M//2*c[6]*(a==2 and b==2 and d!=0)
        x,y=3*b+d,3*h+e
        sq=n*n*square(a,x,y)-n*square(0,4*a,4*b)
        cap=n*n*cut(a,x,y)*(f!=0)-n*cut(0,4*a,4*b)*(d!=0)
        for old,new,adj in [(a,9,b),(3*a,10,d)]:
            if adj:cap+=2*n*(cut(a,new,x)-cut(a,old,x))
            if b:cap-=2*(cut(0,new,4*b)-cut(0,0,4*b))
        if a:cap+=2*(cut(a,9,10)-cut(a,9,3*a)-cut(a,a,10)+cut(a,a,3*a))
        return out-146*sq-100*cap
    from diagonal import injective
    low=(lift or injective)({a:F(sum(map(local,words)),M*len(words)) for a,words in groups.items()},n)
    return low,c,[sum(w for a,w in col) for col in by[:3]],z,fees

def margin(row,n,r,m,y,t,W):
    low,c,w,z,fees=row
    N=n*n
    p,h=2*(m+r-t),2*(m-2*r+2*y)
    B=m-3*r+t-2
    v=sum(a*b for a,b in zip(c,[N*N,p*N,h*N,p*p,p*h,h*h,n*W]))
    v+=sum((B*wc+2*(t-y)*f)*b for wc,f,b in zip(w,fees,[N-p,p-h,h]))
    v+=B*(2*(z[0]*(r-t)+z[1]*(t-y))-w[0]*n)
    return (low*N*N-v)/(10**10*N)
