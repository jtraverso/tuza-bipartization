"""Exact numerical checks and optional replay for SIXTEEN.md."""
from math import comb, isqrt
from pathlib import Path
import subprocess
import sys

if not __debug__: raise RuntimeError("Run with assertions enabled")
def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4

for n in range(28,39):
    C=min(10,2*n-49)
    assert T(n)-31-C>max(Q(4)+6,Q(5)+9)
def gap(n,f,k):
 p=(f-T(n)+31)//2
 L=16-p
 B=max([12*L]+[L*L+2*L-2*(L-m)*(m-3) for m in range(5,min(L,(n-1)//2)+1)])
 lhs=6*f*L-n*L*(n-1+2*p)
 return lhs**2-(n*B-9*L**2)*(n*(n-k)*f-4*f*f) if lhs>0 else 0

orders=range(25,39)
expected=[]
exception=[]
for n in orders:
    for f in range(T(n)-31,Q(1)-5):
        limit=n-(4*f+n-1)//n
        for k in range(1,limit+1):
            if gap(n,f,k)>0:
                exception.append((n,f,k))
                continue
            assert k<=(5 if n<=29 else 4)
            expected.append((16,n,f,k))
            if n<=29:
                for a in range(1,n-k):
                    b=n-k-a
                    if a*b+k*k//4+min(a-1,b-1)*k>=f:
                        assert comb(a,3)+comb(b,3)<=5000
assert len(expected)==852 and len(exception)==40
assert min(gap(n,f,k) for n,f,k in exception)==14136
print('PASS 40 variance exclusions')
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

assert index(saved('pairs16'),'PASS',11,1,5)==expected
for line in saved("pairs16"):
    _,_,n,f,k,tries,cand,valid,leaves,filtered,packing=line.split()
    assert int(cand)>=int(valid) and int(leaves)>=int(filtered)>=int(packing)
assert index(saved('light16'),'ROW',9,1,3)==[(n,i) for n in range(25,28) for i in range(25)]
counts=[list(map(int,line.split()[3:])) for line in saved("light16")]
assert all(nodes>=matrices>=rich>=ok and complete>=tests
           for nodes,matrices,rich,ok,complete,tests in counts)
assert [sum(row[i] for row in counts) for i in (1,4,5)]==[437837,0,0]
print('PASS',len(expected),'degree-sum cases and 75 crossing cases')
if '--replay' in sys.argv:
    assert [line for n in range(25,28) for line in replay("light16",n)]==saved('light16')
    assert [line for n in orders for f in range(T(n)-31,Q(1)-5) for line in replay("pairs16",n,f,16)]==saved('pairs16')
    print('PASS full replay')
