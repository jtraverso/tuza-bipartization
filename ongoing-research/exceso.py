"""Exact upper bounds on b - 2r in the remaining parameter lists."""
from collections import Counter
from fractions import Fraction as Q
from math import floor
from discreto import read,base,regular,rows,v,require
import ajustes as a
# Re-evaluate the old stages and extra prices with a new cut upper bound.
def price(n,r,m,y,t,L,stage,post,divisor):
    # Integer site counts, scaled by n^4 * divisor, except the witness count L.
    l,c,w,u,z=stage
    a=n*n
    P=2*(m+r-t)
    M=2*(m-2*r+2*y)
    B=m-3*r+t-2*slack
    val=c[0]*a*a+(c[1]*P+c[2]*M)*a+c[3]*P*P+c[4]*P*M+c[5]*M*M
    val+=B*(w[0]*(a-P)+w[1]*(P-M)+w[2]*M+2*(u[0]*(r-t)+u[1]*(t-y)))
    val+=2*(t-y)*(z[0]*(a-P)+z[1]*(P-M)+z[2]*M)
    val+=10**10*y*a
    return divisor*(val+c[6]*L*n)-(0 if post else w[0]*B*a)

def bound(n,r,m,U,H,s,stage,post=False,divisor=103):
    pts=[(0,0),(U,U)] if post else [(0,0),(0,U),(U,U)]
    def evaluate(y,t):
        return price(n,r,m,y,t,H-s*t,stage,post,divisor)
    values=[evaluate(y,t) for y,t in pts]
    upper=max(values)
    for i,(y,t) in enumerate(pts):
        for j,(z,w) in enumerate(pts[:i]):
            upper=max(upper,2*evaluate(Q(y+z,2),Q(t+w,2))-(Q(values[i])+values[j])/2)
    return floor((upper-divisor*stage[0]*n**4)/(divisor*10**10*n*n))

data = [dict(read("ajuste%d.json"%i)) for i in range(3)]
extras = [[a.checked(row) for row in z.values()] for z in data]
bonus={(n,r):[a.checked(z) for z in row] for n,r,row in read("refuerzos.json")}
for n in (98,97,96):
    left=read("resto%d.json"%n)
    for slack in range(2,4 if n==96 else 3):
        next_list=[]
        for r,m in left:
            mu=Q(43,100)
            R=Q(4,5)+(Q(3,50)*mu-Q(29,10000))/(2*mu)-Q(24,25)/(mu*n)
            aa=2/(3-6/(mu*n)-R)
            c=1-aa*R
            sig=2*aa+c
            require(aa>0 and c>=0 and aa*(2-3/(mu*n))+c>=2 and sig<5)
            H=aa*((m-r-slack)/(4*mu)+mu*n*n/4-m+2*r)+c*r
            U=(n*n+1-4*slack-4*(m-r))//8
            require(0<=U<=r)
            U=min(U,*(bound(n,r,m,U,0,0,base(n,j),True) for j in range(len(v.bank))))
            for i,t in enumerate((5,11,31)):
                if U<0:break
                Y=U
                if (n,r) in bonus:
                    Y=min(Y,bound(n,r,m,U,H,sig,bonus[n,r][i],False,99))
                for st in extras[i]:
                    Y=min(Y,bound(n,r,m,U,H,sig,st,False,99))
                    if Y<0:break
                if Y>=0:
                    for j,rec in enumerate(rows):
                        if abs((rec[0]+rec[1])/2-10**6*r/n**2)>2500:continue
                        Y=min(Y,bound(n,r,m,U,H,sig,regular(j)[i]))
                        if Y<0:break
                H=floor(H+(t-sig)*U)
                sig=t
                U=Y
            if U>=0:next_list.append([r,m])
        left=next_list
        if n == 96 and slack == 2:
            excess_two = frozenset(map(tuple, left))
        print(n,slack,len(left),Counter(m for r,m in left),flush=True)

    require(not left)
