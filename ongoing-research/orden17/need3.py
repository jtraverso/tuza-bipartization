"""Eleccion de reservas guiada por ejemplos. need3.py n salida  -> salida.13 .14 .15 (filas e s b delta)"""
import sys,pickle,os
from eng2 import *
from slack import load as ld
import glob
FT={t:ld(glob.glob(f"f{t}_*")) for t in (13,14,15,16,17)}
FH={}
for t in FT:
    h={}
    for (E,s,d),b in FT[t].items(): h.setdefault((E,d),[]).append((s,b))
    FH[t]=h
def slk(t,E,s,b,d):
    r=slk0(t,E,s,b,d)
    return r
def slk0(t,E,s,b,d):
    f=max([bb for ss,bb in FH[t].get((E,d),()) if ss<=s],default=None)
    if E<=T(t)+s and s<=2*t-10: f=max(f or 0,s if E-s<=T(t) and E>=s*3 else 0)
    if b<0: return -9 if f is not None else 0
    return 9 if f is None else b-f
MIN=int(os.environ.get("MINS","1")); EL=int(os.environ.get('EL','0')); RC=int(os.environ.get("RC","14"))
@lru_cache(None)
def opts(n,e,s,B,d):
    if F1(n,e,s,d)<=B or proves(n,e,s,B,d): return None
    g=G2(n,e,d,d,e-B-1); out=[]
    for j in range(g,-1,-1):
        E,S,b,dl=e-d-j,s-j,B-j-d//2,max(0,d-1-(j>0))
        out.append(tuple((E,S,b,dd) for dd in range(dl,2*E//(n-1)+1) if F1(n-1,E,S,dd)>b))
    return out
@lru_cache(None)
def score(n,row,t):
    """(holgura minima, filas en t) con la mejor eleccion"""
    if n==t:
        return (9,frozenset()) if F1(n,*row[:2],row[3])<=row[2] else (min(4,slk(t,*row)),frozenset([row]))
    o=opts(n,*row)
    if o is None: return (9,frozenset())
    best=None
    for ch in o:
        r=[score(n-1,c,t) for c in ch]
        sc=min([x[0] for x in r],default=9)
        if best is None or sc>best[0]: best=(sc,frozenset().union(*[x[1] for x in r]))
    return best
def prune(rows):
    t={}
    for e,s,b,d in rows: u=t.setdefault((e,d),{}); u[s]=min(u.get(s,999),b)
    return sorted((e,s,b,d) for (e,d),u in t.items() for s,b in u.items() if not any(S>s and B<=b for S,B in u.items()))
def start(n,z='all'):
    return {(e,r,2*r,d) for r,e in openlist(n) if z=='all' or (e-r<=T(n))==(z=='1') for d in range(2*e//n+1) if F1(n,e,r,d)>2*r}
if __name__=="__main__":
    n=int(sys.argv[1]); S0=sorted(start(n)); asg={t:set() for t in (12,13,14,15,16,17)}; who={t:[] for t in asg}; bad=[]
    LV=[int(x) for x in os.environ.get("LEVELS","13,14,15,16,17").split(",")]
    for row in S0:
        for t in LV:
            sc,rows=score(n,row,t)
            if t==13 and any(x[0]<=EL and slk(13,*x)<=1 for x in rows) and score(n,row,14)[0]>=1: continue
            if sc>=(MIN if row[1]>=RC else MIN+1): asg[t]|=rows; who[t].append(row); break
        else: bad.append((row,[score(n,row,t)[0] for t in LV]))
    print("n",n,"ternas",len(S0),"sin plan",len(bad),bad[:10])
    for t in LV:
        R=prune(asg[t]); open(f"{sys.argv[2]}.{t}",'w').write("".join("%d %d %d %d\n"%x for x in R))
        from collections import Counter
        print(t,"padres",len(who[t]),"filas",len(R),"r",sorted(Counter(x[1] for x in who[t]).items()))
