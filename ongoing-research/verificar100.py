"""Proof checks for 100, the optional intermediate 102 and subregions of 96-99."""
from tempfile import NamedTemporaryFile
from verdiag import check, verify, replay, require, Path, json, Q

files=['sector100'+j+'.json' for j in 'f e d2 d1 c i h g b a'.split()]

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def partial():
    stages={(l,h):t for f in files for l,h,i,y,t in read(f)}
    bands=read('reuso99.json')
    cursor=80000
    margins=[]
    for k,l,h,index,cap,ys in bands:
        require(h==cursor and type(k)==int and k>=0)
        cursor=l
        old=stages[l,h]
        require(0<len(ys)<=len(old))
        row=[l,h,index,cap,[[u,*s[1:]] for u,s in zip(ys,old)]]
        with NamedTemporaryFile(mode='w',dir=Path(__file__).parent,delete=False) as file:
            json.dump([row],file)
        p=Path(file.name)
        try:
            delta=Q(k,10**6)
            first=verify([p],96,l,h,delta,99)
            second=replay([p.name],96,l,h,-delta,99)
            require(first==second and min(first)>0)
            margins.extend(first)
        finally:
            p.unlink()
    require(cursor==56000)
    print('PASS partial 96-99',len(bands),len(margins),min(margins),flush=True)
    for n in range(96,100):
        total=left=0
        for r in range(56*n*n//1000+1,(80*n*n+999)//1000):
            k=max(k for k,l,h,*_ in bands if l*n*n<=r*10**6<=h*n*n)
            for m in range(n*(n-1)//4+1,(n*n+3)//4):
                if (n*(n-1)//2-n*n//4)*(m+r)<(2*r+1)*(n*(n-1)//2):continue
                total+=1
                left+=4*10**6*m<(10**6-4*k)*n*n
        print(n,total,total-left,left,flush=True)

if __name__=='__main__':
    check(files,100,56000,80000)
    check(['sector102'+j+'.json' for j in 'edcba'],102,56000,80000)
    partial()
