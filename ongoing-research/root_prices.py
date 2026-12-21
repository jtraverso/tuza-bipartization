"""Integer verification of cut vectors with separate signs at the roots."""
from auditar_colores import audit,read,prod,key,keys,F,demand,groups


def check(cert,n,q,reference=95):
    # Keep the triangle/path prices at reference order 95. For a
    # different order the caller must pay the transfer error.
    demand(0<n<=reference<=95)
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
    low=min(F(sum(map(local,words)),M*len(words)) for words in groups.values())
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
