"""Necessary integer conditions on every opening history at order 96."""
from colores import Q, floor, price, stage, require, read
from math import ceil
from collections import Counter

def rigidity(r,m,caps,bank):
    mu=Q(43,100)
    R=Q(85395,100000)-Q(932,1000)/(96*mu)
    P=3-6/(96*mu)
    a=2/(P-R)
    c=1-a*R
    sig=2*a+c
    H=a*((m-r-1)/(4*mu)+mu*96**2/4-m+2*r)+c*r
    U,V,Z,last=caps
    require(last==0 and 0<sig<5)
    top=floor(H+(5-sig)*U)+6*V
    allowed=[]
    for t in range(Z+1):
        low=0
        for row in bank[12]:
            gain=99*row[0]*96**4-price(96,r,m,0,t,0,row,False)
            k=99*96*row[1][6]
            require(k>0)
            low=max(low,ceil(gain/k))
        slack=top-11*t-low
        if slack<0:continue
        for v in range(max(t,V-slack//6),V+1):
            for u in range(max(v,U-ceil((slack+1)/(5-sig))),U+1):
                total=floor(H-sig*u)+5*(u-v)+11*(v-t)
                if total<low:continue
                if any(price(96,r,m,y,z,L,row,False)<99*(row[0]*96**4+10**10*96**2*y)
                       for q,y,z,L in [(0,u,u,0),(3,v,u,floor(H-sig*u)),(6,t,v,floor(H-sig*u)+5*(u-v))]
                       for row in bank[q]):continue
                budget=total-low
                allowed.append((t,v,u,budget,low,max(0,v-t-budget),
                                max(0,u-v-budget),max(0,low-11*(v-t)-5*(u-v))))
    if not allowed:return [r,m,0]
    return [r,m,len(allowed),*[list(z) for z in zip(map(min,zip(*allowed)),map(max,zip(*allowed)))]]

def calculate():
    bank={q:[stage(c[i],96,q) for c in read('colores96.json')] for i,q in enumerate((0,3,6,12))}
    records=[rigidity(r,m,caps,bank) for r,m,caps in read('frontera96.json')]
    all_records=records
    records=[x for x in records if x[2]]
    print('pairs, histories:',len(records),sum(x[2] for x in records))
    require((len(records),sum(x[2] for x in records))==(34,63))
    require(all(x[1]==2281 and x[3][0]>=15 and x[8][0]>=64 and x[9][0]>=179 for x in records))
    require(70-(95-11)//2>=8 and 11-3>=8)
    collisions=floor(Q(70*9,11)+Q(4*35**2,121))
    require(70**2>18*(70+2*collisions))
    print('T12,T6,T3,slack,W,full11,full5,final W:')
    print([(min(x[j][0] for x in records),max(x[j][1] for x in records)) for j in range(3,11)])
    print('minimum T12:',Counter(x[3][0] for x in records))
    return all_records

if __name__=='__main__':
    require(read('rigidez96.json')==calculate())
