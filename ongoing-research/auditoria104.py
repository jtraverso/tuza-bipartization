"""Check the last-order argument and reject damaged terminal certificates."""
from copy import deepcopy
from fractions import Fraction as F
from bandas104 import bank,require
from terminal import bound,second

for N in (96,104):
    P=3-F(300,23*N)
    Q=2-F(150,23*N)
    R=F(4,5)-F(43,23*N)
    a=2/(P-R)
    c=1-a*R
    require(a>=0 and c>=0 and a*Q+c>=2 and a*P+c==3 and a*R+c==1 and 2*a+c<5)

tests=0
for n in range(96,112):
    for y in (0,1):
        # Ordered site pairs with zero, one or two triple witnesses.
        counts=[(n-y)**2,2*y*(n-y),y**2]
        for N in [96,min(n,104)]:
            for g,h in [(1,0),(0,1)]:
                v=sum(k*z for k,z in zip(counts,[2*h,g+(2-N)*h,2*(1-N)*(g+h)]))
                require(v==2*(n-y*N)*(g*y+h*n) and v>=0)
                tests+=1
print('PASS site identities',tests)

for N,stop in [(110,112),(104,110),(96,104)]:
    total=inside=partial=unresolved=0
    for n in range(N,stop):
        a=n*(n-1)//4+1
        b=n*(n+1)//4
        require(F(a,n*n)>=F(1,4)-F(1,4*N)+F(1,2*111**2))
        require(F(b,n*n)<=F(1,4)+F(1,4*N))
        pairs=n*(n-1)//2
        internal=pairs-n*n//4
        for r in range(pairs//3+1):
            if (b+r)*internal<(2*r+1)*pairs:continue
            require(12*r<n*n)
            total+=1
            if 56*n*n<1000*r<80*n*n:
                inside+=1
                if N==96:
                    for m in range(a,b+1):
                        if (m+r)*internal<(2*r+1)*pairs:continue
                        if 4*m>=n*n:partial+=1
                        else:unresolved+=1
    print('PASS orders',N,stop-1,'pairs',total,'middle',inside,'triples+/-',partial,unresolved)

for check in [bound,second]:
    def evaluate(c):
        return check(F(56,1000),F(57,1000),104,F(27,1000),c)
    evaluate(bank[0])
    for i in range(6):
        c=deepcopy(bank[0])
        if i<2:c[1][7+i]=-1
        if i==2:c[1][6]=1
        if i==3:c[2][0]=-10**30
        if i==4:c[3][0][-1]=-1
        if i==5:c[4][0][0]=1
        try:evaluate(c)
        except (ArithmeticError,ValueError,AssertionError):continue
        raise ArithmeticError('undetected change')
    print('PASS',check.__name__,'6 negative tests')
