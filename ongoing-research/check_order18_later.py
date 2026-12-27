"""Extend the order-18 transfer. The final section is an implication only."""
from pathlib import Path
from hashlib import sha256
import os, sys, subprocess
from tempfile import TemporaryDirectory
if not __debug__: raise RuntimeError("Run with assertions enabled")
# The first checker consumes the same arguments, including optional replay.
import check_order18_sixteen as prior
from check_order18_sixteen import here, digest, audit_witness, Q, decision

def load(name,expected):
    path=here/name
    assert digest(path).hex()==expected
    return path.read_text().splitlines()

def register(n,lines,excluded):
    rows=[tuple(map(int,l.split())) for l in lines]
    assert len(rows)==len(set(rows))
    for e,s,b,d in rows:
        if (n,e,d) not in excluded:
            Q.FACTS.setdefault((n,e,d),[]).append((s,b))

def transfer(before):
    Q.F.cache_clear()
    Q.F1.cache_clear()
    decision.cache_clear()
    after=[]
    for r,e,*ds in before:
        left=[d for d in ds if not decision(18,e,r,2*r,d)]
        if left:after.append([r,e,*left])
    return after

exceptions={}
excluded=set()
for line in load("order18-later-exceptions.txt","a44cb9983cfcad74501cd026640169caf8e477806bb4db0eb50c9baa5d9dafde"):
    label,i,witness=line.split(" ",2)
    assert label=="later"
    audit_witness(witness)
    e,_,d,_=map(int,witness.split()[:4])
    excluded.add((14,e,d))
    exceptions.setdefault((label,int(i)),[]).append(witness)
assert excluded=={(14,50,5)}
for label,n,parts,count,key in [
    ("later",14,64,25,"a09eb3d5d4dba1e3a0248d476138abceaeedbdb20cc686152d7199c6abd6a5f7"),
]:
    name=f"order18-{label}.{n}"
    rows=load(name,key)
    assert len(rows)==count
    data=(here/f"order18-{label}-replay.txt").read_text().splitlines()[1:]
    assert len(data)==parts
    total=prior.total
    for i,line in enumerate(data):
        row=list(map(int,line.split()))
        assert len(row)==5+2*(n-9) and all(t>=0 for t in row)
        assert row[:3]==[i,(total+parts-1-i)//parts,total]
        rejected=exceptions.pop((label,i),[])
        assert row[3]>=len(rejected) and bool(row[3])==bool(rejected)
        assert row[5]==row[1] and row[-1]==0
        if len(sys.argv)==5:
            os.environ["NEED"]=str(here/name)
            with TemporaryDirectory() as tmp, prior.roots.open("rb") as stream:
                bad=Path(tmp)/"exceptions"
                out=subprocess.check_output([str(prior.low if n==14 else prior.high),str(n),str(parts),str(i),"100000000",str(bad)],stdin=stream,text=True)
                assert bad.read_text().splitlines()==rejected and "TIMEOUT" not in out
                z=out.splitlines()[-1].split()
                assert z[0]==f"N={n}" and z[14]=="visits" and z[15+n-9]=="continued"
                assert row==[i,int(z[2]),int(z[4]),int(z[7]),int(z[13]),*map(int,z[15:15+n-9]),*map(int,z[16+n-9:])]
    print(label,"replayed" if len(sys.argv)==5 else "recorded",sum(int(l.split()[4]) for l in data),"extensions")
    register(n,rows,excluded)
assert not exceptions
after=transfer(prior.after)
assert after==[list(map(int,l.split())) for l in (here/"order18-later.txt").read_text().splitlines()]
print("Remaining pairs",len(after),"profiles",sum(len(row)-2 for row in after),flush=True)

# This optional test establishes sufficiency, never the truth of the proposed bounds.
if os.environ.get("TUZA_CHECK_PLAN")=="1":
    stage15=load("order18-proposed.15","6717e2203164307e6c508041ad806096054aa541cb99482cb78f2705a32c714d")
    assert len(stage15)==4
    register(15,stage15,set())
    open_rows=load("order18-stages.14","d99a7fb39eaeb25bbcffc79337811d577f3f0f78610e15c2a96c5bec5867f7fa")
    assert len(open_rows)==139
    assert sorted(open_rows)==sorted((here/"order18-proposed.14").read_text().splitlines())
    for k,pairs,profiles in [(0,25,70),(42,19,43),(81,7,16),(106,3,7),(108,1,3),(139,0,0)]:
        if k:register(14,open_rows[prev:k],set())
        prev=k
        candidates=transfer(after)
        assert (len(candidates),sum(len(l)-2 for l in candidates))==(pairs,profiles)
        print("Conditional on 4 order-15 bounds and",k,"order-14 bounds:",pairs,profiles,flush=True)
    print("Conditional only: the proposed inequalities would suffice. They remain unverified.")
