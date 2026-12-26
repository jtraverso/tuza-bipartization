"""Exact numerical checks and optional replay for FOURTEEN.md."""
from math import isqrt
from pathlib import Path
import subprocess
import sys

if not __debug__: raise RuntimeError("Run with assertions enabled")
def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4

for n in range(21,25):
    assert T(n)-9>=Q(1)-5  # preserved by n -> n+4
for n in range(26,37):
    C=7 if n==26 else 8
    assert T(n)-27-C>max(Q(4)+6,Q(5)+9)
for n in range(37,45):
    def A(t): return 5*t*t+2*t*(n-5*t)
    for t in (0,1):
        assert A(t)+2*(n-5*t)-7+Q(5*t+7)<T(n)-27
    assert A(2)+Q(11)+1<T(n)-27
    assert Q(2)+4-(T(n)-27)<=4<(n-10)//2
    assert Q(1)+1-(T(n)-27)<=19
    assert max(Q(3)+4,Q(6)+n+1)<T(n)-36
    z=n-5
    for a in range(z+1):
        b=z-a
        U=19-Q(5)+a*b
        if a>U: continue
        assert 2*(U-a)<=6 and b>2*(U-a)
        for D in range(2*(U-a)+1):
            assert 2*min(a,b)-U+D>isqrt(6*D)
for n in range(45,49):
    # Under n -> n+4, T grows by 2n+3, Q_i by 2(n-i)+4.
    assert T(n)-27>=Q(2)+5 and Q(1)+1-(T(n)-27)<=17
    assert T(n)-32>Q(3)+6
print('PASS contact and pentagon inequalities')

orders=[21,22,23,24,*range(26,37)]
expected=[]
exception=[]
for n in orders:
    for f in range(T(n)-27,Q(1)-5):
        limit=n-(4*f+n-1)//n
        for k in range(1,limit+1):
            if k<=(5 if n<=24 else 4):
                expected.append((14,n,f,k))
            else:
                exception.append((n,f,k))
assert exception==[(21,78,6),(22,88,6),(26,135,5),(26,136,5),(27,148,5)]
assert 15*78-15*156+56*21==6<9*2
assert 78//8==9 and 9*8+12*7==156 and 3*7>20
assert 16*88*22==4*88**2 and 3*8>21
for (n,f,k),gap in zip(exception[2:],[2487160,4551248,5672592]):
    B=max([168]+[224-2*(14-m)*(m-3) for m in range(5,(n-1)//2+1)])
    lhs=84*f-14*n*(n-1)
    assert lhs>0 and lhs**2-(n*B-42**2)*(n*(n-k)*f-4*f*f)==gap
print('PASS five exceptional remainder cases')


def saved(name):
    return Path(name+".txt").read_text().splitlines()
def replay(name,*args):
    exe=Path(name+(".exe" if sys.platform=="win32" else "")).resolve()
    return subprocess.check_output([str(exe),*map(str,args)],text=True).splitlines()
def index(rows,head,fields,start,end):
    keys=[]
    for line in rows:
        z=line.split()
        assert len(z)==fields and z[0]==head and all(t.isdecimal() for t in z[1:])
        keys.append(tuple(map(int,z[start:end])))
    return keys

assert index(saved('pairs14'),'PASS',11,1,5)==expected
for line in saved("pairs14"):
    _,_,n,f,k,tries,cand,valid,leaves,filtered,packing=line.split()
    assert int(cand)>=int(valid) and int(leaves)>=int(filtered)>=int(packing)
    if int(n)>32: assert int(valid)==0
assert len(expected)==782 and sum(n<=24 for _,n,_,_ in expected)==268
assert index(saved('light14'),'ROW',9,1,3)==[(n,i) for n in range(21,25) for i in range(25)]
counts=[list(map(int,line.split()[3:])) for line in saved("light14")]
assert all(nodes>=matrices>=rich>=ok and complete>=tests
           for nodes,matrices,rich,ok,complete,tests in counts)
assert [sum(row[i] for row in counts) for i in (1,4,5)]==[654686714,968,11]
print('PASS',len(expected),'degree-sum cases and 100 crossing cases')
if '--replay' in sys.argv:
    assert [line for n in range(21,25) for line in replay("light14",n)]==saved('light14')
    assert [line for n in orders for f in range(T(n)-27,Q(1)-5) for line in replay("pairs14",n,f,14)]==saved('pairs14')
    print('PASS full replay')
