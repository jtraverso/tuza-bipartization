"""Run with Python 3 after compiling Lift.cs. Optionally fetch the ANU data."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from urllib.request import urlopen

here=Path(__file__).resolve().parent
hashes=json.loads((here/'catalogue.json').read_text())
for filename,digest in hashes.items():
    path=here/filename
    if not path.exists() and '--fetch' in sys.argv:
        with urlopen('https://users.cecs.anu.edu.au/~bdm/data/'+filename,timeout=120) as stream:
            raw=stream.read()
        if hashlib.sha256(raw).hexdigest()!=digest:
            raise ValueError(filename)
        with path.open('xb') as output:
            output.write(raw)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError(filename)
print('Verified',len(hashes),'catalogue hashes',flush=True)
if '--hashes' in sys.argv:
    sys.exit(0)
for n in range(2,14):
    k=n if n<=10 else (9 if n==11 else 10)
    subprocess.run([str(here/'Lift.exe'),str(k),str(n)],cwd=here,check=True)
print('PASS orders 2-13')
