"""Check the unused-class halving step and monotonicity of the odd-arc count."""
from collections import Counter
from itertools import combinations
from random import Random

from graded_skeletons import load, valid


def odd_arcs(classes,k):
    a = sorted(classes)
    return sum((((t-s)%k) or k)%2 for s,t in zip(a,a[1:]+a[:1]))


def split(conf,n,k,u):
    # Rotate the unused class to zero. Both parts then miss classes 0,1,2.
    rotated = {e:(d-u)%(2*k) for e,d in conf.items()}
    signs = [None]*n
    for (p,q),d in rotated.items():
        if d%k in (1,2):
            for v,sign in [(p,d//k),(q,1-d//k)]:
                assert signs[v] in (None,sign)
                signs[v] = sign
    for side in (0,1):
        ids = [p for p,s in enumerate(signs) if (s or 0)==side]
        new = {}
        for i,j in combinations(range(len(ids)),2):
            d = rotated[ids[i],ids[j]]
            assert d%k >= 3
            new[i,j] = d%k-2 + (d//k)*(k-2)
        yield len(ids),new


if __name__ == "__main__":
    rng = Random(130504)
    counts = Counter()
    for k,n,conf in load():
        if k<7:
            continue
        for _ in range(25):
            ids = sorted(rng.sample(range(n),rng.randint(2,n)))
            edges = {(i,j):conf[ids[i],ids[j]] for i,j in combinations(range(len(ids)),2)}
            classes = {d%k for d in edges.values()}
            odd = odd_arcs(classes,k)
            assert valid(edges,len(ids),k)
            for u in set(range(k))-classes:
                parts = list(split(edges,len(ids),k,u))
                assert sum(size for size,_ in parts)==len(ids)
                for size,new in parts:
                    assert valid(new,size,k-2)
                    after = odd_arcs({d%(k-2) for d in new.values()},k-2)
                    assert after<=odd
                counts[k] += 1
    print("splits checked by circumference", dict(sorted(counts.items())))
