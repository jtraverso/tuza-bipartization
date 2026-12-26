"""Transfer selected certificates to smaller orders. See RESERVE-CHAIN.md."""
import gzip
import json
import sys
from pathlib import Path
import numpy as np

base = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(base))
n = 59
sys.argv[1] = str(n)
import verify_linked as v

with gzip.open(base / 'order60.json.gz', 'rt') as archive:
    records, _, _ = json.load(archive)

SELECT = [1,2,8,20,26,33,38,47,48,50,60,65,76,77,82,87,98,99,97,107,187,75,78,
          4,5,6,7,13,16,23,29,30,32,34,35,42,44,43,51,56,55,59,61]
# A uniform increase in the sum of the three side prices, before rounding.
ADJUST = {26:8359, 38:23964424, 5:69079555, 6:324872728, 34:421269605, 56:235231977}

def projection(rows):
    # For each (r,m,v), keep the largest charge over u. The charge
    # at stage 3 adds 11(v-t). A smaller deficiency always helps feasibility.
    a = []
    for r,m,U,V,T,*_ in rows:
        v.require(0 <= T <= V <= U <= r,"caps")
        deficiency = v.lack(r,m)
        widths = [v.classes(n, r+m-i, r, r+m) for i in range(V+1)]
        W = v.witnesses(r,m)
        limit = np.array([W(i) for i in range(U+1)], np.int64)
        if v.sharper:
            limit = np.minimum(limit,v.sharper(widths[0],r,m,U))
        cap = np.maximum.accumulate((limit+5*np.arange(U+1))[::-1])[::-1]
        floor = np.minimum.accumulate((np.array([deficiency(i) for i in range(U+1)],np.int64)+np.arange(U+1))[::-1])[::-1]
        a.extend((r,m,b,min(b,T),widths[b],int(cap[b])-5*b,int(floor[b])-b,U-b+1) for b in range(V+1))
    r,m,b,T,width,L,G,count = np.array(a,np.int64).T
    origin = np.repeat(np.arange(len(a)), T+1)
    t = np.arange(len(origin))-np.repeat(np.cumsum(T)-T+np.arange(len(a)),T+1)
    width_t = width[origin-b[origin]+t]
    return r[origin],m[origin],b[origin],t,width[origin],width_t,L[origin],G[origin],count[origin]


def eliminate(data, stage, cert):
    r,m,b,t,wb,wt,L,G,count = data
    y,k,W,width = (t,b,L,wb) if stage==2 else (0*t,t,L+11*(b-t),wt)
    # Exact outward rounding as in Certificate.excluded.
    cost = np.zeros_like(r)
    for a,z,x in zip(cert.up[0],cert.down[0],v.features(r,m,y,k,W,G if stage==2 else G+b-t),strict=True):
        v.require(np.max(abs(x)) < 8*n**4, "feature")
        if a or z:
            cost += np.maximum(a*x,z*x)
    B = m-3*r+k-2
    start = int(B.min())
    low = np.array([cert.low((j,)) for j in range(start,int(B.max())+1)],np.int64)
    return (width <= cert.width) & (low[B-start] > cost)


def run():
    rows = v.window()
    data = projection(rows)
    print("window",n,len(rows),len(data[0]),int(data[-1].sum()),flush=True)
    initial = int(data[-1].sum())
    for i in SELECT:
        stage,width,rec = records[i]
        v.require(stage in (2,3), "stage")
        increment = (ADJUST.get(i,0)+2)//3
        rec[1][:-3] = [a+increment for a in rec[1][:-3]]
        row = v.evaluate(width, [0]*34, rec, stage)
        cert = v.Certificate(width, [(stage,row)])
        mask = eliminate(data,stage,cert)
        data = tuple(a[~mask] for a in data)
        left = set(zip(data[0],data[1]))
        print(i,increment,'profiles',len(rows)-len(left),'histories',initial-int(data[-1].sum()),flush=True)
    for m in sorted(set(z[1] for z in rows)):
        removed = [r for r,j,*_ in rows if m==j and (r,m) not in left]
        spans = []
        for r in sorted(removed):
            if spans and spans[-1][1]+1==r:
                spans[-1][1]=r
            else:
                spans.append([r,r])
        print("m",m,"excluded r (inclusive)",spans)
    print("retained",len(left),int(data[-1].sum()))


if __name__ == "__main__":
    run()
