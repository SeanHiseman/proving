"""Finite window tests for configurations with three saturated centers."""
import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

from contract_check import valid
from six_centers import bits, templates


def anchors(k, size):
    mod, full, lines = 2*k, (1 << (2*k))-1, (1 << k)-1
    def rotate(w, d):
        return ((w >> d) | (w << (mod-d))) & full
    def opposite(w):
        return rotate(w, k)
    words = templates(k)
    seen = set()
    for u in words:
        if u & 3 != 3:
            continue
        partners = [w for w in words if w & opposite(u)]
        for others in combinations(partners,size-1):
            stars = (u,*others)
            if any(not a & opposite(b) for a,b in combinations(stars,2)):
                continue
            union = 0
            for w in stars:
                union |= w
            marks = (union | (union >> k)) & lines
            doubled = marks | (marks << k)
            if (doubled | doubled >> 1 | doubled >> 2 | doubled >> 3 | doubled >> 4) & lines != lines:
                continue
            key = min(tuple(sorted(rotate(x,d) for x in stars)) for d in bits(union)
                      if any(rotate(x,d) & 3 == 3 for x in stars))
            if key in seen:
                continue
            seen.add(key)
            for edges in product(*(bits(a & opposite(b)) for a,b in combinations(stars,2))):
                if size==2 or valid(edges[0],edges[2],(edges[1]+k)%mod,mod,k):
                    yield stars, edges, marks


def test(k, widths, scattered, centers, size):
    mod = 2*k
    allowed = {(a,b): sum(1 << d for d in range(mod) if valid(a,d,(b+k)%mod,mod,k))
               for a in range(mod) for b in range(mod)}
    counts = Counter()
    failures = []
    for stars, edges, marks in anchors(k,size):
        links = list(zip(combinations(range(size),2),edges))
        types = [t for t in product(*(bits(s) for s in stars))
                 if all(allowed[d,t[i]] >> t[j] & 1 for (i,j),d in links)]
        def common(a,b):
            mask = (1 << mod)-1
            for u,v in zip(a,b):
                mask &= allowed[u,v]
            return mask
        pair = [[common(a,b) for b in types] for a in types]
        # Every gap reduced to length four or five may later be extended by
        # an even number of ticks. Reserve an interior seam outside the window.
        occupied = list(bits(marks))
        seams = [set(t%k for t in range(a+1,b-1))
                 for a,b in zip(occupied,occupied[1:]+[occupied[0]+k]) if b-a >= 4]

        # Every actual type must be pairwise compatible. A maximal such
        # family must supply each occupied ray, and two neighbors on the
        # isolated ray of a saturated star in a strict sink.
        families = []
        def extend(chosen, candidates, excluded):
            if not candidates and not excluded:
                families.append(chosen)
            while candidates:
                t = candidates.pop()
                extend(chosen+[t], [s for s in candidates if pair[t][s]],
                       [s for s in excluded if pair[t][s]])
                excluded.append(t)
        extend([], list(range(len(types))), [])
        fixed = [[] for _ in stars]
        for (i,j),d in links:
            fixed[i].append(d)
            fixed[j].append((d+k)%mod)
        def supplies(family):
            for i,star in enumerate(stars):
                for d in bits(star):
                    adjacent = any(star >> ((d+h)%mod) & 1 for h in (-1,1))
                    need = 1 if adjacent else 2
                    available = fixed[i].count(d) + sum(1+bool(pair[t][t]) for t in family if types[t][i]==d)
                    if available < need:
                        return False
            return True
        families = [f for f in families if supplies(f)]
        def possible_supports(family):
            from functools import lru_cache
            @lru_cache(None)
            def capacity(group):
                union = 0
                for t in group:
                    for s in group:
                        union |= pair[t][s]
                lines = (union | (union >> k)) & ((1 << k)-1)
                unused = list(bits(((1 << k)-1) ^ lines))
                buckets = ((k+1)//2 if not unused else
                           sum((b-a)//2 for a,b in zip(unused,unused[1:]+[unused[0]+k])))
                return 1 << buckets
            survivors = set()
            profiles = {(3,8):[(4,0,1)], (3,9):[(4,0,2),(3,2,1)], (2,9):[(6,0,1)]}
            for h,m,l in profiles[size,centers]:
                for heavy,medium,light in product(*(combinations_with_replacement(family,z) for z in (h,m,l))):
                    outside = (*heavy,*medium,*light)
                    used = tuple(sorted(set(outside)))
                    if used in survivors:
                        continue
                    if any(t==s and not pair[t][t] for t,s in combinations(outside,2)):
                        continue
                    if any(fixed[i].count(d) + sum(types[t][i]==d for t in outside) <
                           (1 if any(star >> ((d+h)%mod) & 1 for h in (-1,1)) else 2)
                           for i,star in enumerate(stars) for d in bits(star)):
                        continue
                    for length in range(1,len(used)+1):
                        for group in combinations(used,length):
                            units = 2*sum(t in group for t in heavy)+sum(t in group for t in medium)
                            cap = capacity(group)*16
                            lower = units*(1 << ((k-1)//2))
                            if cap < lower or (cap == lower and any(t in group for t in light)):
                                break
                        else:
                            continue
                        break
                    else:
                        survivors.add(used)
            return survivors
        def fits(classes, family):
            width = len(classes)
            if any(all(c in classes and (c+1)%k in classes for c in gap) for gap in seams):
                return False
            forward = sum(1 << c for c in classes)
            # Vertices are in the order from the cut at zero. A candidate
            # stores its type and all directions from previously chosen points.
            def exists(candidates, need):
                if need == 1:
                    return bool(candidates)
                for t, labels in candidates:
                    extensions = []
                    for s, rays in candidates:
                        domain = pair[t][s] & forward
                        for a,b in zip(labels,rays):
                            domain &= allowed[a,b]
                        for d in bits(domain):
                            extensions.append((s, (*rays,d)))
                    if exists(extensions, need-1):
                        return True
                return False
            budget = (5-size)*(1 << ((width-3)//2))//2
            return not exists([(t,()) for t in family], budget+1)

        if not families:
            counts["support"] += 1
            continue
        if centers:
            families = set().union(*(possible_supports(f) for f in families))
            if not families:
                counts["outside profile"] += 1
                continue
        for width in widths:
            if width > k:
                continue
            if scattered:
                options = (set(cs) for cs in combinations(range(k), width)
                           if all((b-a)%2 for a,b in zip(cs, (*cs[1:],cs[0]+k))))
            else:
                options = ({(start+i)%k for i in range(width)} for start in range(k))
            options = list(options)
            families = [f for f in families if not any(fits(cs, f) for cs in options)]
            if not families:
                counts[width] += 1
                break
        else:
            counts["uncovered"] += 1
            if len(failures) < 2:
                failures.append((stars,edges))
    return counts, failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("k", nargs="+", type=int)
    parser.add_argument("--widths", nargs="+", type=int, default=[3,5,7])
    parser.add_argument("--scattered", action="store_true")
    parser.add_argument("--centers", type=int, choices=(8,9))
    parser.add_argument("--stars", type=int, choices=(2,3),default=3)
    args = parser.parse_args()
    for k in args.k:
        counts, examples = test(k, args.widths, args.scattered, args.centers, args.stars)
        print(k, dict(counts), examples, flush=True)
