from coincidencias95 import read,prepare,bounds,movement,Counter,n,require
def tangent(h,bank):
    r,m,t,v,u=h
    tests=bounds(h,bank)
    L=[max((g+c-1)//c for g,c,k in ts) for ts in tests]
    M=[movement(h,i) for i in (420,425,430,435,440)]
    w0=max(0,*L)
    w1=min((2*C+P*(r-u))//(P+2*R) for P,B,R,C in M)
    for w in range(w1,w0-1,-1):
        cuts=[min([(c*w-g)//H for g,c,H in ts if H]+[121*r]) for ts in tests]
        for b in range(1+min(w//2,*[(C-R*w)//B for P,B,R,C in M])):
            a=min((w-2*b)//3,*[(C-R*w-B*b)//P for P,B,R,C in M])
            start=max(0,(w-(r-u)-b+1)//2)
            for x in range(a,start-1,-1):
                s=w-3*x-2*b
                if x+s>cuts[0] or 4*(x+s)+6*b-4*(w-L[1])>cuts[1] or 10*(x+s)+18*b+30*(u-v)-10*(w-L[2])>cuts[2]:break
                J=10**8*(m-2*r+2*u+3*x+2*b)+85395050*s
                K=10**8*(n*(m-r-1)+24*(x+b//2))+4*88588828*s
                if 4*J**2<=n*10**8*K:return True
    return False
if __name__=='__main__':
    bank=prepare()
    a=[h for h in read('resto95.json') if tangent(h,bank)]
    excluded=[h for h in read('resto95.json') if h not in a]
    require(excluded==read('seis95.json'))
    print(len(a),Counter(h[1] for h in a),Counter(m for r,m in set(tuple(h[:2]) for h in a)))
