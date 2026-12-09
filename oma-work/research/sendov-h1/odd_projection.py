"""Check the projection of the even-per-arc full-slot slice in ROUND13.md."""
from collections import Counter
from itertools import combinations
from random import Random

from e_lemma import par_poly, polymul
from graded_blowup import profile
from graded_skeletons import load, valid
from slot_bound import structure


def check(conf,k,stats,keep_slots=0):
    arcs,stars = structure(conf,k)
    q = sum(a % 2 for a in arcs)
    if q < 5:
        return
    # Begin immediately after an odd arc, so the half-period seam is a
    # region boundary for the order-preserving projection.
    occupied = sorted({d%k for d in conf.values()})
    offset = occupied[(next(i for i,a in enumerate(arcs) if a%2)+1)%len(arcs)]
    conf = {pair:(d-offset)%(2*k) for pair,d in conf.items()}
    arcs,stars = structure(conf,k)
    free = [i for i,a in enumerate(arcs) for _ in range(a//2)]
    if keep_slots>len(free):
        return
    # Take the outermost slots in this list when checking the two-slot face.
    retained = Counter([free[0],free[-1]][:keep_slots]) if keep_slots else Counter()
    reduced = [a%2+2*retained[i] for i,a in enumerate(arcs)]
    q = sum(reduced)
    occupied = sorted({d%k for d in conf.values()})
    image = {}
    region = 0
    for i,a in zip(occupied,reduced):
        image[i] = region
        region += a
    assert region == q
    poly = []
    for gaps in stars:
        row = [1]
        for span,parity in gaps:
            o = sum(reduced[i] for i in span)
            row = polymul(row,par_poly(o//2,parity))
        poly.append(row)
    keep = [p for p,row in enumerate(poly) if any(row)]
    stats["instances"] += 1
    stats["discarded"] += len(keep)<len(poly)
    stats["merged"] += len(set(image.values()))<len(occupied)
    if len(keep)<2:
        return
    out = {(i,j):image[d%k]+q*(d//k) for i,j in combinations(range(len(keep)),2)
           for d in [conf[keep[i],keep[j]]]}
    assert valid(out,len(keep),q)
    incident = [set() for p in keep]
    for (i,j),d in out.items():
        incident[i].add(d)
        incident[j].add((d+q)%(2*q))
    for p,rays in zip(keep,incident):
        smaller = profile(rays,q)
        assert all(v<=smaller[c] for c,v in enumerate(poly[p]))
        stats["strict center comparisons"] += sum(poly[p]) < sum(smaller.values())


def twist_example():
    # Lexicographic pairs; arc i follows the i-th occupied class.
    k = 13
    conf = dict(zip(combinations(range(6),2),[25,0,6,1,5,11,10,9,10,9,9,9,1,4,11]))
    assert valid(conf,6,k)
    occupied = sorted({d%k for d in conf.values()})
    arcs,stars = structure(conf,k)
    assert arcs == [1,3,1,1,3,1,1,1,1]
    selected = {1,4}
    counts = []
    for gaps in stars:
        row = [1]
        for span,parity in gaps:
            row = polymul(row,par_poly(len(span)//2,parity ^ (len(selected.intersection(span))%2)))
        counts.append(row[3] if len(row)>3 else 0)
    def image(d):
        i = occupied.index(d%k)
        return i+9*((d//k) ^ (sum(j<i for j in selected)%2))
    assert all(counts[p] for p in (0,1,5))
    projected = [image(conf[e]) for e in [(0,1),(1,5),(0,5)]]
    assert projected == [17,6,12]
    assert not valid(dict(zip(combinations(range(3),2),[17,12,6])),3,9)
    rays = [set() for _ in range(6)]
    for (p,q),d in conf.items():
        rays[p].add(image(d))
        rays[q].add((image(d)+9)%18)
    options = [sorted(rays[p] & {(x+9)%18 for x in rays[q]}) for p,q in [(0,1),(0,5),(1,5)]]
    assert options == [[17],[12],[5,6,7]]
    assert all(not valid({(0,1):17,(0,2):12,(1,2):v},3,9) for v in options[2])
    print("twisted example, grade-three counts",counts,"projected forward labels",projected)


if __name__ == "__main__":
    rng = Random(50413)
    stats = [Counter() for _ in range(3)]
    for k,n,conf in load():
        assert valid(conf,n,k)
        for rep in range(41):
            ids = list(range(n)) if rep == 0 else sorted(rng.sample(range(n), rng.randint(3,n)))
            sub = {(i,j):conf[ids[i],ids[j]] for i,j in combinations(range(len(ids)),2)}
            for slots in range(3):
                check(sub,k,stats[slots],slots)
    for slots,count in enumerate(stats):
        print("retained slots",slots,dict(count))
    twist_example()
