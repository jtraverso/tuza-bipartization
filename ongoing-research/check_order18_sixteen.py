"""Two terminal orders and the minimum-degree multiplicity test at order 18."""
from pathlib import Path
import sys,os
from functools import lru_cache
if not __debug__: raise RuntimeError("Run with assertions enabled")
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess

from itertools import combinations
def check_obstruction():
    A=[int(x,16) for x in "1bf0 bf0 bf0 bf0 268f 270f 260f 241f 142f 147f bf0 140f 2b01 10f0".split()]
    E=[(i,j) for i,j in combinations(range(14),2) if A[i]>>j&1]
    assert len(E)==49 and min(row.bit_count() for row in A)==5
    assert all(A[i]&(1<<i)==0 and all(A[i]>>j&1==A[j]>>i&1 for j in range(14)) for i in range(14))
    assert min(sum(((S>>i)^(S>>j))&1==0 for i,j in E) for S in range(8192))==7
    cover={(4,7),(4,9),(5,8),(5,9),(6,9),(0,12)}
    assert all(any(e not in E or e in cover for e in combinations(t,2)) for t in combinations(range(14),3))
    packing=[(0,4,7),(1,4,9),(0,5,8),(2,5,9),(3,6,9),(0,11,12)]
    used={e for t in packing for e in combinations(t,2)}
    assert len(used)==18 and used<=set(E)
check_obstruction()

here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()
if len(sys.argv)==5:
    low,high,roots=map(lambda s:Path(s).resolve(),sys.argv[2:])
else:
    assert len(sys.argv)==2
os.chdir(root/'orden17')
sys.path[:0]=[str(Path.cwd()),str(root)]
for name in ("NOASSERT","EXTRA","NOGE"):
    os.environ.pop(name,None)
os.environ["FACTS"]="facts/p17"
os.environ["THM"]="17"
inputs=["reserve16.py","ventana20.py","testigos20.json"]
inputs+=["orden17/"+p for p in ["eng.py","eng2.py","ge.py","walkg.c","prof11.txt"]]
inputs+=[f"orden17/profd{i}.txt" for i in range(4,11)]
inputs+=[f"orden17/facts/p17.{i}" for i in range(13,17)]
def digest(path):
    return sha256(path.read_bytes().replace(b"\r\n",b"\n")).digest()
assert not Path("profd11.txt").exists() and not Path("facts/p17.17").exists()
assert sha256(b"".join(digest(root/p) for p in sorted(inputs))).hexdigest()==(
    "390ccb5729235d5f6d6999cf226bde0924550972dcb7d5c1de3e0e9b596a7d7a")
assert digest(here/'o18.15').hex()=='ebff5b7895d8b8cc564f670fb76e7053ed4069f401f5551e137ad930505fd880'
import eng2 as Q
for line in (here/'o18.15').read_text().splitlines():
    E,S,b,d=map(int,line.split())
    Q.FACTS.setdefault((15,E,d),[]).append((S,b))
assert digest(here/'reusable_leaves.c').hex()=='2480dbae5bd8d8832adfaaa854de40981ddf7490218cc95ee6f858f7de29625b'
assert digest(here/'order18-fifteen.15').hex()=='466cf6de867a4e54d6c7309cd6caabd0b1c0260a8467cd2b3e4cdb159f2fa086'
table=[tuple(map(int,l.split())) for l in (here/'order18-fifteen.15').read_text().splitlines()]
assert len(set(table))==len(table)==66
assert digest(here/'parent_cuts.c').hex()=='9278fefe5888cc4a25550ed2a86914507d304f7c8889376b66f97253ef76b54d'
assert digest(here/'order18-core.14').hex()=='abe81f86a2e4c5dace797cd5b4790f6ec4819ebcbeb78cc17d095db929924634'
assert digest(here/'order18-57.15').hex()=='1a3f775cb065b53c3f5315b50803cc6597069475e7eec0a5ec3b0bb40238aa29'
assert digest(here/'order18-60.15').hex()=='688a65d2009ed581223b514a03259e836bb25907fa9cd00b3a96f286edc103d2'

for E,S,b,d in table:
    Q.FACTS.setdefault((15,E,d),[]).append((S,b))
assert digest(here/'order18-exceptions.txt').hex()=='d0ee038453703d67f78decdd466c98fb71f95983fca8512f28fc1b6995eece52'
# Each first failure at a fixed edge count, minimum degree and cut cost is printed.
def audit_witness(witness):
    m,r,d,B=map(int,witness.split()[:4])
    A=[int(x,16) for x in witness.split()[4:]]
    assert len(A)==14 and all(0<=x<1<<14 for x in A)
    assert all(not (A[i]>>i&1) and all(A[i]>>j&1==A[j]>>i&1 for j in range(14)) for i in range(14))
    E=[(i,j) for i,j in combinations(range(14),2) if A[i]>>j&1]
    assert len(E)==m and min(x.bit_count() for x in A)==d
    assert min(sum(((S>>i)^(S>>j))&1==0 for i,j in E) for S in range(8192))==B
    ts=tuple(sum(1<<E.index(e) for e in combinations(t,2)) for t in combinations(range(14),3)
             if all(e in E for e in combinations(t,2)))
    @lru_cache(None)
    def pack(L):
        if not L:return 0
        return max(pack(L[1:]),1+pack(tuple(x for x in L if not x&L[0])))
    assert pack(ts)==r
    pack.cache_clear()

