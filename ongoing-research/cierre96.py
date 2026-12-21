"""Eliminación de la caja de proyecciones (r,v,u), por dos fórmulas."""
from colores import Q, stage, floor, price, read, require
from auditar_colores import audit
from itertools import product

n=96
N=n*n

def margin(r,m,v,u,row):
    mu=Q(43,100)
    R=Q(85395,100000)-Q(932,1000)/(n*mu)
    a=2/(3-6/(n*mu)-R)
    W=floor(a*((m-r-1)/(4*mu)+mu*N/4-m+2*r-2*u)+(1-a*R)*(r-u))
    return (row[0]*N*N+10**10*N*v-Q(price(n,r,m,v,u,W,row,False),99))/(10**10*N)

def second(r,m,v,u,record):
    g,A,w,z,f=record
    mu=Q(43,100)
    P=3-6/(mu*n)
    a=2/(P-Q(17079,20000)+Q(233,250)/(mu*n))
    budget=a*((m-r-1)/(4*mu)+mu*N/4-m+2*r)+(3-a*P)*r
    L=floor(budget-(2*a+3-a*P)*u)
    p,h=2*(m+r-u),2*(m-2*r+2*v)
    B=m-3*r+u-2
    moments=(N*N,N*p,N*h,p*p,p*h,h*h,n*L)
    value=sum(x*y for x,y in zip(moments,A))
    value+=sum((B*c+2*(u-v)*k)*d for c,k,d in zip(w,f,(N-p,p-h,h)))
    value+=B*(2*z[0]*(r-u)+2*z[1]*(u-v)-w[0]*Q(N,99))
    return (g*N*N-value)/(10**10*N)

if __name__=='__main__':
    cert=read('cierre96.json')
    row=stage(cert,n,3)
    other=audit(cert,n,3)
    require(row==(other[0],other[1][:7],*other[2:]) and row[1][6]>0)
    margins=[]
    for r,m,count,*ranges in read('rigidez96.json'):
        if not count:continue
        for v,u in product(*(range(lo,hi+1) for lo,hi in ranges[1:3])):
            gap=margin(r,m,v,u,row)
            require(gap==second(r,m,v,u,other) and gap>0)
            margins.append((gap,r,m,v,u))
    require(len(margins)==45)
    print('PASS',len(margins),min(margins))
