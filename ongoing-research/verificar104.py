"""Recheck 104 from 110, then test the upper half of the density strip at 96."""
from bandas104 import check, require, Path, json
from tempfile import NamedTemporaryFile

files=['norteB104.json','norteA104.json','centroB104.json','centroA104.json','sur104.json']

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def positive():
    lookup={(l,h):t for file in files for l,h,i,v,t in read(file)}
    data=read("tail96.json")
    for l,h,index,Y,ys in read("reuso96.json"):
        stages=lookup[l,h]
        require(0<len(ys)<=len(stages))
        data.append([l,h,index,Y,[[new,*old[1:]] for new,old in zip(ys,stages)]])
    with NamedTemporaryFile(mode='w',dir=Path(__file__).parent,delete=False) as file:
        json.dump(data,file)
    p=Path(file.name)
    try:
        check([p.name],96,56000,80000,side=True)
    finally:
        p.unlink()

if __name__=='__main__':
    check(files,104,56000,80000)
    positive()
