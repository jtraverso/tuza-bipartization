"""Internal regression checks for the 180 certificate, run with python -O."""
from pathlib import Path
from tempfile import NamedTemporaryFile
from json import dumps, loads
from verificar_aperturas import verify, replay, require
from fractions import Fraction as Q

root = Path(__file__).resolve().parent
data = (root / 'base180.json').read_text()
rows = loads(data)
first = verify(root/'base180.json',180,3000,83334)
second = replay('base180.json',180,3000)
require(first == second and len(first)==122 and len(rows)==33)
require(min(first)==Q(31473592881580189,51328080000000000000000))
print('PASS 180',len(rows),len(first),min(first))

# A single band of unit mass opening at each possible level suffices to
# test the coefficients of the linear telescoping formula.
for L in set(len(r) for l,h,r in rows):
    thresholds = [4,7,15,31][:L][::-1]
    require(len(thresholds)==L)
    for at in range(L+1):  # L denotes survival to the end.
        for i in range(L):
            direct = 0 if at<=i else thresholds[at-1]-1
            cumulative = 3-(thresholds[i]-1)*(at<=i)
            cumulative += sum((thresholds[j-1]-thresholds[j])*(at<=j)
                              for j in range(i+1,L))
            require(direct==cumulative)
print('PASS telescoping')

for case in ('gap','witness','penalty','price','cut','piece','target','truncation'):
    a=loads(data)
    stage=a[0][2][0]
    if case=='gap': del a[1]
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
        for fn,args,err in [(verify,(path,180,3000,83334),ArithmeticError),
                            (replay,(path.name,180,3000),ValueError)]:
            try:
                fn(*args)
            except err:
                continue
            raise ArithmeticError((case,fn.__name__))
        print("REJECTED by both",case)
    finally:
        path.unlink()
