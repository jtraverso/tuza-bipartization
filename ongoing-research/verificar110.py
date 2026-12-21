"""Join the final-order bands. Verification for 112 and above is separate."""
from bandas80 import check, require
from pathlib import Path
import json

blocks = [
    (96,6500,8000,['baja96']),
    (80,8000,50875,['baja80']),
    (96,50875,56000,['medio96','puente96']),
    (110,56000,66750,['tramo110m1','tramo110m2']),
    (110,66750,68500,['borde110']),
    (110,68250,73250,['centralA110','centralB110','puente110']),
    (110,73250,83334,['tope110','norte110']),
]
if __name__=='__main__':
    upper=6500
    rows=steps=0
    for n,lo,hi,parts in blocks:
        require(n<=110 and lo<=upper<hi)
        files=[f+'.json' for f in parts]
        check(files,n,lo,hi)
        for f in files:
            data=json.loads(Path(__file__).with_name(f).read_text())
            rows+=len(data)
            steps+=sum(len(t) for l,h,t in data)
        upper=hi
    require(12*upper>10**6)
    print('PASS 110-111',rows,'bands',steps,'steps')
    check(['extra80.json'],80,7750,8000)
    check(['alta96.json'],96,80000,83334)
