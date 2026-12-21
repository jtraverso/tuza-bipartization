"""Counts with and without the historical capacity-six input."""
from perfiles16 import T,cap,cost,covered

def transfer(r,e,d,j):
    k=r-8-j
    return 0<=j<=r-8 and e-d-j-3*k>=61 and 12+j+3*k+d//2<=2*r

def check(ok):
    if not ok:raise ValueError('reservation')

for s in (5,6,7):
    for e in range(61+s,53+3*s):
        check(e-e//8>=53+s and (e//8)//2<=4)
for e in range(69,77):
    check(all(transfer(8,e,d,0) for d in range(e//8+1)))
for e in range(70,80):
    check(e//8<=min(9,e-62))
    check(all(transfer(9,e,d,1) for d in range(2,min(9,e-62)+1)))
    check(all(transfer(9,e,d,0) for d in range(7)))
    check(e-63<=18)
for e in range(74,83):
    check(all(transfer(10,e,d,0) for d in range(6)))
    check(all(transfer(10,e,d,1) for d in range(2,10)))
    check(all(transfer(10,e,d,2) for d in range(10,e//8+1)))

a=[(r,e) for r in range(5,41) for e in range(max(T(16)+1+r,3*r),cap(16,r)+1)
   if e-3*r<53 and cost(16,e,r)>2*r]
b=[(r,e) for r,e in a if r>=10 and not (r==10 and e>=74)]
c=[x for x in b if not covered(*x)]
check((len(a),len(b),len(c))==(193,154,151))
print('PASS',len(a),len(b),len(c),[e for r,e in c if r==10])
