"""Intrinsic sign-change census in a full binary blow-up of a D(K) skeleton."""
from collections import Counter
from itertools import combinations
from math import comb
import sys


def profile(rays, k):
    """Count completions in the full cube, retaining every external ray."""
    rays = sorted(set(rays), key=lambda d: d % k)
    result = {0: 1}
    for a,b in zip(rays, rays[1:] + [rays[0]]):
        gap = (b-a) % k or k
        change = (a < k) ^ (b < k) ^ (b % k <= a % k)
        steps = 1 + max(0, gap//2-1)
        terms = Counter()
        for i,v in result.items():
            for j in range(int(change), steps+1, 2):
                terms[i+j] += v * comb(steps,j)
        result = terms
    return result


def census(conf, k):
    n = 1 + max(max(edge) for edge in conf)
    stars = [set() for _ in range(n)]
    for (p,q), d in conf.items():
        stars[p].add(d)
        stars[q].add((d+k) % (2*k))
    total = Counter()
    for rays in stars:
        total.update(profile(rays,k))
    return total


def budget(k):
    m = k//2
    return {c: 2*comb(m,c) + comb(m-1,c-1) for c in range(1,m+1,2)}


def triangle_sweep(k):
    """Each ordered triangle with first edge zero, up to orientation reversal."""
    from trisat import tri_ok
    bounds = budget(k)
    count = 0
    for b in range(2*k):
        for c in range(2*k):
            if not tri_ok(0,b,(c+k) % (2*k),k):
                continue
            hist = census({(0,1):0,(1,2):b,(0,2):c},k)
            assert all(v <= bounds[i] for i,v in hist.items()), (k,b,c,hist)
            count += 1
    canonical = {(0,1):0, (0,2):1, (1,2):k-1}
    assert census(canonical,k) == bounds
    return count


def check_construction(k):
    """Build the equality witness and check every triangle and intrinsic grade."""
    from graded_search import changes
    from trisat import tri_ok
    outer = {(0,1):0, (0,2):1, (1,2):k-1}
    levels = [range(3,k-1,2), range(2,k-2,2), range(3,k-3,2)]
    points = [(p,b) for p,ls in enumerate(levels) for b in range(1 << len(ls))]
    edges = {}
    rays = [0]*len(points)
    for i,j in combinations(range(len(points)),2):
        p,a = points[i]
        q,b = points[j]
        d = outer[p,q] if p != q else levels[p][(a^b).bit_length()-1]
        edges[i,j] = d
        rays[i] |= 1 << d
        rays[j] |= 1 << ((d+k)%(2*k))
    for i,j,h in combinations(range(len(points)),3):
        assert tri_ok(edges[i,j],edges[j,h],(edges[i,h]+k)%(2*k),k)
    counts = Counter(changes(w,k) for w in rays)
    assert counts == budget(k)
    print("direct witness", k, len(points), "triangles", comb(len(points),3),
          "grades", sorted(counts.items()))


if __name__ == "__main__":
    limit = int(sys.argv[1])
    print("labelled triangles checked", sum(triangle_sweep(k) for k in range(5,limit+1,2)))
    print("last extremal census", budget(limit))
    if len(sys.argv)>2:
        check_construction(int(sys.argv[2]))
