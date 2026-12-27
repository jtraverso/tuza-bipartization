"""Test the proposed auxiliary bounds. A partial run proves no new bound."""
import os
from pathlib import Path
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from threading import Event

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
binary,roots,output=map(lambda p:Path(p).resolve(),sys.argv[1:4])
workers=int(sys.argv[4])
n=int(sys.argv[5])
assert n in (14,15)
table=Path(__file__).resolve().with_name(f"order18-proposed.{n}")
assert sha256(table.read_bytes().replace(b"\r\n",b"\n")).hexdigest()==(
    "5c3bd18faf341abb4ae7abc00df8596230d110659d37cb140b7ab908d30800c3" if n==14 else
    "6717e2203164307e6c508041ad806096054aa541cb99482cb78f2705a32c714d")
assert sha256(roots.read_bytes().replace(b"\r\n",b"\n")).hexdigest()=="5650c7c979fdffd8c0f99a2f2ee8775938ec2a3dd69aa65be1207936824fc5b3"
output.mkdir(exist_ok=True)
parts,total=(1024 if n==14 else 16),12005168
stop=Event()

def run(i):
    if stop.is_set():return
    stem=output/(f"part-{i:04d}" if n==14 else f"order15-{i:04d}")
    bad,log,counts=(stem.with_suffix(s) for s in (".bad",".log",".txt"))
    if counts.exists():
        assert bad.read_bytes()==b""
        row=list(map(int,counts.read_text().split()))
        assert len(row)==5+2*(n-9) and row[:4]==[i,(total+parts-1-i)//parts,total,0]
        assert row[5]==row[1] and row[-1]==0
        return
    assert not bad.exists() or not bad.stat().st_size
    with roots.open("rb") as src, log.open("wb") as dst:
        job=subprocess.run([str(binary),str(n),str(parts),str(i),"100000000",str(bad)],
            stdin=src,stdout=dst,env={**os.environ,"NEED":str(table)},
            creationflags=getattr(subprocess,"BELOW_NORMAL_PRIORITY_CLASS",0))
    if job.returncode or bad.stat().st_size:
        stop.set()
        print("Inspect",i,job.returncode,bad,flush=True)
        return
    out=log.read_text()
    assert "TIMEOUT" not in out
    z=out.splitlines()[-1].split()
    assert z[0]==f"N={n}" and z[14]=="visits" and z[n+6]=="continued"
    row=[i,int(z[2]),int(z[4]),int(z[7]),int(z[13]),*map(int,z[15:n+6]),*map(int,z[n+7:])]
    assert len(row)==5+2*(n-9)
    assert row[:4]==[i,(total+parts-1-i)//parts,total,0] and row[5]==row[1] and row[-1]==0
    tmp=stem.with_suffix(".tmp")
    tmp.write_text(" ".join(map(str,row))+"\n")
    tmp.replace(counts)
    print("Checked",i,row[4],flush=True)

with ThreadPoolExecutor(workers) as pool:
    list(pool.map(run,range(parts)))
if stop.is_set():sys.exit(1)
print("Complete",parts,"parts")
