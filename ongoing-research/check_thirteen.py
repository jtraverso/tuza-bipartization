"""Check the coverage in THIRTEEN.md and optionally rerun every search."""
from itertools import permutations, product
import subprocess
import sys
from math import isqrt
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def canonical(masks,n):
    return (n,min(tuple(sorted(sum(1<<p[i] for i in range(n) if m>>i&1) for m in masks if m.bit_count()>=2)) for p in permutations(range(n))))
def shapes(n):
    masks=[z for z in range(1,1<<n) if z.bit_count()>=2]
    def gen(st,L):
        yield tuple(L)
        for j in range(st,len(masks)):
            z=masks[j]
            if any((z&m).bit_count()>1 for m in L):continue
            if any(z>>i&1 and sum(m>>i&1 for m in L)>=3 for i in range(n)):continue
            yield from gen(j+1,L+[z])
    return list(gen(0,[]))
def incidences(n):
    for v in shapes(n):
        if canonical(v,n)[1]!=v:continue
        yield sorted(v,key=lambda m:-m.bit_count())+[1<<i for i in range(n) for _ in range(3-sum((m>>i)&1 for m in v))]
patterns=[list(incidences(i)) for i in range(6)]
table=[(a,len(x),*x,5-a,len(y),*y) for a in (5,4,3) for x,y in product(patterns[a],patterns[5-a])]
data=''.join(' '.join(map(str,row))+'\n' for row in table)

if not __debug__: raise RuntimeError("Run with assertions enabled")
assert list(map(len,patterns)) == [1,1,2,5,16,56]
assert data == Path('five-mono.txt').read_text()
four = [(a,len(x),*x,4-a,len(y),*y) for a in (4,3,2) for x,y in product(patterns[a],patterns[4-a])]
assert sorted(tuple(map(int,row.split())) for row in Path("four.txt").read_text().splitlines()) == sorted(four)
assert len(four)==25 and len(table)==82

def T(n): return n*(n-1)//4
def Q(i): return (n-i)**2//4
for n in range(26,33):
    assert max(Q(4)+6,Q(5)+9) < T(n)-32
for n in range(33,41):
    def A(t): return 5*t*t+2*t*(n-5*t)
    for t in (0,1):
        assert A(t)+2*(n-5*t)-7+Q(5*t+7) < T(n)-25
    assert A(2)+Q(11)+1 < T(n)-25
    assert Q(2)+4-(T(n)-25)<=5<(n-10)//2
    assert Q(1)+1-(T(n)-25)<=18
    assert max(Q(3)+4,Q(4)+4,Q(6)+n+1)<T(n)-34
    z=n-5
    for a in range(z+1):
        b=z-a
        U=18-Q(5)+a*b
        if a>U: continue
        assert 2*(U-a)<=8 and b>2*(U-a)
        for D in range(2*(U-a)+1):
            assert 2*min(a,b)-U+D>isqrt(6*D)
for n in range(41,45):
    # T(n+4)-T(n)=2n+3, and Q_i(n+4)-Q_i(n)=2(n-i)+4.
    assert T(n)-25>=Q(2)+5 and Q(1)+1-(T(n)-25)<=16
    assert T(n)-30>Q(3)+6
print('PASS patterns and pentagon inequalities')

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

orders=[21,22,23,*range(26,33)]
expected=[]
for n in orders:
    for f in range(T(n)-25,Q(1)-5):
        limit=n-(4*f+n-1)//n
        assert limit<=(5 if n<=23 else 4)
        expected.extend((13,n,f,k) for k in range(1,limit+1))
assert index(saved('pairs13'),'PASS',11,1,5)==expected
assert index(saved('light13'),'ROW',9,1,3)==[(n,i) for n in range(18,24) for i in range(82 if n<20 else 25)]
print('PASS',len(expected),'degree-sum cases and',len(saved('light13')),'crossing cases')

if '--replay' in sys.argv:
    assert [line for n in range(18,24) for line in replay("light13",n)]==saved('light13')
    assert [line for n in orders for f in range(T(n)-25,Q(1)-5) for line in replay("pairs13",n,f,13)]==saved('pairs13')
    print('PASS full replay')
