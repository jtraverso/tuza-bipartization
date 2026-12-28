"""Rebuild the neighborhood bounds from the previous degree transfer."""
from check_degree_support import support, Q, here, rows


def bounds(r, e, d):
    out = []
    for k in sorted(support(18, e, r, 2*r, d)):
        g = Q.G2(18, e, k, d, e-2*r-1)
        caps = [k//2]*3
        for j in range(k//2+1):
            E = e-k-j
            B = 2*r-k//2-j+int(k == 2*j and j%2 == 1)
            hi = d if k > d else 2*E//17
            U = {u for u in range(d-1-(j > 0), hi+1) if support(17, E, r-j, B, u)}
            for i, possible in enumerate((U, any(u < d for u in U), not j or d-2 in U)):
                if not possible:
                    caps[i] = min(caps[i], j-1)
            if not U:
                break
        a, b, c = caps
        fields = (g, a, min(a,b), min(a,b,c))
        out.append(str(k)+":"+''.join(str(t) if t >= g else "X" for t in fields))
    return f"{r} {e} {d} " + " ".join(out)


profiles = [(r,e,d) for r,e,*degrees in rows("order18-gap.txt") for d in degrees]
report = []
for key in reversed(profiles):
    line = bounds(*key)
    print(line, flush=True)
    report.append(line)
assert sorted(report) == sorted((here/"order18-links.txt").read_text().splitlines())
print("PASS neighborhood bounds", len(report))
