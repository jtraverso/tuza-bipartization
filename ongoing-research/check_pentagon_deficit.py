"""Exact numerical checks for PENTAGON-DEFICIT.md."""
from math import isqrt

if not __debug__: raise RuntimeError("Run with assertions enabled")
def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4

def deficit(n):
    return 3+sum(n>=m for m in (42,44,46,50,54,56))

# At 56 and 57 the last line of the table propagates by n -> n+2.
for n in range(39,58):
    d=deficit(n)
    H=Q(2)-d
    assert H<=T(n)-31
    z=n-5
    W=z//2+3+d
    assert W==Q(1)+1-H
    def A(i):return 5*i*i+2*i*(n-5*i)
    for i in (0,1):
        assert A(i)+2*(n-5*i)-7+Q(5*i+7)<H
    assert A(2)+Q(11)+1<H
    assert z//2>6+2*d
    assert 4+d<(n-10)//2 and 2*(z-W)>max(6,3+d) and z//2-4-d>=2
    C=max(5+isqrt(W),3+isqrt(6*(3*(3+d)//2)),2*((6+(4+d)//2)//2)+1)
    assert C<=13
    assert H-C>max(Q(3)+4,Q(6)+n+1)
    if n==56: assert H==720 and T(n)-H==50
print("PASS contact bounds and pentagon thresholds")
