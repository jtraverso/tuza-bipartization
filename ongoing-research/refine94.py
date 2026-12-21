"""Apply locally verified order-94 prices to the transferred histories."""
from math import floor
from root_prices import read,margin,check,demand,F

n=94
mu=F(43,100)
R=F(85395,100000)-F(932,1000)/(n*mu)
a=2/(3-6/(n*mu)-R)
c=1-a*R
demand(a>0 and c>=0 and a*(2-3/(n*mu))+c>=2)

def survives(z,j,h):
    r,m,t,v,u=h
    W=floor(a*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r-2*u)+c*(r-u))
    return margin(z,n,r,m,*[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),
                             (0,t,W+5*(u-v)+11*(v-t))][j])<=0

if __name__=='__main__':
    h=read('next94.json')
    for j,rec in read('prices94.json'):
        z=check(rec,n,[0,3,6,12][j],reference=n)
        h=[x for x in h if survives(z,j,x)]
    demand(h==read('left94.json'))
    print('PASS',len(h),len(set(tuple(x[:2]) for x in h)))
