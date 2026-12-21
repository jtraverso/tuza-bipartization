"""Profiles remaining under the stated historical catalogue hypothesis."""
from ventana20 import T, cap, cost

def covered(r,e):
    if r==5 and e>=66:return True
    if r==7 and e in (68,69):return True
    return 6<=r<=12 and e>=67+3*(r-6)

if __name__=='__main__':
    a=[(r,e) for r in range(5,41) for e in range(max(T(16)+1+r,3*r),cap(16,r)+1)
       if e-3*r<53 and cost(16,e,r)>2*r]
    b=[x for x in a if not covered(*x)]
    print(len(a),len(b),min(b),max(b),[e for r,e in b if r==8])
    if len(a)!=193 or len(b)!=166 or min(b)!=(8,69):raise ValueError('domain')
