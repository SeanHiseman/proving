"""Enumerate two saturated stars and a specified half-weight star for nine centers."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

from contract_check import r_of, valid
from six_centers import bits, templates


def positive_parts(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(1,total-length+2):
        for rest in positive_parts(total-first,length-1):
            yield (first,*rest)


def half_stars(k):
    """List the exact signed stars of deficit three with at most six marks."""
    mod = 2*k
    words = set()
    for runs in (1,2,3):
        for size in range(runs,min(7-runs,k-runs)+1):
            for lengths in positive_parts(size,runs):
                for blanks in positive_parts(k-size,runs):
                    odd_gaps = size-runs+sum(b%2==0 for b in blanks)
                    if 2*runs+odd_gaps!=7:
                        continue
                    pieces = []
                    start = 0
                    for a,b in zip(lengths,blanks):
                        pieces.append(((1 << a)-1) << start)
                        start += a+b
                    for lifts in product((0,k),repeat=runs-1):
                        word = sum(p << j for p,j in zip(pieces,(0,*lifts)))
                        for shift in range(mod):
                            words.add(((word << shift) | (word >> (mod-shift))) & ((1 << mod)-1))
    return sorted(words)


def assignments(k):
    mod,full,lines = 2*k,(1 << (2*k))-1,(1 << k)-1
    def rotate(w,d):
        return ((w >> d) | (w << (mod-d))) & full
    def mirror(w):
        return sum(1 << ((-d)%mod) for d in bits(w))
    sat = templates(k)
    half = half_stars(k)
    containing = [0]*mod
    for i,w in enumerate(half):
        for d in bits(w):
            containing[d] |= 1 << i
    @lru_cache(None)
    def companions(w):
        pool = 0
        for d in bits(rotate(w,k)):
            pool |= containing[d]
        return pool
    @lru_cache(None)
    def orbit(w):
        return tuple(rotate(x,d) for x in (w,mirror(w)) for d in range(mod))
    seen = set()
    for u in sat:
        if u & 3 != 3:
            continue
        for v in sat:
            edges = u & rotate(v,k)
            if not edges:
                continue
            key = min(tuple(sorted(pair)) for pair in zip(orbit(u),orbit(v)))
            if key in seen:
                continue
            seen.add(key)
            base = u | v
            for ix in bits(companions(u) & companions(v)):
                w = half[ix]
                union = base | w
                marks = (union | (union >> k)) & lines
                doubled = marks | (marks << k)
                if (doubled | doubled >> 1 | doubled >> 2 | doubled >> 3 | doubled >> 4) & lines != lines:
                    continue
                for a,b,c in product(bits(edges),bits(u & rotate(w,k)),bits(v & rotate(w,k))):
                    if valid(a,c,(b+k)%mod,mod,k):
                        yield (u,v,w),(a,b,c),marks


def test(k, profile=True):
    mod = 2*k
    opp = lambda d:(d+k)%mod
    allowed = {(a,b):sum(1 << d for d in range(mod) if valid(a,d,opp(b),mod,k))
               for a in range(mod) for b in range(mod)}
    @lru_cache(None)
    def extra(star,d):
        lines = {v%k for v in bits(star)}
        return r_of(lines-{d%k},k)[0]-r_of(lines,k)[0]
    @lru_cache(None)
    def cover(lines):
        missing = list(bits(((1 << k)-1)^lines))
        return ((k+1)//2 if not missing else
                sum((b-a)//2 for a,b in zip(missing,missing[1:]+[missing[0]+k])))
    stats = Counter()
    first = None
    for stars,(a,b,c),marks in assignments(k):
        stats["assignments"] += 1
        fixed = ((a,b),(opp(a),c),(opp(b),opp(c)))
        choices = [list(bits(w)) for w in stars]
        types = [(x,y,z) for x,y,z in product(*choices)
                 if allowed[a,x] >> y & 1 and allowed[b,x] >> z & 1 and allowed[c,y] >> z & 1]
        demands = []
        for i,star in enumerate(stars):
            for d in choices[i]:
                delta = extra(star,d)
                used = fixed[i].count(d)
                # An unmarked neighbor has weight at most A/2. A sole
                # saturated neighbor can support a single exponent increase.
                need = 1 + (delta>0 and (i<2 or used==0 or delta>=2))
                if need>used:
                    demands.append((i,d,need-used))
        if any(not any(t[i]==d for t in types) for i,d,h in demands):
            continue
        if sum(h for i,d,h in demands if i==2)>6:
            continue
        stats["ray support"] += 1
        if not profile:
            continue
        pair = [[allowed[t[0],s[0]] & allowed[t[1],s[1]] & allowed[t[2],s[2]] for s in types] for t in types]
        @lru_cache(None)
        def capacity(group):
            union = 0
            for t,s in product(group,repeat=2):
                union |= pair[t][s]
            return 8 << cover((union | (union >> k)) & ((1 << k)-1))
        unit = 1 << ((k-1)//2)
        survivors = set()
        for six in combinations_with_replacement(range(len(types)),6):
            group = tuple(sorted(set(six)))
            if group in survivors:
                continue
            if any(not pair[t][s] for t,s in combinations(six,2)):
                continue
            if any(sum(types[t][i]==d for t in six)<h for i,d,h in demands):
                continue
            lights = set(group)
            for j in range(1,len(group)+1):
                for subset in combinations(group,j):
                    count = sum(t in subset for t in six)
                    cap = capacity(subset)
                    if cap <= (count-1)*unit:
                        lights.clear()
                    elif cap < count*unit:
                        lights.intersection_update(subset)
                    if not lights:
                        break
                if not lights:
                    break
            if lights:
                survivors.add(group)
        if survivors:
            stats["outside profiles"] += 1
            if first is None:
                first = (stars,(a,b,c),len(survivors))
    return dict(stats),first


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("k",nargs="+",type=int)
    parser.add_argument("--support-only",action="store_true")
    args = parser.parse_args()
    for k in args.k:
        print(k,*test(k,not args.support_only),flush=True)
