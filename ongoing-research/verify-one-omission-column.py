from itertools import combinations_with_replacement, product, combinations
from collections import Counter
# Three omissions at one B-vertex. Bit 0 denotes that vertex.
# (F_i) is the set of unused spokes and (Y_i) the available set.
# (Q_i), if present, is the two spokes of the supplying triangle at bit 0.
B=8
V=(1<<B)-1
sides=((0,1),(0,2),(1,2))
rows=Counter()
examples=[]
def bits(n):
    while n:
        bit=n&-n
        yield bit
        n^=bit
def pop(n):return n.bit_count()
def availibilities(F,active_q):
    out=[]
    if F&active_q:return []
    pool=(V^F)^active_q
    if not active_q and not F&1:
        pool&=~1
    sub=pool
    while True:
        taken=sub|active_q
        if (pop(taken)%2==0 and pop(taken|F)>=4):
            out.append(taken|F)
        if not sub:break
        sub=(sub-1)&pool
    return out

def good(F,Y,Q):
    inter=[Y[i]&Y[j] for i,j in sides]
    for i,j in combinations(range(3),2):
        y,z=sides[i]
        s,t=sides[j]
        for a in bits(inter[i]):
            for b in bits(inter[j]&~a):
                uses=[0]*3
                uses[y]|=a;uses[z]|=a;uses[s]|=b;uses[t]|=b
                if sum(bool(uses[v]&Q[v]) for v in range(3))<=1:
                    return True
    for a in bits(inter[0]):
        for b in bits(inter[1]&~a):
            for c in bits(inter[2]&~(a|b)):
                uses=(a|b,a|c,b|c)
                # Each touched Q-base has just one U-witness.
                if sum(bool(uses[v]&Q[v]) for v in range(3))>2:
                    continue
                count=0
                for v in range(3):
                    p=uses[v]&~F[v]
                    k=pop(p)
                    same_q_base = Q[v] != 0 and p == Q[v]
                    if k == 2 and (same_q_base or pop(Y[v] & ~F[v]) == 2):
                        k=1
                    count+=k
                if count<=5:
                    return True
    return False

def rep_profiles(k):
    Q=tuple((1|(1<<(i+1))) if i<k else 0 for i in range(3))
    for rich in (-1,0,1,2,3,4):
        # If a rich column belongs to a fixed label, specify it.
        # Otherwise use the first unfixed label for that column.
        if rich>k+1:continue
        fixed=k+1+(rich==k+1)
        # Other columns may be sorted by their unused-spoke labels.
        for first in product(range(4),repeat=fixed):
            if rich>=0 and first[rich]!=0:continue
            for last in combinations_with_replacement(range(4),B-fixed):
                small=first+last
                for val in ((0,) if rich<0 else (3,5,6,7)):
                    if sum(x!=0 for x in small)+val.bit_count()<8:
                        continue
                    marks=[0 if not x else 1<<(x-1) for x in small]
                    if rich>=0:marks[rich]=val
                    F=tuple(sum(1<<j for j,x in enumerate(marks) if x>>i&1) for i in range(3))
                    poss=[availibilities(F[i],Q[i]) for i in range(3)]
                    if not all(poss):continue
                    for Y in product(*poss):
                        if any(Y[i] == Y[j] and (Y[i] ^ Y[3-i-j]) == V
                               and pop(Y[i]) == 4 for i,j in sides):
                            continue
                        rows["tested"]+=1
                        if not good(F,Y,Q):
                            rows["open"]+=1
                            if len(examples)<30:examples.append((F,Y,Q))
    print("ROW",k,dict(rows),flush=True)
for k in range(4):rep_profiles(k)
for x in examples:print(x)
assert not examples, examples
print("PASS", rows["tested"])
