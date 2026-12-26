"""Order-18 transfer with reusable witnesses and the fourteen-triangle table."""
from pathlib import Path
import sys,os
from functools import lru_cache
if not __debug__: raise RuntimeError("Run with assertions enabled")
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess

here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()
if len(sys.argv)==4:
    exe,roots=map(lambda s:Path(s).resolve(),sys.argv[2:])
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
@lru_cache(None)
def transfer(n,e,s,B,d):
    if n*d>2*e or e>n*(n-1)//2 or s<0:return True
    if n<=17 and e-s>n*(n-1)//4 and B>=2*s:return True
    if n==15 and any(e==E and d==D and s<=S and B>=b for E,S,b,D in table):return True
    if Q.F1(n,e,s,d)<=B:return True
    if n==15:return False
    j=min(s,Q.G2(n,e,d,d,e-B-1))
    E=e-d-j
    b=B-d//2-j+int(2*j==d and j%2==1)
    return all(transfer(n-1,E,s-j,b,u) for u in range(max(0,d-1-(j>0)),2*E//(n-1)+1))
for e in range(92,96):
    assert all(transfer(18,e,15,30,d) for d in range(2*e//18+1))
    print("PASS transfer at (18,15,%d) for all minimum degrees"%e)
before=(here/'order18-fourteen.txt').read_text().splitlines()
after=(here/'order18-fifteen.txt').read_text().splitlines()
assert [s.split()[:2] for s in before[:4]]==[['15',str(e)] for e in range(92,96)]
assert after==before[4:] and len(after)==40 and sum(len(s.split())-2 for s in after)==162
assert all(int(s.split()[0])>=16 for s in after)
# The replay records omit elapsed times and keep all integer counts.
total=12005168
if len(sys.argv)==4:
    assert digest(roots).hex()=="5650c7c979fdffd8c0f99a2f2ee8775938ec2a3dd69aa65be1207936824fc5b3"
    os.environ["NEED"]=str(here/"order18-fifteen.15")
def replay(i):
    with TemporaryDirectory() as tmp, roots.open("rb") as f:
        bad=Path(tmp)/"exceptions"
        out=subprocess.check_output([str(exe),"15","32",str(i),"100000000",str(bad)],stdin=f,text=True)
        assert not bad.read_bytes() and "TIMEOUT" not in out
        z=out.splitlines()[-1].split()
        assert z[0]=="N=15" and int(z[4])==total and int(z[7])==0
        return [i,int(z[2]),int(z[4]),int(z[7]),int(z[13]),*map(int,z[15:21]),*map(int,z[22:28])]
records=(here/"order18-fifteen-replay.txt").read_text().splitlines()[1:]
assert len(records)==32
for i,line in enumerate(records):
    row=list(map(int,line.split()))
    assert len(row)==17 and row[:4]==[i,(total+31-i)//32,total,0]
    assert row[5]==row[1] and row[-1]==0 and all(v>=0 for v in row)
    if len(sys.argv)==4:
        assert row==replay(i)
print("PASS transfer and",len(table),"table entries,", "replayed" if len(sys.argv)==4 else "recorded",total,"roots,",sum(int(l.split()[4]) for l in records),"extensions")
