"""Count the order-16 profiles after the regular and heavy-vertex tests."""
from perfiles16 import T,cap,cost,covered

def require(x):
    if not x:raise ValueError('degree test')

for e in range(75,86):
    D=min(14,e-64)
    for j,limit in enumerate((5,8,D-1)):
        require(e-limit-j-3*(2-j)>=63 and 16+j+3*(2-j)+limit//2<=24)
    require(all(t*(D+2-t)>16 for t in range(4,D+1)))
    require(D*(D+1)+6*(15-D)>2*e)
for j,limit in enumerate((5,7,9)):
    require(74-limit-j-3*(2-j)>=63 and 16+j+3*(2-j)+limit//2<=24)
require(all(t*(11-t)>16-t for t in range(4,11)))
for a in range(2,7):
    for l in range(1,5):
        for internal in range(7):
            if 36+4*a+4*(6-l)+internal==74:
                require(max(36+4*a,36+4*(6-l))>=50)
left=[(r,e) for r in range(12,41)
      for e in range(max(T(16)+1+r,3*r),cap(16,r)+1)
      if e-3*r<53 and cost(16,e,r)>2*r and (r>12 or e==73)]
require(len(left)==127 and [p for p in left if p[0]==12]==[(12,73)])
print('PASS',len(left),sum(not covered(*p) for p in left),left[:2])
