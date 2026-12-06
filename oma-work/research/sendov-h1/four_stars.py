"""Enumerate the possible residual edge classes for fixed saturated centers."""
import sys
from itertools import combinations, product
from functools import lru_cache
from six_centers import bits, templates


def check(k, size):
    mod = 2*k
    full = (1 << mod)-1
    lines = (1 << k)-1
    words = templates(k)
    opposite = lambda w: ((w << k) | (w >> k)) & full
    containing = [0]*mod
    for i, w in enumerate(words):
        for d in bits(w):
            containing[d] |= 1 << i
    adjacency = []
    for w in words:
        neighbors = 0
        for d in bits(opposite(w)):
            neighbors |= containing[d]
        adjacency.append(neighbors)
    # allowed[a,b] is the mask of q->r directions if p->q=a and p->r=b.
    def valid(a, b, c):
        turns = ((b-a) % mod, (c-b) % mod, (a-c) % mod)
        return all(2 <= x <= k for x in turns) or all(2 <= (-x) % mod <= k for x in turns)
    allowed = {(a,b): sum(1 << d for d in range(mod) if valid(a,d,(b+k) % mod))
               for a in range(mod) for b in range(mod)}
    pairs = list(combinations(range(size), 2))
    triples = list(combinations(range(size), 3))
    tested = 0
    seen = set()
    largest = 0

    def test(indices):
        nonlocal tested, largest
        star = [words[i] for i in indices]
        marks = 0
        for w in star:
            marks |= (w | (w >> k)) & lines
        cover = marks | (marks << k)
        if (cover | cover >> 1 | cover >> 2 | cover >> 3 | cover >> 4) & lines != lines:
            return  # Five consecutive unmarked classes: contract in this gap.
        # Deduplicate by rotations bringing a directed adjacent pair to 0,1.
        key = min(tuple(sorted(((w >> d) | (w << (mod-d))) & full for w in star))
                  for d in range(mod) if any(w >> d & w >> ((d+1) % mod) & 1 for w in star))
        if key in seen:
            return
        seen.add(key)
        rays = list(product(*(list(bits(w)) for w in star)))
        for choice in product(*(bits(star[i] & opposite(star[j])) for i,j in pairs)):
            edge = dict(zip(pairs, choice))
            if not all(allowed[edge[i,j],edge[i,h]] >> edge[j,h] & 1 for i,j,h in triples):
                continue
            tested += 1
            extensions = [r for r in rays if all(allowed[edge[i,j],r[i]] >> r[j] & 1
                                                  for i,j in pairs)]
            possible = 0
            masks = {}
            for index, a in enumerate(extensions):
                for j, b in enumerate(extensions[index:], index):
                    mask = full
                    for u,v in zip(a,b):
                        mask &= allowed[u,v]
                    masks[index,j] = (mask | (mask >> k)) & lines
                    possible |= masks[index,j]
            def buckets(mask):
                unused = list(bits(lines ^ mask))
                return ((k+1)//2 if not unused else
                        sum((b-a)//2 for a,b in zip(unused, unused[1:]+[k+unused[0]])))
            count = buckets(possible)
            largest = max(largest, count)
            limit = (5-size) << ((k-5)//2)
            if 2**count <= limit:
                continue
            @lru_cache(None)
            def bound(group):
                # Incompatible types cannot both occur. Otherwise splitting
                # a type off and using separate pair covers is always valid.
                if not group:
                    return 0
                types = list(bits(group))
                merged = 0
                for a in types:
                    merged |= masks[a,a]
                for a,b in combinations(types,2):
                    if not masks[a,b]:
                        return max(bound(group ^ (1<<a)), bound(group ^ (1<<b)))
                    merged |= masks[a,b]
                value = 2**buckets(merged)
                if len(types) > 1 and value > 1:
                    for a in types:
                        value = min(value, 2**buckets(masks[a,a]) + bound(group ^ (1<<a)))
                return value
            value = bound((1 << len(extensions))-1)
            if value > limit:
                return star, edge, list(bits(possible)), value, limit

    def extend(chosen, candidates):
        if len(chosen) == size:
            return test(chosen)
        while candidates.bit_count() >= size-len(chosen):
            bit = candidates & -candidates
            i = bit.bit_length()-1
            candidates ^= bit
            failure = extend(chosen+[i], candidates & adjacency[i])
            if failure is not None:
                return failure

    for i,w in enumerate(words):
        if w & 3 == 3:
            failure = extend([i], adjacency[i])
            if failure is not None:
                return tested, largest, failure
    return tested, largest, None


if __name__ == "__main__":
    size = int(sys.argv[1])
    assert size in (2,3,4)
    total = 0
    for k in range(5, 7*size+6, 2):
        tested, largest, failure = check(k, size)
        total += tested
        print(k, tested, largest, flush=True)
        if failure is not None:
            print("residual class bound fails", failure)
            break
    else:
        print("normalized assignments checked:", total)
