"""Second pass at order 18. Supply the pinned orden17 directory as in lower_window.py."""
from lower_window import allowed, possible
import pivot_reserve as pivot

# Reuse the two-pivot proof with the stronger recursive child test.
pivot.live=possible
for r in range(21,15,-1):
    for e in range(102 if r==21 else 106,76+r,-1):
        before=[d for d in range(2*e//18+1) if allowed(18,e,r,2*r+1,d)]
        if not before: continue
        after=[d for d in before if pivot.test(18,e,r,2*r+1,d)]
        print(r,e,before,after,flush=True)
