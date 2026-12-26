"""Lema GE2: emparejamiento garantizado en N(v) por Gallai-Edmonds + corte prohibido, con mejora del corte en el complemento.
gm(n,e,d,dl,K): todo G con n vertices, e aristas, grado minimo>=dl, corte maximo<=K y v de grado d tiene en G[N(v)] emparejamiento >= gm."""
from functools import lru_cache
@lru_cache(None)
def phi(n,e,s,z,dl):
    """cota inferior del corte maximo si hay S con |S|=s, e(S)<=z, grado minimo>=dl"""
    R=n-s; best=10**9
    for zz in range(0,z+1):
        for x in range(max(0,s*dl-2*zz),s*R+1):
            y=e-x-zz
            if y<0: break
            if 2*y>R*(R-1): continue
            g=0
            if R<2: best=min(best,x); continue
            for k in range(1,R+1):   # W aleatorio de tamano k en R pasa al lado de S
                num=k*(2*y-x)*(R-1)-2*y*k*(k-1); den=R*(R-1)
                g=max(g,-((-num)//den))
            best=min(best,x+g)
    return best
def sets(a,parts):
    """pares (|S|,max e(S)) alcanzables; frontera: minimo e por tamano"""
    fr={0:0}
    for z in parts:
        new={}
        for s,c in fr.items():
            for t in range(z+1):
                v=c+t*(t-1)//2
                if v<new.get(s+t,10**9): new[s+t]=v
        fr=new
    out=dict(fr)
    for s,c in fr.items():
        for w in range(1,a+1):
            v=c+w*s+w*(w-1)//2
            if v<out.get(s+w,10**9): out[s+w]=v
    return out
@lru_cache(None)
def odd_parts(total,q,zmin,mx=None):
    if mx is None: mx=total
    if q==0: return ((),) if total==0 else ()
    out=[]
    for z in range(min(mx,total),zmin-1,-1):
        if z%2==0: continue
        if z*q<total: break
        for r in odd_parts(total-z,q-1,zmin,z): out.append((z,)+r)
    return tuple(out)
@lru_cache(None)
def structs(n,d,dl,j):
    h=max(0,dl+d-n); out=[]
    for a in range(0,j+1):
        q=d-2*j+a; zmin=max(1,h+1-a)
        for c0 in range(0,(d-a)//2+1):
            if c0 and 2*c0-1+a<h: continue
            tot=d-a-2*c0
            if tot<q: break
            for ps in odd_parts(tot,q,zmin):
                out.append((a,ps+((2*c0,) if c0 else ())))
    return out
def d_ok(a,parts): return a+sum(parts)>0
@lru_cache(None)
def val(n,e,dl,a,parts):
    return max(phi(n,e,s,z,dl) for s,z in sets(a,parts).items() if s and z<=s*(s-1)//2) if d_ok(a,parts) else 0
@lru_cache(None)
def gm(n,e,d,dl,K):
    for j in range(0,d//2):
        if any(val(n,e,dl,a,p)<=K for a,p in structs(n,d,dl,j)): return j
    return d//2
if __name__=="__main__":
    for r in range(13,22):
        for m in range(69,73):
            e=m+r; print((r,e),m,e-2*r-1,[(dl,[gm(17,e,d,dl,e-2*r-1) for d in range(dl,13)]) for dl in (6,7,8,9,10) if 17*dl<=2*e])
