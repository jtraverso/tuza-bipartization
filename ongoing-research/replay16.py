"""Optional full reconstruction on the supplied 15-vertex representatives. Requires GCC and 2 GB of temporary space."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from hashlib import sha256
import json

root=Path(__file__).resolve().parent
cores=root/'CORES.g6'
if sha256(cores.read_bytes()).hexdigest()!='c2c3998c9f80c7cf189e1c1b8587c603cce9cdf054d155b371eee7fc6a16f505':
    raise ValueError('input digest')
with TemporaryDirectory(dir=root) as tmp:
    tmp=Path(tmp)
    for compiler,source,exe in [('gcc','extend.c','generate'),('gcc','verify_domain.c','verify'),('g++','seis16.cpp','cut')]:
        run([compiler,'-O3',str(root/source),'-o',exe+'.exe'],cwd=tmp,check=True)
    run(['g++','-O3',str(root/'ocho15.cpp'),'-o','check15.exe'],cwd=tmp,check=True)
    with cores.open('rb') as src:run([str(tmp/'check15.exe')],stdin=src,check=True)
    args=['16','67',str(cores),'proof.bin','retained.g6']
    def measure(exe,tail):
        s=run([str(tmp/(exe+'.exe')),*args,*tail],cwd=tmp,capture_output=True,check=True)
        out=json.loads(s.stdout)
        print(exe,out,flush=True)
        if any(out[k]!=v for k,v in dict(cores=85577,core_pruning=2,extension_pruning=62451611,cuts=423730).items()):
            raise ValueError(exe)
        return out
    if measure('generate',['3000','70'])['unpaid']!=0:raise ValueError('generation')
    proof=measure('verify',['70'])
    if proof['retained']!=423730 or proof['below_gate']!=0:raise ValueError('domain')
    with (tmp/'retained.g6').open('rb') as f:
        run([str(tmp/'cut.exe')],stdin=f,check=True)
print('PASS: every retained extension has a cut of cost at most six.')
