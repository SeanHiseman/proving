"""Verify weighted contraction at isolated one/two-class runs, and list reduced supports."""
from collections import Counter
from itertools import combinations
from random import Random

from graded_skeletons import load, valid


def gaps(A,k):
    a = sorted(A)
    return tuple((b-c)%k or k for c,b in zip(a,a[1:]+a[:1]))


def weights(conf,n,k):
    rays = [set() for _ in range(n)]
    for (i,j),d in conf.items():
        rays[i].add(d%k)
        rays[j].add(d%k)
    # Credit a singleton with the size of an explicit binary cube in D(k).
    return [1<<sum(max(0,g//2-1) for g in gaps(a,k)) if a else 1<<(k//2) for a in rays]


def runs(A,k):
    if len(A)==k:
        return
    for start in sorted(A):
        if (start-1)%k in A:
            continue
        length = 1
        while (start+length)%k in A:
            length += 1
        yield start,length


def check(conf,n,k,start,length):
    assert valid(conf,n,k)
    original = weights(conf,n,k)
    # Move the run to {1} or {1,2}. Class zero is a guard.
    rot = {e:(d-start+1)%(2*k) for e,d in conf.items()}
    signs = [None]*n
    for (i,j),d in rot.items():
        if 1<=d%k<=length:
            for p,s in [(i,d//k),(j,1-d//k)]:
                assert signs[p] in (None,s)
                signs[p] = s
    credits = [0]*n
    q = sum(g%2 for g in gaps({d%k for d in conf.values()},k))
    for sign in (0,1):
        keep = [i for i,s in enumerate(signs) if s is None or s==sign]
        part = {}
        for i,j in combinations(range(len(keep)),2):
            d = rot[keep[i],keep[j]]
            assert d%k>=3
            part[i,j] = d%k-2 + (d//k)*(k-2)
        assert valid(part,len(keep),k-2)
        assert sum(g%2 for g in gaps({d%(k-2) for d in part.values()},k-2))<=q
        for p,w in zip(keep,weights(part,len(keep),k-2)):
            credits[p] += w
    assert all(a<=b for a,b in zip(original,credits)), (conf,start,original,credits)
    return sum(s is None for s in signs)


def reduced_patterns(k,q):
    patterns = set()
    for mask in range(1,1<<k):
        A = {i for i in range(k) if mask>>i&1}
        g = gaps(A,k)
        if max(g)>3 or sum(x%2 for x in g)!=q or any(n<=2 for _,n in runs(A,k)):
            continue
        patterns.add(min(t[i:]+t[:i] for t in (g,g[::-1]) for i in range(len(g))))
    return sorted(patterns)


if __name__=="__main__":
    rng = Random(50491)
    totals = Counter()
    for k,n,conf in load():
        for t in range(50):
            keep = list(range(n)) if not t else sorted(rng.sample(range(n),rng.randint(2,n)))
            sub = {(i,j):conf[keep[i],keep[j]] for i,j in combinations(range(len(keep)),2)}
            A = {d%k for d in sub.values()}
            for start,size in runs(A,k):
                if size<=2:
                    neutral = check(sub,len(keep),k,start,size)
                    totals[size,"splits"] += 1
                    totals[size,"neutral incidences"] += neutral
    print("weighted checks", sorted(totals.items()))
    for k in (15,17):
        pats = reduced_patterns(k,9)
        print("K",k,"patterns",len(pats),["".join(map(str,g)) for g in pats])