exceptions={}
excluded=set()
for line in (here/'order18-exceptions.txt').read_text().splitlines():
    batch,i,witness=line.split(' ',2)
    e,r,d,B=map(int,witness.split()[:4])
    assert batch=='core' and len(witness.split())==18
    exceptions.setdefault((batch,int(i)),[]).append(witness)
    audit_witness(witness)
    excluded.add((14,e,d))
assert excluded=={(14, 51, 5)}
jobs=[("core",14,128,96),("57",15,8,2),("60",15,16,1)]
for label,n,parts,count in jobs:
    path=here/f'order18-{label}.{n}'
    rows=[tuple(map(int,l.split())) for l in path.read_text().splitlines()]
    assert len(rows)==len(set(rows))==count
    for E,S,b,d in rows:
        if (n,E,d) in excluded: continue
        Q.FACTS.setdefault((n,E,d),[]).append((S,b))

# A child still has a vertex of degree at most delta if one minimum was left.
@lru_cache(None)
def decision(n,e,s,B,d):
 if n*d>2*e or e>n*(n-1)//2 or s<0 or Q.F1(n,e,s,d)<=B:return True
 if n==14:return False
 def can(k,lo,hi):
  g=min(s,Q.G2(n,e,k,d,e-B-1))
  for j in range(g,-1,-1):
   E=e-k-j;b=B-k//2-j+int(2*j==k and j%2==1)
   if all(decision(n-1,E,s-j,b,u) for u in range(max(0,lo-1-(j>0)),min(hi,2*E//(n-1))+1)):return True
  return False
 if can(d,d,n):return True
 ds=[k for k in range(d+1,n) if not can(k,d,d)]
 if not can(d,d,d) and feasible(ds+[d],n-2,2*e-2*d):return False
 if not can(d,d+1,n) and feasible(ds,n-1,2*e-d):return False
 return True
def feasible(ds,n,a):
 if a<0:return False
 lo=1
 for i in range(n):
  hi=0
  for d in ds:hi|=lo<<d
  lo=hi
 return (lo>>a)&1

before=[list(map(int,l.split())) for l in (here/'order18-fifteen.txt').read_text().splitlines()]
assert len(before)==40 and sum(len(row)-2 for row in before)==162
after=[]
for r,e,*ds in before:
    # Test all degrees for r=16. For larger r start with the previous list.
    degrees=range(2*e//18+1) if r==16 else ds
    left=[d for d in degrees if not decision(18,e,r,2*r,d)]
    if r==16:
        assert not left,(r,e,left)
        print("PASS",r,e,flush=True)
    if left:after.append([r,e,*left])
assert after==[list(map(int,l.split())) for l in (here/'order18-sixteen.txt').read_text().splitlines()]
print("Remaining pairs",len(after),"profiles",sum(len(row)-2 for row in after))

total=12005168
if len(sys.argv)==5:
    assert digest(roots).hex()=="5650c7c979fdffd8c0f99a2f2ee8775938ec2a3dd69aa65be1207936824fc5b3"
for label,n,parts,count in jobs:
    data=(here/f'order18-{label}-replay.txt').read_text().splitlines()[1:]
    assert len(data)==parts
    for i,line in enumerate(data):
        row=list(map(int,line.split()))
        assert len(row)==5+2*(n-9) and all(t>=0 for t in row)
        assert row[:3]==[i,(total+parts-1-i)//parts,total]
        rejected=exceptions.pop((label,i),[])
        assert row[3]>=len(rejected) and bool(row[3])==bool(rejected)
        assert row[5]==row[1] and row[-1]==0
        if len(sys.argv)==5:
            os.environ['NEED']=str(here/f'order18-{label}.{n}')
            with TemporaryDirectory() as tmp, roots.open('rb') as stream:
                bad=Path(tmp)/'exceptions'
                out=subprocess.check_output([str(low if n==14 else high),str(n),str(parts),str(i),'100000000',str(bad)],stdin=stream,text=True)
                assert bad.read_text().splitlines()==rejected and "TIMEOUT" not in out
                z=out.splitlines()[-1].split()
                assert z[0]==f'N={n}' and z[14]=='visits' and z[15+n-9]=='continued'
                assert row==[i,int(z[2]),int(z[4]),int(z[7]),int(z[13]),*map(int,z[15:15+n-9]),*map(int,z[16+n-9:])]
    print(label,"replayed" if len(sys.argv)==5 else "recorded",sum(int(l.split()[4]) for l in data),"extensions")
assert not exceptions
