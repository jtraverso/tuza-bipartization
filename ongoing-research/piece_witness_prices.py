"""Retain contact and triple-witness charges by using the surviving piece classes."""
from fractions import Fraction
from math import ceil


def movement_lines(n,r,m,u):
    data=[]
    for rate in range(400,461,5):
        mu=Fraction(rate,1000)
        x=1/(mu*n)
        P,Q,R=3-6*x,2-3*x,Fraction(85395,100000)-Fraction(886,1000)*x
        F=(m-r-1)/(4*mu)+mu*n*n/4-m+2*r-2*u
        assert P>3*R and Q>2*R
        from math import lcm
        d=lcm(*(a.denominator for a in (R,P-3*R,Q-2*R,F)))
        data.append(tuple(int(d*a) for a in (R,P-3*R,Q-2*R,F)))
    return data


def requirements(records,n,r,m,y,k):
    N=n*n
    p=2*(m+r-k)
    f=2*(m-2*r+2*y)
    B=m-3*r+k-2
    for low,c,w,z,fees in records:
        D=c[0]*N*N+(c[1]*p+c[2]*f)*N+c[3]*p*p+c[4]*p*f+c[5]*f*f
        D+=B*(w[0]*(N-p-n)+w[1]*(p-f)+w[2]*f+2*z[0]*(r-k)+2*z[1]*(k-y))
        D+=2*(k-y)*(fees[0]*(N-p)+fees[1]*(p-f)+fees[2]*f)
        yield ceil(low(B)*N*N)-D,n*c[6],2*c[10],2*n*c[8]


def earlier_rewards(n,r,k,three_open,six_open,q,inequality):
    U,C,H,E=inequality
    bonus_a=max(0,3*C-H*(q-2)+E)
    bonus_b=max(0,2*C-2*H*(q-3))
    bonus_s=max(0,C-H*(q-2))
    room=three_open*max(bonus_a,5*C-5*H*(q-6))
    room+=six_open*max(bonus_a,11*C-11*H*(q-12))
    return U+E*(r-k)-room,bonus_a,bonus_b,bonus_s


def fits(h,records,n,witnesses):
    r,m,t,v,u=h
    W=witnesses(r,m)(u)
    S3=u-v
    S6=v-t
    parts=[list(requirements(g,n,r,m,y,k)) for g,(y,k) in
           zip(records,((u,u),(v,u),(t,v),(0,t)))]
    if any(U>0 for U,*_ in parts[0]):
        return False
    bound=[W,W+5*S3,W+5*S3+11*S6]
    lower=0
    for j,rows in enumerate(parts[1:]):
        for U,C,H,E in rows:
            if U>C*bound[j]:
                return False
            if C:
                lower=max(lower,-(-U//C)-(bound[j]-W))
    tests=[(U+E*(r-u),C,H,E) for U,C,H,E in parts[1] if H or E]
    before=[earlier_rewards(n,r,v,S3,0,6,z) for z in parts[2] if z[2] or z[3]]
    before += [earlier_rewards(n,r,t,S3,S6,12,z) for z in parts[3] if z[2] or z[3]]
    lines=movement_lines(n,r,m,u)
    for w in range(W,lower-1,-1):
        caps=[(D-R*w,P,Q) for R,P,Q,D in lines]
        if min(d for d,P,Q in caps)<0:
            continue
        Amax=min((min(r-u,w//3),*(d//P for d,P,Q in caps)))
        for a in range(Amax,-1,-1):
            b=min(((w-3*a)//2,*((d-P*a)//Q for d,P,Q in caps)))
            if b<0 or w-2*a-b>r-u:
                continue
            s=w-3*a-2*b
            if any(C*w-H*(a+s)+E*a<U for U,C,H,E in tests):
                continue
            if any(A*a+B*b+S*s<U for U,A,B,S in before):
                continue
            return True
    return False
