"""Explicit lists: profiles open in the user's replay (original ventana20 cap/cost, after their own exclusions)
versus open after exact base <= NB + minimum-degree tracking.  Also the zone split of what remains."""
import sys
from math import comb
import check_induction_reserve as C
import ventana20 as V
import replay_delta as R     # loads engine with NB from argv
def user_open(n):
    pairs=[]
    for r in range(5,comb(n,2)//3+1):
        for e in range(C.threshold(n)+r,V.cap(n,r)+1):
            if e-3*r>=(n-1)**2//4-5 or V.cost(n,e,r)<=2*r: continue
            pairs.append((r,e))
    excl=set(C.profiles(n)[3])
    return [p for p in pairs if p not in excl],sorted(excl)
out=open(f"closures_base{R.NB}.txt","w")
for n in range(17,21):
    uo,ux=user_open(n)
    mo,mx,_,_=R.profiles(n)
    new=sorted(set(uo)-set(mo)); lost=sorted(set(mo)-set(uo))
    T=n*n//4; K=2*n-10 if n%2 else 3*n//2-5
    z1=[p for p in mo if p[1]-p[0]<=T]; z2=[p for p in mo if p[1]-p[0]>T]
    z2low=[p for p in z2 if p[0]<K]
    line=(f"n={n}: user open {len(uo)} (their exclusions {len(ux)}) -> now open {len(mo)} ; newly closed {len(new)} ; "
          f"open-but-closed-by-user {lost} ; remaining: zone1 (m<=T) {len(z1)}, zone2 (m>T) {len(z2)} of which r<Gyori range {len(z2low)}")
    print(line); out.write(line+"\n   newly closed (r,e): "+" ".join(f"({r},{e})" for r,e in new)+"\n   still open (r,e): "+" ".join(f"({r},{e})" for r,e in mo)+"\n")
out.close()
