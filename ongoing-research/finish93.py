"""Verify the last three edge levels at order 93."""
from fractions import Fraction as Q
from math import floor
from hybrid import check,margin,demand,read
from three import three,gap

def verify(n,hist,certificates):
    mu=Q(43,100)
    R=Q(85395,100000)-Q(932,1000)/(mu*n)
    A=2/(3-6/(mu*n)-R)
    C=1-A*R
    cases=[]
    for r,m,t,v,u in hist:
        W=floor(A*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r-2*u)+C*(r-u))
        cases.append((r,m,[(u,u,0),(v,u,W),(t,v,W+5*(u-v)),(0,t,W+5*(u-v)+11*(v-t))]))
    best=[None]*len(hist)
    for j,rec in certificates:
        demand(0<=j<=3)
        q=(0,3,6,12)[j]
        if any(k[0]>=6 for k in rec[2]):
            row=three(rec,n,q)
            evaluate=gap
        else:
            row=check(rec,n,q,n)
            evaluate=margin
        for i,(r,m,stages) in enumerate(cases):
            g=evaluate(row,n,r,m,*stages[j])
            if best[i] is None or best[i]<g:best[i]=g
    return min(best)

if __name__=='__main__':
    from joint93 import hist
    g=verify(93,hist,read('dual93.json'))
    demand(g==Q(111995045357,7207500000000)>Q(3,200))
    print('PASS',len(hist),g,float(g))
