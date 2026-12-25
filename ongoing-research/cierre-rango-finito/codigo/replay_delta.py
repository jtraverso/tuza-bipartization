"""The user's reserve replay (check_induction_reserve.profiles) with two changes:
 (1) exact tables for orders <= NB as base of cap/cost; (2) minimum degree carried to the child.
Everything else (reserve, matching test, theorem at smaller orders) is the user's logic."""
import sys
from math import comb
import check_induction_reserve as C
import engine as E
NB=int(sys.argv[1]) if len(sys.argv)>1 else 10
E.load(NB)
th=C.threshold
def child_cut(n,e,s,dl):
    b=E.cost(n,e,s,dl)
    if b>E.NEG and e-s>=th(n): b=min(b,2*s)
    return b
def profiles(n):
    openp=[]; closed_cost=[]; excluded=[]; zero=0; triples=0
    for r in range(0,comb(n,2)//3+1):
        for e in range(th(n)+r,comb(n,2)+1):
            if e>E.cap(n,r,0):break
            if e-3*r>=(n-1)**2//4-5 or E.cost(n,e,r,0)<=2*r:
                continue
            ok=True; anyd=False
            for d in range(0,2*e//n+1):
                if E.cost(n,e,r,d)==E.NEG and e>E.cap(n,r,d):   # no graph with min degree >= d
                    break
                # parent has min degree exactly d : child min degree >= d-1 (>= d-2 if bases are removed)
                if child_cut(n-1,e-d,r,d-1)==E.NEG and all(child_cut(n-1,e-d,r-j,d-1)==E.NEG for j in range(1,d//2+1)):
                    continue
                anyd=True; triples+=1
                k=C.reserve(n,e,r,d)
                small=next((j for j in range(min(k,d//2)+1)
                            if child_cut(n-1,e-d,r-j,d-1)+d//2<=2*r),k)
                zero+= small==0
                g=C.original_matching(n,d,e-2*r-1)
                ok&=any(child_cut(n-1,e-d-j,r-j,d-1-(j>0))+j+d//2<=2*r for j in range(g+1))
            if ok: excluded.append((r,e))
            else: openp.append((r,e))
    return openp,excluded,triples,zero
if __name__=="__main__":
    for n in range(17,21):
        o,x,t,z=profiles(n)
        print(f"n={n}: still open {len(o)}  closed by matching test {len(x)}  (r,e,d) triples {t}  zero-demand {z}")
        print("   closed by test:",x)
        byr={}
        for r,e in o: byr.setdefault(r,[]).append(e)
        print("   open:"," ".join(f"{r}:{min(v)}-{max(v)}"+("" if len(v)==max(v)-min(v)+1 else f"[{len(v)}]") for r,v in sorted(byr.items())),flush=True)
