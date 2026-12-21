"""Check the reduction from 16 to 13 and the exact boundary used by reserve13.c."""
from collections import defaultdict
from math import comb
from pathlib import Path
import re
from ventana20 import cap, cost

def require(ok):
    if not ok:
        raise ValueError("reservation certificate")

def options(n, e, s, B, d):
    # Minimum degree inside the neighborhood supplies the first guarantee.
    j = min(d // 2, max(0, 2*d - n))
    while j < d // 2:
        edges = max(comb(2*j + 1, 2), comb(j, 2) + j*(d-j))
        if d*d - 2*edges < e - B:
            break
        j += 1
    for k in range(j, -1, -1):
        yield e-d-k, s-k, B-k-d//2

def known(n, e, s, B):
    return (n == 15 and e >= 62 and s <= 10 and B >= 16) or cost(n,e,s) <= B

def children(n, parents):
    out = defaultdict(lambda: 100)
    for e,s,B in parents:
        for d in range(2*e//n + 1):
            choices = list(options(n,e,s,B,d))
            if any(known(n-1,*row) for row in choices):
                continue
            E,S,b = choices[0]
            out[E,S] = min(out[E,S],b)
    # At the same edge count, a larger capacity with a smaller bound suffices.
    kept = {(e,s,b) for (e,s),b in out.items()
            if not any(f == e and t > s and c <= b for (f,t),c in out.items())}
    for (e,s),b in out.items():
        require(any(f == e and t >= s and c <= b for f,t,c in kept))
    return kept

def boundary():
    initial = {(e,r,2*r) for r in range(13,41)
               for e in range(max(61+r,3*r),cap(16,r)+1)
               if e-3*r < 53 and cost(16,e,r) > 2*r}
    require(len(initial) == 126)
    rows = initial
    for n, total in [(16,138), (15,164), (14,152)]:
        rows = children(n,rows)
        require(len(rows) == total)
        print(n-1, total, "profiles")
    return rows

if __name__ == "__main__":
    rows = boundary()
    text = Path(__file__).with_name("reserve13.c").read_text()
    table = text.split("for(int d=0;d<=16;d++){",1)[1].split("}",1)[0]
    body = "".join(f"for(int b={B+1};b<=105;b++)need[N][d][{e}][b]={s+1};"
                   for e,s,B in sorted(rows))
    require(re.sub(r"\s+", "", table) == re.sub(r"\s+", "", body))
    for e in range(79):
        for b in range(e+1):
            vals = [s+1 for E,s,B in sorted(rows) if E == e and b > B]
            require(vals == sorted(vals))
    print("PASS 126 initial profiles and the complete order-13 boundary")
