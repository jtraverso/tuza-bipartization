"""Verify the bound for the 62-edge layer on all 432 disjoint slices."""
import ctypes as C
import hashlib, gzip, json, sys, os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

def batch(args):
    raw,k,N=args
    lib=C.CDLL(str(Path(__file__).with_name("extend62.dll" if os.name=="nt" else "extend62.so")))
    verify=lib.verify
    verify.argtypes=[C.c_char_p,C.c_int,C.c_int,C.c_int,C.POINTER(C.c_ulonglong)]
    c=(C.c_ulonglong*33)()
    width=1+(k*(k-1)//2+5)//6
    count=len(raw)//width
    if len(raw)!=count*width:raise ValueError("width")
    result=verify(raw,count,k,N,c)
    if result!=0 or c[k]!=count:raise ValueError((result,raw[(result-1)*width:result*width]))
    return list(c)

if __name__=='__main__':
    k,N,cores=map(int,sys.argv[1:4])
    if len(sys.argv)!=4:raise ValueError("expected 10 15 processes")
    stride=1
    if not (10<=k<=10 and k<=N<=15 and stride>0):raise ValueError()
    Path(__file__).with_name('extend62-record.txt').write_text('')
    start=perf_counter()
    file=Path(__file__).with_name('graph%d.g6'%k+('.gz' if k==10 else ''))
    data=file.read_bytes()
    if hashlib.sha256(data).hexdigest()!=json.loads(file.with_name('catalogue.json').read_text())[file.name]:raise ValueError("digest")
    records=(gzip.decompress(data) if k==10 else data).splitlines()
    if len(records)!=[1,1,2,4,11,34,156,1044,12346,274668,12005168][k]:raise ValueError("incomplete")
    width=1+(k*(k-1)//2+5)//6
    if any(len(x)!=width for x in records):raise ValueError("bad record")
    rows=records[::stride]
    del records
    parts=432
    jobs=[(b''.join(rows[j::parts]),k,N) for j in range(parts)]
    count=len(rows)
    del rows
    total=[0]*33
    with ProcessPoolExecutor(max_workers=cores) as pool:
        for j,s in enumerate(as_completed([pool.submit(batch,job) for job in jobs]),1):
            total=[v+w for v,w in zip(total,s.result())]
            if j%9==0 or j==1:
                with file.with_name('extend62-record.txt').open('a') as out:
                    print(j,parts,total[k],total[32],round(perf_counter()-start,1),file=out)
    if total[k]!=count:raise ValueError("coverage")
    with file.with_name('extend62-record.txt').open('a') as out:
        print('PASS',k,N,stride,total,file=out)
    print('PASS' if stride==1 else 'PILOT ONLY',k,N,stride,total,flush=True)
