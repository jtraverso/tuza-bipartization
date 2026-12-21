"""Enumerate cut counts for the two unmatched neighbors, including wrong parity."""
for k in range(49):
    count=bad=0
    for i in range(k+1):
        for j in range(k-i+1):
            q=k-i-j
            for h in range(3):
                left=2*i+q+h
                right=2*j+q+2-h
                cost=min(left,right)+i+j
                paid=int((h==1)!=(k%2==1))
                if cost-paid>2*k: raise ValueError((k,i,j,h))
                bad+=cost-(1-paid)>2*k
                count+=1
    if not bad: raise ValueError(('wrong parity undetected',k))
    print(k,count,bad)
