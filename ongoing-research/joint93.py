"""Recover the histories below the previous order-93 window."""
from window93 import start,I,T,solve,bank,initial,sig,require,Counter

def remaining():
    for m in range(2140,2143):
        for r in range(start,(I*m-T)//(2*T-I)+1):
            caps=solve(r,m,bank)
            if caps[-1]>=0:
                yield (r,m,*caps)

from fast import joint
hist=list(joint(93,initial,sig,bank,remaining()))
require(Counter(h[1] for h in hist)=={2140:23988,2141:11230,2142:4293})
print('PASS',len(hist),'joint histories')
