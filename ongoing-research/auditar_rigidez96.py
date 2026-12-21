"""Recorrido directo de los topes, con la segunda implementación de los precios."""
from auditar_colores import audit, read, demand, F
from math import ceil, floor
from functools import lru_cache

N = 96**2
bank = [[audit(block[j],96,q) for block in read('colores96.json')]
        for j,q in enumerate((0,3,6,12))]

def check(r,m,caps):
    @lru_cache(None)
    def needed(j,y,t):
        p,h = 2*(m+r-t),2*(m-2*r+2*y)
        B = m-3*r+t-2
        answer = 0
        for low,A,w,z,fees in bank[j]:
            diff = low*N*N - A[0]*N*N - N*(A[1]*p + A[2]*h)
            diff -= A[3]*p*p + A[4]*h*p + A[5]*h*h
            diff -= B*(w[0]*(N-p-F(N,99))+w[1]*(p-h)+w[2]*h
                       +2*z[0]*(r-t)+2*z[1]*(t-y))
            diff -= 2*(t-y)*(fees[0]*(N-p)+fees[1]*(p-h)+fees[2]*h)
            if A[6]:
                answer = max(answer,ceil(diff/(96*A[6])))
            elif diff>0:
                return 10**9
        return answer

    mu = F(43,100)
    P = 3-6/(96*mu)
    a = 2/(P-F(17079,20000)+F(233,250)/(96*mu))
    c = 3-a*P
    U,V,Z,last = caps
    demand(last==0 and 2*a+c<5)
    W = [floor(a*((m-r-1)/(4*mu)+mu*N/4-m+2*r-2*u)+c*(r-u))
         for u in range(U+1)]
    result = []
    for t in range(Z+1):
        L = needed(3,0,t)
        for v in range(t,V+1):
            for u in range(U,v-1,-1):
                w6 = W[u]+5*(u-v)
                rem = w6+11*(v-t)-L
                if rem<0:break
                if needed(2,t,v)>w6 or needed(1,v,u)>W[u] or needed(0,u,u)>0:continue
                result.append([t,v,u,rem,L,max(0,v-t-rem),max(0,u-v-rem),
                               max(0,L+11*t-6*v-5*u)])
    return [r,m,len(result)]+[[min(s),max(s)] for s in zip(*result)]

all_rows = [check(*case) for case in read('frontera96.json')]
demand(all_rows==read('rigidez96.json'))
print('Verified pairs and histories:',sum(x[2]>0 for x in all_rows),sum(x[2] for x in all_rows))
