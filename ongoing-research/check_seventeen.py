"""Exact numerical checks and optional replay for SEVENTEEN.md."""
from math import comb, isqrt
from pathlib import Path
import subprocess
import sys

if not __debug__: raise RuntimeError("Run with assertions enabled")
def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4

for n in range(30,42):
    C=min(11,2*n-52)
    assert T(n)-33-C>max(Q(4)+6,Q(5)+9)
def gap(n,f,k):
 p=(f-T(n)+33)//2
 L=17-p
 B=max([12*L]+[L*L+2*L-2*(L-m)*(m-3) for m in range(5,min(L,(n-1)//2)+1)])
 lhs=6*f*L-n*L*(n-1+2*p)
 return lhs**2-(n*B-9*L**2)*(n*(n-k)*f-4*f*f) if lhs>0 else 0

orders=range(30,42)
expected=[]
exception=[]
for n in orders:
    for f in range(T(n)-33,Q(1)-5):
        limit=n-(4*f+n-1)//n
        for k in range(1,limit+1):
            if gap(n,f,k)>0:
                exception.append((n,f,k))
                continue
            assert k<=4
            expected.append((17,n,f,k))
            if n==30:
                for a in range(1,n-k):
                    b=n-k-a
                    if a*b+k*k//4+min(a-1,b-1)*k>=f:
                        assert comb(a,3)+comb(b,3)<=5000
assert len(expected)==713 and len(exception)==50
assert min(gap(n,f,k) for n,f,k in exception)==32400
print('PASS 50 variance exclusions')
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

assert index(saved('pairs17'),'PASS',11,1,5)==expected
for line in saved("pairs17"):
    _,_,n,f,k,tries,cand,valid,leaves,filtered,packing=line.split()
    assert int(cand)>=int(valid) and int(leaves)>=int(filtered)>=int(packing)
print('PASS',len(expected),'degree-sum cases')
if '--replay' in sys.argv:
    assert [line for n in orders for f in range(T(n)-33,Q(1)-5) for line in replay("pairs17",n,f,17)]==saved('pairs17')
    print('PASS full replay')
