"""Reproduce el cierre del orden n desde los asertos <pref>.13-.16 (filas E s B delta: orden t, E aristas, nu<=s, grado minimo exactamente delta => b<=B).
Recalcula F con esos asertos como base; debe quedar vacia la lista de perfiles abiertos."""
import sys
import eng2 as Q
n,pref=int(sys.argv[1]),sys.argv[2]
facts={}
for t in (13,14,15,16):
    for l in open(f"{pref}.{t}"):
        E,s,B,d=map(int,l.split()); facts.setdefault((t,E,d),[]).append((s,B))
old=Q.F1.__wrapped__
from functools import lru_cache
@lru_cache(None)
def F1(m,e,s,d0):
    if e>Q.cap(m,s,d0): return Q.NEG
    if m in Q.exact: return old(m,e,s,d0)
    B=min([Q.base(m,e,s)]+[b for S,b in facts.get((m,e,d0),()) if S>=s])
    while B>=0 and Q.proves(m,e,s,B-1,d0): B-=1
    return B if B>=0 else Q.NEG
Q.F1=F1
L=Q.openlist(n)
print("orden",n,"asertos",sum(map(len,facts.values())),"perfiles abiertos",L)
