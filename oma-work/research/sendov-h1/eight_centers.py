"""Standalone eight-center verifier. Only the Python standard library is needed."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import sys


def check(k, centers):
    mod = 2*k
    profiles = {(2,2,2,2,0)} if centers==8 else {(2,2,2,2,0,0),(2,2,2,1,1,0)}
    profiles = sorted({p for profile in profiles for p in permutations(profile)})
    def opp(d):
        return (d+k)%mod
    def angle(a,b):
        return min((a-b)%mod,(b-a)%mod)
    @lru_cache(None)
    def triangle(x,y,z):
        # Forward edges 01=x, 02=y, 12=z.
        angles = angle(x,y), angle(opp(x),z), angle(y,z)
        return sum(angles)==k and max(angles)<=k-2
    def rotate(star,shift):
        return tuple(sorted((d+shift)%mod for d in star))
    shapes = [(0,1,2,3)]
    for d in range(3,k-1,2):
        shapes.extend([(0,1,d),(0,1,d+k)])
    stars = {rotate(s,i) for s in shapes for i in range(mod)}
    reverse = {s:{opp(d) for d in s} for s in stars}

    @lru_cache(None)
    def buckets(lines):
        if len(lines)==k:
            return (k+1)//2
        start = next(i for i in range(k) if i not in lines)
        count, pos = 0, 1
        while pos < k:
            if (start+pos)%k in lines:
                count += 1
                pos += 2
            else:
                pos += 1
        return count

    tested = fallback = multiset_count = 0
    seen = set()
    for u in sorted(s for s in stars if 0 in s and 1 in s):
        for v,w in combinations(sorted(s for s in stars if reverse[s].intersection(u)),2):
            if not reverse[w].intersection(v):
                continue
            triple = u,v,w
            marked = sorted({d%k for star in triple for d in star})
            gaps = list(zip(marked,marked[1:]+[marked[0]+k]))
            if any(b-a>5 for a,b in gaps):
                continue
            key = min(tuple(sorted(rotate(s,i) for s in triple)) for i in range(mod))
            if key in seen:
                continue
            seen.add(key)
            windows = []
            for window in combinations(range(k),5):
                if any((b-a)%2==0 for a,b in zip(window, (*window[1:],window[0]+k))):
                    continue
                if all(any(c%k not in window or (c+1)%k not in window for c in range(a+1,b-1))
                       for a,b in gaps if b-a>=4):
                    windows.append(window)
            for x,y,z in product(reverse[v].intersection(u), reverse[w].intersection(u), reverse[w].intersection(v)):
                if not triangle(x,y,z):
                    continue
                tested += 1
                chosen = (x,y), (opp(x),z), (opp(y),opp(z))
                types = [t for t in product(*triple) if triangle(x,t[0],t[1])
                         and triangle(y,t[0],t[2]) and triangle(z,t[1],t[2])]
                demands = [(i,d,1+int((d-1)%mod not in s and (d+1)%mod not in s)-chosen[i].count(d))
                           for i,s in enumerate(triple) for d in s]
                demands = [(i,d,h) for i,d,h in demands if h>0]
                if any(not any(t[i]==d for t in types) for i,d,h in demands):
                    continue
                domain = {(a,b):{e for e in range(mod) if all(triangle(i,j,e) for i,j in zip(a,b))}
                          for a,b in product(types, repeat=2)}
                @lru_cache(None)
                def capacity(group):
                    lines = frozenset(e%k for a,b in product(group, repeat=2) for e in domain[a,b])
                    return 1 << buckets(lines)
                @lru_cache(None)
                def good_window(group):
                    for window in windows:
                        # Sort a putative triangle in the half-circle order at cut 0.
                        for a,b,c in product(group,repeat=3):
                            labels = [domain[p].intersection(window) for p in ((a,b),(a,c),(b,c))]
                            if any(triangle(*edges) for edges in product(*labels)):
                                break
                        else:
                            return True
                    return False
                used_window = False
                for outside in combinations_with_replacement(types,centers-3):
                    if any(not domain[a,b] for a,b in combinations(outside,2)):
                        continue
                    if any(sum(t[i]==d for t in outside)<h for i,d,h in demands):
                        continue
                    group = tuple(sorted(set(outside)))
                    # A zero in a profile represents a strictly positive
                    # weight; all other entries give lower bounds in quarter units.
                    possible = profiles
                    for length in range(1,len(group)+1):
                        for sub in combinations(group,length):
                            indices = [i for i,t in enumerate(outside) if t in sub]
                            cap = 16*capacity(sub)
                            def fits(profile):
                                lower = sum(profile[i] for i in indices) << ((k-1)//2)
                                return cap>lower or (cap==lower and all(profile[i] for i in indices))
                            possible = [profile for profile in possible if fits(profile)]
                            if not possible:
                                break
                        if not possible:
                            break
                    if possible:
                        multiset_count += 1
                        if not good_window(group):
                            raise AssertionError((k,triple,(x,y,z),outside))
                        used_window = True
                fallback += used_window
    return tested,fallback,multiset_count


if __name__ == "__main__":
    centers = int(sys.argv[1]) if len(sys.argv)>1 else 8
    assert centers in (8,9)
    for k in range(5,26,2):
        print(k,*check(k,centers),flush=True)
