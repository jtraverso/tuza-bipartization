"""Arithmetic and evidence checks for TWELVE.md. Use --replay for the C++ runs."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Enable Python assertions.")

def lines(name):
    return Path(name).read_text(encoding="utf-8-sig").splitlines()

def replay(exe,*args):
    return subprocess.check_output([str(Path(exe+(".exe" if sys.platform=="win32" else "")).resolve()),*map(str,args)],text=True).splitlines()

def plan():
    for r0, orders in [(11,range(22,26)),(12,range(19,32)),(13,[24,25]),(14,[25])]:
        for n in orders:
            for f in range(n*(n-1)//4+1-2*r0,(n-1)**2//4-5):
                yield r0,n,f

# For cheap cuts, compare the lower crossing count against every pattern.
for n in range(18,40):
    T=n*(n-1)//4
    def Q(i):
        return (n-i)**2//4
    assert T-9>=Q(1)-5
    two=max(Q(3)+4,Q(4)+4,Q(6)+n+1)
    four=max(Q(4)+4,Q(5)+9,Q(4)+6)
    three=max(four,Q(3)+3)
    if n<=21:
        assert Q(0)-36<T-29
    if 22<=n<=25:
        h,f,p=[(92,104,6),(101,114,7),(111,125,7),(121,136,8)][n-22]
        assert (h,f)==(Q(4)+11,Q(2)+4) and h+2*p>=f>h+2*p-2
        assert Q(1)+1-f==(n-5)//2-1<=9 and four<h-4
        assert 20+4*(n-10)+Q(11)+1<f
        for t in (0,1):
            assert 5*t*t+2*t*(n-5*t)+2*(n-5*t)-7+Q(5*t+7)<f
        assert T-26>four and T-21>three and T-17>two
    if 22<=n<=31:
        assert T-28>max(Q(4)+4,Q(5)+9)
        assert T-28>Q(4)+6 or (n==22 and T-28==Q(4)+6==87)
    if 32<=n<=38:
        def A(t):
            return 5*t*t+2*t*(n-5*t)
        h=T-23
        for t in (0,1):
            assert A(t)+2*(n-5*t)-7+Q(5*t+7)<h
        assert A(2)+Q(11)+1<h
        assert Q(1)+1-h<=16 and Q(2)+4-h<=4
        assert h-9>two
        for a in range(n-4):
            b=n-5-a
            U=16-Q(5)+a*b
            if a<=U:
                assert 2*(U-a)<=6 and b>2*(U-a)
                assert 2*min(a,b)-U>6
for n in range(39,43):
    # Each difference increases on replacing n by n+4.
    T=n*(n-1)//4
    assert T-23>=(n-2)**2//4+5 and T-27>(n-3)**2//4+6
    assert (n-1)**2//4+1-(T-23)<=15
print("PASS contact inequalities and pentagon budgets")

def check_large(r,n,f,k):
    assert k==5 and 22<=n<=25 and r>=12
    q=n-k
    p=(f-(n*(n-1)//4+1-2*r))//2
    if p:
        assert (n,f,r,p)==(25,125,14,1) and 3*10>24+2*p
        return
    upper=max([12*r]+[r*r+2*r-2*(r-M)*(M-3) for M in range(5,(n-1)//2+1)])
    gap=6*r*f-n*r*(n-1)
    assert gap>0 and gap**2>(n*upper-9*r*r)*(n*q*f-4*f*f)

expected=[]
for r,n,f in plan():
    if r>=13:
        assert n*(n-1)//4+1-2*r-6>(n-4)**2//4+6
    if n<=21:
        assert (n-1)**2//4+n-3-f<49
    for k in range(2 if n<=21 else 1,n-(4*f+n-1)//n+1):
        if k>(5 if n<=21 else 4):
            check_large(r,n,f,k)
        else:
            expected.append((r,n,f,k))
print("PASS degree-sum and variance exclusions")

dense=lines("twelve-dense.txt")
assert len(dense)==15
for f,line in enumerate(dense[1:],53):
    j=(f-53)//2
    fields=line.split()
    assert fields[:5]==["PASS","18",str(f),str(2+2*j),str(12-j)]
    assert len(fields)==10 and min(map(int,fields[5:]))>=0
print("PASS 14 neighborhood comparisons")
pairs=lines("twelve-pairs.txt")
assert [tuple(map(int,l.split()[1:5])) for l in pairs]==expected
for line in pairs:
    fields=line.split()
    assert fields[0]=="PASS" and len(fields)==11
    tries,cand,valid,leaves,filtered,packing=map(int,fields[5:])
    assert tries>=0 and cand>=valid>=0 and leaves>=filtered>=packing>=0
light=lines("twelve-light.txt")
assert [l.split()[:3] for l in light]==[["ROW",str(n),str(i)] for n in range(18,22) for i in range(25)]
for line in light:
    assert len(line.split())==9 and min(map(int,line.split()[3:]))>=0
print("PASS",len(pairs),"degree-sum comparisons and",len(light),"light pattern records")

old=[tuple(map(int,line.split())) for line in lines("order18-eleven.txt")]
new=[t for t in old if t[1]-3*t[0]<53]
assert [" ".join(map(str,t)) for t in new]==lines("order18-twelve.txt")
assert [t[:2] for t in old if t not in new]==[(r,3*r+h) for r in range(12,17) for h in (53,54) if (r,h)!=(16,54)]
assert (len(new),sum(len(t)-2 for t in new))==(55,257)
print("PASS order 18, 55 remaining pairs and 257 minimum-degree profiles")

if sys.argv[1:]==["--replay"]:
    assert dense==replay("twelve_dense")
    assert light==[line for n in range(18,22) for line in replay("twelve_light",n)]
    assert pairs==[line for r,n,f in plan() for line in replay("max_pair",n,f,r)]
    print("PASS full C++ replay")
