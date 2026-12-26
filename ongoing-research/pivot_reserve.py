"""Simultaneous reservations with a cut conditioned on the pivot neighborhood."""
from functools import cache
from math import comb
from degree_barriers import floor_edges
from simultaneous_reserve import forced, local, live
from ventana20 import cap


def cells(n, e, B, d, h):
    o = n-1-h
    K = e-B
    # Fix the pivot on side zero. Take i neighbors and j nonneighbors on side one.
    cuts = []
    for i in range(h+1):
        for j in range(o+1):
            a = max(1, h*(h-1))
            b = max(1, o*(o-1))
            c = max(1, h*o)
            p = 2*i*(h-i)*b*c
            q = 2*j*(o-j)*a*c
            z = (i*(o-j)+j*(h-i))*a*b
            cuts.append((p-z, q-z, (K-i)*a*b*c-z*(e-h)))
    for A in range(max(0, B-comb(o,2), floor_edges(n,e,B,d,h)), comb(h,2)+1):
        lo = max(B-A, floor_edges(n,e,B,d,o), e-h-A-h*o, o*d-e+h+A)
        hi = min(comb(o,2), e-h-A, e-h+A-h*(d-1))
        for p,q,z in cuts:
            if q>0:
                hi=min(hi, (z-p*A)//q)
            elif q<0:
                lo=max(lo, -((p*A-z)//q))
            elif p*A>z:
                break
            if lo>hi:
                break
        else:
            if lo<=hi:
                yield A,lo,hi


def test(n,e,s,B,d):
    def one(h):
        return next((j-1 for j in range(h//2+1)
                     if not live(n-1,e-h-j,s-j,B-h//2-j+int(h==2*j and j%2),
                                 max(0,d-1-int(j>0)))),h//2)
    def matching(h, q, E):
        return forced(n,e,B,d,h,q,max(0,d+h-n-q),E)
    degrees={}
    for h in range(d,min(n,2*e-(n-1)*d+1)):
        cell=list(cells(n,e,B,d,h))
        if cell and matching(h,0,cell[0][0])<=one(h):
            degrees[h]=cell
    @cache
    def pair(h,y,edge):
        if y<h:
            return pair(y,h,edge)
        D=h+y
        for c in range(max(0,D-n+2-2*edge),h-edge+1):
            p=int(edge and c>0)
            loss=(D//2-1 if edge else h//2+y//2)
            if edge:
                lost=lambda u:c+p*(u-2)
            else:
                lost=lambda u:0
            # Reserve the first matching in the pivot neighborhood and
            # the second entirely outside it. Keep both edge counts coupled.
            def outside(u,w):
                o=n-1-u
                z=w-edge-c
                extra=(1-edge)*(o-1-z)
                return min(matching(u-edge-p,0,A-lost(u))+
                           matching(z,0,comb(z,2)-comb(o,2)+lo+extra)
                           for A,lo,_ in degrees[u])
            def bases(u, q):
                v=u-edge-p
                return matching(v,q,degrees[u][0][0]-lost(u)-q*((c-p)//2))
            count=max(bases(h,0)+bases(y,1),bases(y,0)+bases(h,1),
                      outside(h,y),outside(y,h))
            if all(live(n-2,e-D+edge-j,s-p-j,B-loss-j,max(0,d-1-int(c>0)-min(j,1+int(c>p))))
                   for j in range(count+1)):
                return True
        return False
    # Cache only answers about pairs whose endpoints are still present.
    while d in degrees:
        gone=[]
        for h in degrees:
            sums=1
            limits=[]
            for edge,count in [(1,h),(0,n-1-h)]:
                keep=[y for y in degrees if pair(h,y,edge)]
                if count and keep:
                    limits.append((min(keep)*count,max(keep)*count))
                else:
                    limits.append((0,0))
                for _ in range(count):
                    new=0
                    for y in keep:
                        new |= sums << y
                    sums=new
            (a,b),(f,g)=limits
            if not (sums>>(2*e-h))&1 or not any(
                    max(lo,e+A-b,f-e+h+A)<=min(hi,e+A-a,g-e+h+A)
                    for A,lo,hi in degrees[h]):
                gone.append(h)
        if not gone:
            return True
        for h in gone:
            del degrees[h]
    return False

if __name__ == "__main__":
    cases = [(18,21,113),(19,26,113),(19,26,114),(19,26,130),(20,32,139)]
    for n,r,e in cases:
        B=2*r+1
        before=[d for d in range(max(0,e-cap(n-1,r)),2*e//n+1)
                if local(n,e,r,B,d)]
        after=[d for d in before if test(n,e,r,B,d)]
        if not before or after:
            raise ArithmeticError((n,r,e,before,after))
        print("PASS",n,r,e,"candidate minimum degrees",before,"retained",after,flush=True)
