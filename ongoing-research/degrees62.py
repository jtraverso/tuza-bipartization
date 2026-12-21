"""Arithmetic in the last case at twelve and the order-16 profile count."""
from perfiles16 import T,cap,cost

def require(ok):
    if not ok:raise ValueError('order-16 inequality')

def reserves():
    for j,d in enumerate([5,7,9]):
        yield 73-d-j-3*(2-j)-62
        yield 24-(16+j+3*(2-j)+d//2)
    yield 6*8-6+8-49
    for t in range(4,11):
        yield t*(12-t)-17
    yield 10*11+8*5-147
    yield 73-60-10-1
    for a in range(2,7):
        for low in range(1,5):
            if 66+4*a-4*low>=73:
                yield max(36+4*a,36+4*(6-low))-49

if __name__=='__main__':
    require(min(reserves())>=0)
    left=[(r,e) for r in range(13,41)
          for e in range(max(T(16)+1+r,3*r),cap(16,r)+1)
          if e-3*r<53 and cost(16,e,r)>2*r]
    require(len(left)==126 and left[0]==(13,74))
    print('PASS',len(left),left[:3])
