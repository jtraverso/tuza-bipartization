"""Integer-budget estimates for cut extensions after deleting a vertex block."""
from functools import lru_cache
from math import comb, isqrt


@lru_cache(maxsize=None)
def placement_table(limits, missing):
    z = isqrt(missing)
    # At index c, store the least total degree loss needed to place c edges internally.
    table = [0]
    for limit in limits:
        choices = [0] + [max(0, limit - count - missing//count) for count in range(1,z+1)]
        nxt = [10**8]*(len(table)+z)
        for c, loss in enumerate(table):
            for d, extra in enumerate(choices):
                nxt[c+d] = min(nxt[c+d], loss+extra)
        table = nxt
    return table

def placement_cap(limits, missing, budget):
    return max(i for i,loss in enumerate(placement_table(tuple(sorted(limits)),missing))
               if loss<=budget)


def bad_pair_bound(limits,large_side,budget,placement,per_vertex):
    """Bound internal bad pairs from the total deficit of the deleted vertices."""
    D=sorted(limits)
    k=len(D)
    all_pairs=comb(k,2)
    best=all_pairs
    for index,threshold in enumerate(D):
        count=k-index
        need=2*threshold-large_side-2
        if need<=0 or count<2:
            continue
        # Half units in the rounded cover. Each selected 1 costs two units.
        available=(2*(budget+min(placement,count*per_vertex)))//need
        if available>=count:
            continue
        high_bound=0
        for ones in range(min(count,available//2)+1):
            halves=min(count-ones,available-2*ones)
            edges=ones*(count-ones)+comb(ones,2)+comb(halves,2)
            high_bound=max(high_bound,edges)
        best=min(best,all_pairs-comb(count,2)+high_bound)
    return best


def weighted_bound(k,pairs,K,old_edges,small_degrees=()):
    best=0
    for side in range(k//2+1):
        crossing=side*(k-side)
        extra=max(0,old_edges-crossing)
        maximum=min(K,pairs-crossing)
        if small_degrees:
            maximum=min(maximum,K-max(0,sum(small_degrees[:side])-side*(side-1)))
        best=max(best,2*maximum-extra)
    return best

@lru_cache(maxsize=50000)
def refine_caps(caps,loss,large_side,K,old_edges):
    k=len(caps)
    all_pairs=comb(k,2)
    root=[]
    best=0
    target=sum(caps)-loss

    def visit(i,rest,lower):
        nonlocal best
        if i==k:
            if rest:
                return
            degrees=sorted(sum(s+t<=large_side+2 for j,t in enumerate(root) if j!=i)
                           for i,s in enumerate(root))
            edges=sum(degrees)//2
            best=max(best,weighted_bound(k,all_pairs,min(K,edges),old_edges,
                                         degrees if edges<=K else ()))
            return
        left=k-i
        upto=min(caps[i],rest//left)
        bottom=max(lower,rest-sum(caps[i+1:]))
        for s in range(bottom,upto+1):
            root.append(s)
            visit(i+1,rest-s,s)
            root.pop()

    visit(0,target,min(caps)-loss)
    return best


def certificate_extra(limits, large_side, total_budget, placement, per_vertex,
                      core_budget, old_edges, pair_cap, packing):
    """Bound the added cut cost from edges on the deleted vertices."""
    k = len(limits)
    pair_cap = min(pair_cap, bad_pair_bound(
        limits, large_side, total_budget, placement, per_vertex))
    adjusted = [limit - min(old_edges, k - i - 1)
                for i, limit in enumerate(limits)]
    pair_cap = min(pair_cap, bad_pair_bound(
        adjusted, large_side, core_budget, placement, per_vertex))
    cut_cost = weighted_bound(k, comb(k, 2), pair_cap, old_edges)
    for allowances, budget in ((adjusted, core_budget), (limits, total_budget)):
        loss = budget + placement
        if placement + cut_cost > packing and comb(k + loss, k) <= 60000:
            cut_cost = min(cut_cost, refine_caps(
                tuple(sorted(allowances)), loss, large_side, pair_cap, old_edges))
    return cut_cost


@lru_cache(maxsize=30000)
def placement_on_side(limits, missing, across):
    """Find the least loss for each placement total with a fixed opposite side."""
    table=[0]
    z=isqrt(missing)
    for limit in limits:
        losses=[max(0,limit-across)]
        losses.extend(max(0,limit-s-min(across,missing//s))
                      for s in range(1,z+1))
        next_table=[10**6]*(len(table)+z)
        for count,budget in enumerate(table):
            for add,loss in enumerate(losses):
                next_table[count+add]=min(next_table[count+add],budget+loss)
        table=next_table
    return table

def core_triangle_pairs(limits, across, loss, core_degree):
    """Count pairs that can join a core vertex in a monochromatic triangle."""
    count=0
    for allowance in sorted(limits):
        loss-=max(0,allowance-across-2+core_degree)
        if loss<0:
            break
        count+=1
    return comb(count,2)


def minimum_independent(limits, across, loss):
    """Count vertices forced to have more than half of the opposite core."""
    low=0
    for allowance in limits:
        loss-=max(0,allowance-across//2)
        if loss<0:
            break
        low+=1
    return len(limits)-low


def split_cost(limits, large, small, missing, budget, old_edges, packing, pair_cap, cap, core_degree):
    """Return true if each assignment and split can pay for the extension."""
    k=len(limits)
    sizes=(large,small)
    z=isqrt(missing)
    candidates=set()
    for flags in range(1<<k):
        groups=tuple(tuple(sorted(d for i,d in enumerate(limits) if ((flags >> i) & 1) == side))
                     for side in range(2))
        candidates.add(groups)
    for one,two in candidates:
        l=len(one)
        cross=l*(k-l)
        counted=max(0,old_edges-cross)
        K=min(pair_cap,comb(l,2)+comb(k-l,2))
        if cap+2*K-counted<=packing:
            continue
        max_one=placement_on_side(one,missing,large)
        max_two=placement_on_side(two,missing,small)
        for used in range(min(max_one),budget-min(max_two)+1):
            rem=budget-used
            C1=max(i for i,cost in enumerate(max_one) if cost<=used)
            C2=max(i for i,cost in enumerate(max_two) if cost<=rem)
            C=min(cap,C1+C2)
            if C+2*K-counted<=packing:
                continue
            K1=bad_pair_bound(one,large,used,min(cap,C1),z)
            K2=bad_pair_bound(two,small,rem,min(cap,C2),z)
            pairs=min(K,K1+K2)
            if C+2*pairs-counted<=packing:
                continue
            heavy=core_triangle_pairs(one,large,used+min(cap,C1),core_degree)
            heavy+=core_triangle_pairs(two,small,rem+min(cap,C2),core_degree)
            if C+pairs+min(pairs,heavy)<=packing:
                continue
            independent=max(minimum_independent(one,large,used+min(cap,C1)),
                            minimum_independent(two,small,rem+min(cap,C2)))
            if 2*independent>k and old_edges>independent*(k-independent):
                continue
            return False
    return True


if __name__ == "__main__":
    from poda80 import check

    for order in range(17, 20):
        for packing in range(3):
            check(order, packing, blocks=True)
    print(17, 19, "r <= 2", 9, "PASS", flush=True)

    for first, numerator in ((20, 8500), (31, 10000)):
        profiles = 0
        for order in range(first, 84):
            for packing in range(numerator * order ** 2 // 10 ** 6 + 1):
                check(order, packing, blocks=True)
                profiles += 1
        print(first, 83, numerator, profiles, "PASS", flush=True)


    extra_profiles=0
    for order in range(56,81):
        for packing in range(order**2//100+1,10600*order**2//1000000+1):
            check(order,packing,blocks=True)
            extra_profiles+=1
    print(56,80,10600,extra_profiles,"additional profiles PASS",flush=True)
