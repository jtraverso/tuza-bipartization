"""Check parameter coverage and produce the remaining order-18 list.
Run the C++ search separately to regenerate the numerical search counters.
"""
from math import isqrt
from pathlib import Path

root = Path(__file__).resolve().parent


def require(ok):
    if not ok:
        raise ArithmeticError("inconsistent numerical certificate")


def check_orders():
    expected = []
    for n in range(18, 60):
        T = n*(n-1)//4
        Q = [(n-i)**2//4 for i in range(12)]
        require(T-9 >= Q[1]-5)
        require(2*n-7+Q[7] < Q[2]+5)
        require(Q[6]+1+2*n-5 == Q[2]+4)
        require(Q[1]-Q[2]-4 < (n-5)//2)
        C = 1+isqrt(Q[1]-Q[2]-4)
        require(C <= 6 and Q[2]+5-C > Q[3]+4)
        require(max(Q[4]+9, Q[6]+n+6) <= Q[3]+4)
        require(Q[5]+12 < Q[4]+6)
        if n <= 20:
            require(T-21 >= Q[4]+6)
            require((T-21 == Q[4]+6) == (n == 18))
        if 21 <= n <= 32:
            require(C <= 4 and T-23 > Q[4]+9)
            require((Q[2]+5-(T-19)+1)//2 ==
                    (5,5,4,4,3,3,3,2,2,2,1,1)[n-21])
        if n == 27:
            require(T == 175 and Q[1] == 169 and Q[2] == 156)
            for a in range(23):
                b = 22-a
                U = 14-(121-a*b)
                if a <= U:
                    require(min(a,b)>=9 and U-a<=3 and 2*min(a,b)-U>5)
                for D in range(U+1):
                    if D>=22-U:
                        require(2*min(a,b)-2*U+D>=2)
            require(88+Q[11]+1 < T-19)
            require(2*n-7+Q[7] < T-19 and 49+44-7+56 < T-19)
            require(Q[4]+9==141 and Q[3]+6==150)
        if 28 <= n <= 32:
            require(Q[1]+1-T+19 == (13,13,13,13,12)[n-28])
            require(Q[2]+4-T+19 == (3,2,2,1,0)[n-28])
            for t in (0,1,2):
                m = n-5*t
                lost = 5*t*t+2*t*m
                require(lost + m*m//4 == Q[t]+t*t)
                limit = (m-1)**2//4+1 if t==2 else 2*m-7+(m-7)**2//4
                require(lost+limit < T-19)
            require(T-26 > Q[3]+6 and T-15 >= Q[2]+5)
            for a in range(n-4):
                b = n-5-a
                U = 13-Q[5]+a*b
                if a <= U:
                    require(min(a,b)>=10 and U-a<=2)
                for D in range(U+1):
                    if D >= n-5-U:
                        require(min(a,b)>=10 and 2*min(a,b)-2*U+D>=4)
                        require(2*(n-5)-2*U>=20 and U-b+2<=5)
        if n >= 33:
            require(T-19 >= Q[2]+5)
        if n <= 21:
            for f in range(T-19,Q[1]-5):
                j = (f-T+19)//2
                require(0 <= j <= 4 and n-1-(2*f+n-1)//n <= 11)
                expected.append((n,f,3+2*j,10-j))
    rows = (root/"five-replay.txt").read_text().splitlines()
    require(rows[0].split() == "status n free cap needed shapes eligible nodes leaves cover_tests".split())
    observed = []
    total = 0
    for row in rows[1:]:
        status,*nums = row.split()
        n,f,cap,need,shapes,eligible,nodes,leaves,tests = map(int,nums)
        require(status == "PASS" and shapes >= eligible >= 0)
        require(nodes >= leaves >= tests >= 0)
        observed.append((n,f,cap,need))
        total += leaves
    require(observed == expected)
    print("PASS",len(expected),"comparisons,",total,"leaf visits")


def survivors():
    before = (root/"order18-after.txt").read_text().splitlines()
    require(len(before) == 85)
    kept = []
    counts = {}
    profiles = 0
    for line in before:
        r,e,*degrees = map(int,line.split())
        if e-3*r >= 57:
            counts.setdefault(r,[]).append(e)
        else:
            kept.append(line)
            profiles += len(degrees)
    require(counts == {10:[87,88],11:[90,91],12:[93,94],
                       13:[96,97],14:[99,100],15:[102]})
    require(len(kept) == 74 and profiles == 364)
    print("PASS",len(kept),"pairs and",profiles,"degree profiles")
    return "\n".join(kept)+"\n"


if __name__ == "__main__":
    check_orders()
    result = survivors()
    require((root/"order18-ten.txt").read_text() == result)
