"""Necessary integer profiles after enlargement to a maximum order."""
def parts(n,a):
    # Minimum edges if independence number <= a (complementary Turan).
    return sum(((n+i)//a)*((n+i)//a-1)//2 for i in range(a))

def middle(n,r):
    k=10**6*r
    if n>=96:return 56000*n*n<k<80000*n*n
    if n>=80:return 6200*n*n<k<7750*n*n or k>50875*n*n
    return True

def profiles(n):
    q=n*(n-1)//2
    top=n*(n+1)//4
    for r in range((n*n-1)//12+1):
        if not middle(n,r):continue
        for m in range(q//2+1,top+1):
            if n>=96 and 4*m>=n*n:continue
            e=m+r
            if (q-n*n//4)*e < (2*r+1)*q:continue
            # More than floor((n-1)^2/4)+1 edges force a useful bipartition.
            if e-3*r>(n-1)**2//4+1:continue
            # Extending a last-order example by an independent neighborhood.
            if n<96 and (top==m or e<parts(n,top-m)):continue
            yield (n,r,m)

if __name__=='__main__':
    for a,b in [(14,19),(20,29),(30,49),(50,79),(80,95),(96,103)]:
        rows=[t for n in range(a,b+1) for t in profiles(n)]
        print(a,b,len(rows),len({(n,r) for n,r,m in rows}))
