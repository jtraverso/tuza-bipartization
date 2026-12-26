"""Check the eight reserve cases, the profile reduction, and optional full replay."""
from pathlib import Path
import subprocess
import sys

if not __debug__: raise RuntimeError("Run with assertions enabled")
shards={(51,7):4,(51,8):2,(52,7):2,(52,8):2,(53,7):2,(53,8):1,(54,7):1,(54,8):1}
rows=Path("reserve18.txt").read_text().splitlines()
keys=[]
totals={case:[0]*5 for case in shards}
for line in rows:
    record=line.split()
    assert record[0]=="PASS" and len(record)==11
    f,d,i,s,shapes,*counts=map(int,record[1:])
    assert shapes=={7:20622,8:2783}[d]
    assert min(counts)>=0 and 0<counts[0]<=shapes and counts[4]<=counts[3]
    keys.append((f,d,i,s))
    totals[f,d]=[a+b for a,b in zip(totals[f,d],counts)]
assert keys==[(f,d,i,s) for (f,d),s in shards.items() for i in range(s)]
for case,(eligible,nodes,pruned,leaves,risky) in totals.items():
    assert eligible<={7:20622,8:2783}[case[1]]
    print(*case,eligible,nodes,pruned,leaves,risky)
print("PASS eight cases in",len(keys),"parts")

def profiles(name):
    return [tuple(map(int,line.split())) for line in Path(name).read_text().splitlines()]
old=profiles("order18-twelve.txt")
assert len(old)==len(set(t[:2] for t in old))==55 and sum(len(t)-2 for t in old)==257
assert all(e-r>=77 and e-3*r<=52 for r,e,*_ in old)
new=[t for t in old if t[1]-3*t[0]<51]
assert new==profiles("order18-thirteen.txt")
assert len(new)==46 and sum(len(t)-2 for t in new)==206
assert min(t[0] for t in new)==14
assert {t[:2] for t in old if t not in new}=={
    (r,3*r+h) for r in range(13,18) for h in (51,52) if 3*r+h<=102}
print("PASS 55 -> 46 pairs, 257 -> 206 minimum-degree profiles")
if "--replay" in sys.argv:
    exe=Path("reserve18"+(".exe" if sys.platform=="win32" else "")).resolve()
    for key,line in zip(keys,rows):
        actual=subprocess.check_output([str(exe),*map(str,key)],text=True)
        assert actual.splitlines()==[line],key
    print("PASS full replay")
