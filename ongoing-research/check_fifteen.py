"""Exact numerical checks and optional replay for FIFTEEN.md."""
from math import comb, isqrt
from pathlib import Path
import subprocess
import sys

if not __debug__: raise RuntimeError("Run with assertions enabled")
def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4

for n in range(27,40):
    C=7 if n==27 else 9
    assert T(n)-29-C>max(Q(4)+6,Q(5)+9)
for n in range(40,53):
    def A(t): return 5*t*t+2*t*(n-5*t)
    for t in (0,1):
        assert A(t)+2*(n-5*t)-7+Q(5*t+7)<T(n)-29
    assert A(2)+Q(11)+1<T(n)-29
    assert Q(2)+4-(T(n)-29)<=4<(n-10)//2
    assert Q(1)+1-(T(n)-29)<=20
    assert max(Q(3)+4,Q(6)+n+1)<T(n)-38
    z=n-5
    for a in range(z+1):
        b=z-a
        U=20-Q(5)+a*b
        if a>U: continue
        assert 2*(U-a)<=6 and b>2*(U-a)
        for D in range(2*(U-a)+1):
            assert 2*min(a,b)-U+D>isqrt(6*D)
for n in range(53,57):
    # Under n -> n+4, T grows by 2n+3, Q_i by 2(n-i)+4.
    assert T(n)-29>=Q(2)+5 and Q(1)+1-(T(n)-29)<=17
    assert T(n)-34>Q(3)+6
print('PASS contact and pentagon inequalities')

orders=range(23,40)
expected=[]
exception=[]
for n in orders:
    for f in range(T(n)-29,Q(1)-5):
        limit=n-(4*f+n-1)//n
        for k in range(1,limit+1):
            if k<=(5 if n<=26 else 4) and (n,f,k) not in {
                (24,114,5),(25,124,5),(25,125,5),(26,134,5),(26,136,5)}:
                expected.append((15,n,f,k))
            else:
                exception.append((n,f,k))
assert len(expected)==947 and sum(n<=26 for _,n,_,_ in expected)==281
assert len(exception)==12
# Capacity of the same-neighborhood triple array.
for _,n,f,k in expected:
    if n>26: continue
    for a in range(1,n-k):
        b=n-k-a
        if a*b+k*k//4+min(a-1,b-1)*k>=f:
            assert comb(a,3)+comb(b,3)<=1540
for n,f,k in exception:
    p=(f-T(n)+29)//2
    L=15-p
    B=max([12*L]+[L*L+2*L-2*(L-m)*(m-3) for m in range(5,min(L,(n-1)//2)+1)])
    lhs=6*f*L-n*L*(n-1+2*p)
    assert lhs>0 and lhs**2-(n*B-9*L**2)*(n*(n-k)*f-4*f*f)>=219024
print("PASS twelve variance exclusions")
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

assert index(saved('pairs15'),'PASS',11,1,5)==expected
for line in saved("pairs15"):
    _,_,n,f,k,tries,cand,valid,leaves,filtered,packing=line.split()
    assert int(cand)>=int(valid) and int(leaves)>=int(filtered)>=int(packing)
assert index(saved('light15'),'ROW',9,1,3)==[(n,i) for n in range(23,27) for i in range(25)]
counts=[list(map(int,line.split()[3:])) for line in saved("light15")]
assert all(nodes>=matrices>=rich>=ok and complete>=tests
           for nodes,matrices,rich,ok,complete,tests in counts)
assert [sum(row[i] for row in counts) for i in (1,4,5)]==[73593604,63,0]
print('PASS',len(expected),'degree-sum cases and 100 crossing cases')
if '--replay' in sys.argv:
    assert [line for n in range(23,27) for line in replay("light15",n)]==saved('light15')
    assert [line for n in orders for f in range(T(n)-29,Q(1)-5) for line in replay("pairs15",n,f,15)]==saved('pairs15')
    print('PASS full replay')

if '--joint' in sys.argv:
    assert "PASS 15 23 99 5 57454943 63537162 24237 610128 138989 3" in saved('pairs15')
    assert replay('joint15',23,99,15,5)==["PASS 15 23 99 5 57454943 63537162 24237 600656 138533 3"]
    print('PASS shared deletion costs at (23,99,5)')
