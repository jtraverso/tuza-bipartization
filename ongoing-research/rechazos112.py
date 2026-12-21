"""Mutate copies of the certificates. Each verifier must reject each mutation."""
from json import loads,dumps
from pathlib import Path
from tempfile import NamedTemporaryFile
from verificar112 import verify,replay

root=Path(__file__).resolve().parent
data=dumps([band for suffix in 'abcd' for band in loads((root/f'base112{suffix}.json').read_text())])
for case in ('gap','witness','penalty','price','cut','piece','target','truncation'):
    a=loads(data)
    stage=a[0][2][0]
    if case=='gap': a[1][1]-=1
    if case=='witness': stage[1][6]=-1
    if case=='penalty': stage[2][-2]=-1
    if case=='price': stage[2][0]=-10**19
    if case=='cut': stage[3].append([1,1001]+[0]*8+[1])
    if case=='piece': stage[4].append([1,1,1,1001]+[0]*26)
    if case=='target': stage[0]=0
    if case=='truncation': a[0][2].pop()
    with NamedTemporaryFile(dir=root,mode='w',delete=False) as f:
        f.write(dumps(a))
    path=Path(f.name)
    try:
        for fn,args,err in [(verify,([path],112,5000,83334),ArithmeticError),
                            (replay,([path.name],112,5000),ValueError)]:
            try:
                fn(*args)
            except err:
                continue
            raise ArithmeticError((case,fn.__name__))
        print("REJECTED by both",case)
    finally:
        path.unlink()
