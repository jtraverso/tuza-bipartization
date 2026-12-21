"""Check the arithmetic of the order-16 transfer from the capacity-ten test."""
from perfiles16 import T,cap,cost,covered

def require(x):
    if not x:raise ValueError('failed transfer')

for e in (71,72,73):
    require(e-e//8>=63 and 16+(e//8)//2<=20)
for e in range(72,86):
    cutoff=min(11,e-64)
    require(cutoff>=8 and e-63<=22)
    for d in range(e//8+1):
        if d>cutoff:
            require((d,e)==(9,72))
        elif d<=6:
            require(e-d-3>=63 and 16+3+d//2<=22)
        else:
            require(e-d-1>=63 and 16+1+d//2<=22)
pairs=[(r,e) for r in range(5,41)
       for e in range(max(T(16)+1+r,3*r),cap(16,r)+1)
       if e-3*r<53 and cost(16,e,r)>2*r]
left=[p for p in pairs if p[0]>=12 or p==(11,72)]
with_H15=[p for p in left if not covered(*p)]
require(len(pairs)==193 and len(left)==140 and min(left)==(11,72))
print('PASS',len(left),len(with_H15),min(left),min(with_H15))
