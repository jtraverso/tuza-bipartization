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
        need=2*threshold-large_side-3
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
            degrees=sorted(sum(s+t<=large_side+3 for j,t in enumerate(root) if j!=i)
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


if __name__ == "__main__":
    from poda80 import check

    for first, numerator in ((27, 5000), (36, 6200), (44, 6700)):
        profiles = 0
        for order in range(first, 84):
            for packing in range(numerator * order ** 2 // 10 ** 6 + 1):
                check(order, packing, blocks=True)
                profiles += 1
        print(first, 83, numerator, profiles, "PASS", flush=True)
