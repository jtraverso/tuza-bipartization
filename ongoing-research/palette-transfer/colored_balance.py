"""Balance signs on selected independent color classes in a cut test."""
from functools import lru_cache
from pathlib import Path

from active_pairs import active_patterns
from balanced_pairs import D,weight
from check_gallai_palette import at_palette as with_palette
import three

@lru_cache(None)
def tangent(n,k,j,anchor):
    if j not in (1,2,3) or not 0<=anchor<=min(k,n-2):
        raise ArithmeticError('invalid color count or anchor')
    slope=0 if not anchor else D*j*(4-j)//(4*anchor**2)
    intercept=min(
        D*(s*j*(4-j)-(s*j%4)*(4-s*j%4))//(4*s*(s-1))+slope*s
        for s in range(2,min(k,n-2)+1))
    return intercept,slope

def values(flags,n,k):
    den=9*D*(k-1)
    by={}
    for kind,r,j,anchor,mask,*a,w in flags:
        if not (kind==11 and r in (0,1,2) and w>=0 and 0<=mask<512 and len(a)==11
                and all(type(z) is int and abs(z)<=1000 for z in a)
                and abs(a[9])==abs(a[10])==1000):
            raise ArithmeticError('invalid colored balance flag')
        intercept,slope=tangent(n,k,j,anchor)
        sel=[(mask>>v)&1 for v in range(9)]+[0,0]
        g=[weight(v,j)*s for v,s in zip(a,sel)]
        tables,old=by.setdefault(r,([[[0]*12 for _ in range(12)] for _ in range(9)],0))
        by[r]=tables,old+w
        for s,K in enumerate(tables):
            charge=(k-1)*(intercept-slope*(n-2)*sel[s])
            for x,h in enumerate(a):
                for y,z in enumerate((*a,a[s])):
                    idx=s if y==11 else y
                    value=den*h*z
                    if sel[x] and sel[idx]:
                        value-=charge*g[x]*g[idx]
                    if not (sel[x] or sel[idx]):
                        value-=9*D*(10**6+h*z-1000*abs(h+z))
                    K[x][y]+=w*value
    out=[]
    d=n-3
    for labels in active_patterns():
        value=rate=0
        for (r,s,x,y,h,j,l,a,b,c,f),mult in labels:
            if r in by:
                table,w=by[r]
                K=table[s]
                value+=mult*(d*(d-1)*f*K[x][y]+2*d*(h*K[x][9]+j*K[x][10]+l*K[x][11])
                             +2*(a*K[9][10]+b*K[9][11]+c*K[10][11]))
                rate+=mult*w
        out.append((value,rate))
    return out,den

@lru_cache(None)
def at(k):
    paired=with_palette(k).__globals__
    scope=dict(three.__dict__,prod=paired['prod'],check=paired['check'],
               colored=lambda flags,n:values(flags,n,k))
    code=Path(three.__file__).read_text(encoding='utf-8').split('def three(',1)[1]
    old="        from balanced_pairs import balanced_values\n        other,other_den=balanced_values(balanced,n)"
    if code.count(old)!=1:
        raise ArithmeticError('unexpected base reader')
    code=code.replace('if flag[0]==9:', 'if flag[0]==11:')
    code=code.replace(old,'        other,other_den=colored(balanced,n)')
    code=code.replace('146',str(2*(k-1))).replace('73*',str(k-1)+'*')
    exec('def three('+code,scope)
    def verified(record,n,q):
        if any(a[0] in (8,9,10) for a in record[2]):
            raise ArithmeticError('unsupported mix of cut kernels')
        return scope['three'](record,n,q)
    return verified
