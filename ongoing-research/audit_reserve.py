"""Compare the C table to a separate enumeration of all continuations to 13."""
import ctypes as C
from itertools import product,groupby
from math import comb
from pathlib import Path
import os
from reserve16 import boundary, require

def gain(h,t,k):
    # h vertices precede a run of k vertices with t old neighbors each.
    if k == 1:
        return 0
    if k == 2:
        return int(2*t > h)
    require(k == 3)
    # A triangle always fits. Hall gives the other two alternatives.
    common = max(0,2*t-h)
    union = max(0,(3*t-h+1)//2)
    hall = min(3,1+common,union)
    return max(1, hall, 2 if common >= 2 else 0, 3 if common >= 3 else 0)

def independent(m,e,rows):
    # Allow all remaining degree tuples, then enforce each necessary bound.
    req = [[0]*(e+1) for _ in range(m+1)]
    for seq in product(*(range(i+1) for i in range(m,13))):
        if any(seq[i]>seq[i-1]+1 for i in range(1,len(seq))):
            continue
        if any(d*(m+i-1)>2*(e+sum(seq[:i])) for i,d in enumerate(seq)):
            continue
        h = m
        extra = 0
        for _,group in groupby(range(len(seq)),key=lambda i:seq[i]-i):
            indices = list(group)
            extra += gain(h,seq[indices[0]],len(indices))
            h += len(indices)
        L = sum(d//2 for d in seq)
        for s,B in rows.get(e+sum(seq),[]):
            b = max(0,B+1-L)
            if b <= e:
                req[seq[0]][b] = max(req[seq[0]][b],s+1-extra)
    for d,row in enumerate(req):
        for b in range(e+1):
            if b:row[b] = max(row[b],row[b-1])
            if d:row[b] = max(row[b],req[d-1][b])
    return req

if __name__ == "__main__":
    rows = {}
    for E,s,B in boundary():
        rows.setdefault(E,[]).append((s,B))
    lib = C.CDLL(str(Path(__file__).with_name("audit_reserve.dll" if os.name=="nt" else "audit_reserve.so")))
    lib.forecasts.restype = C.POINTER(C.c_ubyte)
    cells = lib.forecasts()
    count = 0
    for m in (10,11,12):
        for e in range(comb(m,2)+1):
            for d,row in enumerate(independent(m,e,rows)):
                for b,w in enumerate(row):
                    # The table is indexed by m, upper degree bound, e, b.
                    pos = ((m*17+d)*128+e)*128+b
                    if cells[pos] != w:
                        raise ValueError((m,d,e,b,cells[pos],w))
                    count += 1
    print("PASS",count,"forecast entries")
