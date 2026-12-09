"""Look for the five-piece partition of a three-dimensional Boolean face."""
from itertools import combinations
import sys

from region_families import threshold


def order_obstruction(words,q,d):
    """Test subfamilies compatible with fixing all except d coordinates."""
    from collections import defaultdict
    from functools import lru_cache
    from verify_region_grades import orderable

    @lru_cache(None)
    def possible(family):
        if len(family)<=2:
            return True
        # Put the two sign parts in opposite blocks and interchange the
        # blocks at r. Both internal sweeps may use all the other regions.
        for r in range(d):
            if all((p|n)>>r&1 for p,n in family):
                parts = [tuple(w for w in family if w[b]>>r&1) for b in (0,1)]
                if all(parts):
                    return all(possible(part) for part in parts)
        return orderable(family,d)

    tested = 0
    for coord in combinations(range(q),d):
        free = sum(1<<t for t in coord)
        outside = (1<<q)-1-free
        groups = defaultdict(list)
        for i,(p,n) in enumerate(words):
            blank = outside & ~(p|n)
            extra = blank
            local = tuple(sum(1<<j for j,r in enumerate(coord) if mask>>r&1) for mask in (p,n))
            while True:
                groups[(p&outside)|extra].append((i,local))
                if not extra:
                    break
                extra = (extra-1)&blank
        for background,entries in groups.items():
            if len(entries)<3:
                continue
            tested += 1
            if not possible(tuple(sorted(w for _,w in entries))):
                return coord,background,[i for i,_ in entries],tested
    return None,None,[],tested


def windmill(words,q):
    # Values[x] is the unique selected template compatible with assignment x.
    owner = []
    for x in range(1<<q):
        hits = [i for i,(p,n) in enumerate(words) if x&p==p and not x&n]
        assert len(hits)<=1
        owner.append(hits[0] if hits else -1)
    for a,b,c in combinations(range(q),3):
        rr = [1<<t for t in (a,b,c)]
        offsets = [sum(r for j,r in enumerate(rr) if i>>j&1) for i in range(8)]
        for x in range(1<<q):
            if x&offsets[-1]:
                continue
            rows = [owner[x|v] for v in offsets]
            if -1 in rows or len(set(rows))!=5:
                continue
            singles = [i for i,v in enumerate(rows) if rows.count(v)==1]
            if len(singles)==2 and singles[0]^singles[1]==7:
                assert sorted(rows.count(t) for t in set(rows)) == [1,1,2,2,2]
                return (a,b,c), x, rows
    return None


if __name__ == '__main__':
    if sys.argv[1]=='order':
        from ast import literal_eval
        from pathlib import Path
        family = literal_eval(Path(sys.argv[2]).read_text())
        print(order_obstruction(family,13,int(sys.argv[3])),flush=True)
        sys.exit(0)
    from region_orders import orbit
    q,k,limit = map(int,sys.argv[1:])
    remaining = {tuple(sorted(w)) for w in threshold(q,k,limit)}
    while remaining:
        family = min(remaining)
        images = orbit(family,q,k%2)
        assert images <= remaining
        remaining -= images
        result = windmill(family,q)
        print('orbit',len(images),'face',result,flush=True)
        if result is None:
            print('representative',family,flush=True)
